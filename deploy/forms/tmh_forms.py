#!/usr/bin/env python3
"""Form backend for The Manufacturing House website.

Receives the "Start a project" brief as JSON on POST /api/brief and the enquiry / quick-quote
forms (js/lead.js) on POST /api/lead (nginx proxies both here). For a brief it
emails it with the tech pack attached to the merchandising inbox, sends the visitor a copy,
and saves every submission to disk first so no lead is lost if mail is down.

Python standard library only. Settings come from the environment (see tmh-forms.env.example);
the SMTP password lives only in /etc/tmh-forms.env on the server, never in the repo.
"""
import base64
import json
import os
import re
import smtplib
import ssl
import sys
import threading
import time
import uuid
from email.message import EmailMessage
from email.utils import formataddr, make_msgid
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

SMTP_HOST = os.environ.get("SMTP_HOST", "smtp.gmail.com")
SMTP_PORT = int(os.environ.get("SMTP_PORT", "587"))
SMTP_USER = os.environ.get("SMTP_USER", "")
SMTP_PASS = os.environ.get("SMTP_PASS", "").replace(" ", "")
MAIL_TO = [a.strip() for a in os.environ.get("MAIL_TO", "launchpad@lal10.com").split(",") if a.strip()]
FROM_NAME = os.environ.get("FROM_NAME", "The Manufacturing House")
REPLY_TO = os.environ.get("REPLY_TO", "contact@lal10.com")
LISTEN = os.environ.get("LISTEN", "127.0.0.1:8787")
DATA_DIR = os.environ.get("DATA_DIR", "/var/lib/tmh-forms")
MAX_FILE = 10 * 1024 * 1024          # tech pack limit, bytes (Gmail caps a message at 25 MB)
MAX_BODY = 15 * 1024 * 1024          # request limit: 10 MB file is ~13.4 MB as base64
RATE = (5, 600)                      # at most 5 briefs per IP per 10 minutes

EMAIL_RE = re.compile(r"^[^\s@<>,;\"]+@[^\s@<>,;\"]+\.[^\s@<>,;\"]+$")
FIELDS = [  # key, label, max length
    ("name", "Name", 120), ("email", "Email", 200), ("company", "Brand / company", 200),
    ("phone", "Phone / WhatsApp", 60), ("need", "I need", 60), ("cat", "Making", 60),
    ("qty", "Units per style", 60), ("ship", "Ship to", 60), ("notes", "Notes", 4000),
    ("page", "Sent from page", 200),
]
_hits = {}
_lock = threading.Lock()


def log(*a):
    print(time.strftime("%Y-%m-%d %H:%M:%S"), *a, file=sys.stderr, flush=True)


def one_line(s):
    return re.sub(r"[\r\n\t]+", " ", s).strip()


def rate_ok(ip):
    now = time.time()
    with _lock:
        recent = [t for t in _hits.get(ip, []) if now - t < RATE[1]]
        if len(recent) >= RATE[0]:
            _hits[ip] = recent
            return False
        recent.append(now)
        _hits[ip] = recent
        if len(_hits) > 5000:  # keep memory bounded
            for k in [k for k, v in _hits.items() if not v or now - v[-1] > RATE[1]]:
                _hits.pop(k, None)
        return True


def clean(data):
    out = {}
    for key, _, limit in FIELDS:
        v = data.get(key, "")
        v = v if isinstance(v, str) else ""
        v = v.strip()[:limit]
        out[key] = v if key == "notes" else one_line(v)
    return out


def summary(d, file_name):
    rows = [f"{label}: {d[key] or '-'}" for key, label, _ in FIELDS if key != "page"]
    rows.append(f"Tech pack: {file_name + ' (attached)' if file_name else 'not attached'}")
    return "\n".join(rows)


def send(msgs):
    ctx = ssl.create_default_context()
    with smtplib.SMTP(SMTP_HOST, SMTP_PORT, timeout=30) as s:
        s.starttls(context=ctx)
        s.login(SMTP_USER, SMTP_PASS)
        for m in msgs:
            s.send_message(m)


