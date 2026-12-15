"""Builds the SEO / GEO / AEO landing pages, hubs, sitemap and llms files for
themanufacturinghouse.com.

Run from anywhere:  python tools/seo/build.py
Edit the page content in content_*.py, then re-run. Generated files are written
to the site root. Facts about the company live in FACTS below: change them in one
place and every page, schema block and llms file picks them up.
"""
import html
import urllib.parse
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
sys.path.insert(0, HERE)

from content_services import PAGES as SERVICE_PAGES  # noqa: E402
from content_products import PAGES as PRODUCT_PAGES  # noqa: E402
from content_markets import PAGES as MARKET_PAGES  # noqa: E402
from content_guides import PAGES as GUIDE_PAGES  # noqa: E402
from content_hubs import build_hubs  # noqa: E402
from content_more import GUIDES as MORE_GUIDES, PRODUCTS as MORE_PRODUCTS  # noqa: E402

from content_more2 import (GUIDES as MORE_GUIDES2, PRODUCTS as MORE_PRODUCTS2,  # noqa: E402
                           SRC as SOURCES, SOURCES_FOR)

from content_countries import build_country_pages, hub_page as country_hub, calc_data, COUNTRIES, EXISTING  # noqa: E402
from content_lang import LANGS, CAT_SLUGS  # noqa: E402

PRODUCT_PAGES = PRODUCT_PAGES + MORE_PRODUCTS + MORE_PRODUCTS2
GUIDE_PAGES = GUIDE_PAGES + MORE_GUIDES + MORE_GUIDES2
for _p in PRODUCT_PAGES + GUIDE_PAGES + SERVICE_PAGES + MARKET_PAGES:
    if _p['slug'] in SOURCES_FOR and not _p.get('sources'):
        _p['sources'] = SOURCES_FOR[_p['slug']]

SITE = 'https://themanufacturinghouse.com'
UPDATED = '2026-12-15'
UPDATED_HUMAN = '15 December 2026'
FIRST_PUBLISHED = '2026-12-09'
ORG_ID = SITE + '/#org'
WA = ('https://wa.me/919167106930?text=Hi%20The%20Manufacturing%20House%2C%20I%27d%20'
      'like%20to%20discuss%20a%20production%20order.')

FACTS = {
    'factories': '180+',
    'moq': 'from 25 units per style on select designs',
    'sample': 'about 15 days',
    'bulk': 'about 25 days after sample approval',
    'shelf': 'around 35 days from concept to shelf with TheFashionOS',
    'brands': '45+',
    'livelihoods': '40,000+',
    'founded': '2017',
    'email': 'contact@lal10.com',
    'wa': '+91 91671 06930',
}

ARROW = ('<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" '
         'stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">'
         '<path d="M5 12h14"></path><path d="M13 6l6 6-6 6"></path></svg>')

NAV = [('index.html', 'Home'), ('about.html', 'About'), ('manufacturing.html', 'Manufacturing'),
       ('services.html', 'Services'), ('lookbook.html', 'Lookbook'), ('guides.html', 'Guides'),
       ('team.html', 'Team'), ('investors.html', 'Investors')]

SECTION_LABEL = {'service': 'Services', 'product': 'Services', 'market': 'Services', 'guide': 'Guides',
                 'country': 'By country'}
SECTION_HUB = {'service': 'services.html', 'product': 'services.html', 'market': 'services.html',
               'guide': 'guides.html', 'country': 'clothing-manufacturer-by-country.html'}
COUNTRY_PAGES = []  # filled in main()
LANG_PAGES = []  # filled in main()

UI_EN = dict(home='Home', countries='By country', short='Short answer', key_facts='Key facts',
             updated='Updated 15 December 2026 · By the merchandising team at The Manufacturing House (Lal10), Noida',
             toc='On this page', faq_eyebrow='FAQ', faq_h='Questions buyers ask', keep='Keep reading', related='Related pages',
             quote='Get a quote in 1 working day', lookbook='See the lookbook', start='Start a project',
             cta_eyebrow='Start a project', cta_h='Send us a tech pack. We’ll send back a sample.',
             cta_lede='Send a tech pack, a reference garment or just a target price. A merchandiser replies within one working day '
                      'with costing, MOQ and a sampling slot. Low MOQs from 25 units per style on select designs.',
             name='Your name *', company='Brand / company', email='Work email *', phone='Phone / WhatsApp', country='Country *',
             other='Which country?', making='What are you making?', units='Units per style', launch='Target launch',
             launch_ph='e.g. March 2027', message='Tell us about the order',
             message_ph='Styles, fabric, target price, FOB or landed, links to a tech pack or references',
             submit='Get costing, MOQ and a sampling slot',
             note='A merchandiser replies within one working day. We use your details only to reply to this enquiry.',
             privacy='Privacy', or_email='Or email', choose='Choose', choose_country='Choose a country', other_country='Other country',
             err='Please add your name, a valid email and your country.',
             ok='Thank you. Your brief is with our merchandising team. Expect costing, MOQ and a sampling slot within one working day.',
             almost='Almost done. Send your brief to a merchandiser by email or WhatsApp. We reply within one working day.',
             send_email='Send by email', send_wa='Send on WhatsApp', ship_to='Ship to', brief_on='Brief sent on',
             approve='Days you need to approve the sample', c_sample='Sample in your hands*', c_bulk='Bulk ready to ship',
             c_sea='Arrives by sea', c_air='Arrives by air',
             c_note='*Samples about 15 days; bulk about 25 days after approval; transit is typical port to port and excludes '
                    'customs clearance. Estimates, not a commitment.',
             c_cta='Lock in this timeline: get a quote', consent='We use analytics cookies only if you agree.',
             accept='Accept', decline='Decline', quick_h='Get a quote in one working day',
             quick_p='Tell us where you sell and what you make. A merchandiser replies with costing, MOQ and a sampling slot.',
             quick_btn='Get my quote')
QUICK_UI = {
    'de': ('Angebot in einem Werktag', 'Sagen Sie uns, wo Sie verkaufen und was Sie fertigen möchten.', 'Angebot anfordern'),
    'fr': ('Devis en un jour ouvré', 'Dites-nous où vous vendez et ce que vous fabriquez.', 'Recevoir mon devis'),
    'es': ('Presupuesto en un día hábil', 'Díganos dónde vende y qué quiere fabricar.', 'Pedir presupuesto'),
    'it': ('Preventivo in un giorno lavorativo', 'Diteci dove vendete e cosa volete produrre.', 'Chiedi il preventivo'),
    'nl': ('Offerte binnen één werkdag', 'Vertel ons waar u verkoopt en wat u wilt laten maken.', 'Offerte aanvragen'),
    'pt': ('Orçamento num dia útil', 'Diga-nos onde vende e o que quer produzir.', 'Pedir orçamento'),
    'ar': ('عرض سعر خلال يوم عمل', 'أخبرنا أين تبيع وماذا تريد أن تصنع.', 'اطلب عرض السعر'),
    'he': ('הצעת מחיר תוך יום עבודה', 'ספרו לנו איפה אתם מוכרים ומה תרצו לייצר.', 'קבלו הצעת מחיר'),
    'ru': ('Расчёт за один рабочий день', 'Расскажите, где вы продаёте и что хотите производить.', 'Получить расчёт'),
}
for _L in LANGS:
    _q = QUICK_UI[_L['code']]
    _L['ui'] = dict(UI_EN, **_L['ui'])
    _L['ui'].update(quick_h=_q[0], quick_p=_q[1], quick_btn=_q[2], cats=_L['cats'], cnames=_L['countries'])
