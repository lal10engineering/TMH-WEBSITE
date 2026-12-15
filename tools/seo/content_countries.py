"""Country landing pages: one page per destination country, built from the data
table below. Every page carries facts specific to that country (ports, transit,
label language, trade agreement, time zone, work week, sales channels and
rules), so no two pages are the same text with a different name.

Wording on trade and regulation is deliberately cautious: duties and rules
change, so each page tells the buyer to confirm the current position.

Transit times are typical sea-freight ranges from India's west-coast ports
(Nhava Sheva / Mundra) and are also used by the delivery-date calculator.
"""

PUBLISHED = '2026-12-15'

EU_RULES = [
    'Fibre composition on the label in the official language(s) of the country of sale (Regulation (EU) No 1007/2011), using EU fibre names.',
    'The product or its packaging must identify the manufacturer and an EU-based responsible economic operator, usually the importer (General Product Safety Regulation).',
    'REACH restrictions on chemicals in textiles (for example azo dyes, nickel on metal trims and certain substances in children’s wear).',
    'Children’s cords and drawstrings to EN 14682.',
]
GCC_RULES = [
    'Arabic (or Arabic and English) labelling is commonly required for consumer goods; check the current rule for your product with your importer.',
    'Most garments pay the GCC common external tariff, typically 5% on the customs value.',
]

# hero images rotated across country pages (all already on the site)
HEROES = [
    ('factory-onsite-2024-12.jpg', 'Sewing line in The Manufacturing House factory network, India'),
    ('factory-onsite-2024-11.jpg', 'Finishing and checking tables, with packed cartons ready to ship'),
    ('factory-onsite-2024-10.jpg', 'A full production floor, line after line'),
    ('factory-onsite-2024-08.jpg', 'Operators on a sewing line, with green line flags above each machine'),
    ('factory-onsite-2024-14.jpg', 'A team member inspecting fabric on the sampling line'),
    ('factory-onsite-2024-16.jpg', 'Thread-cutting check shirts at the finishing table'),
    ('factory-onsite-2024-17.jpg', 'Cutting stacked fabric with a straight-knife cutter'),
    ('factory-onsite-2024-19.jpg', 'Cut panels being bundled and ticketed'),
    ('factory-onsite-2024-09.jpg', 'Defect reference boards and quality procedures beside approved garments'),
    ('po_floor.jpg', 'A garment production floor in India'),
    ('po_stitch.jpg', 'Stitching on the production line'),
    ('po_cut.jpg', 'Cutting fabric panels for bulk production'),
]