def build_mails(d, file_name, file_type, file_bytes, ref):
    what = d["cat"] or "production enquiry"
    who = d["company"] or d["name"]
    team = EmailMessage()
    team["Subject"] = f"New brief - {what} - {who} [{ref}]"
    team["From"] = formataddr((f"{FROM_NAME} website", SMTP_USER))
    team["To"] = ", ".join(MAIL_TO)
    team["Reply-To"] = formataddr((d["name"], d["email"]))
    team["Message-ID"] = make_msgid(domain=SMTP_USER.split("@")[-1] or None)
    team.set_content(
        "A new brief came in from the website. Reply to this email to answer the brand directly.\n\n"
        f"{summary(d, file_name)}\n\nPage: {d['page'] or '-'}\nReference: {ref}\n"
    )
    if file_bytes:
        maintype, _, subtype = (file_type or "application/octet-stream").partition("/")
        if not subtype or "/" in subtype:
            maintype, subtype = "application", "octet-stream"
        team.add_attachment(file_bytes, maintype=maintype, subtype=subtype, filename=file_name)

    copy = EmailMessage()
    copy["Subject"] = "We received your brief - The Manufacturing House"
    copy["From"] = formataddr((FROM_NAME, SMTP_USER))
    copy["To"] = formataddr((d["name"], d["email"]))
    copy["Reply-To"] = REPLY_TO
    copy.set_content(
        f"Hi {d['name']},\n\n"
        "Thank you for your brief. A merchandiser will reply within one working day with costing, "
        "MOQ and a sampling slot.\n\n"
        "Here is a copy of what you sent:\n\n"
        f"{summary(d, file_name)}\n\n"
        "To add anything, just reply to this email or WhatsApp us on +91 85860 52969.\n\n"
        "The Manufacturing House by Lal10\nhttps://themanufacturinghouse.com\n"
    )
    return team, copy


def save(ref, d, file_name, file_bytes):
    day = os.path.join(DATA_DIR, time.strftime("%Y-%m"))
    os.makedirs(day, exist_ok=True)
    base = os.path.join(day, time.strftime("%Y%m%d-%H%M%S-") + ref)
    if file_bytes:
        safe = re.sub(r"[^\w.\-]+", "_", file_name)[:120] or "file"
        with open(base + "-" + safe, "wb") as f:
            f.write(file_bytes)
    with open(base + ".json", "w", encoding="utf-8") as f:
        json.dump(dict(d, file=file_name, ref=ref), f, ensure_ascii=False, indent=1)
    return base


# ---------- enquiry / quick-quote forms (js/lead.js posts here) ----------
LEAD_FIELDS = [  # key, label, max length
    ("name", "Name", 120), ("company", "Company", 200), ("email", "Email", 200), ("phone", "Phone / WhatsApp", 60),
    ("country_name", "Country", 80), ("category", "Making", 80), ("quantity", "Units per style", 40),
    ("launch", "Launch / delivery", 80), ("message", "Message", 4000), ("lang", "Language", 5), ("form", "Form", 10),
    ("page", "Page", 300), ("landing", "Landing page", 300), ("referrer", "Referrer", 300), ("pages", "Pages viewed", 5),
    ("utm_source", "utm_source", 100), ("utm_medium", "utm_medium", 100), ("utm_campaign", "utm_campaign", 150),
    ("utm_term", "utm_term", 150), ("utm_content", "utm_content", 150), ("gclid", "gclid", 200), ("gbraid", "gbraid", 200),
    ("wbraid", "wbraid", 200), ("fbclid", "fbclid", 200), ("msclkid", "msclkid", 200), ("li_fat_id", "li_fat_id", 200),
]
FREE_MAIL = re.compile(r"@(gmail|googlemail|yahoo|ymail|hotmail|outlook|live|msn|icloud|me|aol|proton|protonmail|gmx|web|mail|yandex|qq|163)\.", re.I)
# Auto-reply per page language, same text as tools/lead/google-apps-script.gs
REPLY = {
 "en": [
  "We received your enquiry",
  "Thank you for contacting The Manufacturing House. A merchandiser will reply within one working day with costing, MOQ and a sampling slot.\n\nTo speed things up, reply to this email with a tech pack, reference photos or a target price.\n\nUseful reading: https://themanufacturinghouse.com/guides.html"
 ],
 "de": [
  "Wir haben Ihre Anfrage erhalten",
  "Vielen Dank für Ihre Anfrage bei The Manufacturing House. Ein Merchandiser meldet sich innerhalb eines Werktags mit Kalkulation, MOQ und Musterslot.\n\nAntworten Sie gern mit Tech Pack, Referenzfotos oder Zielpreis auf diese E-Mail."
 ],
 "fr": [
  "Nous avons bien reçu votre demande",
  "Merci d’avoir contacté The Manufacturing House. Un merchandiser vous répondra sous un jour ouvré avec chiffrage, MOQ et créneau de prototype.\n\nVous pouvez répondre à cet e-mail avec une fiche technique, des photos de référence ou un prix cible."
 ],
 "es": [
  "Hemos recibido su solicitud",
  "Gracias por contactar con The Manufacturing House. Un merchandiser le responderá en un día hábil con costes, MOQ y fecha de muestra.\n\nPuede responder a este email con su ficha técnica, fotos de referencia o precio objetivo."
 ],
 "it": [
  "Abbiamo ricevuto la vostra richiesta",
  "Grazie per aver contattato The Manufacturing House. Un merchandiser risponderà entro un giorno lavorativo con costi, MOQ e slot campione.\n\nPotete rispondere a questa email con scheda tecnica, foto di riferimento o prezzo obiettivo."
 ],
 "nl": [
  "We hebben uw aanvraag ontvangen",
  "Bedankt voor uw aanvraag bij The Manufacturing House. Een merchandiser antwoordt binnen één werkdag met calculatie, MOQ en sampleslot.\n\nU kunt op deze e-mail reageren met een tech pack, referentiefoto’s of doelprijs."
 ],
 "pt": [
  "Recebemos o seu pedido",
  "Obrigado por contactar a The Manufacturing House. Um merchandiser responderá num dia útil com custos, MOQ e data de amostra.\n\nPode responder a este email com ficha técnica, fotos de referência ou preço-alvo."
 ],
 "ar": [
  "تلقينا طلبك",
  "شكرًا لتواصلك مع The Manufacturing House. سيرد عليك مسؤول تجاري خلال يوم عمل بالتكلفة والحد الأدنى للطلب وموعد العينة.\n\nيمكنك الرد على هذه الرسالة بملف المواصفات أو صور مرجعية أو السعر المستهدف."
 ],
 "he": [
  "קיבלנו את פנייתכם",
  "תודה שפניתם ל-The Manufacturing House. מרצ׳נדייזר יחזור אליכם תוך יום עבודה עם תמחור, מינימום ומועד דוגמה.\n\nאפשר להשיב למייל זה עם Tech Pack, תמונות רפרנס או מחיר יעד."
 ],
 "ru": [
  "Мы получили ваш запрос",
  "Спасибо за обращение в The Manufacturing House. Мерчандайзер ответит в течение рабочего дня с расчётом, MOQ и датой образца.\n\nВы можете ответить на это письмо, приложив техзадание, фото-референсы или целевую цену."
 ]
}