U = UI_EN
I18N_KEYS = ['err', 'ok', 'almost', 'send_email', 'send_wa', 'ship_to', 'brief_on', 'approve', 'c_sample', 'c_bulk', 'c_sea',
             'c_air', 'c_note', 'c_cta', 'choose_country', 'other_country', 'consent', 'accept', 'decline', 'privacy']
LANG_LINK = {'de': 'Diese Seite auf Deutsch', 'fr': 'Lire en français', 'es': 'Leer en español', 'it': 'Leggi in italiano',
             'nl': 'Lees in het Nederlands', 'pt': 'Ler em português', 'ar': 'اقرأ بالعربية', 'he': 'לקריאה בעברית',
             'ru': 'Читать на русском'}
POPULAR = ['germany', 'france', 'netherlands', 'spain', 'italy', 'sweden', 'denmark', 'switzerland', 'israel',
           'saudi-arabia', 'canada', 'australia', 'russia', 'poland']


def esc(s):
    return html.escape(s, quote=True)


def strip_tags(s):
    return re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', s))).strip()


def all_pages():
    return SERVICE_PAGES + PRODUCT_PAGES + MARKET_PAGES + GUIDE_PAGES + COUNTRY_PAGES + LANG_PAGES


def page_index():
    return {p['slug']: p for p in all_pages()}


# --------------------------------------------------------------------------- chrome

def header_html(active):
    links = ''.join(
        '<a href="%s" class="navlink%s">%s</a>' % (h, ' on' if h == active else '', t) for h, t in NAV)
    return f'''<header class="site-h">
<div class="wrap" style="max-width:1440px;display:flex;flex-wrap:wrap;align-items:center;justify-content:space-between;gap:14px 32px;padding-top:24px;padding-bottom:24px">
<a href="index.html" aria-label="The Manufacturing House home" style="text-decoration:none;color:inherit;display:flex;align-items:center;gap:14px">
<img src="assets/images/logo.png" alt="Lal10" style="height:44px;width:auto" width="88" height="44">
<span style="display:flex;flex-direction:column;line-height:1.05;gap:5px"><span style="font-family:'Archivo',sans-serif;font-weight:800;font-size:17px;font-stretch:118%;letter-spacing:0.04em">THE MANUFACTURING HOUSE</span><span class="mono" style="font-size:9.5px;letter-spacing:.32em;opacity:.75">by Lal10 · India</span></span>
</a>
<button type="button" class="mnav-btn" aria-label="Open menu" aria-expanded="false" aria-controls="mainnav"><svg class="ic-menu" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><path d="M4 7h16"></path><path d="M4 12h16"></path><path d="M4 17h16"></path></svg><svg class="ic-close" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><path d="M6 6l12 12"></path><path d="M18 6L6 18"></path></svg></button>
<nav id="mainnav" aria-label="Main" style="display:flex;flex-wrap:wrap;gap:6px 26px;align-items:center">{links}</nav>
<a href="#start" class="btn btn-red" style="min-height:44px;padding:0 20px">{U['start']} {ARROW}</a>
</div>
</header>'''


def footer_links_html():
    """Link band shared by every page (new and existing) so crawlers and answer
    engines can reach every landing page in two clicks."""
    idx = page_index()

    def col(title, slugs):
        items = ''.join('<a href="%s">%s</a>' % (s + '.html', esc(idx[s]['nav'])) for s in slugs if s in idx)
        return '<div class="fl-col"><span class="mono fl-h">%s</span>%s</div>' % (title, items)

    return ('<nav class="fl" aria-label="Services, products, markets and guides">'
            + col('Services', [p['slug'] for p in SERVICE_PAGES])
            + col('What we make', [p['slug'] for p in PRODUCT_PAGES])
            + col('Markets we ship to', [p['slug'] for p in MARKET_PAGES]).replace(
                '</div>', '<a href="clothing-manufacturer-by-country.html"><strong>All countries →</strong></a></div>')
            + col('Popular countries', ['clothing-manufacturer-india-' + c for c in POPULAR])
            + col('Buyer guides', [p['slug'] for p in GUIDE_PAGES])
            + '<div class="fl-col"><span class="mono fl-h">Other languages</span>%s</div>' % ''.join(
                '<a href="%s.html" lang="%s" hreflang="%s">%s</a>' % (L['slug'], L['code'], L['code'], L['native']) for L in LANGS)
            + '</nav>')


def footer_html():
    nav = ''.join('<a href="%s" style="color:#fff;text-decoration:none">%s</a>' % (h, t) for h, t in NAV)
    nav += '<a href="faq.html" style="color:#fff;text-decoration:none">FAQ</a><a href="glossary.html" style="color:#fff;text-decoration:none">Glossary</a><a href="contact.html" style="color:#fff;text-decoration:none">Contact</a><a href="clothing-manufacturer-by-country.html" style="color:#fff;text-decoration:none">Countries</a><a href="privacy.html" style="color:#fff;text-decoration:none">Privacy</a>'
    certs = ''.join(
        '<span class="cert"><img src="assets/images/%s" alt="%s" loading="lazy"></span>' % (f, a)
        for f, a in [('cert_bsci.png', 'amfori BSCI'), ('cert_wrap.png', 'WRAP'), ('cert_gots.png', 'GOTS'),
                     ('cert_oeko.png', 'OEKO-TEX® Standard 100'), ('cert_sedex.png', 'Sedex · SMETA')])
    return f'''<footer style="background:#0B0C0E;color:#fff">
<div class="wrap" style="padding-top:40px;padding-bottom:40px;display:flex;flex-direction:column;gap:40px">
<!-- seo-links:start -->{footer_links_html()}<!-- seo-links:end -->
<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(200px,1fr));gap:40px;border-top:1px solid rgba(255,255,255,.16);padding-top:44px;font-size:15px;line-height:1.6">
<div style="display:flex;flex-direction:column;gap:14px"><img src="assets/images/logo.png" alt="Lal10" loading="lazy" style="height:64px;width:auto;align-self:flex-start"><span style="color:#A9A59C">The Manufacturing House is operated by Bhagwandas Retail Pvt Ltd (Lal10). Fair Trade certified.</span></div>
<div style="display:flex;flex-direction:column;gap:10px"><span class="mono" style="color:#A9A59C">Explore</span>{nav}</div>
<div style="display:flex;flex-direction:column;gap:10px"><span class="mono" style="color:#A9A59C">Talk to us</span><a href="mailto:contact@lal10.com" style="color:#fff;text-decoration:none">contact@lal10.com</a><a href="{WA}" target="_blank" rel="noopener" style="color:#fff;text-decoration:none">WhatsApp +91 91671 06930</a><a href="tel:+918890584844" style="color:#fff;text-decoration:none">+91 88905 84844</a></div>
<div style="display:flex;flex-direction:column;gap:10px"><span class="mono" style="color:#A9A59C">Offices</span><span>India (HQ, Noida) · United States · Japan</span><span class="mono" style="color:#A9A59C;margin-top:8px">Network compliance</span><span style="display:flex;flex-wrap:wrap;gap:6px">{certs}</span></div>
</div>
<div style="display:flex;flex-wrap:wrap;justify-content:space-between;gap:12px"><p class="mono" style="margin:0;color:#A9A59C;font-size:11px">© 2026 The Manufacturing House · themanufacturinghouse.com</p><p class="mono" style="margin:0;color:#A9A59C;font-size:11px">Made in India. Worn everywhere.</p></div>
</div></footer>
<div class="dock"><a href="#start" class="up" aria-label="Send a tech pack"><span>Send tech pack</span></a><a href="{WA}" class="wa" target="_blank" rel="noopener" aria-label="Chat with us on WhatsApp"><span>WhatsApp us</span></a></div>'''


