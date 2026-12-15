"""Hub pages: Services, Guides, FAQ, Glossary, Contact."""
from content_more import TERMS_MORE
from content_more2 import TERMS_MORE as TERMS_MORE2

HOME_FAQS = [
    ('What is The Manufacturing House?', 'The Manufacturing House is a garment manufacturer and buying house in India, run by Lal10 (Bhagwandas Retail Pvt Ltd) from its headquarters in Noida. It operates 180+ certified MSME garment factories as one accountable operation, so fashion brands, retailers and marketplaces get one merchandiser, one price and one ship date from design to delivery.'),
    ('What is the minimum order quantity (MOQ)?', 'Minimum orders start from 25 units per style on select designs. Standard runs depend on the category, fabric and trims. Send a tech pack and a merchandiser will confirm the MOQ and costing within one working day.'),
    ('How long do sampling and bulk production take?', 'Samples are ready in about 15 days and bulk production takes about 25 days after sample approval. With TheFashionOS trend-to-production platform, concept to shelf can be around 35 days.'),
    ('What types of clothing do you manufacture?', 'Shirts, tops, dresses, knits and tees, bottoms, sleepwear, sportswear jerseys and soft-home products, across menswear, womenswear and kidswear, in wovens, knits, yarn-dyes, prints, embroidery and handloom.'),
    ('Which brands have you manufactured for?', '45+ global brands, including Primark, Pepe Jeans, Myntra, The Souled Store, Leota, Wildfang, Zohar Ariel, Soko Street and Glitchez.'),
    ('Which countries do you export garments to?', 'The United States, the United Kingdom, the European Union, the Middle East, Japan and more, shipped FOB or landed to retail distribution centres and marketplace warehouses. Lal10 has offices in India, the United States and Japan.'),
    ('What is the FOCO manufacturing model?', "FOCO is Lal10's cloud manufacturing model. Independent certified MSME factories run their own floors, while The Manufacturing House runs planning, materials, quality control and logistics around them. Brands get the capacity of 180+ factories with one PO, one invoice and zero working capital tied up in plant."),
    ('How is quality controlled?', "Quality is checked inline on the production line and again at final inspection, with measurement checks against the brand's spec. A QC report is shared before every shipment, and orders can be tracked in the Lal10 for Brands app."),
    ('Who founded Lal10 and The Manufacturing House?', 'Lal10 was founded in 2017 by Maneet Gohil (CEO), Sanchit Govil (COO) and Albin Jose (CPO). It has raised $8.5M from institutional investors and founders of Zomato, BigBasket, Flipkart, Nazara Technologies and others.'),
    ('How do I start a garment manufacturing project with you?', 'Send a tech pack, a reference garment or just a target price to contact@lal10.com or on WhatsApp at +91 91671 06930. A merchandiser replies within one working day with costing, MOQ and a sampling slot.'),
]