# fields: name, adj (for "German brands"), region, ports, sea (min, max weeks), air days,
# langs, trade, tz (hours India is AHEAD of the main city, standard time; negative = behind),
# city, dst, week, channels, rules (list), south (southern hemisphere), extra (html paragraph)
COUNTRIES = [
 # ----------------------------------------------------------------- Europe (EU)
 dict(slug='germany', name='Germany', adj='German', region='Europe', ports='Hamburg and Bremerhaven', sea=(4, 6), air='2–5',
      langs='German', tz=4.5, city='Berlin', dst=True, week=None,
      channels='Zalando, Otto, About You, department stores and D2C webshops',
      trade='eu',
      rules=EU_RULES + ['Larger German companies must run supply-chain due diligence under the Supply Chain Due Diligence Act (LkSG); our audited network (BSCI, SMETA, WRAP) and documentation support that.',
                        'The state-run Grüner Knopf (Green Button) textile label sets social and environmental criteria some German retailers ask about.'],
      extra='German buyers usually ask for audit reports, chemical test results and precise measurement tolerances before the first order. We plan all three into sampling.'),
 dict(slug='france', name='France', adj='French', region='Europe', ports='Le Havre and Marseille-Fos', sea=(3, 6), air='2–5',
      langs='French', tz=4.5, city='Paris', dst=True, week=None,
      channels='La Redoute, Galeries Lafayette, Zalando, concept stores and D2C webshops',
      trade='eu',
      rules=EU_RULES + ['The AGEC anti-waste law bans destroying unsold clothing and requires consumer sorting information (Triman / Info-tri) on many textiles.',
                        'Large French companies have a legal duty of vigilance over their supply chains (Loi de vigilance, 2017).'],
      extra='French brands often combine prints, embroidery and fluid viscose in small, frequent drops, which suits low MOQs and fast sampling.'),
 dict(slug='netherlands', name='the Netherlands', adj='Dutch', region='Europe', ports='Rotterdam', sea=(4, 6), air='2–5',
      langs='Dutch', tz=4.5, city='Amsterdam', dst=True, week=None,
      channels='bol.com, Zalando, Wehkamp, de Bijenkorf and D2C webshops',
      trade='eu',
      rules=EU_RULES,
      extra='Rotterdam is Europe’s largest port, and many brands across the EU land goods there and distribute from Dutch warehouses. We can ship landed to a Dutch 3PL for onward EU delivery.'),
 dict(slug='belgium', name='Belgium', adj='Belgian', region='Europe', ports='Antwerp-Bruges', sea=(4, 6), air='2–5',
      langs='Dutch and French (German where sold in German-speaking areas)', tz=4.5, city='Brussels', dst=True, week=None,
      channels='Zalando, bol.com, department stores and D2C webshops',
      trade='eu', rules=EU_RULES,
      extra='Belgium is multilingual: brands selling nationwide usually print fibre content in Dutch and French (and German where needed). We set up multilingual care and content labels from the tech pack.'),
 dict(slug='spain', name='Spain', adj='Spanish', region='Europe', ports='Valencia, Barcelona and Algeciras', sea=(3, 5), air='2–5',
      langs='Spanish', tz=4.5, city='Madrid', dst=True, week=None,
      channels='El Corte Inglés, Zalando, marketplaces and D2C webshops',
      trade='eu', rules=EU_RULES,
      extra='Mediterranean ports are closer to India than northern Europe, so sea transit to Spain is often a little shorter.'),
 dict(slug='italy', name='Italy', adj='Italian', region='Europe', ports='Genoa and La Spezia', sea=(3, 5), air='2–5',
      langs='Italian', tz=4.5, city='Rome', dst=True, week=None,
      channels='YOOX, Zalando, multi-brand boutiques and D2C webshops',
      trade='eu', rules=EU_RULES + ['Italian sizing runs differently: a women’s IT 42 is roughly a UK 10 or FR 38. We grade to your chart, not to labels.'],
      extra='Italian brands often source India for hand embroidery, block print and handloom, alongside European fabric. We can work with fabric you supply (CMT) or source it mill-direct.'),
 dict(slug='portugal', name='Portugal', adj='Portuguese', region='Europe', ports='Leixões, Lisbon and Sines', sea=(3, 5), air='2–5',
      langs='Portuguese', tz=5.5, city='Lisbon', dst=True, week=None,
      channels='department stores, marketplaces and D2C webshops',
      trade='eu', rules=EU_RULES,
      extra='Portugal has its own garment industry; Portuguese brands typically add India for cotton-led ranges, craft and lower-cost repeat styles.'),
 dict(slug='ireland', name='Ireland', adj='Irish', region='Europe', ports='Dublin and Cork', sea=(4, 6), air='2–5',
      langs='English (Irish may be added)', tz=5.5, city='Dublin', dst=True, week=None,
      channels='Arnotts, Brown Thomas, marketplaces and D2C webshops',
      trade='eu', rules=EU_RULES + ['Since Brexit, goods moving through Great Britain to Ireland face extra customs steps; shipping direct to an Irish port keeps it simple.'],
      extra='Irish brands share a language and time zone with the UK but follow EU rules, so labels and documents follow the EU, not the UK.'),
 dict(slug='austria', name='Austria', adj='Austrian', region='Europe', ports='Hamburg, Koper or Trieste, then road or rail', sea=(4, 6), air='2–5',
      langs='German', tz=4.5, city='Vienna', dst=True, week=None,
      channels='Zalando, About You, department stores and D2C webshops',
      trade='eu', rules=EU_RULES,
      extra='Austria is landlocked; the Adriatic ports of Koper and Trieste are often the shortest route from India.'),
 dict(slug='poland', name='Poland', adj='Polish', region='Europe', ports='Gdańsk and Gdynia', sea=(4, 7), air='2–5',
      langs='Polish', tz=4.5, city='Warsaw', dst=True, week=None,
      channels='Allegro, Zalando, Modivo and D2C webshops',
      trade='eu', rules=EU_RULES,
      extra='Poland is a major e-commerce fulfilment hub for Central Europe; landed delivery to a Polish warehouse can serve several EU markets.'),
 dict(slug='czech-republic', name='the Czech Republic', adj='Czech', region='Europe', ports='Hamburg, then rail', sea=(4, 7), air='2–5',
      langs='Czech', tz=4.5, city='Prague', dst=True, week=None,
      channels='Zalando, Allegro, marketplaces and D2C webshops',
      trade='eu', rules=EU_RULES,
      extra='Most sea freight for Czech buyers lands in Hamburg and continues by rail, which is fast and predictable.'),
 dict(slug='greece', name='Greece', adj='Greek', region='Europe', ports='Piraeus and Thessaloniki', sea=(3, 5), air='2–5',
      langs='Greek', tz=3.5, city='Athens', dst=True, week=None,
      channels='department stores, resort boutiques and D2C webshops',
      trade='eu', rules=EU_RULES,
      extra='Greek resortwear brands use India for linen, cotton voile, embroidery and block print, made in small runs ahead of the summer season.'),
 dict(slug='denmark', name='Denmark', adj='Danish', region='Europe', ports='Aarhus and Copenhagen', sea=(4, 7), air='2–5',
      langs='Danish', tz=4.5, city='Copenhagen', dst=True, week=None,
      channels='Boozt, Zalando, Magasin and D2C webshops',
      trade='eu', rules=EU_RULES + ['Many Danish brands ask for certified materials (GOTS, OEKO-TEX) and, for some ranges, the Nordic Swan Ecolabel criteria.'],
      extra='Danish fashion brands are known for sustainability commitments; we share audit and certification documents up front.'),
 dict(slug='sweden', name='Sweden', adj='Swedish', region='Europe', ports='Gothenburg', sea=(4, 7), air='2–5',
      langs='Swedish', tz=4.5, city='Stockholm', dst=True, week=None,
      channels='Boozt, Zalando, Åhléns, Ellos and D2C webshops',
      trade='eu', rules=EU_RULES + ['Nordic Swan Ecolabel and GOTS are common requests for sustainable ranges.'],
      extra='Gothenburg is Scandinavia’s largest port and the usual landing point for Swedish orders.'),
 dict(slug='finland', name='Finland', adj='Finnish', region='Europe', ports='Helsinki and Kotka-Hamina', sea=(5, 7), air='2–5',
      langs='Finnish and Swedish', tz=3.5, city='Helsinki', dst=True, week=None,
      channels='Stockmann, Zalando, Boozt and D2C webshops',
      trade='eu', rules=EU_RULES,
      extra='Finland is bilingual, so fibre and care labels are normally printed in Finnish and Swedish.'),
 # ----------------------------------------------------------------- Europe (non-EU)
 dict(slug='switzerland', name='Switzerland', adj='Swiss', region='Europe', ports='Rotterdam or Antwerp, then Rhine barge or road to Basel', sea=(4, 7), air='2–5',
      langs='German, French and Italian (by region of sale)', tz=4.5, city='Zurich', dst=True, week=None,
      channels='Manor, Globus, Galaxus, Zalando and D2C webshops',
      trade='Switzerland abolished import duties on industrial goods, including clothing, from 1 January 2024, and the India–EFTA Trade and Economic Partnership Agreement entered into force on 1 October 2025. Import VAT still applies.',
      rules=['Switzerland is outside the EU customs union: goods clear Swiss customs separately from EU shipments.',
             'Swiss retailers usually expect product information in German, French and Italian.',
             'Swiss chemical rules (ChemRRV) broadly follow EU REACH restrictions.'],
      extra='With no Swiss duty on clothing, landed cost from India is mostly the FOB price, freight and VAT.'),
 dict(slug='norway', name='Norway', adj='Norwegian', region='Europe', ports='Oslo', sea=(5, 7), air='2–5',
      langs='Norwegian', tz=4.5, city='Oslo', dst=True, week=None,
      channels='Zalando, Boozt, department stores and D2C webshops',
      trade='Norway is a member of EFTA, and the India–EFTA Trade and Economic Partnership Agreement entered into force on 1 October 2025, cutting duties on many Indian goods. Check the current rate for your HS codes.',
      rules=['Norway is outside the EU but in the European Economic Area, so most EU product rules, including REACH, apply.',
             'Labels in Norwegian are expected for consumer information.'],
      extra='Norwegian buyers often consolidate orders through Swedish or Danish warehouses; we ship to either.'),
 dict(slug='russia', name='Russia', adj='Russian', region='Europe', ports='St Petersburg or Novorossiysk, or the International North–South Transport Corridor via Iran', sea=(4, 8), air='3–6',
      langs='Russian', tz=2.5, city='Moscow', dst=False, week=None,
      channels='Wildberries, Ozon, Lamoda and wholesale buyers',
      trade='India and Russia trade without a free trade agreement in force; Russian import duties and Eurasian Economic Union rules apply. Talks on an India–EAEU agreement have been held; check the current position.',
      rules=['Clothing must conform to the Eurasian Economic Union technical regulation TR CU 017/2011 (light industry products), with an EAC declaration or certificate of conformity.',
             'Labelling in Russian is mandatory.',
             'Many clothing categories must carry Chestny ZNAK digital marking (a Data Matrix code) before sale in Russia.',
             'Payment terms, currency and banking routes are agreed before the order, in line with Indian law and the sanctions rules that apply to the banks and companies involved.'],
      extra='Russian marketplace sellers usually need EAC paperwork and Chestny ZNAK codes in place before goods arrive; we plan labels and packing around them from the tech pack.'),
 # ----------------------------------------------------------------- Middle East
 dict(slug='israel', name='Israel', adj='Israeli', region='Middle East', ports='Haifa and Ashdod', sea=(3, 6), air='2–4',
      langs='Hebrew', tz=3.5, city='Tel Aviv', dst=True,
      week='Israel’s working week runs Sunday to Thursday, so we overlap fully Monday to Thursday and answer Sunday messages first thing Monday.',
      channels='Israeli fashion chains, D2C brands and online stores',
      trade='India and Israel have been negotiating a free trade agreement; until one is in force, standard Israeli duties apply. Check the current rate for your HS codes.',
      rules=['Consumer information, including fibre content and care, is expected in Hebrew; your importer will confirm the exact label text.',
             'Israel has been reforming its import rules to accept many products that meet EU standards, so EU-compliant labelling and testing is a good baseline.'],
      extra='Sea routes from India to Israel can run through the Red Sea or around Africa depending on conditions, so we confirm routing and transit with each booking.'),
 dict(slug='saudi-arabia', muslim=True, name='Saudi Arabia', adj='Saudi', region='Middle East', ports='Jeddah (Red Sea) and Dammam (Gulf)', sea=(1, 3), air='1–3',
      langs='Arabic (Arabic and English common)', tz=2.5, city='Riyadh', dst=False,
      week='The Saudi weekend is Friday and Saturday; we overlap Monday to Thursday in full, and Sunday messages are answered on Monday morning, India time.',
      channels='Noon, Namshi, regional retail groups and D2C brands',
      trade='Saudi Arabia applies the GCC common external tariff. India and the GCC have discussed a free trade agreement; check the current position.',
      rules=GCC_RULES + ['Imports of regulated products, including textiles, go through SASO conformity requirements and the SABER platform; your importer applies for the certificates.'],
      extra='Saudi retail is growing fast, with modest-wear, abayas and resort ranges in demand; we make long, layered and loose-fit styles in breathable fabrics.'),
 dict(slug='qatar', muslim=True, name='Qatar', adj='Qatari', region='Middle East', ports='Hamad Port', sea=(1, 3), air='1–3',
      langs='Arabic and English', tz=2.5, city='Doha', dst=False,
      week='Qatar’s weekend is Friday and Saturday; we overlap Monday to Thursday in full.',
      channels='regional retail groups, malls and online stores',
      trade='Qatar applies the GCC common external tariff. Check the current rate for your HS codes.',
      rules=GCC_RULES,
      extra='Short transit from India’s west coast makes repeat and top-up orders practical for Qatari retailers.'),
 dict(slug='kuwait', muslim=True, name='Kuwait', adj='Kuwaiti', region='Middle East', ports='Shuwaikh and Shuaiba', sea=(1, 3), air='1–3',
      langs='Arabic and English', tz=2.5, city='Kuwait City', dst=False,
      week='Kuwait’s weekend is Friday and Saturday; we overlap Monday to Thursday in full.',
      channels='regional retail groups and online stores',
      trade='Kuwait applies the GCC common external tariff. Check the current rate for your HS codes.',
      rules=GCC_RULES, extra='Most Kuwaiti orders ship by sea in one to three weeks; urgent top-ups can go by air.'),
 dict(slug='oman', muslim=True, name='Oman', adj='Omani', region='Middle East', ports='Sohar and Salalah', sea=(1, 2), air='1–3',
      langs='Arabic and English', tz=1.5, city='Muscat', dst=False,
      week='Oman’s weekend is Friday and Saturday; we overlap Monday to Thursday in full, and the time difference is only an hour and a half.',
      channels='regional retail groups and online stores',
      trade='India and Oman signed a Comprehensive Economic Partnership Agreement in December 2025; check whether it is in force for your HS codes. Until then the GCC common external tariff applies.',
      rules=GCC_RULES, extra='Oman is one of the closest markets to India’s west coast by sea.'),
 dict(slug='bahrain', muslim=True, name='Bahrain', adj='Bahraini', region='Middle East', ports='Khalifa bin Salman Port', sea=(1, 3), air='1–3',
      langs='Arabic and English', tz=2.5, city='Manama', dst=False,
      week='Bahrain’s weekend is Friday and Saturday; we overlap Monday to Thursday in full.',
      channels='regional retail groups and online stores',
      trade='Bahrain applies the GCC common external tariff. Check the current rate for your HS codes.',
      rules=GCC_RULES, extra='Bahrain is often used as a distribution base for the northern Gulf.'),
 # ----------------------------------------------------------------- Americas
 dict(slug='canada', name='Canada', adj='Canadian', region='Americas', ports='Montreal, Halifax, Vancouver and Prince Rupert', sea=(5, 7), air='3–6',
      langs='English and French', tz=10.5, city='Toronto', dst=True, week=None,
      channels='Canadian department stores, Simons, Amazon.ca, Shopify D2C brands',
      trade='Canada and India do not have a trade agreement in force, so standard Canadian duties apply; many garments pay around 18%. Check the rate for your HS codes.',
      rules=['Textile Labelling Act: fibre content in English and French, plus the dealer’s identity (name and postal address, or a CA identification number).',
             'Care labelling is voluntary in Canada, but if you use care symbols they must follow the Canadian standard (CAN/CGSB-86.1).',
             'Children’s clothing must meet the Canada Consumer Product Safety Act rules, including on drawstrings and flammability.'],
      extra='We plan bilingual labels from the tech pack and can ship to Eastern or Western Canada, or landed to your 3PL.'),
 dict(slug='mexico', name='Mexico', adj='Mexican', region='Americas', ports='Manzanillo, Lázaro Cárdenas and Veracruz', sea=(5, 7), air='3–6',
      langs='Spanish', tz=11.5, city='Mexico City', dst=False, week=None,
      channels='Liverpool, Mercado Libre, Coppel and D2C brands',
      trade='Mexico raised import duties on clothing from countries without a trade agreement with it, including India, in 2024–26. Check the current rate for your HS codes before costing.',
      rules=['Textile labels must follow Mexico’s NOM-004 commercial information standard, in Spanish (fibre content, care, size, country of origin, importer details).'],
      extra='Because Mexican duties changed recently, we quote FOB and help you calculate landed cost with your customs broker before you commit.'),
 dict(slug='brazil', name='Brazil', adj='Brazilian', region='Americas', ports='Santos and Itajaí', sea=(4, 6), air='3–6',
      langs='Portuguese', tz=8.5, city='São Paulo', dst=False, south=True, week=None,
      channels='Dafiti, Mercado Livre, Renner, C&A Brasil and D2C brands',
      trade='Brazil applies the Mercosur common external tariff, which is high for most clothing (often 35%). The India–Mercosur preferential trade agreement covers only limited lines.',
      rules=['Textile labelling must follow Inmetro rules, in Portuguese (fibre content, care, size, origin and importer details).'],
      extra='Brazil’s seasons are opposite to Europe’s and North America’s, so summer ranges ship when northern brands are buying autumn.'),
 # ----------------------------------------------------------------- Asia-Pacific
 dict(slug='australia', name='Australia', adj='Australian', region='Asia-Pacific', ports='Sydney (Port Botany), Melbourne and Brisbane', sea=(3, 5), air='3–5',
      langs='English', tz=-4.5, city='Sydney', dst=True, south=True, week=None,
      channels='THE ICONIC, Myer, David Jones, boutiques and D2C brands',
      trade='Under the India–Australia Economic Cooperation and Trade Agreement (ECTA), in force since 29 December 2022, Australia removed duties on Indian textiles and clothing.',
      rules=['Care labelling for clothing is a mandatory consumer product information standard in Australia.',
             'Imported clothing needs a true trade description, including country of origin; check details with your customs broker.',
             'Children’s nightwear must meet Australia’s mandatory flammability and labelling standard.'],
      extra='Seasons are reversed: Australian summer ranges are developed and shipped while northern brands are buying autumn and winter.'),
 dict(slug='new-zealand', name='New Zealand', adj='New Zealand', region='Asia-Pacific', ports='Auckland and Tauranga', sea=(4, 6), air='3–5',
      langs='English', tz=-6.5, city='Auckland', dst=True, south=True, week=None,
      channels='department stores, boutiques and D2C brands',
      trade='India and New Zealand announced the conclusion of free trade agreement negotiations in December 2025; check whether it is in force for your HS codes.',
      rules=['Care labelling for clothing is mandatory under New Zealand’s consumer information standard.',
             'Children’s nightwear must meet the mandatory flammability and labelling standard.'],
      extra='Most New Zealand orders transship through Singapore or an Australian port; we confirm routing at booking.'),
 dict(slug='singapore', climate='tropical', name='Singapore', adj='Singaporean', region='Asia-Pacific', ports='Singapore', sea=(1, 2), air='1–3',
      langs='English', tz=-2.5, city='Singapore', dst=False, week=None,
      channels='Zalora, Shopee, Lazada, malls and D2C brands',
      trade='Singapore charges no customs duty on clothing; GST applies on import. India and Singapore also have the CECA trade agreement.',
      rules=['Labels in English are standard.', 'Singapore is a regional hub: many brands hold stock there and ship across Southeast Asia.'],
      extra='Sea transit from India to Singapore is short, so smaller, more frequent shipments are practical.'),
 dict(slug='malaysia', muslim=True, climate='tropical', name='Malaysia', adj='Malaysian', region='Asia-Pacific', ports='Port Klang and Penang', sea=(1, 3), air='1–3',
      langs='Bahasa Malaysia or English', tz=-2.5, city='Kuala Lumpur', dst=False, week=None,
      channels='Zalora, Shopee, Lazada and D2C brands',
      trade='India and Malaysia trade under the ASEAN–India Trade in Goods Agreement and the bilateral CECA; check the preferential rate for your HS codes.',
      rules=['Labels in Bahasa Malaysia or English; modest-wear ranges are a large share of demand.'],
      extra='Malaysian modest-wear and festive (Hari Raya) ranges are planned months ahead; we work back from your launch date.'),
 dict(slug='south-korea', name='South Korea', adj='Korean', region='Asia-Pacific', ports='Busan and Incheon', sea=(2, 4), air='2–4',
      langs='Korean', tz=-3.5, city='Seoul', dst=False, week=None,
      channels='Musinsa, W Concept, Coupang, department stores and D2C brands',
      trade='India and South Korea have a Comprehensive Economic Partnership Agreement, in force since 2010, with preferential duties on many textiles. Check the rate for your HS codes.',
      rules=['Labels in Korean are required for consumer information.',
             'Children’s products need KC safety certification before sale.'],
      extra='Korean buyers expect precise specs and fast replies; your merchandiser answers within one working day, in English.'),
 dict(slug='south-africa', name='South Africa', adj='South African', region='Africa', ports='Durban and Cape Town', sea=(2, 4), air='2–5',
      langs='English', tz=3.5, city='Johannesburg', dst=False, south=True, week=None,
      channels='Takealot, Superbalist, retail chains and D2C brands',
      trade='South Africa has relatively high import duties on clothing and no trade agreement with India in force. Check the rate for your HS codes.',
      rules=['Clothing must show fibre content, care and country of origin under South African consumer protection rules.'],
      extra='Seasons are reversed, and Durban is one of the shortest sea routes from India to Africa.'),
]