def cta_html():
    return f'''<section id="start" class="cta">
<div class="wrap">
<p class="mono eyebrow" style="color:#FF6B52">{U['cta_eyebrow']}</p>
<h2 class="disp" style="font-size:clamp(40px,5.4vw,84px);color:#fff;margin-top:18px">{U['cta_h']}</h2>
<p class="lede" style="color:#CFCBC3;max-width:760px;margin-top:22px">{U['cta_lede']}</p>
{lead_form_html()}
<div style="display:flex;flex-wrap:wrap;gap:12px;margin-top:30px">
<a class="btn btn-ghost" style="color:#fff" href="mailto:contact@lal10.com?subject=Production%20enquiry%20-%20The%20Manufacturing%20House">{U['or_email']} contact@lal10.com</a>
<a class="btn btn-ghost" style="color:#fff" href="{WA}" target="_blank" rel="noopener">WhatsApp +91 91671 06930</a>
</div>
</div>
</section>'''


CATS_EN = ['Shirts', 'Tops &amp; blouses', 'Dresses', 'T-shirts &amp; knits', 'Trousers &amp; bottoms', 'Jackets &amp; outerwear',
           'Denim', 'Kidswear', 'Sportswear', 'Sleepwear &amp; loungewear', 'Soft-home', 'Craft / handloom']
QTY = ['25–100', '100–500', '500–2,000', '2,000–10,000', '10,000+']


def cat_options():
    labels = U.get('cats') or CATS_EN
    return ''.join('<option value="%s">%s</option>' % (en, lab) for en, lab in zip(CATS_EN, labels))


def quick_form_html():
    return f'''<div class="quick"><h2 class="h3">{U['quick_h']}</h2><p>{U['quick_p']}</p>
<form class="lead lead-quick" novalidate aria-label="{esc(U['quick_h'])}"><div class="lead-fields"><div class="lead-grid">
<label>{U['email']}<input name="email" type="email" autocomplete="email" required></label>
<label>{U['country']}<select name="country" required><option value="">{U['choose_country']}</option></select></label>
<label hidden>{U['other']}<input name="country_other"></label>
<label>{U['making']}<select name="category"><option value="">{U['choose']}</option>{cat_options()}</select></label>
<label>{U['units']}<select name="quantity"><option value="">{U['choose']}</option>{''.join('<option>%s</option>' % q for q in QTY)}</select></label>
</div><label class="lead-hp" aria-hidden="true">Website<input name="website" tabindex="-1" autocomplete="off"></label>
<p class="lead-err" role="alert" hidden></p><button type="submit" class="btn btn-red">{U['quick_btn']} {ARROW}</button>
<p class="lead-note">{U['note']} <a href="privacy.html">{U['privacy']}</a>.</p></div><div class="lead-done" hidden></div></form></div>'''


def lead_form_html():
    qty = QTY
    opt = lambda xs: ''.join('<option>%s</option>' % x for x in xs)
    return f'''<form class="lead" novalidate aria-label="{esc(U['cta_eyebrow'])}">
<div class="lead-fields">
<div class="lead-grid">
<label>{U['name']}<input name="name" autocomplete="name" required></label>
<label>{U['company']}<input name="company" autocomplete="organization"></label>
<label>{U['email']}<input name="email" type="email" autocomplete="email" required></label>
<label>{U['phone']}<input name="phone" type="tel" autocomplete="tel"></label>
<label>{U['country']}<select name="country" required><option value="">{U['choose_country']}</option></select></label>
<label hidden>{U['other']}<input name="country_other"></label>
<label>{U['making']}<select name="category"><option value="">{U['choose']}</option>{cat_options()}</select></label>
<label>{U['units']}<select name="quantity"><option value="">{U['choose']}</option>{opt(qty)}</select></label>
<label>{U['launch']}<input name="launch" placeholder="{esc(U['launch_ph'])}"></label>
</div>
<label class="lead-msg">{U['message']}<textarea name="message" rows="3" placeholder="{esc(U['message_ph'])}"></textarea></label>
<label class="lead-hp" aria-hidden="true">Website<input name="website" tabindex="-1" autocomplete="off"></label>
<p class="lead-err" role="alert" hidden></p>
<button type="submit" class="btn btn-red">{U['submit']} {ARROW}</button>
<p class="lead-note">{U['note']} <a href="privacy.html">{U['privacy']}</a>.</p>
</div>
<div class="lead-done" hidden></div>
</form>'''


def alternates_html(p, url):
    alts = p.get('alternates') or [('en', url), ('x-default', url)]
    return '\n'.join('<link rel="alternate" hreflang="%s" href="%s">' % a for a in alts)


def html_attrs(p):
    return 'lang="%s"%s' % (p.get('lang', 'en'), ' dir="rtl"' if p.get('dir') == 'rtl' else '')


def head_html(p, url, graph, hero):
    title = p['title']
    desc = p['desc']
    kw = p.get('keywords', '')
    img = SITE + '/assets/images/' + hero
    return f'''<!doctype html>
<html {html_attrs(p)}>
<head>
<meta charset="utf-8">
<title>{esc(title)}</title>
<meta name="viewport" content="width=device-width, initial-scale=1">
<link rel="icon" href="favicon.ico" sizes="any">
<link rel="icon" type="image/png" sizes="32x32" href="assets/images/favicon-32.png">
<link rel="apple-touch-icon" href="assets/images/apple-touch-icon.png">
<link rel="manifest" href="site.webmanifest">
<meta name="theme-color" content="#0B0C0E">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Archivo:wdth,wght@62..125,400..900&amp;family=Inter:wght@400;500;600&amp;family=JetBrains+Mono:wght@400;500&amp;display=swap" rel="stylesheet">
<link rel="preload" as="image" href="assets/images/{hero}" fetchpriority="high">
<link rel="stylesheet" href="css/content.css">
<link rel="stylesheet" href="css/mobile.css">
<script src="js/mobile.js" defer></script>
<script src="js/lead-config.js" defer></script>
<script src="js/lead.js" defer></script>
<!-- seo:start -->
<meta name="description" content="{esc(desc)}">
{('<meta name="keywords" content="%s">' % esc(kw)) if kw else ''}
<meta name="robots" content="index,follow,max-image-preview:large,max-snippet:-1,max-video-preview:-1">
<link rel="canonical" href="{url}">
{alternates_html(p, url)}
<meta name="author" content="The Manufacturing House by Lal10">
<meta name="geo.region" content="IN-UP">
<meta name="geo.placename" content="Noida, India">
<meta property="og:type" content="{'article' if p.get('type') == 'guide' else 'website'}">
<meta property="og:site_name" content="The Manufacturing House by Lal10">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{img}">
<meta property="og:image:alt" content="{esc(p.get('hero_alt', 'Garment production in The Manufacturing House network, India'))}">
<meta property="og:locale" content="{p.get('locale', 'en_US')}">
{('<meta property="article:published_time" content="%s">\n<meta property="article:modified_time" content="%s">' % (p.get('published', FIRST_PUBLISHED), UPDATED)) if p.get('type') == 'guide' else ''}
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{esc(title)}">
<meta name="twitter:description" content="{esc(desc)}">
<meta name="twitter:image" content="{img}">
<link rel="sitemap" type="application/xml" href="/sitemap.xml">
<link rel="alternate" type="application/rss+xml" title="The Manufacturing House: buyer guides" href="/feed.xml">
<script type="application/ld+json">
{json.dumps(graph, indent=1, ensure_ascii=False)}
</script>
<!-- seo:end -->
</head>'''


