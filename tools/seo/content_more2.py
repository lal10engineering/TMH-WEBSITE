"""Third wave of SEO / GEO / AEO pages (December 2026).

GUIDES: production-detail questions buyers and answer engines ask (printing,
embroidery, sample stages, labelling, private vs white label, sizing).
PRODUCTS: outerwear and denim, both shown as edits in the lookbook.
SOURCES: authoritative references cited on pages (rendered as a Sources list
and as `citation` in the Article schema). Only organisation home pages are
linked, so the links stay valid when those sites reorganise."""

PUBLISHED = '2026-12-15'

SRC = {
    'iso': ('ISO: International Organization for Standardization (ISO 2859-1, ISO 3758)', 'https://www.iso.org'),
    'ftc': ('US Federal Trade Commission: Textile and Care Labeling rules', 'https://www.ftc.gov'),
    'cpsc': ('US Consumer Product Safety Commission (CPSIA, flammability)', 'https://www.cpsc.gov'),
    'icc': ('International Chamber of Commerce: Incoterms® rules', 'https://iccwbo.org'),
    'gots': ('Global Organic Textile Standard (GOTS)', 'https://global-standard.org'),
    'oeko': ('OEKO-TEX®', 'https://www.oeko-tex.com'),
    'amfori': ('amfori BSCI', 'https://www.amfori.org'),
    'wrap': ('WRAP: Worldwide Responsible Accredited Production', 'https://wrapcompliance.org'),
    'sedex': ('Sedex (SMETA audits)', 'https://www.sedex.com'),
    'ginetex': ('GINETEX: international care labelling symbols', 'https://www.ginetex.net'),
    'eurlex': ('EUR-Lex: Regulation (EU) No 1007/2011 on textile fibre names and labelling', 'https://eur-lex.europa.eu'),
    'govuk': ('GOV.UK: textile labelling and product safety guidance', 'https://www.gov.uk'),
    'caa': ('Consumer Affairs Agency, Japan: Household Goods Quality Labeling Act', 'https://www.caa.go.jp'),
    'aepc': ('Apparel Export Promotion Council of India', 'https://aepcindia.com'),
    'texmin': ('Ministry of Textiles, Government of India', 'https://texmin.nic.in'),
}

# Which existing pages get which sources (slug -> keys).
SOURCES_FOR = {
    'guide-garment-certifications': ['gots', 'oeko', 'amfori', 'wrap', 'sedex'],
    'sustainable-clothing-manufacturer-india': ['gots', 'oeko', 'amfori', 'wrap', 'sedex'],
    'guide-fob-vs-landed-incoterms': ['icc'],
    'clothing-manufacturer-for-us-brands': ['ftc', 'cpsc'],
    'kidswear-manufacturer-india': ['cpsc', 'oeko'],
    'clothing-manufacturer-for-uk-brands': ['govuk', 'sedex'],
    'clothing-manufacturer-for-european-brands': ['eurlex', 'gots', 'oeko'],
    'clothing-manufacturer-for-japan-brands': ['caa', 'iso'],
    'guide-garment-quality-inspection-aql': ['iso'],
    'guide-garment-manufacturing-hubs-india': ['texmin', 'aepc'],
    'guide-india-vs-china-bangladesh-vietnam': ['texmin', 'aepc'],
    'guide-how-to-choose-clothing-manufacturer-india': ['amfori', 'wrap', 'sedex'],
}