# Markets that already have a full page: listed in the hub and the calculator.
EXISTING = [
    dict(slug='clothing-manufacturer-for-us-brands', name='United States', region='Americas', sea=(4, 6), air='3–6'),
    dict(slug='clothing-manufacturer-for-uk-brands', name='United Kingdom', region='Europe', sea=(4, 6), air='2–5'),
    dict(slug='clothing-manufacturer-for-european-brands', name='European Union (all)', region='Europe', sea=(3, 6), air='2–5'),
    dict(slug='clothing-manufacturer-for-middle-east-brands', name='United Arab Emirates', region='Middle East', sea=(1, 2), air='1–3'),
    dict(slug='clothing-manufacturer-for-japan-brands', name='Japan', region='Asia-Pacific', sea=(2, 4), air='2–4'),
]

EU_TRADE = ('India and the EU concluded negotiations on a free trade agreement in January 2026. Until it is in force, '
            'standard EU duties apply to most garments (often around 12%). Check the current rate for your HS codes.')

REGIONS = ['Europe', 'Middle East', 'Americas', 'Asia-Pacific', 'Africa']


from content_countries2 import COUNTRIES2  # noqa: E402

COUNTRIES = COUNTRIES + COUNTRIES2


def calendar_html(c):
    """Buying calendar by season pattern, plus Ramadan / Eid timing where it drives demand."""
    sea = '%d–%d weeks' % c['sea']
    if c.get('climate') == 'tropical':
        rows = [('Year-round core', 'Brief and sample any time; most brands drop new styles monthly or each quarter.'),
                ('Festive peaks', 'Develop festive and gifting ranges about four months before the date they must be in store.')]
    elif c.get('south'):
        rows = [('Spring/Summer (Sep–Feb in store)', 'Design and sample Feb–Apr · bulk May–Jul · land Jul–Sep'),
                ('Autumn/Winter (Mar–Aug in store)', 'Design and sample Aug–Oct · bulk Nov–Jan · land Jan–Mar'),
                ('Christmas and summer holidays', 'Land by October')]
    else:
        rows = [('Spring/Summer (Feb–Jul in store)', 'Design and sample Aug–Oct · bulk Nov–Jan · land Jan–Mar'),
                ('Autumn/Winter (Aug–Jan in store)', 'Design and sample Feb–Apr · bulk May–Jul · land Jul–Sep'),
                ('Holiday and gifting', 'Land by October')]
    if c.get('muslim'):
        rows.append(('Ramadan and Eid', 'Ramadan is expected to begin around 8 February 2027 and 28 January 2028 (moon-sighting dates). '
                     'Festive stock should land three to four weeks before; for 2028, start sampling by September 2027.'))
    body = ''.join('<tr><th>%s</th><td>%s</td></tr>' % r for r in rows)
    return ('<div class="tbl"><table><thead><tr><th>Season</th><th>When to work with us</th></tr></thead><tbody>%s</tbody></table></div>'
            '<p>Timings include about 15 days for samples, about 25 days for bulk and %s of sea transit to %s. '
            'Air freight shortens the last step to %s days.</p>' % (body, sea, _the(c['name']), c['air']))