# --------------------------------------------------------------------------- schema

FOUNDERS = [
    {'@type': 'Person', '@id': SITE + '/team.html#maneet-gohil', 'name': 'Maneet Gohil',
     'jobTitle': 'CEO & Co-Founder', 'worksFor': {'@id': ORG_ID}, 'sameAs': 'https://www.linkedin.com/in/maneetgohil/'},
    {'@type': 'Person', '@id': SITE + '/team.html#sanchit-govil', 'name': 'Sanchit Govil',
     'jobTitle': 'COO & Co-Founder', 'worksFor': {'@id': ORG_ID}, 'sameAs': 'https://www.linkedin.com/in/sanchitgovil/'},
    {'@type': 'Person', '@id': SITE + '/team.html#albin-jose', 'name': 'Albin Jose',
     'jobTitle': 'CPO & Co-Founder', 'worksFor': {'@id': ORG_ID}, 'sameAs': 'https://www.linkedin.com/in/albin-anto-jose/'},
]


def org_ref():
    return {'@type': 'Organization', '@id': ORG_ID, 'name': 'The Manufacturing House',
            'alternateName': ['The Manufacturing House by Lal10', 'Lal10'],
            'legalName': 'Bhagwandas Retail Pvt Ltd', 'url': SITE + '/',
            'logo': SITE + '/assets/images/logo.png', 'email': FACTS['email'],
            'telephone': '+91-91671-06930', 'foundingDate': FACTS['founded'],
            'address': {'@type': 'PostalAddress', 'addressLocality': 'Noida',
                        'addressRegion': 'Uttar Pradesh', 'addressCountry': 'IN'},
            'description': ('The Manufacturing House by Lal10 is a garment manufacturer and buying house in India. '
                            'It runs 180+ certified MSME garment factories as one accountable operation, taking '
                            'fashion brands, retailers and marketplaces from design and sampling to bulk production '
                            'and FOB or landed shipping.'),
            'slogan': 'Made in India. Worn everywhere.',
            'image': SITE + '/assets/images/factory-onsite-2024-12.jpg',
            'areaServed': ['United States', 'United Kingdom', 'European Union', 'Middle East', 'Japan', 'India'],
            'contactPoint': [{'@type': 'ContactPoint', 'contactType': 'sales', 'email': FACTS['email'],
                              'telephone': '+91-91671-06930', 'availableLanguage': ['English', 'Hindi'],
                              'areaServed': 'Worldwide'}],
            'founder': FOUNDERS,
            'award': ['Forbes Asia 30 Under 30 2020', 'Forbes India 30 Under 30',
                      'Entrepreneur India 35 Under 35 2021', 'ET Power of Ideas winner'],
            'hasCredential': [{'@type': 'EducationalOccupationalCredential', 'name': 'Fair Trade certified'}],
            'knowsAbout': ['Garment manufacturing', 'Apparel sourcing', 'Buying house services',
                           'Private label clothing', 'Low MOQ clothing production', 'Cut-make-trim (CMT)',
                           'Tech packs and sampling', 'Garment quality inspection (AQL)',
                           'Sustainable fashion manufacturing', 'Handloom and Indian craft textiles',
                           'Home textiles'],
            'sameAs': ['https://lal10.com']}


def breadcrumb(items):
    return {'@type': 'BreadcrumbList', 'itemListElement': [
        {'@type': 'ListItem', 'position': i + 1, 'name': n, 'item': SITE + '/' + (u if u != 'index.html' else '')}
        for i, (n, u) in enumerate(items)]}


def faq_schema(url, faqs):
    return {'@type': 'FAQPage', '@id': url + '#faq', 'mainEntity': [
        {'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': strip_tags(a)}}
        for q, a in faqs]}


def word_count(p):
    txt = ' '.join([p['answer']] + [h + ' ' + b for h, b in p['sections']]
                   + [q + ' ' + a for q, a in p.get('faqs', [])] + p.get('takeaways', []))
    return len(strip_tags(txt).split())


def graph_for(p, url, crumbs):
    hero = SITE + '/assets/images/' + p['hero']
    g = [org_ref(),
         {'@type': 'WebSite', '@id': SITE + '/#website', 'url': SITE + '/', 'name': 'The Manufacturing House',
          'publisher': {'@id': ORG_ID}, 'inLanguage': 'en'},
         {'@type': p.get('webpage_type', 'WebPage'), '@id': url + '#webpage', 'url': url, 'name': p['title'],
          'description': p['desc'], 'isPartOf': {'@id': SITE + '/#website'}, 'about': {'@id': ORG_ID},
          'inLanguage': p.get('lang', 'en'), 'datePublished': p.get('published', FIRST_PUBLISHED), 'dateModified': UPDATED,
          'lastReviewed': UPDATED, 'reviewedBy': {'@id': ORG_ID},
          'primaryImageOfPage': {'@type': 'ImageObject', 'url': hero},
          'breadcrumb': {'@id': url + '#breadcrumb'},
          'speakable': {'@type': 'SpeakableSpecification', 'cssSelector': ['h1', '.answer', '.kt']}}]
    if p.get('faq_all'):
        g[-1]['mainEntity'] = faq_schema(url, p['faq_all'])['mainEntity']
    bc = breadcrumb(crumbs)
    bc['@id'] = url + '#breadcrumb'
    g.append(bc)
    t = p.get('type')
    if t in ('service', 'product', 'market', 'country', 'lang'):
        svc = {'@type': 'Service', '@id': url + '#service', 'name': p['h1_plain'],
               'serviceType': p.get('service_type', p['nav']), 'description': strip_tags(p['answer']),
               'provider': {'@id': ORG_ID}, 'url': url, 'image': hero,
               'areaServed': [{'@type': 'Country', 'name': a} for a in p['area']] if t in ('country', 'lang') else p.get('area', ['United States', 'United Kingdom', 'European Union',
                                            'Middle East', 'Japan', 'India']),
               'availableChannel': {'@type': 'ServiceChannel', 'serviceUrl': url,
                                    'servicePhone': '+91-91671-06930', 'availableLanguage': ['English', 'Hindi']}}
        if p.get('offers'):
            svc['hasOfferCatalog'] = {'@type': 'OfferCatalog', 'name': p['nav'], 'itemListElement': [
                {'@type': 'Offer', 'itemOffered': {'@type': 'Service', 'name': o}} for o in p['offers']]}
        g.append(svc)
    if t == 'guide':
        g.append({'@type': 'Article', '@id': url + '#article', 'headline': p['h1_plain'][:110],
                  'description': p['desc'], 'image': hero,
                  'datePublished': p.get('published', FIRST_PUBLISHED), 'dateModified': UPDATED,
                  'author': {'@id': ORG_ID}, 'publisher': {'@id': ORG_ID},
                  'mainEntityOfPage': {'@id': url + '#webpage'}, 'inLanguage': 'en',
                  'articleSection': 'Buyer guides', 'isAccessibleForFree': True,
                  'copyrightHolder': {'@id': ORG_ID}, 'copyrightYear': UPDATED[:4],
                  'keywords': p.get('keywords', ''), 'wordCount': word_count(p),
                  'about': [{'@type': 'Thing', 'name': a} for a in p.get('about', [])]})
    if p.get('sources'):
        cites = [{'@type': 'CreativeWork', 'name': SOURCES[k][0], 'url': SOURCES[k][1]} for k in p['sources']]
        target = next((n for n in g if n['@type'] == 'Article'), g[2])
        target['citation'] = cites
    if p.get('howto'):
        h = p['howto']
        g.append({'@type': 'HowTo', '@id': url + '#howto', 'name': h['name'],
                  'totalTime': h.get('total'), 'step': [
                      {'@type': 'HowToStep', 'position': i + 1, 'name': n, 'text': d}
                      for i, (n, d) in enumerate(h['steps'])]})
    if p.get('terms'):
        g.append({'@type': 'DefinedTermSet', '@id': url + '#terms', 'name': p['h1_plain'], 'hasDefinedTerm': [
            {'@type': 'DefinedTerm', 'name': n, 'description': strip_tags(d), 'inDefinedTermSet': url + '#terms'}
            for n, d in p['terms']]})
    if p.get('itemlist'):
        g.append({'@type': 'ItemList', 'name': p['itemlist_name'], 'itemListElement': [
            {'@type': 'ListItem', 'position': i + 1, 'url': SITE + '/' + u, 'name': n}
            for i, (n, u) in enumerate(p['itemlist'])]})
    if p.get('faqs'):
        g.append(faq_schema(url, p['faqs']))
    return {'@context': 'https://schema.org', '@graph': g}