def lead_score(d):
    qty = {"25\u2013100": 5, "100\u2013500": 15, "500\u20132,000": 25, "2,000\u201310,000": 35, "10,000+": 40}
    s = qty.get(d["quantity"], 0)
    s += 10 if d["company"] else 0
    s += 15 if d["email"] and not FREE_MAIL.search(d["email"]) else 0
    s += 10 if d["phone"] else 0
    s += 10 if len(d["message"]) > 40 else 0
    s += 5 if d["launch"] else 0
    s += 5 if d["category"] else 0
    s += 5 if any(d[k] for k in ("utm_source", "gclid", "fbclid", "msclkid", "li_fat_id")) else 0
    try:
        s += 5 if int(d["pages"] or 0) >= 3 else 0
    except ValueError:
        pass
    return s, ("HOT" if s >= 60 else "WARM" if s >= 30 else "COLD")


def handle_lead(data):
    d = {}
    for key, _, limit in LEAD_FIELDS:
        v = data.get(key, "")
        v = (v if isinstance(v, str) else str(v) if isinstance(v, (int, float)) else "").strip()[:limit]
        d[key] = v if key == "message" else one_line(v)
    if not EMAIL_RE.match(d["email"]):
        return 400, {"ok": False, "error": "Please add a valid email so we can reply."}
    score, grade = lead_score(d)
    ref = uuid.uuid4().hex[:8].upper()
    try:
        path = save(ref, dict(d, score=score, grade=grade, kind="lead"), "", b"")
    except Exception as e:
        path = None
        log("save failed", ref, repr(e))
    who = d["company"] or d["name"] or d["email"]
    team = EmailMessage()
    team["Subject"] = f"[{grade} {score}] Enquiry - {who} ({d['country_name'] or '-'}) [{ref}]"
    team["From"] = formataddr((f"{FROM_NAME} website", SMTP_USER))
    team["To"] = ", ".join(MAIL_TO)
    team["Reply-To"] = formataddr((d["name"] or who, d["email"]))
    rows = [f"{label}: {d[key] or '-'}" for key, label, _ in LEAD_FIELDS if d[key] or key in ("name", "company", "phone", "country_name")]
    team.set_content("A new enquiry came in from the website. Reply to this email to answer the buyer directly.\n\n"
                     f"Lead score: {grade} ({score})\n\n" + "\n".join(rows) + f"\n\nReference: {ref}\n")
    try:
        send([team])
    except Exception as e:
        log("MAIL FAILED", ref, repr(e), "saved at", path)
        if not path:
            return 502, {"ok": False, "error": "We could not send your enquiry just now."}
        return 200, {"ok": True, "ref": ref}
    subj, body = REPLY.get(d["lang"], REPLY["en"])
    copy = EmailMessage()
    copy["Subject"] = f"{subj} - The Manufacturing House"
    copy["From"] = formataddr((FROM_NAME, SMTP_USER))
    copy["To"] = formataddr((d["name"], d["email"])) if d["name"] else d["email"]
    copy["Reply-To"] = REPLY_TO
    copy.set_content((f"{d['name']},\n\n" if d["name"] else "") + body + "\n\nThe Manufacturing House by Lal10\n"
                     "https://themanufacturinghouse.com \u00b7 WhatsApp +91 85860 52969\n")
    try:
        send([copy])
    except Exception as e:
        log("copy to visitor failed", ref, repr(e))
    log("lead", ref, grade, score)
    return 200, {"ok": True, "ref": ref}