GUIDES = [
# ---------------------------------------------------------------------------
{
 'slug': 'guide-garment-printing-methods', 'type': 'guide', 'published': PUBLISHED,
 'nav': 'Garment printing methods',
 'title': 'Garment Printing Methods Compared: Screen, DTG, DTF, Sublimation, Rotary, Block Print | The Manufacturing House',
 'desc': 'Screen print, DTG, DTF, sublimation, rotary, digital and hand block printing compared: fabrics, colours, MOQ, durability and cost, and which suits your garment.',
 'keywords': 'garment printing methods, screen printing vs DTG, DTF printing, sublimation printing, rotary printing fabric, digital textile printing, block printing, fabric printing India',
 'hero': 'cad_floral.jpg', 'hero_alt': 'A floral print design developed for a brand',
 'eyebrow': 'Guide · Printing',
 'h1': 'Garment printing methods, compared.', 'h1_plain': 'Garment printing methods compared',
 'lede': 'There are two kinds of print: on the finished garment, and on the fabric before it is cut. Here is how to choose.',
 'about': ['Textile printing', 'Screen printing', 'Garment manufacturing'],
 'answer': '<p>Choose by fabric, colours, quantity and placement. <strong>Screen printing</strong> is cheapest per piece for larger runs of a few spot colours. <strong>DTG</strong> and <strong>DTF</strong> suit small runs and full-colour artwork. <strong>Sublimation</strong> gives all-over colour on white polyester only. For all-over patterns on dresses and shirts, fabric is printed before cutting by <strong>rotary screen</strong>, <strong>digital</strong> or <strong>hand block</strong> printing.</p>',
 'takeaways': [
   'Placement print (on the garment): screen, DTG, DTF, heat transfer.',
   'All-over print (on the fabric, before cutting): rotary screen, digital, hand block.',
   'Sublimation needs light-coloured, high-polyester fabric.',
   'Screen printing gets cheaper per piece as quantity rises; digital methods have low set-up cost.',
   'Always approve a strike-off on the bulk fabric before production.'],
 'sections': [
  ('Placement printing methods', '''
<div class="tbl"><table><thead><tr><th>Method</th><th>Best for</th><th>Fabrics</th><th>Watch out for</th></tr></thead><tbody>
<tr><th>Screen printing</th><td>Logos and graphics in a few spot colours; medium to large runs</td><td>Cotton, blends, most knits and wovens</td><td>One screen per colour; set-up cost per design</td></tr>
<tr><th>DTG (direct to garment)</th><td>Small runs, photographic or many-colour art</td><td>Best on high-cotton fabrics</td><td>Higher unit cost; pre-treatment on dark garments</td></tr>
<tr><th>DTF (direct to film)</th><td>Small runs, full colour, many fabric types</td><td>Cotton, polyester, blends</td><td>Film-like hand-feel on large areas</td></tr>
<tr><th>Heat transfer / vinyl</th><td>Names, numbers, small logos</td><td>Most fabrics</td><td>Can crack or peel if poorly applied</td></tr>
<tr><th>Sublimation</th><td>All-over colour, sportswear jerseys</td><td>Light-coloured polyester only</td><td>Does not work on cotton or dark fabric</td></tr>
</tbody></table></div>'''),
  ('Fabric (all-over) printing methods', '''
<ul>
<li><strong>Rotary screen printing:</strong> cylindrical screens print long runs of fabric fast; economical at volume, one screen per colour.</li>
<li><strong>Digital textile printing:</strong> inkjet onto fabric; unlimited colours, low minimums, quick to sample.</li>
<li><strong>Hand block printing:</strong> carved wooden blocks, as in Bagru, Sanganer and Ajrakh; artisanal look, natural irregularity. <a href="handloom-block-print-embroidery-clothing-india.html">Block print and craft</a>.</li>
<li><strong>Discharge and pigment vs reactive:</strong> reactive dyes bond with cotton for a soft hand; pigment sits on the surface; discharge removes the ground colour to print light on dark.</li>
</ul>'''),
  ('How to brief a print', '''
<ol>
<li>Send vector or high-resolution artwork with Pantone or TCX colour references.</li>
<li>Give placement and size on the tech pack, per size if it scales. <a href="guide-tech-pack.html">Tech pack guide</a>.</li>
<li>Say how it should feel (soft, raised, puff, metallic) and how often it will be washed.</li>
<li>Approve a strike-off on the bulk fabric for colour, placement and wash-fastness.</li>
</ol>'''),
 ],
 'faqs': [
  ('Which is better, screen printing or DTG?', 'Screen printing is more durable and cheaper per piece for larger runs with few colours. DTG is better for small runs and detailed full-colour artwork.'),
  ('Can you sublimate on cotton?', 'No. Sublimation dye bonds with polyester; on cotton it washes out. Use DTG, DTF or screen printing for cotton.'),
  ('What is the cheapest way to print an all-over pattern?', 'For large quantities, rotary screen printing the fabric before cutting; for small runs, digital textile printing.'),
 ],
 'related': ['guide-garment-embroidery-types', 'handloom-block-print-embroidery-clothing-india', 't-shirt-knitwear-manufacturer-india', 'guide-fabric-types-gsm'],
},
# ---------------------------------------------------------------------------
{
 'slug': 'guide-garment-embroidery-types', 'type': 'guide', 'published': PUBLISHED,
 'nav': 'Embroidery types for clothing',
 'title': 'Embroidery Types for Clothing: Machine, 3D Puff, Chenille, Sequin, Aari, Zardozi, Chikankari | The Manufacturing House',
 'desc': 'Machine and hand embroidery types for clothing brands: flat, 3D puff, chenille, appliqué, sequin, aari, zardozi, chikankari, kantha, and how to brief each.',
 'keywords': 'embroidery types clothing, machine embroidery vs hand embroidery, 3D puff embroidery, chenille embroidery, aari embroidery, zardozi, chikankari manufacturer, embroidery manufacturer India',
 'hero': 'factory-onsite-2024-16.jpg', 'hero_alt': 'Thread-cutting check shirts at the finishing table',
 'eyebrow': 'Guide · Embroidery',
 'h1': 'Embroidery types for clothing brands.', 'h1_plain': 'Embroidery types for clothing',
 'lede': 'From a small chest logo to a fully hand-worked yoke: what each technique looks like, costs and needs.',
 'about': ['Embroidery', 'Indian crafts', 'Garment manufacturing'],
 'answer': '<p><strong>Machine embroidery</strong> (flat, 3D puff, chenille, appliqué, sequin) is fast and consistent, so it suits logos and repeat motifs at volume. <strong>Hand embroidery</strong> (aari, zardozi, chikankari, kantha, mirror work) is slower and costlier but gives texture and craft value machines can’t copy. India is one of the world’s main sources of both, especially Delhi NCR and Lucknow.</p>',
 'takeaways': [
   'Machine embroidery cost depends mostly on stitch count and number of thread colours.',
   'Hand embroidery cost depends on hours of work; plan more lead time.',
   'Approve an embroidery strike-off on the bulk fabric before production.',
   'Use backing and stabilisers suited to the fabric to avoid puckering.'],
 'sections': [
  ('Machine embroidery', '''
<div class="tbl"><table><thead><tr><th>Type</th><th>Look</th><th>Used for</th></tr></thead><tbody>
<tr><th>Flat embroidery</th><td>Classic satin and fill stitches</td><td>Logos, monograms, motifs</td></tr>
<tr><th>3D puff</th><td>Raised, foam-filled</td><td>Caps, bold logos</td></tr>
<tr><th>Chenille</th><td>Towel-like loops</td><td>Varsity patches and letters</td></tr>
<tr><th>Appliqué</th><td>Fabric pieces stitched on</td><td>Large graphics, kidswear</td></tr>
<tr><th>Sequin and cording</th><td>Sparkle, outlines</td><td>Occasionwear, festive</td></tr>
<tr><th>Schiffli / all-over</th><td>Repeat embroidery on fabric</td><td>Broderie anglaise, eyelet dresses and blouses</td></tr>
</tbody></table></div>'''),
  ('Hand embroidery from India', '''
<ul>
<li><strong>Aari:</strong> chain stitch with a hooked needle; fine, fast hand work.</li>
<li><strong>Zardozi:</strong> metallic thread work, often with beads; occasion and festive wear.</li>
<li><strong>Chikankari:</strong> delicate white-work from Lucknow.</li>
<li><strong>Kantha:</strong> running stitch from West Bengal; quilted, textural.</li>
<li><strong>Mirror work and beading:</strong> embellishment for festive and resort styles.</li>
<li><strong>Smocking and pintucks:</strong> decorative gathering, common on dresses and kidswear.</li>
</ul>
<p><a href="handloom-block-print-embroidery-clothing-india.html">Handloom, block print and embroidery for brands</a>.</p>'''),
  ('How to brief embroidery', '''
<ol>
<li>Artwork with size and placement, per size if it scales.</li>
<li>Thread colours (Pantone or thread-card codes) and thread type: polyester, rayon or cotton.</li>
<li>Technique and any backing preference.</li>
<li>Strike-off on the bulk fabric, checked after washing.</li>
</ol>'''),
 ],
 'faqs': [
  ('Is machine or hand embroidery better?', 'Machine embroidery is better for consistency, speed and cost at volume; hand embroidery is better for texture, craft value and premium positioning.'),
  ('What drives the cost of embroidery?', 'For machine work, stitch count and number of colours; for hand work, labour hours, materials such as metallic thread or beads, and the size of the motif.'),
  ('Can embroidered clothing be made at low MOQ?', 'Yes. The Manufacturing House starts from 25 units per style on select designs; heavily hand-worked pieces may need more time.'),
 ],
 'related': ['guide-garment-printing-methods', 'handloom-block-print-embroidery-clothing-india', 'womens-tops-blouses-manufacturer-india', 'dress-manufacturer-india'],
},
# ---------------------------------------------------------------------------
{
 'slug': 'guide-garment-sample-types', 'type': 'guide', 'published': PUBLISHED,
 'nav': 'Garment sample types',
 'title': 'Garment Sample Types Explained: Proto, Fit, SMS, Size Set, PP, TOP and Shipment Samples | The Manufacturing House',
 'desc': 'Every garment sample stage explained: proto, fit, salesman (SMS), photo, size set, pre-production (PP), top of production (TOP) and shipment samples.',
 'keywords': 'garment sample types, proto sample, fit sample, PP sample meaning, size set sample, TOP sample, salesman sample, apparel sampling process',
 'hero': 'p_atelier.jpg', 'hero_alt': 'The sampling atelier',
 'eyebrow': 'Guide · Sampling',
 'h1': 'Garment sample types, from proto to shipment.', 'h1_plain': 'Garment sample types explained',
 'lede': 'Each sample answers one question. Knowing which one you are approving saves rounds, time and money.',
 'about': ['Garment sampling', 'Product development'],
 'answer': '<p>A garment usually goes through a <strong>proto sample</strong> (is the design right?), a <strong>fit sample</strong> (does it fit?), optional <strong>salesman or photo samples</strong> (to sell and shoot), a <strong>size set</strong> (is the grading right?), a <strong>pre-production (PP) sample</strong> in bulk fabric and trims (the reference for production) and a <strong>top of production (TOP) or shipment sample</strong> taken from bulk. At The Manufacturing House the first sample takes about 15 days.</p>',
 'takeaways': [
   'Proto checks the design; fit checks the body; size set checks the grading.',
   'The PP sample, in bulk fabric and trims, is the reference QC inspects against.',
   'TOP and shipment samples come from bulk, to confirm production matches the PP.',
   'Consolidated written comments with photos cut the number of rounds.'],
 'sections': [
  ('The sample stages', '''
<div class="tbl"><table><thead><tr><th>Sample</th><th>Question it answers</th><th>Made in</th></tr></thead><tbody>
<tr><th>Proto (prototype)</th><td>Is the design, construction and look right?</td><td>Similar or available fabric</td></tr>
<tr><th>Fit sample</th><td>Does it fit the base size on a model or form?</td><td>Close-to-bulk fabric</td></tr>
<tr><th>Salesman sample (SMS)</th><td>Can we sell it to buyers and wholesale accounts?</td><td>Bulk-quality fabric, multiple pieces</td></tr>
<tr><th>Photo sample</th><td>Can we shoot it for e-commerce or the catalogue?</td><td>Bulk-quality fabric, sample size</td></tr>
<tr><th>Size set</th><td>Is the grading right across sizes?</td><td>Bulk or close fabric, one per size</td></tr>
<tr><th>Pre-production (PP)</th><td>Is everything exactly as bulk will be?</td><td>Bulk fabric and trims</td></tr>
<tr><th>Top of production (TOP)</th><td>Does bulk match the PP?</td><td>Pulled from the line</td></tr>
<tr><th>Shipment sample</th><td>What exactly shipped?</td><td>Pulled from packed goods</td></tr>
</tbody></table></div>
<p>Not every order needs every stage. Repeat styles on approved specs often go straight to a PP sample.</p>'''),
  ('How to cut sampling rounds', '''
<ul>
<li>Start from a complete tech pack with tolerances. <a href="guide-tech-pack.html">Tech pack guide</a>.</li>
<li>Send one set of written fit comments with photos and measurements, not several messages.</li>
<li>Approve fabric, print strike-offs and lab dips in parallel with fit.</li>
<li>Customise a pattern-ready <a href="lookbook.html">lookbook</a> style to skip the proto stage.</li>
</ul>
<p><a href="garment-sampling-tech-pack-development.html">Sampling and tech pack development at The Manufacturing House</a>.</p>'''),
 ],
 'faqs': [
  ('What is a PP sample in garments?', 'A pre-production sample made in the actual bulk fabric and trims. Once approved it becomes the reference for production and final inspection.'),
  ('What is a TOP sample?', 'A top of production sample taken from the first garments off the bulk line, to confirm production matches the approved PP sample.'),
  ('How many sample rounds are normal?', 'Usually two to three before bulk: proto, fit and a size set or PP. Clear tech packs and consolidated comments keep it low.'),
  ('How long does a garment sample take?', 'About 15 days at The Manufacturing House.'),
 ],
 'related': ['garment-sampling-tech-pack-development', 'guide-tech-pack', 'guide-garment-production-lead-times', 'guide-garment-quality-inspection-aql'],
},
# ---------------------------------------------------------------------------
{
 'slug': 'guide-clothing-labelling-requirements', 'type': 'guide', 'published': PUBLISHED,
 'nav': 'Clothing labelling by market',
 'title': 'Clothing Label Requirements by Market: US, UK, EU, Japan, UAE (Fibre, Care, Origin) | The Manufacturing House',
 'desc': 'What a clothing label must show in the US, UK, EU, Japan and the UAE: fibre content, care instructions, country of origin and manufacturer identity, compared.',
 'keywords': 'clothing label requirements, garment labelling requirements US UK EU, care label requirements, fibre content label, country of origin label clothing, textile labelling regulation, care symbols',
 'hero': 'factory-onsite-2024-11.jpg', 'hero_alt': 'Finishing and checking tables, with packed cartons ready to ship',
 'eyebrow': 'Guide · Compliance',
 'h1': 'Clothing label requirements by market.', 'h1_plain': 'Clothing label requirements by market',
 'lede': 'Fibre content, care, origin and who made it: what each market asks for, so labels are right before the first carton ships.',
 'about': ['Textile labelling', 'Compliance', 'Care labels'],
 'answer': '<p>Almost every market requires <strong>fibre content</strong> on clothing. The <strong>US</strong> also requires country of origin, the manufacturer or dealer identity (name or RN) and permanent care instructions. The <strong>EU and UK</strong> require fibre composition using standard fibre names; care labels are customary but not mandatory EU-wide. <strong>Japan</strong> requires fibre, care symbols to JIS L 0001 and the labeller’s name. Always confirm with your compliance team for each product.</p>',
 'takeaways': [
   'Fibre content: required almost everywhere, using the legal fibre names of the market.',
   'US: fibre, origin, RN or company name, and care instructions (FTC).',
   'EU and UK: fibre composition required; care symbols widely used (GINETEX / ISO 3758).',
   'Japan: fibre, JIS L 0001 care symbols and the labeller’s name and contact.',
   'Plan labels in the tech pack so they are made with the trims, not after.'],
 'sources': ['ftc', 'eurlex', 'govuk', 'caa', 'ginetex', 'iso'],
 'sections': [
  ('Label requirements compared', '''
<div class="tbl"><table><thead><tr><th>Market</th><th>Fibre content</th><th>Care instructions</th><th>Country of origin</th><th>Who made / sold it</th></tr></thead><tbody>
<tr><th>United States</th><td>Required, by % of weight (FTC Textile Act)</td><td>Required, permanent (FTC Care Labeling Rule)</td><td>Required (“Made in India”)</td><td>Required: company name or RN number</td></tr>
<tr><th>European Union</th><td>Required (Regulation (EU) 1007/2011), in the language(s) of the country of sale</td><td>Not mandatory EU-wide; GINETEX symbols widely used</td><td>Not generally mandatory; must not mislead</td><td>Product safety rules require trader identification</td></tr>
<tr><th>United Kingdom</th><td>Required (UK textile labelling regulations)</td><td>Not mandatory; customary</td><td>Not generally mandatory; must not mislead</td><td>Product safety rules require trader identification</td></tr>
<tr><th>Japan</th><td>Required (Household Goods Quality Labeling Act)</td><td>Required, JIS L 0001 symbols</td><td>Commonly shown; must not mislead</td><td>Required: labeller name and contact</td></tr>
<tr><th>UAE / GCC</th><td>Commonly required; check emirate and product rules</td><td>Commonly required</td><td>Required on imports</td><td>Importer details; Arabic text may be required</td></tr>
</tbody></table></div>
<p>A planning summary, not legal advice. Rules are updated; check the current regulation for your products and channels.</p>'''),
  ('Children’s wear needs more', '''
<p>Children’s clothing often needs tracking labels (US CPSIA), drawstring rules and flammability compliance for sleepwear. <a href="kidswear-manufacturer-india.html">Kidswear manufacturing</a> · <a href="clothing-manufacturer-for-us-brands.html">US compliance checklist</a>.</p>'''),
  ('Getting labels right in production', '''
<ul>
<li>Put the label artwork, position and content in the tech pack.</li>
<li>Calculate fibre content from the approved bulk fabric, not the sample fabric.</li>
<li>Check label content at final inspection. <a href="guide-garment-quality-inspection-aql.html">QC and AQL</a>.</li>
<li>Add retailer requirements (barcodes, price tickets, routing-guide labels) for each channel.</li>
</ul>'''),
 ],
 'faqs': [
  ('What must be on a clothing label in the US?', 'Fibre content by percentage, country of origin, the manufacturer or dealer’s name or RN number, and permanent care instructions.'),
  ('Are care labels mandatory in the EU?', 'No EU-wide law requires care labels, but they are standard practice and some countries or retailers expect them. Fibre composition labelling is mandatory.'),
  ('Do you make and attach the labels?', 'Yes. Woven brand labels, care and content labels, hang tags and barcodes are sourced and attached to your spec during production.'),
 ],
 'related': ['clothing-manufacturer-for-us-brands', 'clothing-manufacturer-for-european-brands', 'clothing-manufacturer-for-japan-brands', 'private-label-clothing-manufacturer-india'],
},
# ---------------------------------------------------------------------------
{
 'slug': 'guide-private-label-vs-white-label', 'type': 'guide', 'published': PUBLISHED,
 'nav': 'Private label vs white label',
 'title': 'Private Label vs White Label vs Custom Clothing Manufacturing: What’s the Difference? | The Manufacturing House',
 'desc': 'Private label, white label and fully custom clothing manufacturing compared: design ownership, MOQ, cost, speed and exclusivity, and which suits your brand.',
 'keywords': 'private label vs white label clothing, white label clothing manufacturer, private label clothing meaning, custom clothing manufacturing, cut and sew vs private label, blank apparel',
 'hero': 'lookbook-tss-05-0.jpg', 'hero_alt': 'House of Brands',
 'eyebrow': 'Guide · Business models',
 'h1': 'Private label vs white label vs custom.', 'h1_plain': 'Private label vs white label vs custom clothing manufacturing',
 'lede': 'Three ways to put your name on clothing, and what you get, own and pay for with each.',
 'about': ['Private label clothing', 'White label clothing'],
 'answer': '<p><strong>White label</strong> means buying a manufacturer’s existing product, the same one others can buy, and adding your label. <strong>Private label</strong> means a product made for your brand only, usually by customising a manufacturer’s base style in your fabric, colours and trims. <strong>Fully custom (cut and sew)</strong> means the garment is developed from your own design and pattern. White label is fastest and cheapest; custom gives the most control and exclusivity.</p>',
 'takeaways': [
   'White label: existing product, your label, fastest, not exclusive.',
   'Private label: customised base style, exclusive to you, moderate development.',
   'Custom cut and sew: your own design and pattern, most control, most development.',
   'Low MOQs make private label realistic for small brands.'],
 'sections': [
  ('Comparison', '''
<div class="tbl"><table><thead><tr><th></th><th>White label</th><th>Private label</th><th>Custom (cut and sew)</th></tr></thead><tbody>
<tr><th>Design</th><td>Manufacturer’s, unchanged</td><td>Manufacturer’s base, customised</td><td>Yours</td></tr>
<tr><th>Exclusive to you</th><td>No</td><td>Yes, your version</td><td>Yes</td></tr>
<tr><th>Development time</th><td>Minimal</td><td>Short: fabric, colour, trims, fit tweaks</td><td>Longest: pattern, proto, fit rounds</td></tr>
<tr><th>MOQ</th><td>Lowest</td><td>Low to medium</td><td>Medium, by category</td></tr>
<tr><th>Best for</th><td>Merch, tests, quick launches</td><td>Growing brands that want exclusivity fast</td><td>Brands with a design team and signature fits</td></tr>
</tbody></table></div>'''),
  ('How The Manufacturing House fits', '''
<p>We do private label and custom. Start from a pattern-ready style in the <a href="lookbook.html">lookbook</a> and change the fabric, colour, print, trims and label, or send your own design and our team builds the tech pack. Orders start from 25 units per style on select designs. <a href="private-label-clothing-manufacturer-india.html">Private label manufacturing</a> · <a href="full-package-cmt-garment-production-india.html">Full-package and CMT</a>.</p>'''),
 ],
 'faqs': [
  ('What is the difference between private label and white label clothing?', 'White label is a generic product any brand can buy and relabel; private label is made exclusively for your brand, usually a customised version of a base style.'),
  ('Is private label clothing good quality?', 'It can be as good as any branded product: quality depends on the fabric, construction and QC you specify, not on the model.'),
  ('Can I own the design in private label?', 'You own your brand, artwork and the customisations you specify; confirm design ownership terms with your manufacturer in writing.'),
 ],
 'related': ['private-label-clothing-manufacturer-india', 'guide-start-a-clothing-brand', 'low-moq-clothing-manufacturer', 'guide-buying-house-vs-manufacturer'],
},
# ---------------------------------------------------------------------------
{
 'slug': 'guide-size-charts-grading', 'type': 'guide', 'published': PUBLISHED,
 'nav': 'Size charts & grading',
 'title': 'Size Charts, Grading and Tolerances for Clothing Brands (US, UK, EU Sizes) | The Manufacturing House',
 'desc': 'How clothing size charts, grade rules and measurement tolerances work, with women’s US/UK/EU size conversion and tips for consistent fit across sizes.',
 'keywords': 'size chart clothing, garment grading, grade rules, measurement tolerance garments, size conversion US UK EU women, points of measure, apparel sizing',
 'hero': 'factory-onsite-2024-14.jpg', 'hero_alt': 'A team member inspecting fabric on the sampling line',
 'eyebrow': 'Guide · Fit and sizing',
 'h1': 'Size charts, grading and tolerances.', 'h1_plain': 'Size charts, grading and tolerances for clothing brands',
 'lede': 'How one well-fitting sample becomes a full size run that fits the same way.',
 'about': ['Garment grading', 'Sizing', 'Fit'],
 'answer': '<p>A <strong>size chart</strong> lists the finished garment measurements for every size. <strong>Grading</strong> scales the base-size pattern up and down using <strong>grade rules</strong> (how much each point of measure changes between sizes). <strong>Tolerances</strong> set how far a measurement may vary in production, often around ±1 cm on body measurements and ±0.5 cm on small details. All three belong in the tech pack.</p>',
 'takeaways': [
   'Fit the base size first; grade only after fit is approved.',
   'Grade rules differ by category, market and customer.',
   'Set tolerances per point of measure; tighter for small or critical points.',
   'Check a size set before bulk.'],
 'sections': [
  ('Women’s size conversion (approximate)', '''
<div class="tbl"><table><thead><tr><th>US</th><th>UK</th><th>EU / FR</th><th>Letter</th></tr></thead><tbody>
<tr><td>0</td><td>4</td><td>32</td><td>XXS</td></tr>
<tr><td>2</td><td>6</td><td>34</td><td>XS</td></tr>
<tr><td>4</td><td>8</td><td>36</td><td>S</td></tr>
<tr><td>6</td><td>10</td><td>38</td><td>M</td></tr>
<tr><td>8</td><td>12</td><td>40</td><td>M / L</td></tr>
<tr><td>10</td><td>14</td><td>42</td><td>L</td></tr>
<tr><td>12</td><td>16</td><td>44</td><td>XL</td></tr>
</tbody></table></div>
<p>Brands differ; define sizes by body and garment measurements, not by labels alone.</p>'''),
  ('Points of measure and tolerances', '''
<div class="tbl"><table><thead><tr><th>Point of measure</th><th>Typical tolerance</th></tr></thead><tbody>
<tr><th>Chest / bust, waist, hip</th><td>±1 to ±1.5 cm</td></tr>
<tr><th>Body length, sleeve length, inseam</th><td>±1 cm</td></tr>
<tr><th>Shoulder, armhole</th><td>±0.5 to ±1 cm</td></tr>
<tr><th>Neck opening, cuff, collar, pocket</th><td>±0.3 to ±0.5 cm</td></tr>
</tbody></table></div>
<p>Typical industry practice; knits often get slightly wider tolerances than wovens. Agree yours in the tech pack. <a href="guide-tech-pack.html">Tech pack guide</a>.</p>'''),
  ('Getting consistent fit', '''
<ul>
<li>Use a fit model or form that matches your customer.</li>
<li>Approve the base-size fit sample before grading. <a href="guide-garment-sample-types.html">Sample types</a>.</li>
<li>Check a size set: smallest, base and largest at minimum.</li>
<li>Measure at final inspection against the chart. <a href="guide-garment-quality-inspection-aql.html">QC and AQL</a>.</li>
</ul>'''),
 ],
 'faqs': [
  ('What is grading in garment manufacturing?', 'Scaling the approved base-size pattern up and down to create the other sizes using grade rules.'),
  ('What is a normal measurement tolerance for clothing?', 'Often about ±1 cm on main body measurements and ±0.3–0.5 cm on small details such as collars and cuffs, agreed in the tech pack.'),
  ('Can you match our existing size chart?', 'Yes. Send your size chart or a reference garment and we grade to it, with a size set before bulk.'),
 ],
 'related': ['guide-tech-pack', 'guide-garment-sample-types', 'garment-sampling-tech-pack-development', 'dress-manufacturer-india'],
},
]