# --------------------------------------------------------------------------- body

def facts_html(facts):
    rows = ''.join('<tr><th scope="row">%s</th><td>%s</td></tr>' % (k, v) for k, v in facts)
    return '<table class="facts"><caption class="mono">%s</caption><tbody>%s</tbody></table>' % (U['key_facts'], rows)


def takeaways_html(items):
    if not items:
        return ''
    return ('<div class="kt" aria-label="Key takeaways"><p class="mono">Key takeaways</p><ul>%s</ul></div>'
            % ''.join('<li>%s</li>' % esc(t) for t in items))


def sources_html(keys):
    if not keys:
        return ''
    items = ''.join('<li><a href="%s" target="_blank" rel="noopener">%s</a></li>' % (SOURCES[k][1], esc(SOURCES[k][0]))
                    for k in keys)
    return ('<section class="sec" aria-labelledby="src-h"><div class="wrap narrow"><p class="mono eyebrow">References</p>'
            '<h2 id="src-h" class="disp h2">Sources and standards</h2><ul class="src">%s</ul>'
            '<p class="upd mono">Rules and standards change. Check the current version with the issuing body.</p>'
            '</div></section>' % items)


def faqs_html(faqs):
    items = ''.join('<details class="faq"%s><summary><h3>%s</h3></summary><div class="faq-a">%s</div></details>'
                    % (' open' if i < 2 else '', esc(q), a if a.lstrip().startswith('<') else '<p>%s</p>' % a)
                    for i, (q, a) in enumerate(faqs))
    return ('<section class="sec" id="faq" aria-labelledby="faq-h"><div class="wrap narrow">'
            '<p class="mono eyebrow">%s</p><h2 id="faq-h" class="disp h2">%s</h2>%s</div></section>' % (U['faq_eyebrow'], U['faq_h'], items))


def related_html(slugs):
    idx = page_index()
    cards = ''.join('<a class="rel" href="%s.html"><span class="mono">%s</span><strong>%s</strong><span>%s</span></a>'
                    % (s, SECTION_LABEL.get(idx[s]['type'], 'Page') if idx[s]['type'] != 'guide' else 'Guide',
                       esc(idx[s]['nav']), esc(idx[s]['desc'][:120].rsplit(' ', 1)[0] + '…'))
                    for s in slugs if s in idx)
    extra = ('<a class="rel" href="manufacturing.html"><span class="mono">Process</span><strong>How production works</strong>'
             '<span>The 9-step order journey, FOCO model, compliance and specs.</span></a>'
             '<a class="rel" href="lookbook.html"><span class="mono">Lookbook</span><strong>Ready-to-customise styles</strong>'
             '<span>Menswear, womenswear, kidswear and sportswear you can put your label on.</span></a>')
    return ('<section class="sec alt"><div class="wrap"><p class="mono eyebrow">%s</p>'
            '<h2 class="disp h2">%s</h2><div class="rels">%s%s</div></div></section>' % (U['keep'], U['related'], cards, extra))


def body_html(p, crumbs):
    bc = ''.join(('<li><a href="%s">%s</a></li>' % (u, esc(n))) if i < len(crumbs) - 1
                 else '<li aria-current="page">%s</li>' % esc(n) for i, (n, u) in enumerate(crumbs))
    toc = ''.join('<li><a href="#s%d">%s</a></li>' % (i + 1, esc(strip_tags(h))) for i, (h, _) in enumerate(p['sections']))
    secs = ''.join('<section class="sec%s" id="s%d"><div class="wrap narrow"><h2 class="disp h2">%s</h2>%s</div></section>'
                   % (' alt' if i % 2 else '', i + 1, h, b) for i, (h, b) in enumerate(p['sections']))
    active = SECTION_HUB.get(p.get('type'), p.get('active', ''))
    country = p['country']['slug'] if p.get('country') else ''
    return f'''<body{(' data-country="%s"' % country) if country else ''}>
<script type="application/json" id="tmh-dest">{json.dumps(dest_data(), ensure_ascii=False)}</script>
<script type="application/json" id="tmh-i18n">{json.dumps({k: U[k] for k in I18N_KEYS}, ensure_ascii=False)}</script>
<a class="skip" href="#main">Skip to content</a>
<div class="page">
{header_html(active)}
<section class="hero">
<img src="assets/images/{p['hero']}" alt="{esc(p.get('hero_alt', ''))}" width="1600" height="1000" fetchpriority="high" decoding="async">
<div class="shade"></div>
<div class="wrap">
<nav aria-label="Breadcrumb"><ol class="crumbs mono">{bc}</ol></nav>
<p class="mono eyebrow">{p['eyebrow']}</p>
<h1 class="disp">{p['h1']}</h1>
<p class="lede">{p['lede']}</p>
<div class="hero-cta"><a href="#start" class="btn btn-red">{U['quote']} {ARROW}</a><a href="lookbook.html" class="btn btn-ghost" style="color:#fff">{U['lookbook']}</a></div>
</div>
</section>
<main id="main">
<section class="sec"><div class="wrap narrow">
<div class="answer" role="note" aria-label="{esc(U['short'])}"><p class="mono">{U['short']}</p>{p['answer']}</div>
{takeaways_html(p.get('takeaways'))}
{facts_html(p['facts']) if p.get('facts') else ''}
<p class="upd mono">{U['updated']}</p>
{('<nav class="toc" aria-label="%s"><p class="mono">%s</p><ol>%s</ol></nav>' % (esc(U['toc']), U['toc'], toc)) if len(p['sections']) > 2 else ''}
{quick_form_html() if p.get('type') in ('service', 'product', 'market', 'country', 'lang') else ''}
</div></section>
{secs}
{faqs_html(p['faqs']) if p.get('faqs') else ''}
{sources_html(p.get('sources'))}
{related_html(p.get('related', []))}
{cta_html()}
</main>
{footer_html()}
</div>
</body>
</html>
'''


