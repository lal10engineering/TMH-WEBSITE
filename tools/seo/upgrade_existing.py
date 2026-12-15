"""Applies SEO / GEO / AEO upgrades to the six original pages. Idempotent:
safe to re-run after build.py (e.g. when the footer link band changes).

  python tools/seo/build.py && python tools/seo/upgrade_existing.py
"""
import json
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
SITE = 'https://themanufacturinghouse.com'
UPDATED = '2026-12-15'

PAGES = {
    # file: (breadcrumb name, keyword eyebrow replacing the plain one, hero image to load eagerly)
    'index.html': (None, None, None),
    'about.html': ('About', 'About us · Garment sourcing company in India since 2017', 'factory-onsite-2024-13.jpg'),
    'manufacturing.html': ('Manufacturing', 'Apparel manufacturing in India · Design to delivery', None),
    'lookbook.html': ('Lookbook', 'The Lookbook · Private label clothing collection', None),
    'team.html': ('Team', 'Team · Lal10 founders &amp; merchandisers, Noida', 'team-group.jpg'),
    'investors.html': ('Investors', 'Investors · Lal10 has raised $8.5M', 'p_tour.jpg'),
}
OLD_EYEBROW = {
    'about.html': '>About us</p>\n<h1',
    'manufacturing.html': '>Manufacturing</p>\n<h1',
    'lookbook.html': '>The Lookbook · Design Collection</p>',
    'team.html': '>Team</p>\n<h1',
    'investors.html': '>Investors</p>\n<h1',
}

SERVICE_CATALOG = [
    ('Private label clothing manufacturing', 'private-label-clothing-manufacturer-india.html'),
    ('Low MOQ clothing manufacturing', 'low-moq-clothing-manufacturer.html'),
    ('Apparel buying house services', 'apparel-buying-house-india.html'),
    ('Sustainable and ethical clothing manufacturing', 'sustainable-clothing-manufacturer-india.html'),
    ('Garment sampling and tech pack development', 'garment-sampling-tech-pack-development.html'),
    ('Full-package and CMT garment production', 'full-package-cmt-garment-production-india.html'),
    ('Shirt manufacturing', 'shirt-manufacturer-india.html'),
    ('Dress and womenswear manufacturing', 'dress-manufacturer-india.html'),
    ('T-shirt and knitwear manufacturing', 't-shirt-knitwear-manufacturer-india.html'),
    ("Kidswear manufacturing", 'kidswear-manufacturer-india.html'),
    ('Sportswear and jersey manufacturing', 'sportswear-jersey-manufacturer-india.html'),
    ('Sleepwear and loungewear manufacturing', 'sleepwear-loungewear-manufacturer-india.html'),
    ('Handloom, block print and embroidered clothing', 'handloom-block-print-embroidery-clothing-india.html'),
    ('Trousers and bottoms manufacturing', 'trousers-bottoms-manufacturer-india.html'),
    ("Women's tops and blouses manufacturing", 'womens-tops-blouses-manufacturer-india.html'),
    ('Soft-home and home textiles manufacturing', 'home-textiles-soft-home-manufacturer-india.html'),
    ('Jackets and outerwear manufacturing', 'jackets-outerwear-manufacturer-india.html'),
    ('Denim manufacturing', 'denim-manufacturer-india.html'),
]

FL_CSS = ('<style id="seo-fl">.fl{display:grid;grid-template-columns:repeat(auto-fit,minmax(210px,1fr));gap:28px 40px;'
          'font-size:14px;line-height:1.5}.fl-col{display:flex;flex-direction:column;gap:8px}.fl-h{color:#A9A59C;'
          'margin-bottom:4px}.fl a{color:#DAD6CE;text-decoration:none}.fl a:hover{color:#fff;text-decoration:underline}</style>')


