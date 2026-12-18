#!/usr/bin/env bash
# Run ON the EC2 server (Ubuntu) as the ubuntu user:
#   curl -fsSL https://raw.githubusercontent.com/productlal10/TMH-WEBSITE/main/deploy/server-setup.sh | bash
# Installs nginx, clones/pulls the repo, serves it, and (once DNS points here) adds HTTPS.
# Re-run any time to deploy the latest commit.
set -euo pipefail
REPO=https://github.com/productlal10/TMH-WEBSITE.git
DOMAIN=themanufacturinghouse.com
SRC=/opt/tmh-website

sudo apt-get update -y
sudo apt-get install -y nginx git rsync dnsutils certbot python3-certbot-nginx

if [ -d "$SRC/.git" ]; then sudo git -C "$SRC" pull --ff-only; else sudo git clone "$REPO" "$SRC"; fi

sudo mkdir -p /var/www/tmh
sudo rsync -a --delete --exclude .git --exclude deploy "$SRC"/ /var/www/tmh/
sudo chown -R www-data:www-data /var/www/tmh

# Form mailer (deploy/forms). The SMTP password lives only in /etc/tmh-forms.env.
sudo mkdir -p /opt/tmh-forms
sudo cp "$SRC/deploy/forms/tmh_forms.py" /opt/tmh-forms/
sudo cp "$SRC/deploy/forms/tmh-forms.service" /etc/systemd/system/
if [ ! -f /etc/tmh-forms.env ]; then
  sudo install -m 600 -o root -g root "$SRC/deploy/forms/tmh-forms.env.example" /etc/tmh-forms.env
  echo "Created /etc/tmh-forms.env: put the real SMTP app password in it, then: sudo systemctl restart tmh-forms"
fi
sudo systemctl daemon-reload
sudo systemctl enable tmh-forms
sudo systemctl restart tmh-forms

sudo cp "$SRC/deploy/nginx-tmh.conf" /etc/nginx/sites-available/tmh
sudo ln -sf /etc/nginx/sites-available/tmh /etc/nginx/sites-enabled/tmh
sudo rm -f /etc/nginx/sites-enabled/default
sudo nginx -t && sudo systemctl enable --now nginx && sudo systemctl reload nginx
echo "Site is live over HTTP on this server."

# HTTPS only works once the Route 53 A records point at this server.
# The nginx config above is replaced on every deploy, so certbot re-applies the
# existing certificate each time (it only requests a new one when near expiry).
if [ "$(dig +short $DOMAIN | tail -1)" = "$(curl -s https://checkip.amazonaws.com)" ]; then
  sudo certbot --nginx -d $DOMAIN -d www.$DOMAIN --non-interactive --agree-tos     --register-unsafely-without-email --redirect --keep-until-expiring
  # HTTP/2 lets the browser download the site's many images in parallel over one connection.
  sudo sed -i -E 's/listen (\[::\]:)?443 ssl;/listen \1443 ssl http2;/' /etc/nginx/sites-available/tmh
  sudo nginx -t && sudo systemctl reload nginx
  echo "HTTPS enabled."
else
  echo "DNS does not point here yet; rerun this script after it does to enable HTTPS."
fi