class Handler(BaseHTTPRequestHandler):
    server_version = "tmh-forms"

    def log_message(self, fmt, *args):
        pass

    def reply(self, code, obj):
        body = json.dumps(obj).encode()
        self.send_response(code)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        if self.path == "/api/health":
            return self.reply(200, {"ok": True})
        self.reply(404, {"ok": False})

    def do_POST(self):
        route = self.path.split("?")[0]
        if route not in ("/api/brief", "/api/lead"):
            return self.reply(404, {"ok": False})
        ip = self.headers.get("X-Real-IP") or self.client_address[0]
        try:
            n = int(self.headers.get("Content-Length") or 0)
        except ValueError:
            n = 0
        if n <= 0 or n > MAX_BODY:
            return self.reply(413, {"ok": False, "error": "That file is too large. Send the brief without it and email or WhatsApp the file to us."})
        try:
            data = json.loads(self.rfile.read(n))
            assert isinstance(data, dict)
        except Exception:
            return self.reply(400, {"ok": False, "error": "Something went wrong reading the form."})

        if data.get("website"):  # honeypot field humans never see: pretend success
            log("honeypot", ip)
            return self.reply(200, {"ok": True})
        if not rate_ok(ip):
            return self.reply(429, {"ok": False, "error": "Too many briefs from your connection. Please wait a few minutes."})

        if route == "/api/lead":
            return self.reply(*handle_lead(data))

        d = clean(data)
        if not d["name"]:
            return self.reply(400, {"ok": False, "error": "Please add your name."})
        if not EMAIL_RE.match(d["email"]):
            return self.reply(400, {"ok": False, "error": "Please add a valid email so we can reply."})

        file_name = one_line(str(data.get("file_name") or ""))[:150].replace("/", "_").replace("\\", "_")
        file_type = one_line(str(data.get("file_type") or ""))[:100]
        file_bytes = b""
        if data.get("file_b64") and file_name:
            try:
                file_bytes = base64.b64decode(str(data["file_b64"]), validate=True)
            except Exception:
                return self.reply(400, {"ok": False, "error": "The file could not be read. Try sending it again."})
            if len(file_bytes) > MAX_FILE:
                return self.reply(413, {"ok": False, "error": "That file is over 10 MB. Send the brief without it and email or WhatsApp the file to us."})
        else:
            file_name = ""

        ref = uuid.uuid4().hex[:8].upper()
        try:
            path = save(ref, d, file_name, file_bytes)
        except Exception as e:
            path = None
            log("save failed", ref, repr(e))

        team, copy = build_mails(d, file_name, file_type, file_bytes, ref)
        try:
            send([team])
        except Exception as e:
            log("MAIL FAILED", ref, repr(e), "saved at", path)
            if path:  # saved on disk: the team can still recover it, so tell the visitor it arrived
                return self.reply(200, {"ok": True, "ref": ref, "copy": False})
            return self.reply(502, {"ok": False, "error": "We could not send your brief just now."})
        try:
            send([copy])
            sent_copy = True
        except Exception as e:
            sent_copy = False
            log("copy to visitor failed", ref, repr(e))
        log("brief", ref, "from", ip, "file" if file_bytes else "no file")
        return self.reply(200, {"ok": True, "ref": ref, "copy": sent_copy})


def main():
    if "--check" in sys.argv:  # verify the SMTP login without sending anything
        with smtplib.SMTP(SMTP_HOST, SMTP_PORT, timeout=30) as s:
            s.starttls(context=ssl.create_default_context())
            s.login(SMTP_USER, SMTP_PASS)
        print("SMTP login OK for", SMTP_USER)
        return
    if not SMTP_USER or not SMTP_PASS:
        sys.exit("SMTP_USER and SMTP_PASS must be set")
    host, _, port = LISTEN.rpartition(":")
    srv = ThreadingHTTPServer((host or "127.0.0.1", int(port)), Handler)
    log("tmh-forms listening on", LISTEN, "->", ", ".join(MAIL_TO))
    srv.serve_forever()


if __name__ == "__main__":
    main()