TERMS = [
    ('AQL (Acceptable Quality Limit)', 'A statistical sampling standard used in final inspection that sets how many defective pieces are acceptable in a sample drawn from a lot, commonly AQL 2.5 for major defects in apparel.'),
    ('BOM (Bill of Materials)', 'The list of every fabric, trim, label and packing item in a garment, with codes, colours and consumption per piece.'),
    ('Buying house', 'A company in the producing country that sources factories, negotiates, follows up production and inspects quality for overseas brands. See <a href="guide-buying-house-vs-manufacturer.html">buying house vs manufacturer</a>.'),
    ('CAD', 'A computer-drawn design or flat sketch of a garment, and also the digital pattern used for marker making.'),
    ('CMT (Cut-Make-Trim)', 'Production where the factory cuts, sews and finishes garments from fabric and trims supplied by the brand.'),
    ('Colourway', 'One colour version of a style.'),
    ('Consumption', 'The amount of fabric needed per garment, usually in metres or kilograms, including marker wastage.'),
    ('DDP (Delivered Duty Paid)', 'Incoterm where the seller delivers to the buyer’s address with import duties paid; often called a landed price.'),
    ('Dobby', 'A woven fabric with small geometric patterns created on a dobby loom.'),
    ('FOB (Free On Board)', 'Incoterm where the seller clears goods for export and loads them on the vessel; the buyer pays freight, insurance and import costs. See <a href="guide-fob-vs-landed-incoterms.html">FOB vs landed</a>.'),
    ('FOCO model', 'Lal10’s cloud manufacturing model: independent certified MSME factories run their floors while The Manufacturing House runs planning, materials, quality and logistics, giving brands one PO and one invoice.'),
    ('Full-package production', 'Production where the manufacturer sources fabric and trims and delivers finished garments for one price per piece.'),
    ('Grading', 'Scaling a base-size pattern up and down to create the other sizes according to a grade rule.'),
    ('GSM', 'Grams per square metre, the standard measure of fabric weight.'),
    ('Handloom', 'Fabric woven on a hand-operated loom rather than a power loom.'),
    ('Hand block printing', 'Printing fabric by hand with carved wooden blocks, as in Bagru, Dabu and Ajrakh.'),
    ('HS code', 'The Harmonized System code that classifies a product for customs and determines its import duty.'),
    ('Inline inspection', 'Quality checks carried out while garments are on the production line, so defects are caught early.'),
    ('Lab dip', 'A small dyed fabric sample made to match a brand’s colour standard before bulk dyeing.'),
    ('Landed cost', 'The total cost of a garment delivered to your warehouse: FOB price plus freight, insurance, duty, brokerage and delivery.'),
    ('Marker', 'The layout of pattern pieces on fabric for cutting, planned to minimise waste.'),
    ('Merchandiser', 'The person at the manufacturer who owns an order from brief to shipment and is the brand’s main contact.'),
    ('MOQ (Minimum Order Quantity)', 'The smallest quantity a manufacturer will produce per style, colour, fabric or order. See <a href="guide-garment-moq.html">MOQs explained</a>.'),
    ('MSME', 'Micro, Small and Medium Enterprise, the Indian classification that covers most garment factories in The Manufacturing House network.'),
    ('PP sample (pre-production sample)', 'A sample made in bulk fabric and trims that becomes the approved reference for production and inspection.'),
    ('Private label', 'Garments made by a manufacturer and sold under the buying brand’s own label. See <a href="private-label-clothing-manufacturer-india.html">private label manufacturing</a>.'),
    ('Proto sample', 'The first sample of a new design, used to check style, construction and fabric.'),
    ('SAM (Standard Allowed Minutes)', 'The standard time needed to sew a garment, used to plan lines and calculate labour cost.'),
    ('Size-set sample', 'Samples in several sizes that confirm grading before bulk production.'),
    ('Slub', 'A fabric with deliberate thick and thin irregularities in the yarn, giving a textured look.'),
    ('Strike-off', 'A trial of a print or embroidery on the actual fabric, approved for colour and placement before bulk.'),
    ('Tech pack', 'The technical specification for making a garment. See <a href="guide-tech-pack.html">the tech pack guide</a>.'),
    ('TheFashionOS', 'Lal10’s trend-to-production platform for line planning, which helps take a collection from concept to shelf in around 35 days.'),
    ('Transaction certificate (TC)', 'A GOTS document that certifies a specific shipment of goods as organic.'),
    ('Yarn-dyed', 'Fabric woven from yarns dyed before weaving, used for checks and stripes.'),
]

TERMS = sorted(TERMS + TERMS_MORE + TERMS_MORE2, key=lambda t: t[0].lower())