# ---------------------------------------------------------------------------
BASE = [
    ('Manufacturer', 'The Manufacturing House by Lal10, Noida, India'),
    ('Minimum order', 'From 25 units per style on select designs'),
    ('Lead time', 'Samples ~15 days; bulk ~25 days after sample approval'),
    ('Delivery', 'FOB or landed to the US, UK, EU, Middle East, Japan and more'),
]

PRODUCTS = [
{
 'slug': 'jackets-outerwear-manufacturer-india', 'type': 'product', 'published': PUBLISHED,
 'nav': 'Jackets & outerwear',
 'service_type': 'Jackets and outerwear manufacturing',
 'title': 'Jackets & Outerwear Manufacturer in India: Overshirts, Shackets, Quilted & Denim Jackets | The Manufacturing House',
 'desc': 'Jacket and light outerwear manufacturer in India: overshirts, shackets, chore, quilted, denim and utility jackets and waistcoats, for brands, low MOQ.',
 'keywords': 'jacket manufacturer India, outerwear manufacturer India, overshirt manufacturer, shacket manufacturer, quilted jacket manufacturer India, denim jacket manufacturer, private label jackets',
 'hero': 'lb_s13_0.jpg', 'hero_alt': 'Outerwear Focused edit, menswear',
 'eyebrow': 'Product · Outerwear',
 'h1': 'Jackets and outerwear manufacturer in India.', 'h1_plain': 'Jackets and outerwear manufacturer in India',
 'lede': 'Overshirts, shackets, chore, quilted, denim and utility jackets: the layering pieces that carry a collection.',
 'answer': '<p>The Manufacturing House makes <strong>jackets and light outerwear in India</strong>: overshirts, shackets, chore and utility jackets, quilted jackets, denim jackets and waistcoats, for menswear and womenswear, in twill, canvas, denim, corduroy, linen and quilted fabrics. See the Outerwear Focused and Jackets edits in the lookbook. MOQ from 25 units per style on select designs.</p>',
 'facts': BASE + [('Styles', 'Overshirts, shackets, chore and utility jackets, quilted jackets, denim jackets, waistcoats'),
                  ('Fabrics', 'Twill, canvas, denim, corduroy, linen, quilted cotton')],
 'offers': ['Overshirt and shacket manufacturing', 'Utility and chore jacket manufacturing', 'Quilted jacket manufacturing', 'Denim jacket manufacturing'],
 'sections': [
  ('What we make', '''
<ul>
<li><strong>Menswear:</strong> overshirts, shackets, chore and utility jackets. See the Outerwear Focused and Utility &amp; Volume edits in the <a href="lookbook.html">lookbook</a>.</li>
<li><strong>Womenswear:</strong> cropped and boxy jackets, quilted jackets, waistcoats, co-ord jackets. See the Jackets edit.</li>
<li><strong>Denim:</strong> trucker and overshirt styles. <a href="denim-manufacturer-india.html">Denim manufacturing</a>.</li>
</ul>
<p>For technical waterproof, down-filled or seam-sealed outerwear, tell us the spec first so we can confirm the right factory.</p>'''),
  ('Construction and trims', '''
<p>Jackets have more parts than any other category: linings, interlinings, quilting, zips, snaps, shanks, drawcords and pockets. Every trim is approved before bulk, and construction details go in the tech pack. <a href="guide-tech-pack.html">Tech pack guide</a>.</p>'''),
 ],
 'faqs': [
  ('What is the MOQ for jackets?', 'From 25 units per style on select designs; lined or quilted styles may need more depending on fabric.'),
  ('Do you make quilted jackets?', 'Yes, quilted cotton jackets and waistcoats. For technical down or waterproof jackets, send your spec first.'),
 ],
 'related': ['denim-manufacturer-india', 'shirt-manufacturer-india', 'trousers-bottoms-manufacturer-india', 'private-label-clothing-manufacturer-india'],
},
{
 'slug': 'denim-manufacturer-india', 'type': 'product', 'published': PUBLISHED,
 'nav': 'Denim',
 'service_type': 'Denim garment manufacturing',
 'title': 'Denim Manufacturer in India: Jeans, Denim Jackets, Shirts, Skirts & Washes | The Manufacturing House',
 'desc': 'Denim garment manufacturer in India for brands: jeans, jackets, shirts, skirts and shorts, with mill-direct denim and washes from rinse to stone and enzyme.',
 'keywords': 'denim manufacturer India, jeans manufacturer India, denim jacket manufacturer, denim shirt manufacturer, private label jeans, denim washing India',
 'hero': 'lb_s02_0.jpg', 'hero_alt': 'Denim & Detail edit, menswear',
 'eyebrow': 'Product · Denim',
 'h1': 'Denim manufacturer in India.', 'h1_plain': 'Denim manufacturer in India',
 'lede': 'Jeans, jackets, shirts, skirts and shorts in mill-direct denim, washed and finished to your standard.',
 'answer': '<p>The Manufacturing House makes <strong>denim garments in India</strong> for brands: jeans, denim jackets, shirts, overshirts, skirts and shorts, using denim sourced mill-direct and washes from rinse to stone and enzyme. See the Denim &amp; Detail edit in the lookbook. MOQ from 25 units per style on select designs; samples in about 15 days.</p>',
 'facts': BASE + [('Styles', 'Jeans, jackets, shirts, overshirts, skirts, shorts'),
                  ('Finishes', 'Rinse, stone, enzyme and garment washes; distressing to spec')],
 'offers': ['Jeans manufacturing', 'Denim jacket manufacturing', 'Denim shirt manufacturing', 'Denim washing and finishing'],
 'sections': [
  ('Denim, step by step', '''
<ol>
<li><strong>Fabric:</strong> choose weight (often given in oz per square yard), stretch, colour and shrinkage from mill options.</li>
<li><strong>Fit:</strong> waist, hip, rise, thigh, knee and leg opening approved at fit sample. <a href="guide-size-charts-grading.html">Grading and tolerances</a>.</li>
<li><strong>Wash standard:</strong> approve a wash sample; shade varies by lot, so agree a shade band.</li>
<li><strong>Trims:</strong> rivets, buttons, zips, patches and labels.</li>
<li><strong>QC:</strong> measurements after washing, shade and finish against the standard. <a href="guide-garment-quality-inspection-aql.html">QC and AQL</a>.</li>
</ol>'''),
  ('Why India for denim', '''
<p>India grows cotton and has large denim mills, especially around Ahmedabad and Bengaluru, so fabric sits close to the factory. <a href="guide-garment-manufacturing-hubs-india.html">India’s garment hubs</a>.</p>'''),
 ],
 'faqs': [
  ('Do you manufacture jeans?', 'Yes: jeans and other denim styles, with fit, wash and trims approved in sampling before bulk.'),
  ('What is the MOQ for denim?', 'From 25 units per style on select designs; custom washes and special fabrics may need more.'),
  ('Can you match a wash from a reference?', 'Yes. Send the reference garment; we sample the wash and agree a shade band before bulk.'),
 ],
 'related': ['jackets-outerwear-manufacturer-india', 'trousers-bottoms-manufacturer-india', 'guide-fabric-types-gsm', 'low-moq-clothing-manufacturer'],
},
]