def dest_data():
    """Calculator / form destinations, with country names in the page language where known."""
    d = calc_data()
    for k, (n, _l) in (U.get('cnames') or {}).items():
        if k in d:
            d[k] = [n] + d[k][1:]
    return d


def write_page(p):
    global U
    U = p.get('ui', UI_EN)
    url = SITE + '/' + p['slug'] + '.html'
    t = p.get('type')
    crumbs = [(U['home'], 'index.html')]
    if t == 'lang':
        crumbs.append((U['countries'], 'clothing-manufacturer-by-country.html'))
    elif t in SECTION_HUB and p['slug'] not in ('services', 'guides'):
        crumbs.append((SECTION_LABEL[t], SECTION_HUB[t]))
    crumbs.append((p['nav'], p['slug'] + '.html'))
    graph = graph_for(p, url, crumbs)
    out = head_html(p, url, graph, p['hero']) + '\n' + body_html(p, crumbs)
    if p.get('wa_text'):
        out = out.replace(WA, 'https://wa.me/919167106930?text=' + urllib.parse.quote(p['wa_text']))
    with open(os.path.join(ROOT, p['slug'] + '.html'), 'w', encoding='utf-8', newline='\n') as f:
        f.write(out)
    U = UI_EN


# --------------------------------------------------------------------------- site files

CORE = [('', '1.0', 'weekly', 'factory-onsite-2024-12.jpg', 'Garment manufacturer and buying house in India'),
        ('manufacturing.html', '0.9', 'monthly', 'po_floor.jpg', 'Apparel manufacturing process'),
        ('lookbook.html', '0.9', 'weekly', 'lookbook-cas-09-0.jpg', 'Private label clothing lookbook'),
        ('about.html', '0.8', 'monthly', 'factory-onsite-2024-13.jpg', 'About Lal10'),
        ('team.html', '0.6', 'monthly', 'team-group.jpg', 'Team'),
        ('investors.html', '0.6', 'monthly', 'p_tour.jpg', 'Investors')]


SKIP_IMG = ('logo', 'favicon', 'icon-', 'apple-touch', 'cert_', 'aw', 'lg_', 'bl_', 'in0', 'in1', 'iv', 'f_', 'pl')


def page_images(fname):
    """Content photos on a built page with descriptive alt text, for the image sitemap."""
    path = os.path.join(ROOT, fname)
    if not os.path.exists(path):
        return []
    s = open(path, encoding='utf-8').read()
    out, seen = [], set()
    for f, alt in re.findall(r'<img[^>]*?src="assets/images/([^"]+\.(?:jpg|png))"[^>]*?alt="([^"]{6,})"', s):
        if f in seen or f.startswith(SKIP_IMG):
            continue
        seen.add(f)
        out.append((f, html.unescape(alt)))
    return out


def write_sitemap(extra):
    rows = []
    for path, pr, cf, img, cap in CORE:
        rows.append((path, pr, cf, img, cap))
    for p, pr, cf in extra:
        rows.append((p['slug'] + '.html', pr, cf, p['hero'], p.get('hero_alt', p['nav'])))
    xml = ['<?xml version="1.0" encoding="UTF-8"?>',
           '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" '
           'xmlns:image="http://www.google.com/schemas/sitemap-image/1.1">']
    for path, pr, cf, img, cap in rows:
        imgs = [(img, cap)] + [i for i in page_images(path or 'index.html') if i[0] != img]
        tags = ''.join('<image:image><image:loc>%s/assets/images/%s</image:loc><image:title>%s</image:title></image:image>'
                       % (SITE, f, esc(c)) for f, c in imgs[:30])
        xml.append('  <url><loc>%s/%s</loc><lastmod>%s</lastmod><changefreq>%s</changefreq><priority>%s</priority>%s</url>'
                   % (SITE, path, UPDATED, cf, pr, tags))
    xml.append('</urlset>')
    with open(os.path.join(ROOT, 'sitemap.xml'), 'w', encoding='utf-8', newline='\n') as f:
        f.write('\n'.join(xml) + '\n')


def md(s):
    """Very small HTML -> Markdown for llms-full.txt."""
    s = re.sub(r'<h3[^>]*>(.*?)</h3>', lambda m: '\n#### ' + strip_tags(m.group(1)) + '\n', s, flags=re.S)
    s = re.sub(r'<li[^>]*>(.*?)</li>', lambda m: '\n- ' + strip_tags(m.group(1)), s, flags=re.S)
    s = re.sub(r'<tr[^>]*>(.*?)</tr>', lambda m: '\n- ' + ' | '.join(
        strip_tags(c) for c in re.findall(r'<t[hd][^>]*>(.*?)</t[hd]>', m.group(1), flags=re.S)), s, flags=re.S)
    s = re.sub(r'<a [^>]*href="([^"]+)"[^>]*>(.*?)</a>', lambda m: '[%s](%s)' % (
        strip_tags(m.group(2)), m.group(1) if m.group(1).startswith(('http', 'mailto')) else SITE + '/' + m.group(1)),
               s, flags=re.S)
    s = re.sub(r'</p>|<br\s*/?>|</ul>|</ol>|</table>', '\n', s)
    s = re.sub(r'<[^>]+>', '', s)
    s = html.unescape(s)
    s = re.sub(r'[ \t]+', ' ', s)
    s = re.sub(r'\n\s*\n\s*\n+', '\n\n', s)
    return s.strip()