def build_hubs(FACTS, services, products, markets, guides):
    def cards(ps):
        return '<div class="cards">' + ''.join(
            '<div class="card"><h3><a href="%s.html">%s</a></h3><p>%s</p></div>' % (p['slug'], p['nav'], p['desc'])
            for p in ps) + '</div>'

    all_faqs = list(HOME_FAQS)
    seen = {q for q, _ in all_faqs}
    faq_sections = []
    for group, ps in [('Services and production', services), ('Products', products),
                      ('Markets and shipping', markets), ('Sourcing guides', guides)]:
        block = []
        for p in ps:
            for q, a in p.get('faqs', []):
                if q not in seen:
                    seen.add(q)
                    all_faqs.append((q, a))
                    block.append('<h3>%s</h3><p>%s <a href="%s.html">More: %s</a></p>' % (q, a, p['slug'], p['nav']))
        faq_sections.append((group, ''.join(block)))
    general = ''.join('<h3>%s</h3><p>%s</p>' % (q, a) for q, a in HOME_FAQS)

    hubs = [
        {
         'slug': 'services', 'active': 'services.html', 'priority': '0.9',
         'nav': 'Services',
         'title': 'Garment Manufacturing Services in India: Private Label, Sampling, Bulk, Buying House | The Manufacturing House',
         'desc': 'Every garment manufacturing service from The Manufacturing House: private label, low MOQ, buying house, sustainable production, sampling, full-package and CMT.',
         'keywords': 'garment manufacturing services India, apparel manufacturing services, clothing production services India',
         'hero': 'factory-onsite-2024-10.jpg', 'hero_alt': 'A full production floor, line after line',
         'eyebrow': 'Services', 'h1': 'Everything it takes to make your clothes.', 'h1_plain': 'Garment manufacturing services in India',
         'lede': 'Services, product categories and the markets we ship to, all run by one house from Noida, India.',
         'answer': '<p>The Manufacturing House offers end-to-end <strong>garment manufacturing services in India</strong>: design and tech packs, sampling in about 15 days, private label and low MOQ production from 25 units per style on select designs, full-package and CMT bulk in about 25 days, quality control and FOB or landed shipping to the US, UK, EU, Middle East and Japan.</p>',
         'facts': [('Factory network', '180+ certified MSME garment factories'), ('Brands served', '45+'),
                   ('MOQ', 'From 25 units per style on select designs'), ('Lead times', 'Samples ~15 days; bulk ~25 days')],
         'itemlist_name': 'Garment manufacturing services',
         'itemlist': [(p['nav'], p['slug'] + '.html') for p in services + products + markets],
         'sections': [('Services', cards(services)), ('What we make', cards(products)), ('Markets we ship to', cards(markets))],
         'faqs': HOME_FAQS[:4],
        },
        {
         'slug': 'guides', 'active': 'guides.html', 'priority': '0.8',
         'nav': 'Guides', 'webpage_type': 'CollectionPage',
         'title': 'Guides to Sourcing Clothing from India | The Manufacturing House',
         'desc': 'Guides for brands sourcing clothing from India: production steps, lead times, AQL, fabric GSM, MOQs, costing, certifications, Incoterms and country comparisons.',
         'keywords': 'clothing sourcing guide India, garment manufacturing guide, apparel sourcing guide',
         'hero': 'p_review.jpg', 'hero_alt': 'Line review with the design team',
         'eyebrow': 'Guides', 'h1': 'Guides to sourcing clothing from India.', 'h1_plain': 'Guides to sourcing clothing from India',
         'lede': 'Written by the merchandising team that runs orders every day: plain answers to the questions brands ask before their first order.',
         'answer': '<p>These guides explain how clothing is made and sourced in India: the 9-step production process, lead times, quality inspection and AQL, fabrics and GSM, tech packs, MOQs, costing, certifications, FOB versus landed shipping, buying houses versus manufacturers, India’s manufacturing hubs, how India compares with China, Bangladesh and Vietnam, and how to start a clothing brand. Each starts with a short answer, then goes into the detail.</p>',
         'itemlist_name': 'Sourcing guides',
         'itemlist': [(p['nav'], p['slug'] + '.html') for p in guides] + [('Glossary', 'glossary.html'), ('FAQ', 'faq.html')],
         'sections': [('All guides', cards(guides)),
                      ('Reference', '<div class="cards"><div class="card"><h3><a href="glossary.html">Glossary</a></h3><p>Garment manufacturing terms, from AQL to yarn-dyed.</p></div><div class="card"><h3><a href="faq.html">FAQ</a></h3><p>Every question buyers ask us, answered in one place.</p></div></div>')],
        },
        {
         'slug': 'faq', 'active': '', 'priority': '0.8',
         'nav': 'FAQ', 'webpage_type': 'FAQPage',
         'title': 'Garment Manufacturing FAQ: MOQ, Lead Times, Certifications, Shipping | The Manufacturing House',
         'desc': 'Answers to every question brands ask The Manufacturing House: MOQ, sampling and bulk lead times, certifications, costing, shipping, private label and more.',
         'keywords': 'garment manufacturing FAQ, clothing manufacturer questions, MOQ lead time certifications FAQ',
         'hero': 'factory-onsite-2024-07.jpg', 'hero_alt': 'Visiting brand team reviewing first samples in the sampling unit',
         'eyebrow': 'FAQ', 'h1': 'Every question buyers ask us.', 'h1_plain': 'Garment manufacturing FAQ',
         'lede': 'MOQs, lead times, certifications, costing, shipping and how to start, answered by the merchandising team.',
         'answer': '<p>The Manufacturing House (Lal10, Noida, India) makes clothing for brands in 180+ certified factories, <strong>from 25 units per style on select designs</strong>, with <strong>samples in about 15 days and bulk in about 25 days</strong>, and ships FOB or landed worldwide. Email contact@lal10.com or WhatsApp +91 91671 06930 for a quote within one working day.</p>',
         'sections': [('General', general)] + [s for s in faq_sections if s[1]],
         'faq_all': all_faqs,
        },
        {
         'slug': 'glossary', 'active': '', 'priority': '0.6',
         'nav': 'Glossary',
         'title': 'Garment Manufacturing Glossary: %d Apparel Sourcing Terms Defined | The Manufacturing House' % len(TERMS),
         'desc': 'Plain-English definitions of garment manufacturing and sourcing terms: AQL, BOM, CMT, FOB, DDP, GSM, lab dip, MOQ, PP sample, single jersey, tech pack and more.',
         'keywords': 'garment manufacturing glossary, apparel terms, clothing production terms, what is CMT, what is AQL, what is a lab dip',
         'hero': 'factory-onsite-2024-19.jpg', 'hero_alt': 'Cut panels being bundled and ticketed',
         'eyebrow': 'Glossary', 'h1': 'Garment manufacturing glossary.', 'h1_plain': 'Garment manufacturing glossary',
         'lede': 'The words merchandisers, factories and sourcing teams use every day, defined in plain English.',
         'answer': '<p>This glossary defines %d garment manufacturing and sourcing terms used by The Manufacturing House and the wider apparel industry, from AQL and BOM to white label and zardozi.</p>' % len(TERMS),
         'terms': TERMS,
         'sections': [('A–Z', '<dl class="gl">' + ''.join('<dt id="%s"><strong>%s</strong></dt><dd><p>%s</p></dd>' % (
             ''.join(c for c in n.lower().split(' (')[0].replace(' ', '-') if c.isalnum() or c == '-'), n, d) for n, d in TERMS) + '</dl>')],
        },
        {
         'slug': 'contact', 'active': '', 'priority': '0.7',
         'nav': 'Contact', 'webpage_type': 'ContactPage',
         'title': 'Contact The Manufacturing House | Garment Manufacturer in Noida, India | Email, WhatsApp, Phone',
         'desc': 'Contact The Manufacturing House by Lal10: contact@lal10.com, WhatsApp +91 91671 06930, phone +91 88905 84844. Head office in Noida, India; teams in the US and Japan.',
         'keywords': 'contact The Manufacturing House, Lal10 contact, garment manufacturer Noida contact, clothing manufacturer India email',
         'hero': 'p_office.jpg', 'hero_alt': 'The Lal10 team at their desks in the Noida office',
         'eyebrow': 'Contact', 'h1': 'Talk to a merchandiser.', 'h1_plain': 'Contact The Manufacturing House',
         'lede': 'Send a tech pack, a reference garment or just a target price. A merchandiser replies within one working day.',
         'answer': '<p>Contact The Manufacturing House at <a href="mailto:contact@lal10.com">contact@lal10.com</a>, on WhatsApp at <a href="https://wa.me/919167106930">+91 91671 06930</a> or by phone on <a href="tel:+918890584844">+91 88905 84844</a>. The head office is in Noida, Uttar Pradesh, India, with teams in the United States and Japan. A merchandiser replies within one working day with costing, MOQ and a sampling slot.</p>',
         'facts': [('Email', '<a href="mailto:contact@lal10.com">contact@lal10.com</a>'),
                   ('WhatsApp', '<a href="https://wa.me/919167106930">+91 91671 06930</a>'),
                   ('Phone', '<a href="tel:+918890584844">+91 88905 84844</a>'),
                   ('Head office', 'Noida, Uttar Pradesh, India (Delhi NCR)'),
                   ('Other offices', 'United States · Japan'),
                   ('Operated by', 'Bhagwandas Retail Pvt Ltd (Lal10)'),
                   ('Languages', 'English, Hindi'),
                   ('Response time', 'Within one working day')],
         'sections': [('What to send for a fast quote', '''
<ul><li>Category and style (or a tech pack, sketch or reference photos)</li>
<li>Quantity per style and colour, and size range</li>
<li>Fabric, or a reference for the feel you want</li>
<li>Destination country, and FOB or landed</li>
<li>Target price and delivery window</li></ul>
<p>Or use the 4-step brief on the <a href="index.html#start">home page</a>.</p>''')],
        },
    ]
    return hubs