def page_slug(c):
    return 'clothing-manufacturer-india-' + c['slug']


def _tz(c):
    h = c['tz']
    hh = ('%g' % abs(h)).replace('.5', '½')
    if h > 0:
        s = 'India (IST, UTC+5:30) is %s hours ahead of %s' % (hh, c['city'])
    else:
        s = 'India (IST, UTC+5:30) is %s hours behind %s' % (hh, c['city'])
    if c['dst']:
        s += ' in standard time; the gap changes by an hour while daylight saving time is in effect'
    return s + '.'


def _the(name):
    return name[0].upper() + name[1:]


def build_country_pages(facts):
    pages = []
    for i, c in enumerate(COUNTRIES):
        slug = page_slug(c)
        N, A = c['name'], c['adj']
        Ncap = _the(N)
        trade = EU_TRADE if c['trade'] == 'eu' else c['trade']
        sea = '%d–%d weeks' % c['sea']
        hero, alt = HEROES[i % len(HEROES)]
        regional = {'Europe': 'clothing-manufacturer-for-european-brands',
                    'Middle East': 'clothing-manufacturer-for-middle-east-brands'}.get(c['region'])
        rules = ''.join('<li>%s</li>' % r for r in c['rules'])
        season = ('<p><strong>Seasons:</strong> %s is in the southern hemisphere, so your spring/summer range is '
                  'developed while northern brands are buying autumn/winter. Plan sampling about four months before launch.</p>'
                  % Ncap) if c.get('south') else ''
        week = c.get('week') or ('%s works Monday to Friday, like our Noida office, so every working day overlaps.' % Ncap)
        p = {
            'slug': slug, 'type': 'country', 'published': PUBLISHED, 'country': c,
            'nav': Ncap,
            'area': [N.replace('the ', '')],
            'service_type': 'Clothing manufacturing in India for brands in %s' % N.replace('the ', ''),
            'title': 'Clothing Manufacturer in India for %s Brands | Ship to %s | The Manufacturing House' % (A, N.replace('the ', '')),
            'desc': ('Clothing manufacturer in India for %s brands: low MOQ, samples in ~15 days, %s labels, '
                     'FOB or landed to %s (%s by sea).' % (A, c['langs'].split(' (')[0], c['ports'].split(',')[0].split(' (')[0].split(' and ')[0], sea)),
            'keywords': ('clothing manufacturer India %s, garment manufacturer for %s brands, apparel supplier India to %s, '
                         'private label clothing %s, Indian clothing exporter %s, low MOQ clothing manufacturer %s'
                         % (N.replace('the ', ''), A, N.replace('the ', ''), N.replace('the ', ''), N.replace('the ', ''), N.replace('the ', ''))),
            'hero': hero, 'hero_alt': alt,
            'eyebrow': '%s · %s' % (c['region'], Ncap),
            'h1': 'Clothing manufacturer in India for %s brands.' % A,
            'h1_plain': 'Clothing manufacturer in India for %s brands' % A,
            'lede': ('Private label and custom clothing for brands, retailers and marketplace sellers in %s: '
                     'made in 180+ certified Indian factories, labelled in %s and shipped FOB or landed.' % (N, c['langs'].split(' (')[0])),
            'answer': ('<p>The Manufacturing House is a <strong>clothing manufacturer in India for %s brands</strong>. '
                       'It makes garments in 180+ certified factories from <strong>25 units per style on select designs</strong>, '
                       'with samples in about 15 days and bulk in about 25 days, labels them for %s (%s) and ships FOB from India '
                       'or landed to %s, typically <strong>%s by sea</strong> or %s days by air.</p>'
                       % (A, N, c['langs'], c['ports'], sea, c['air'])),
            'facts': [('Manufacturer', 'The Manufacturing House by Lal10, Noida, India'),
                      ('Minimum order', 'From 25 units per style on select designs'),
                      ('Lead time', 'Samples ~15 days; bulk ~25 days after sample approval'),
                      ('Ports for %s' % N, c['ports']),
                      ('Sea transit (typical)', sea + ' from India’s west coast'),
                      ('Air freight (typical)', c['air'] + ' days'),
                      ('Label language', c['langs']),
                      ('Time difference', _tz(c))],
            'sections': [
                ('What %s brands make with us' % A, '''
<ul>
<li><a href="shirt-manufacturer-india.html">Shirts</a>, <a href="womens-tops-blouses-manufacturer-india.html">tops and blouses</a> and <a href="dress-manufacturer-india.html">dresses</a> in cotton, linen, viscose and handloom.</li>
<li><a href="t-shirt-knitwear-manufacturer-india.html">T-shirts and knits</a>, <a href="sleepwear-loungewear-manufacturer-india.html">sleepwear and loungewear</a>.</li>
<li><a href="trousers-bottoms-manufacturer-india.html">Trousers and bottoms</a>, <a href="jackets-outerwear-manufacturer-india.html">jackets and outerwear</a>, <a href="denim-manufacturer-india.html">denim</a>.</li>
<li><a href="kidswear-manufacturer-india.html">Kidswear</a>, <a href="sportswear-jersey-manufacturer-india.html">sportswear jerseys</a> and <a href="home-textiles-soft-home-manufacturer-india.html">soft-home</a>.</li>
<li><a href="handloom-block-print-embroidery-clothing-india.html">Block print, embroidery and handloom</a> from India’s craft clusters.</li>
</ul>
<p>%s</p>%s''' % (c['extra'], season)),
                ('Labels, compliance and rules for %s' % N, '<ul>%s</ul><p>A planning checklist, not legal advice. '
                 'Confirm current requirements with your importer or compliance team. '
                 '<a href="guide-clothing-labelling-requirements.html">Label requirements by market</a>.</p>' % rules),
                ('Trade and duty: India to %s' % N, '<p>%s</p><p>Landed quotes use the duty rate current for your HS codes on the ship date. '
                 '<a href="guide-fob-vs-landed-incoterms.html">FOB vs landed explained</a> · '
                 '<a href="guide-garment-costing.html">What drives garment cost</a>.</p>' % trade),
                ('Shipping from India to %s' % N, '''
<div class="tbl"><table><thead><tr><th>Mode</th><th>Typical transit</th><th>Best for</th></tr></thead><tbody>
<tr><th>Sea freight to %s</th><td>%s port to port</td><td>Bulk orders, lowest cost per piece</td></tr>
<tr><th>Air freight</th><td>%s days</td><td>Launch stock, top-ups, samples</td></tr>
<tr><th>Courier (samples)</th><td>A few days</td><td>Proto, fit and PP samples</td></tr>
</tbody></table></div>
<p>Ship <strong>FOB</strong> with your own forwarder, or <strong>landed</strong> with one price to your warehouse, 3PL or marketplace fulfilment centre. Transit is indicative; routing and port conditions change. %s</p>''' % (
                    c['ports'], sea, c['air'],
                    ('See also <a href="%s.html">our regional page</a>.' % regional) if regional else '')),
                ('Working with us from %s' % N, '<p>%s %s Your merchandiser in Noida replies within one working day with costing, MOQ and a sampling slot, and orders can be tracked in the Lal10 for Brands app.</p>'
                 '<p><strong>Where %s brands sell:</strong> we pack and ticket to the requirements of %s.</p>' % (_tz(c), week, A, c['channels'])),
                ('Buying calendar for %s brands' % A, calendar_html(c)),
                ('Delivery date calculator', '<div class="calc" data-calc="%s"></div>' % c['slug']),
            ],
            'faqs': [
                ('Can you manufacture clothing in India and ship it to %s?' % N,
                 'Yes. The Manufacturing House makes clothing for %s brands and ships FOB from India or landed to %s.' % (A, c['ports'])),
                ('How long does shipping from India to %s take?' % N,
                 'Typically %s by sea port to port, or %s days by air, plus customs clearance and delivery. Production adds about 15 days for samples and about 25 days for bulk.' % (sea, c['air'])),
                ('What labels does clothing need in %s?' % N, c['rules'][0]),
                ('Is there a trade agreement between India and %s?' % N, trade),
                ('What is the minimum order for %s brands?' % A,
                 'From 25 units per style on select designs; standard runs depend on category, fabric and trims.'),
            ],
            'related': [r for r in [regional, 'low-moq-clothing-manufacturer', 'private-label-clothing-manufacturer-india',
                                    'guide-garment-production-lead-times'] if r][:4],
            'wa_text': 'Hi The Manufacturing House, I am a brand from %s and would like a quote for a production order.' % N.replace('the ', ''),
        }
        pages.append(p)
    return pages