TERMS_MORE = [
    ('DTG (Direct to Garment)', 'Inkjet printing straight onto a finished garment; suits small runs and full-colour art. See <a href="guide-garment-printing-methods.html">printing methods</a>.'),
    ('DTF (Direct to Film)', 'Printing artwork onto film, then heat-transferring it to the garment; works on many fabrics.'),
    ('Grade rule', 'The amount each measurement changes between one size and the next. See <a href="guide-size-charts-grading.html">size charts and grading</a>.'),
    ('Point of measure (POM)', 'A defined place on a garment where a measurement is taken, such as chest one inch below the armhole.'),
    ('Rotary screen printing', 'Printing fabric with cylindrical screens for long, economical runs of all-over prints.'),
    ('Salesman sample (SMS)', 'Samples made to show and sell a collection to buyers before production. See <a href="guide-garment-sample-types.html">sample types</a>.'),
    ('Shade band', 'A set of approved fabric or wash shades that bulk production may fall within.'),
    ('Sublimation', 'Printing with dyes that turn to gas and bond with polyester; gives all-over colour on light polyester only.'),
    ('TOP sample (Top of Production)', 'A sample pulled from the first garments off the bulk line to confirm they match the PP sample.'),
    ('White label', 'An existing generic product sold to several brands, each adding its own label. See <a href="guide-private-label-vs-white-label.html">private vs white label</a>.'),
    ('Zardozi', 'Hand embroidery with metallic threads, often with beads and sequins. See <a href="guide-garment-embroidery-types.html">embroidery types</a>.'),
    ('Aari embroidery', 'Hand chain-stitch embroidery worked with a hooked needle on a frame.'),
    ('RN number', 'A Registered Identification Number issued by the US FTC that can identify the company on a US clothing label.'),
]