def upgrade(fname, links_band):
    path = os.path.join(ROOT, fname)
    s = open(path, encoding='utf-8').read()
    crumb, eyebrow, hero = PAGES[fname]

    # 1. Nav: add Services and Guides
    if 'href="services.html" class="navlink' not in s:
        s = re.sub(r'(<a href="manufacturing\.html" class="navlink(?: on)?">Manufacturing</a>)',
                   r'\1<a href="services.html" class="navlink">Services</a>', s, count=1)
        s = re.sub(r'(<a href="lookbook\.html" class="navlink(?: on)?">Lookbook</a>)',
                   r'\1<a href="guides.html" class="navlink">Guides</a>', s, count=1)

    # 2. Footer link band (replace if present)
    band = '<!-- seo-links:start -->' + links_band + '<!-- seo-links:end -->'
    if '<!-- seo-links:start -->' in s:
        s = re.sub(r'<!-- seo-links:start -->.*?<!-- seo-links:end -->', lambda m: band, s, flags=re.S)
    else:
        s = s.replace('<footer style="background:#0B0C0E;color:#fff">\n<div class="wrap" style="padding-top:40px;padding-bottom:40px;display:flex;flex-direction:column;gap:40px">',
                      '<footer style="background:#0B0C0E;color:#fff">\n<div class="wrap" style="padding-top:40px;padding-bottom:40px;display:flex;flex-direction:column;gap:40px">\n' + band, 1)
    if 'id="seo-fl"' not in s:
        s = s.replace('<!-- seo:start -->', FL_CSS + '\n<!-- seo:start -->', 1)
    # Explore column: FAQ, Glossary, Contact
    if 'href="faq.html" style="color:#fff' not in s:
        s = s.replace('<a href="investors.html" style="color:#fff;text-decoration:none">Investors</a></div>',
                      '<a href="investors.html" style="color:#fff;text-decoration:none">Investors</a>'
                      '<a href="services.html" style="color:#fff;text-decoration:none">Services</a>'
                      '<a href="guides.html" style="color:#fff;text-decoration:none">Guides</a>'
                      '<a href="faq.html" style="color:#fff;text-decoration:none">FAQ</a>'
                      '<a href="contact.html" style="color:#fff;text-decoration:none">Contact</a></div>', 1)

    # 3. LCP: hero image loads eagerly with high priority
    if hero:
        s = re.sub(r'(<img src="assets/images/%s"[^>]*?)loading="lazy"' % re.escape(hero),
                   r'\1loading="eager" fetchpriority="high"', s, count=1)

    # 4. Keyword-rich eyebrow above the H1
    if eyebrow and fname in OLD_EYEBROW and eyebrow not in s:
        old = OLD_EYEBROW[fname]
        if old in s:
            if old.startswith('<p'):
                s = s.replace(old, old.replace('>About us<', '>%s<' % eyebrow), 1)
            else:
                s = s.replace(old, old.replace(old.split('<')[0][1:], eyebrow, 1), 1)

    # 5. hreflang
    canon = re.search(r'<link rel="canonical" href="([^"]+)">', s).group(1)
    if 'hreflang="x-default"' not in s:
        s = s.replace('<link rel="canonical" href="%s">' % canon,
                      '<link rel="canonical" href="%s">\n<link rel="alternate" hreflang="en" href="%s">\n'
                      '<link rel="alternate" hreflang="x-default" href="%s">' % (canon, canon, canon), 1)

    # 5b. RSS feed discovery
    if 'href="/feed.xml"' not in s:
        s = s.replace('<link rel="sitemap" type="application/xml" href="/sitemap.xml">',
                      '<link rel="sitemap" type="application/xml" href="/sitemap.xml">\n'
                      '<link rel="alternate" type="application/rss+xml" title="The Manufacturing House: buyer guides" href="/feed.xml">', 1)

    # 6. JSON-LD: offer catalog on the Organization, breadcrumb, dateModified, speakable
    m = re.search(r'(<!-- seo:start -->.*?<script type="application/ld\+json">\n)(.*?)(\n</script>)', s, re.S)
    data = json.loads(m.group(2))
    g = data['@graph']
    org = next(n for n in g if n.get('@type') == 'Organization')
    org['hasOfferCatalog'] = {'@type': 'OfferCatalog', 'name': 'Garment manufacturing services', 'itemListElement': [
        {'@type': 'Offer', 'itemOffered': {'@type': 'Service', 'name': n, 'url': SITE + '/' + u}} for n, u in SERVICE_CATALOG]}
    org['numberOfEmployees'] = org.get('numberOfEmployees')
    if not org['numberOfEmployees']:
        del org['numberOfEmployees']
    for extra in ['Garment manufacturing in India', 'Kidswear manufacturing', 'Sportswear and jersey manufacturing',
                  'GOTS organic cotton clothing', 'Incoterms and garment export', 'Hand block printing',
                  'Garment quality inspection (AQL)', 'Fabric selection and GSM', 'Home textiles']:
        if extra not in org.setdefault('knowsAbout', []):
            org['knowsAbout'].append(extra)
    for n in g:
        if n.get('@type') == 'WebPage':
            n['dateModified'] = UPDATED
            n['speakable'] = {'@type': 'SpeakableSpecification', 'cssSelector': ['h1', 'meta[name=description]']}
            if crumb:
                n['breadcrumb'] = {'@id': canon + '#breadcrumb'}
    g[:] = [n for n in g if n.get('@type') != 'BreadcrumbList']
    if crumb:
        g.append({'@type': 'BreadcrumbList', '@id': canon + '#breadcrumb', 'itemListElement': [
            {'@type': 'ListItem', 'position': 1, 'name': 'Home', 'item': SITE + '/'},
            {'@type': 'ListItem', 'position': 2, 'name': crumb, 'item': canon}]})
    s = s[:m.start(2)] + json.dumps(data, indent=1, ensure_ascii=False) + s[m.end(2):]

    with open(path, 'w', encoding='utf-8', newline='') as f:
        f.write(s)
    print('upgraded', fname)


def main():
    band = open(os.path.join(HERE, 'footer_links.html'), encoding='utf-8').read()
    for f in PAGES:
        upgrade(f, band)


if __name__ == '__main__':
    main()