def calc_data():
    """Destinations for the delivery-date calculator: slug -> [name, sea min, sea max, air]."""
    d = {}
    for c in COUNTRIES:
        d[c['slug']] = [_the(c['name']), c['sea'][0], c['sea'][1], c['air']]
    for e in EXISTING:
        d[e['slug'].replace('clothing-manufacturer-for-', '').replace('-brands', '')] = [e['name'], e['sea'][0], e['sea'][1], e['air']]
    return d


def hub_page(pages):
    by_region = {r: [] for r in REGIONS}
    for e in EXISTING:
        by_region[e['region']].append((e['name'], e['slug']))
    for p in pages:
        by_region[p['country']['region']].append((p['nav'], p['slug']))
    secs = []
    for r in REGIONS:
        items = sorted(by_region[r], key=lambda x: x[0].replace('The ', ''))
        if items:
            secs.append(('%s' % r, '<div class="cards">' + ''.join(
                '<div class="card"><h3><a href="%s.html">%s</a></h3><p>Clothing manufacturing in India for brands in %s: ports, transit, labels, duty and MOQ.</p></div>'
                % (s, n, n) for n, s in items) + '</div>'))
    rows = ''.join('<tr><th><a href="%s.html">%s</a></th><td>%s</td><td>%d–%d weeks</td><td>%s days</td><td>%s</td></tr>'
                   % (p['slug'], p['nav'], p['country']['region'], p['country']['sea'][0], p['country']['sea'][1],
                      p['country']['air'], p['country']['langs'].split(' (')[0])
                   for p in sorted(pages, key=lambda x: x['nav'].replace('The ', '')))
    secs.append(('Transit and labels at a glance',
                 '<div class="tbl"><table><thead><tr><th>Country</th><th>Region</th><th>Sea (typical)</th><th>Air</th><th>Label language</th></tr></thead>'
                 '<tbody>%s</tbody></table></div><p>Sea times are typical port-to-port ranges from India’s west coast; routing changes them.</p>' % rows))
    secs.append(('Delivery date calculator', '<div class="calc" data-calc=""></div>'))
    total = len(pages) + len(EXISTING)
    return {
        'slug': 'clothing-manufacturer-by-country', 'active': 'services.html', 'priority': '0.9', 'type': 'hub',
        'nav': 'By country', 'webpage_type': 'CollectionPage',
        'title': 'Clothing Manufacturer in India for Brands in Every Country: Europe, US, Canada, Middle East, Asia | The Manufacturing House',
        'desc': 'Clothing manufacturing in India for brands in %d countries: Europe, the US, Canada, the UK, Israel, the Gulf, Australia and Asia, with transit, labels and duty.' % total,
        'keywords': 'clothing manufacturer India export countries, garment exporter India worldwide, clothing manufacturer for European brands, clothing manufacturer India Canada, Israel, Russia, Australia',
        'hero': 'factory-onsite-2024-11.jpg', 'hero_alt': 'Finishing and checking tables, with packed cartons ready to ship',
        'eyebrow': 'Countries we ship to', 'h1': 'Made in India, shipped to your country.',
        'h1_plain': 'Clothing manufacturer in India for brands in every country',
        'lede': 'Pick your country for ports, transit times, label rules, duty and how we work with brands there.',
        'answer': ('<p>The Manufacturing House makes clothing in India for brands in <strong>%d countries and regions</strong> across Europe, '
                   'the Americas, the Middle East, Asia-Pacific and Africa. Every order gets samples in about 15 days, bulk in about '
                   '25 days, labels for the destination market and FOB or landed shipping.</p>' % total),
        'itemlist_name': 'Countries we ship clothing to',
        'itemlist': [(p['nav'], p['slug'] + '.html') for p in pages] + [(e['name'], e['slug'] + '.html') for e in EXISTING],
        'sections': secs,
        'faqs': [('Which countries do you export clothing to?',
                  'Brands in the US, Canada, the UK, the EU, Switzerland, Norway, Israel, the Gulf, Australia, New Zealand, Japan, South Korea, Southeast Asia, Latin America, South Africa and more.'),
                 ('Do you ship landed with duties paid?', 'Yes, to most destinations, or FOB from India if you use your own forwarder.')],
    }