def write_llms(pages, hubs):
    head = open(os.path.join(HERE, 'llms_head.md'), encoding='utf-8').read().strip()
    groups = [('Services', SERVICE_PAGES), ('Products we manufacture', PRODUCT_PAGES),
              ('Markets we ship to', MARKET_PAGES), ('Countries we ship to', COUNTRY_PAGES), ('Buyer guides', GUIDE_PAGES),
              ('Pages in other languages', LANG_PAGES)]
    lines = [head, '', '## Core pages',
             '- [Home](%s/): overview, brands, capacity, FAQ' % SITE,
             '- [Manufacturing](%s/manufacturing.html): the 9-step order journey, FOCO model, compliance, specs, crafts, FAQ' % SITE,
             '- [Services hub](%s/services.html): every service, product category and market' % SITE,
             '- [Lookbook](%s/lookbook.html): customisable private label collections for menswear, womenswear, kidswear and sportswear' % SITE,
             '- [Guides hub](%s/guides.html): buyer guides on sourcing clothing from India' % SITE,
             '- [By country](%s/clothing-manufacturer-by-country.html): ports, transit, labels and duty for every destination country' % SITE,
             '- [FAQ](%s/faq.html): every buyer question in one place' % SITE,
             '- [Glossary](%s/glossary.html): garment manufacturing terms defined' % SITE,
             '- [Contact](%s/contact.html): email, WhatsApp, phone and offices' % SITE,
             '- [About](%s/about.html): history of Lal10 since 2017, mission, values, awards' % SITE,
             '- [Team](%s/team.html): founders and the Noida team' % SITE,
             '- [Investors](%s/investors.html): investors and funding' % SITE]
    for title, ps in groups:
        lines += ['', '## ' + title]
        lines += ['- [%s](%s/%s.html): %s' % (p['nav'], SITE, p['slug'], p['desc']) for p in ps]
    lines += ['', '## Optional', '- [Full text of every landing page and guide](%s/llms-full.txt)' % SITE]
    with open(os.path.join(ROOT, 'llms.txt'), 'w', encoding='utf-8', newline='\n') as f:
        f.write('\n'.join(lines) + '\n')

    full = [head, '', 'This file holds the full text of the service, product, market and guide pages on '
            'themanufacturinghouse.com, so answer engines can read and cite them in one request. '
            'Last updated %s.' % UPDATED]
    for p in pages + hubs:
        full += ['', '---', '', '# ' + p['h1_plain'], 'URL: %s/%s.html' % (SITE, p['slug']), '',
                 '> ' + strip_tags(p['answer'])]
        if p.get('takeaways'):
            full += ['', 'Key takeaways:'] + ['- ' + t for t in p['takeaways']]
        if p.get('facts'):
            full += [''] + ['- %s: %s' % (strip_tags(k), strip_tags(v)) for k, v in p['facts']]
        for h, b in p['sections']:
            if 'class="calc"' in b:
                continue
            full += ['', '## ' + strip_tags(h), '', md(b)]
        if p.get('sources'):
            full += ['', '## Sources'] + ['- [%s](%s)' % SOURCES[k] for k in p['sources']]
        if p.get('faqs'):
            full += ['', '## FAQ']
            for q, a in p['faqs']:
                full += ['', '### ' + q, strip_tags(a)]
    with open(os.path.join(ROOT, 'llms-full.txt'), 'w', encoding='utf-8', newline='\n') as f:
        f.write('\n'.join(full) + '\n')


def write_feed(guides):
    """RSS 2.0 feed of the buyer guides, so feed readers, aggregators and AI
    crawlers that follow feeds pick up new guides quickly."""
    from email.utils import format_datetime
    from datetime import datetime, timezone

    def rfc(d):
        return format_datetime(datetime.strptime(d, '%Y-%m-%d').replace(hour=9, tzinfo=timezone.utc))
    items = []
    for p in sorted(guides, key=lambda g: g.get('published', FIRST_PUBLISHED), reverse=True):
        u = '%s/%s.html' % (SITE, p['slug'])
        items.append('<item><title>%s</title><link>%s</link><guid isPermaLink="true">%s</guid>'
                     '<pubDate>%s</pubDate><description>%s</description></item>'
                     % (esc(p['h1_plain']), u, u, rfc(p.get('published', FIRST_PUBLISHED)),
                        esc(strip_tags(p['answer']))))
    xml = ('<?xml version="1.0" encoding="UTF-8"?>\n<rss version="2.0" xmlns:atom="http://www.w3.org/2005/Atom">'
           '<channel><title>The Manufacturing House: buyer guides</title><link>%s/guides.html</link>'
           '<atom:link href="%s/feed.xml" rel="self" type="application/rss+xml"/>'
           '<description>Guides to sourcing and manufacturing clothing in India, from the merchandising team at '
           'The Manufacturing House by Lal10.</description><language>en</language><lastBuildDate>%s</lastBuildDate>'
           '%s</channel></rss>\n' % (SITE, SITE, rfc(UPDATED), ''.join(items)))
    with open(os.path.join(ROOT, 'feed.xml'), 'w', encoding='utf-8', newline='\n') as f:
        f.write(xml)


LANG_HEROES = {'de': 'factory-onsite-2024-12.jpg', 'fr': 'po_dress.jpg', 'es': 'factory-onsite-2024-10.jpg',
               'it': 'factory-onsite-2024-16.jpg', 'nl': 'factory-onsite-2024-11.jpg', 'pt': 'factory-onsite-2024-08.jpg',
               'ar': 'factory-onsite-2024-17.jpg', 'he': 'factory-onsite-2024-14.jpg', 'ru': 'po_floor.jpg'}


def build_lang_pages():
    """One full landing page per language, from content_lang.LANGS."""
    cinfo = {c['slug']: c for c in COUNTRIES}
    for e in EXISTING:
        k = e['slug'].replace('clothing-manufacturer-for-', '').replace('-brands', '')
        cinfo[k] = dict(e, ports={'middle-east': 'Jebel Ali (Dubai)', 'us': 'US ports', 'uk': 'UK ports',
                                  'japan': 'Tokyo, Yokohama, Osaka', 'european': 'EU ports'}.get(k, ''))
    pages = []
    for L in LANGS:
        rows = []
        for k, (cn, lab) in L['countries'].items():
            c = cinfo[k]
            rows.append('<tr><th>%s</th><td>%s</td><td>%d–%d %s</td><td>%s %s</td><td>%s</td></tr>'
                        % (cn, c['ports'], c['sea'][0], c['sea'][1], L['weeks'], c['air'], L['days'], lab))
        table = ('<div class="tbl"><table><thead><tr>%s</tr></thead><tbody>%s</tbody></table></div><p>%s</p>'
                 % (''.join('<th>%s</th>' % h for h in L['ship_cols']), ''.join(rows), L['ship_note']))
        cats = ''.join('<li><a href="%s.html">%s</a></li>' % (sl, lab) for sl, lab in zip(CAT_SLUGS, L['cats']))
        steps = ''.join('<li><strong>%s.</strong> %s</li>' % st for st in L['steps'])
        first = next(iter(L['countries']))
        en_country = [k for k in L['countries'] if k in {c['slug'] for c in COUNTRIES}]
        pages.append({
            'slug': L['slug'], 'type': 'lang', 'lang': L['code'], 'dir': L['dir'], 'locale': L['locale'], 'ui': L['ui'],
            'nav': L['native'], 'title': L['title'], 'desc': L['desc'], 'keywords': L['keywords'],
            'hero': LANG_HEROES[L['code']], 'hero_alt': 'The Manufacturing House, India', 'eyebrow': L['eyebrow'],
            'h1': L['h1'], 'h1_plain': L['h1_plain'], 'lede': L['lede'], 'answer': L['answer'], 'facts': L['facts'],
            'service_type': L['h1_plain'], 'area': [cinfo[k]['name'].replace('the ', '') if 'name' in cinfo[k] else k
                                                    for k in L['countries']],
            'country': {'slug': first},
            'sections': [(L['why_h'], '<ul>%s</ul>' % ''.join('<li>%s</li>' % w for w in L['why'])),
                         (L['what_h'], '<ul>%s</ul>' % cats),
                         (L['how_h'], '<ol>%s</ol>' % steps),
                         (L['ship_h'], table),
                         (L['rules_h'], '<ul>%s</ul>' % ''.join('<li>%s</li>' % r for r in L['rules'])),
                         (L['calc_h'], '<div class="calc" data-calc="%s"></div>' % first)],
            'faqs': L['faqs'],
            'related': ['clothing-manufacturer-india-' + k for k in en_country][:2]
                       + ['private-label-clothing-manufacturer-india', 'low-moq-clothing-manufacturer'],
        })
    alts = [(P['lang'], '%s/%s.html' % (SITE, P['slug'])) for P in pages]
    alts += [('en', SITE + '/clothing-manufacturer-by-country.html'),
             ('x-default', SITE + '/clothing-manufacturer-by-country.html')]
    for P in pages:
        P['alternates'] = alts
    return pages, alts


def privacy_page():
    return {
        'slug': 'privacy', 'active': '', 'priority': '0.3', 'nav': 'Privacy',
        'title': 'Privacy Notice | The Manufacturing House by Lal10',
        'desc': 'How The Manufacturing House (Bhagwandas Retail Pvt Ltd, Lal10) uses the details you send through enquiry forms, email and WhatsApp.',
        'hero': 'p_office.jpg', 'hero_alt': 'The Lal10 team at their desks in the Noida office',
        'eyebrow': 'Privacy', 'h1': 'Privacy notice.', 'h1_plain': 'Privacy notice',
        'lede': 'What we collect when you contact us, why, and how to ask us to change or delete it.',
        'answer': '<p>When you send an enquiry we use your name, company, contact details, country and order details only to reply, '
                  'prepare quotes and run any order that follows. We do not sell your data. Email '
                  '<a href="mailto:contact@lal10.com">contact@lal10.com</a> to see, correct or delete what we hold.</p>',
        'sections': [
            ('Who we are', '<p>This website is run by Bhagwandas Retail Pvt Ltd (Lal10), Noida, Uttar Pradesh, India, trading as '
                           'The Manufacturing House. Contact: <a href="mailto:contact@lal10.com">contact@lal10.com</a>.</p>'),
            ('What we collect', '<ul><li>What you type into an enquiry form, email or WhatsApp message: name, company, email, phone, '
                                'country and order details.</li><li>Basic context sent with a form: the page you were on, the page you '
                                'first landed on, the referring site and campaign tags (such as utm_source) in the link you followed.</li>'
                                '<li>We do not set advertising or tracking cookies. The campaign context is kept in your browser tab only '
                                'until you close it.</li></ul>'),
            ('Why we use it', '<p>To answer your enquiry, send costing, MOQ and sampling details, and manage any order that follows '
                              '(steps you ask for before a contract, and our legitimate interest in replying to business enquiries).</p>'),
            ('Where it is kept and for how long', '<p>In our business email and, if configured, a secure spreadsheet used by the sales '
                                                  'team. We keep enquiry details while we are discussing or running work with you, and '
                                                  'delete them when they are no longer needed.</p>'),
            ('Third parties', '<p>Pages load fonts from Google Fonts, and some pages play videos from YouTube; those services receive '
                              'your IP address. WhatsApp messages are handled by WhatsApp (Meta).</p>'),
            ('Your rights', '<p>You can ask to see, correct or delete your data, or object to how we use it, by emailing '
                            '<a href="mailto:contact@lal10.com">contact@lal10.com</a>. If you are in the EU or UK you may also complain '
                            'to your data protection authority.</p>'),
        ],
    }


def write_404():
    out = f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>Page not found | The Manufacturing House</title>
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex,follow">
<link rel="icon" href="/favicon.ico" sizes="any">
<base href="/">
<link href="https://fonts.googleapis.com/css2?family=Archivo:wdth,wght@62..125,400..900&amp;family=Inter:wght@400;500;600&amp;family=JetBrains+Mono:wght@400;500&amp;display=swap" rel="stylesheet">
<link rel="stylesheet" href="css/content.css">
<link rel="stylesheet" href="css/mobile.css">
<script src="js/mobile.js" defer></script>
<script src="js/lead-config.js" defer></script>
<script src="js/lead.js" defer></script>
</head>
<body>
<script type="application/json" id="tmh-dest">{json.dumps(calc_data(), ensure_ascii=False)}</script>
<div class="page">
{header_html('')}
<section class="hero" style="min-height:520px"><img src="assets/images/factory-onsite-2024-10.jpg" alt="" fetchpriority="high"><div class="shade"></div>
<div class="wrap"><p class="mono eyebrow">404</p><h1 class="disp">This page isn’t on the line.</h1>
<p class="lede">The page you’re looking for has moved or never existed. Try one of these instead.</p></div></section>
<main id="main"><section class="sec"><div class="wrap"><div class="rels">
<a class="rel" href="index.html"><span class="mono">Home</span><strong>The Manufacturing House</strong><span>Garment manufacturer and buying house in India.</span></a>
<a class="rel" href="services.html"><span class="mono">Services</span><strong>All services</strong><span>Private label, low MOQ, sampling, bulk, markets.</span></a>
<a class="rel" href="guides.html"><span class="mono">Guides</span><strong>Buyer guides</strong><span>How to source clothing from India.</span></a>
<a class="rel" href="contact.html"><span class="mono">Contact</span><strong>Talk to a merchandiser</strong><span>Reply within one working day.</span></a>
</div></div></section>{cta_html()}</main>
{footer_html()}
</div>
</body>
</html>
'''
    with open(os.path.join(ROOT, '404.html'), 'w', encoding='utf-8', newline='\n') as f:
        f.write(out)


def main():
    COUNTRY_PAGES[:] = build_country_pages(FACTS)
    lp, alts = build_lang_pages()
    LANG_PAGES[:] = lp
    # link English country and market pages to their native-language page
    idx = {p['slug']: p for p in COUNTRY_PAGES + MARKET_PAGES}
    for L in LANGS:
        for k in L['countries']:
            slug = 'clothing-manufacturer-for-middle-east-brands' if k == 'middle-east' else 'clothing-manufacturer-india-' + k
            if slug in idx and L['slug'] + '.html' not in idx[slug]['answer']:
                idx[slug]['answer'] += ('<p class="langlink"><a href="%s.html" lang="%s" hreflang="%s">%s →</a></p>'
                                        % (L['slug'], L['code'], L['code'], LANG_LINK[L['code']]))
    pages = all_pages()
    for p in pages:
        write_page(p)
    hubs = build_hubs(FACTS, SERVICE_PAGES, PRODUCT_PAGES, MARKET_PAGES, GUIDE_PAGES)
    ch = country_hub(COUNTRY_PAGES)
    ch['alternates'] = alts
    ch['sections'].insert(0, ('Read in your language', '<p class="langs">%s</p>' % ' · '.join(
        '<a href="%s.html" lang="%s" hreflang="%s">%s</a>' % (L['slug'], L['code'], L['code'], L['native']) for L in LANGS)))
    hubs += [ch, privacy_page()]
    svc = next(h for h in hubs if h['slug'] == 'services')
    svc['sections'] = svc['sections'] + [('Countries we ship to', '<p>Pages for %d destination countries, with ports, transit, '
                                          'label rules and duty: <a href="clothing-manufacturer-by-country.html">see every country</a>.</p>'
                                          % len(COUNTRY_PAGES))]
    for p in hubs:
        write_page(p)
    extra = [(p, '0.8', 'monthly') for p in SERVICE_PAGES + PRODUCT_PAGES]
    extra += [(p, '0.7', 'monthly') for p in MARKET_PAGES + GUIDE_PAGES + COUNTRY_PAGES]
    extra += [(p, '0.8', 'monthly') for p in LANG_PAGES]
    extra += [(p, p.get('priority', '0.7'), 'monthly') for p in hubs]
    write_sitemap(extra)
    write_llms(pages, hubs)
    write_404()
    write_feed(GUIDE_PAGES)
    with open(os.path.join(HERE, 'footer_links.html'), 'w', encoding='utf-8', newline='\n') as f:
        f.write(footer_links_html())
    print('built %d pages + %d hubs, sitemap, feed.xml, llms.txt, llms-full.txt' % (len(pages), len(hubs)))


if __name__ == '__main__':
    main()
