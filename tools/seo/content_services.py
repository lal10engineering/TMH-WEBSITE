"""Service landing pages. Every company fact here must match the live site
(180+ factories, MOQ from 25 units on select designs, ~15-day samples,
~25-day bulk, BSCI / WRAP / GOTS / OEKO-TEX / Sedex, Fair Trade, Noida HQ)."""

COMMON_FACTS = [
    ('Factory network', '180+ certified MSME garment factories across India, run as one operation'),
    ('Minimum order', 'From 25 units per style on select designs; standard runs by category'),
    ('Sampling', 'About 15 days'),
    ('Bulk production', 'About 25 days after sample approval'),
    ('Certifications in the network', 'amfori BSCI, WRAP, GOTS, OEKO-TEX® Standard 100, Sedex SMETA; Lal10 is Fair Trade certified'),
    ('Shipping', 'FOB or landed to the US, UK, EU, Middle East, Japan, India and more'),
]

PAGES = [
# ---------------------------------------------------------------------------
{
 'slug': 'private-label-clothing-manufacturer-india', 'type': 'service',
 'nav': 'Private label clothing manufacturer',
 'service_type': 'Private label clothing manufacturing',
 'title': 'Private Label Clothing Manufacturer in India | Low MOQ, 15-Day Samples | The Manufacturing House',
 'desc': 'Private label clothing manufacturer in India for fashion brands: your label, fabric, fit and trims. 180+ certified factories, MOQ from 25 units, samples in 15 days.',
 'keywords': 'private label clothing manufacturer India, private label apparel manufacturer, white label clothing manufacturer, custom clothing manufacturer India, clothing manufacturer for brands',
 'hero': 'factory-onsite-2024-18.jpg', 'hero_alt': 'Finished check shirts being inspected on the final checking table',
 'eyebrow': 'Private label clothing · India',
 'h1': 'Private label clothing manufacturer in India.', 'h1_plain': 'Private label clothing manufacturer in India',
 'lede': 'Your brand on the label, your fabric, fit and trims, made in certified Indian factories and shipped to your warehouse. Start from our lookbook or your own tech pack.',
 'answer': '<p>The Manufacturing House (by Lal10, Noida) is a <strong>private label clothing manufacturer in India</strong> that designs, samples and produces garments under your brand name. It runs 180+ certified MSME factories as one operation, starts from 25 units per style on select designs, delivers samples in about 15 days and bulk in about 25 days, and ships FOB or landed worldwide.</p>',
 'facts': COMMON_FACTS + [('Labels & packaging', 'Your woven labels, care labels, hang tags, barcodes and polybags, to your spec')],
 'offers': ['Private label design from the lookbook', 'Tech pack development', 'Sampling', 'Bulk production', 'Labelling and packaging', 'FOB and landed shipping'],
 'sections': [
  ('What private label manufacturing means here', '''
<p>Private label manufacturing means we make the garment and you own the brand. Everything that reaches your customer carries your name: the woven neck label, the care label, the hang tag, the barcode sticker and the polybag. Designs, tech packs and patterns developed exclusively for you are yours; set out the IP terms in your supply agreement.</p>
<p>There are two ways in:</p>
<ul>
<li><strong>Customise a style from our <a href="lookbook.html">lookbook</a>.</strong> Our designers keep a running collection of menswear, womenswear, kidswear and sportswear that is already pattern-made and costed. You change the fabric, print, colour, fit or trims and add your label. This is the fastest route to a first drop.</li>
<li><strong>Bring your own design.</strong> A finished tech pack, a reference garment, a sketch or just a target price. Our in-house designers turn it into CADs, a tech pack and a bill of materials, with fit and grading done in-house.</li>
</ul>'''),
  ('How a private label order runs', '''
<ol>
<li><strong>Brief (day 0).</strong> Category, quantity, destination, target cost and delivery window. One merchandiser owns your order from here and sends a costed quote and timeline.</li>
<li><strong>Design and tech pack.</strong> CADs, tech pack, BOM, fit and grading, with fabric and trim options shortlisted.</li>
<li><strong>Sample in about 15 days.</strong> Proto, fit and size-set samples from our sampling atelier, plus embroidery and print strike-offs.</li>
<li><strong>Fabric and trims.</strong> Bought mill-direct, with the yarn and fabric trail kept visible.</li>
<li><strong>Bulk in about 25 days.</strong> Marker-planned cutting, then sewing in the factory in our network best matched to your category, volume and price point.</li>
<li><strong>Quality.</strong> Inline checks on the line and a final inspection, with measurement checks against your spec and a QC report before shipment.</li>
<li><strong>Label, pack and ship.</strong> Ticketed and packed to your spec, then shipped FOB or landed to your DC or marketplace warehouse.</li>
</ol>
<p>The full stage-by-stage journey is on the <a href="manufacturing.html">manufacturing page</a>.</p>'''),
  ('What we can put your label on', '''
<div class="cards">
<div class="card"><h3><a href="shirt-manufacturer-india.html">Shirts</a></h3><p>Button-ups, camp collars, oxfords, checks and prints for menswear and womenswear.</p></div>
<div class="card"><h3><a href="dress-manufacturer-india.html">Dresses &amp; tops</a></h3><p>Maxi, midi and mini dresses, blouses and co-ords in cotton, viscose, rayon and georgette.</p></div>
<div class="card"><h3><a href="t-shirt-knitwear-manufacturer-india.html">Tees &amp; knits</a></h3><p>T-shirts, polos, sweatshirts and knit tops in cotton and blends.</p></div>
<div class="card"><h3><a href="kidswear-manufacturer-india.html">Kidswear</a></h3><p>Sets, co-ords, tees and embroidered summer pieces.</p></div>
<div class="card"><h3><a href="sportswear-jersey-manufacturer-india.html">Sportswear</a></h3><p>Sublimated jerseys, baseball and athleisure pieces.</p></div>
<div class="card"><h3><a href="sleepwear-loungewear-manufacturer-india.html">Sleepwear</a></h3><p>Pyjama sets, night shirts and loungewear.</p></div>
</div>'''),
  ('Private label vs white label', '''
<div class="tbl"><table><thead><tr><th>Question</th><th>Private label (custom)</th><th>White label (ready style)</th></tr></thead><tbody>
<tr><th>Who designs it?</th><td>You, or our designers to your brief</td><td>Our design team; you choose from the lookbook</td></tr>
<tr><th>What can change?</th><td>Everything: pattern, fit, fabric, trims, print</td><td>Fabric, colour, print, trims and label</td></tr>
<tr><th>Is it exclusive?</th><td>Yes, the design is yours</td><td>Your fabric and print versions are yours</td></tr>
<tr><th>Speed to first sample</th><td>About 15 days after the tech pack is signed off</td><td>Usually faster, as the pattern already exists</td></tr>
<tr><th>Best for</th><td>Established brands with a set look</td><td>New labels, test drops and fast replenishment</td></tr>
</tbody></table></div>
<p>Many brands mix both: a few hero styles designed from scratch, filled out with customised lookbook styles. <a href="guide-buying-house-vs-manufacturer.html">Read how that compares with a buying house</a>.</p>'''),
  ('Why brands choose The Manufacturing House', '''
<ul>
<li><strong>One partner, every stage.</strong> Design, fabric, cut-make-trim, embroidery, quality and freight inside one house, with one merchandiser, one PO and one invoice.</li>
<li><strong>Capacity that flexes.</strong> Our FOCO network of 180+ certified MSME factories means a 25-piece test and a multi-thousand-unit replenishment can both be placed.</li>
<li><strong>Compliance on file.</strong> Factories are certified or audited to amfori BSCI, WRAP, GOTS, OEKO-TEX® Standard 100 and Sedex SMETA, and each order is matched to units holding the certificates your brand needs.</li>
<li><strong>Proven with global brands.</strong> 45+ brands including Primark, Pepe Jeans, Myntra, The Souled Store, Leota, Wildfang and Zohar Ariel.</li>
<li><strong>Indian craft at scale.</strong> Handloom, block print and hand embroidery from 17+ craft techniques. See <a href="handloom-block-print-embroidery-clothing-india.html">craft clothing</a>.</li>
</ul>'''),
 ],
 'faqs': [
  ('What is the minimum order for private label clothing?', 'From 25 units per style on select designs. Standard runs depend on the category, fabric and trims; a merchandiser confirms MOQ and costing within one working day of your brief.'),
  ('Can I use my own labels and packaging?', 'Yes. We apply your woven labels, care labels, hang tags, barcodes and polybags to your spec, or source them for you in India.'),
  ('Do I need a tech pack to start?', 'No. A reference garment, a sketch or a target price is enough. Our designers create the CADs, tech pack and bill of materials, with fit and grading done in-house.'),
  ('Who owns the designs?', 'Designs, patterns and tech packs developed exclusively for your label are yours. Lookbook styles are shared designs, but the fabric, print and trim versions you develop are yours. Put the IP terms in your supply agreement.'),
  ('How long does private label clothing take from brief to delivery?', 'Samples take about 15 days and bulk about 25 days after sample approval, plus transit. With TheFashionOS trend-to-production platform, concept to shelf can be around 35 days.'),
 ],
 'related': ['low-moq-clothing-manufacturer', 'garment-sampling-tech-pack-development', 'guide-how-to-manufacture-clothing-in-india', 'guide-tech-pack'],
},
# ---------------------------------------------------------------------------
{
 'slug': 'low-moq-clothing-manufacturer', 'type': 'service',
 'nav': 'Low MOQ clothing manufacturer',
 'service_type': 'Low minimum order clothing manufacturing',
 'title': 'Low MOQ Clothing Manufacturer in India: From 25 Units per Style | The Manufacturing House',
 'desc': 'Low MOQ clothing manufacturer for startups and small brands: from 25 units per style on select designs, 15-day samples, certified Indian factories, global shipping.',
 'keywords': 'low MOQ clothing manufacturer, small batch clothing manufacturer, clothing manufacturer for startups, low minimum order garment factory India, small quantity clothing manufacturer',
 'hero': 'factory-onsite-2024-07.jpg', 'hero_alt': 'Visiting brand team reviewing first samples in the sampling unit',
 'eyebrow': 'Low MOQ · Startups & small brands',
 'h1': 'Low MOQ clothing manufacturing, from 25 units.', 'h1_plain': 'Low MOQ clothing manufacturer in India',
 'lede': 'Test a style before you commit to a container. Small runs, the same certified factories and QC as our largest orders, and one merchandiser who answers your messages.',
 'answer': '<p>The Manufacturing House produces clothing <strong>from 25 units per style on select designs</strong>, which makes it a low MOQ manufacturer suited to startups, D2C labels and brands testing new styles. Samples take about 15 days and bulk about 25 days, in certified Indian factories, shipped FOB or landed.</p>',
 'facts': COMMON_FACTS,
 'offers': ['Small-batch production from 25 units per style', 'Mixed-style and mixed-size runs', 'Test drops', 'Reorders on approved specs'],
 'sections': [
  ('Why our minimums can start so low', '''
<p>Most factories set high minimums because a production line has to be set up, fabric has to be bought by the roll and the cutting table has a fixed cost per lay. We lower that barrier in three ways:</p>
<ul>
<li><strong>A network, not one floor.</strong> Our FOCO model spreads work across 180+ certified MSME factories, so small runs go to units set up for short, flexible lines instead of being squeezed into a mass-production line.</li>
<li><strong>Pattern-ready styles.</strong> Styles from our <a href="lookbook.html">lookbook</a> are already pattern-made and costed, so there is less development cost to spread over a small quantity.</li>
<li><strong>Shared fabric buying.</strong> Where your design allows, we use fabrics and trims we already buy mill-direct, instead of forcing a full mill minimum on a single style.</li>
</ul>
<p>That is how we helped <strong>Leota</strong>, a US women’s clothing brand: a minimum of 25 on select designs let them test the market and adjust inventory, with mixed packaging that cut their costs.</p>'''),
  ('What affects the minimum for your style', '''
<div class="tbl"><table><thead><tr><th>Factor</th><th>Lowers the MOQ</th><th>Raises the MOQ</th></tr></thead><tbody>
<tr><th>Fabric</th><td>Stock fabrics, solids, existing prints</td><td>Custom-dyed colours, custom prints, yarn-dyed checks woven to order</td></tr>
<tr><th>Trims</th><td>Standard buttons, zips, stock labels</td><td>Custom-moulded buttons, engraved hardware, special tapes</td></tr>
<tr><th>Embellishment</th><td>Screen print, simple embroidery</td><td>Multi-colour all-over embroidery, hand techniques needing a full set-up</td></tr>
<tr><th>Size ratio</th><td>Standard size curves</td><td>Very wide size ranges at tiny quantities per size</td></tr>
<tr><th>Colourways</th><td>One or two colourways</td><td>Many colourways split across small totals</td></tr>
</tbody></table></div>
<p>Send your tech pack or a reference and a merchandiser will confirm the real MOQ for that style within one working day. Read our <a href="guide-garment-moq.html">guide to garment MOQs</a> for more detail.</p>'''),
  ('Low MOQ does not mean lower standards', '''
<p>A 25-piece order goes through the same steps as a large one: sample approval, inline quality checks, measurement checks against your spec, a final inspection and a QC report before shipment. Factories are certified or audited to amfori BSCI, WRAP, GOTS, OEKO-TEX® Standard 100 and Sedex SMETA, so you can show retailers and marketplaces a compliant supply chain from your first drop.</p>'''),
  ('How small brands usually grow with us', '''
<ol>
<li><strong>Test drop.</strong> Three to ten styles at small quantities, often customised from the lookbook.</li>
<li><strong>Read the sell-through.</strong> Reorder what sells; drop what doesn’t.</li>
<li><strong>Reorder on approved specs.</strong> Repeat styles move faster because the pattern, fabric and QC standards are already signed off.</li>
<li><strong>Scale.</strong> As volumes grow, the same merchandiser moves your styles to larger lines in the network, so you never have to switch suppliers.</li>
</ol>'''),
 ],
 'faqs': [
  ('What is the lowest MOQ you accept?', 'From 25 units per style on select designs. The exact minimum depends on fabric, trims, embellishment and colourways, and is confirmed with your costing.'),
  ('Is the price per piece higher for small orders?', 'Usually yes. Set-up, cutting and fabric minimums are spread over fewer pieces, so unit cost falls as quantity rises. Your quote shows the price at different quantities so you can choose.'),
  ('Can I mix sizes and colours within the minimum?', 'Often yes, within reason. Tell us your size ratio and colourways and the merchandiser will confirm what works within the MOQ for that style.'),
  ('Do you work with first-time founders?', 'Yes. Many of the brands we make for started small. We can start from a sketch or a reference garment and help with the tech pack, fabric choice and costing.'),
 ],
 'related': ['private-label-clothing-manufacturer-india', 'guide-garment-moq', 'guide-how-to-manufacture-clothing-in-india', 'garment-sampling-tech-pack-development'],
},
# ---------------------------------------------------------------------------
{
 'slug': 'apparel-buying-house-india', 'type': 'service',
 'nav': 'Apparel buying house in India',
 'service_type': 'Apparel buying house and sourcing agent services',
 'title': 'Apparel Buying House in India | Sourcing Agent + Manufacturer | The Manufacturing House',
 'desc': 'A buying house in India that also manufactures: sourcing, costing, sampling, follow-up and QC across 180+ certified factories, with one PO and one invoice.',
 'keywords': 'buying house India, apparel buying house India, garment sourcing agent India, clothing sourcing company India, buying agent Noida Delhi NCR',
 'hero': 'factory-onsite-2024-03.jpg', 'hero_alt': 'A brand team reviewing a sample jacket during a brief',
 'eyebrow': 'Buying house · Sourcing agent · India',
 'h1': 'A buying house in India that also runs the factories.', 'h1_plain': 'Apparel buying house in India',
 'lede': 'Sourcing, negotiation, production follow-up and quality inspection, like any good buying house, plus in-house design, sampling and production across 180+ certified factories.',
 'answer': '<p>The Manufacturing House is an <strong>apparel buying house in India</strong> (Noida, Delhi NCR) that also manufactures. Like a buying house it sources, costs, follows up production and inspects quality for overseas brands; unlike most, it also designs, samples and runs production through 180+ certified factories, with one PO and one invoice.</p>',
 'facts': COMMON_FACTS + [('Location', 'Head office in Noida, Uttar Pradesh (Delhi NCR); teams in the United States and Japan')],
 'offers': ['Supplier sourcing and factory matching', 'Costing and negotiation', 'Sampling coordination', 'Production follow-up', 'Inline and final quality inspection', 'Shipping and documentation'],
 'sections': [
  ('What a buying house does', '''
<p>A buying house (also called a sourcing agent or buying agent) is a company in the producing country that acts for overseas brands. A traditional buying house:</p>
<ul>
<li>finds and vets factories for each product,</li>
<li>negotiates price and delivery,</li>
<li>follows up sampling and production,</li>
<li>inspects quality before shipment, and</li>
<li>coordinates shipping documents.</li>
</ul>
<p>It usually earns a commission, and the brand still places a separate PO with each factory, so the brand carries the factory relationships, payments and risk.</p>'''),
  ('How we are different', '''
<div class="tbl"><table><thead><tr><th></th><th>Typical buying house</th><th>The Manufacturing House</th></tr></thead><tbody>
<tr><th>Design and tech packs</th><td>Rarely</td><td>In-house designers, CADs, tech packs, fit and grading</td></tr>
<tr><th>Sampling</th><td>Requested from each factory</td><td>Our own sampling atelier, samples in about 15 days</td></tr>
<tr><th>Who you contract with</th><td>Each factory separately</td><td>One house: one PO, one invoice</td></tr>
<tr><th>Accountability for delivery</th><td>The factory</td><td>Us, end to end</td></tr>
<tr><th>Factory pool</th><td>The agent’s contacts</td><td>180+ certified MSME factories in one managed network</td></tr>
<tr><th>Compliance</th><td>Varies by factory</td><td>Orders matched to units holding BSCI, WRAP, GOTS, OEKO-TEX® or SMETA as needed</td></tr>
</tbody></table></div>
<p>We call this the <strong>FOCO model</strong>: independent certified factories run their floors; we run planning, materials, quality and logistics around them. You get the capacity of 180 factories with the accountability of one. <a href="guide-buying-house-vs-manufacturer.html">Read the full comparison</a>.</p>'''),
  ('Products we source and make', '''
<p>Shirts, tops, dresses, knits and tees, bottoms, sleepwear, sportswear jerseys and soft-home, across menswear, womenswear and kidswear, in wovens, knits, yarn-dyes, prints, embroidery and handloom. We have made garments for 45+ brands including Primark, Pepe Jeans, Myntra, The Souled Store, Leota, Wildfang and Zohar Ariel.</p>'''),
  ('Why Noida and Delhi NCR', '''
<p>Our headquarters is in Noida, inside Delhi NCR, one of India’s largest garment-export clusters alongside Tirupur, Bengaluru, Mumbai and Jaipur. NCR is strong in woven womenswear, embroidery and embellishment, and is close to Delhi’s international airport and inland container depots for sea freight. Our network reaches beyond NCR, so knitwear, handloom and craft techniques are made in the clusters that do them best.</p>'''),
 ],
 'faqs': [
  ('Is The Manufacturing House a buying house or a manufacturer?', 'Both. It sources, negotiates, follows up and inspects like a buying house, and also designs, samples and produces through its FOCO network of 180+ certified factories, with one PO and one invoice for the brand.'),
  ('Do you charge a buying commission?', 'You get one FOB or landed price per style on one invoice, covering materials, production and quality control and, for landed orders, freight, instead of a factory price plus a separate agent fee. Your merchandiser can walk you through how the quote is built.'),
  ('Can you inspect goods from a factory I already use?', 'Our focus is orders made in our own network, where we are accountable for quality end to end. Talk to us about your situation and we will tell you honestly whether we can help.'),
  ('Where is your buying office?', 'In Noida, Uttar Pradesh (Delhi NCR), India, with teams in the United States and Japan who work in your time zone.'),
 ],
 'related': ['guide-buying-house-vs-manufacturer', 'private-label-clothing-manufacturer-india', 'guide-how-to-choose-clothing-manufacturer-india', 'clothing-manufacturer-for-us-brands'],
},
# ---------------------------------------------------------------------------
{
 'slug': 'sustainable-clothing-manufacturer-india', 'type': 'service',
 'nav': 'Sustainable & ethical clothing manufacturer',
 'service_type': 'Sustainable and ethical clothing manufacturing',
 'title': 'Sustainable & Ethical Clothing Manufacturer in India | GOTS, OEKO-TEX, Fair Trade | The Manufacturing House',
 'desc': 'Ethical, sustainable clothing manufacturing in India: GOTS organic cotton, OEKO-TEX, BSCI, WRAP and SMETA audited factories, traceable fabric, Fair Trade certified.',
 'keywords': 'sustainable clothing manufacturer India, ethical clothing manufacturer, organic cotton clothing manufacturer, GOTS certified garment manufacturer India, eco friendly clothing manufacturer',
 'hero': 'sustainability-floor.jpg', 'hero_alt': 'A team member at the thread-cutting table on our production floor',
 'eyebrow': 'Sustainable · Ethical · Certified',
 'h1': 'Sustainable and ethical clothing, made in India.', 'h1_plain': 'Sustainable and ethical clothing manufacturer in India',
 'lede': 'Organic and natural fibres, traceable fabric, less waste on the cutting table and factories audited to the standards your retailer asks for.',
 'answer': '<p>The Manufacturing House is a <strong>sustainable and ethical clothing manufacturer in India</strong>. Its 180+ factory network is certified or audited to amfori BSCI, WRAP, GOTS, OEKO-TEX® Standard 100 and Sedex SMETA, Lal10 itself is Fair Trade certified, and production supports 40,000+ livelihoods across garment and craft clusters.</p>',
 'facts': [
  ('Social compliance', 'amfori BSCI, WRAP, Sedex SMETA audited factories'),
  ('Materials', 'GOTS organic textiles; OEKO-TEX® Standard 100 tested for harmful substances'),
  ('Company certification', 'Lal10 is Fair Trade certified'),
  ('Fibres', 'Organic cotton, natural fibres, traceable yarns and handloom fabrics'),
  ('Waste', 'Marker-planned cutting and small, flexible runs'),
  ('Livelihoods', '40,000+ across garment and craft clusters'),
 ],
 'offers': ['GOTS organic cotton garments', 'OEKO-TEX tested garments', 'Handloom and natural fibre clothing', 'Audited social compliance'],
 'sections': [
  ('What “sustainable” means in our production', '''
<p>Sustainability claims are only useful if your audit team can check them. Ours rest on four things you can verify:</p>
<h3>1. Certified materials</h3>
<p>For organic claims we use GOTS-certified supply chains, so the fibre, processing and finishing are covered and transaction certificates can follow your shipment. For chemical safety we use fabrics and trims tested to OEKO-TEX® Standard 100.</p>
<h3>2. Audited factories</h3>
<p>Every factory in the network is certified or audited to the social standards global retailers ask for: amfori BSCI, WRAP and Sedex SMETA. We match each order to units that hold the certificates your brand requires.</p>
<h3>3. Less waste</h3>
<p>Cutting is planned to marker for every size and colourway to minimise fabric waste, and small, flexible runs (from 25 units per style on select designs) mean you make closer to what you will sell, instead of overproducing to meet a minimum.</p>
<h3>4. Fair work</h3>
<p>Lal10 is Fair Trade certified and began in 2017 by connecting India’s artisan clusters with global buyers. Today the network supports 40,000+ livelihoods with fair wages and safe workplaces.</p>'''),
  ('Sustainable fabrics we work with', '''
<ul>
<li><strong>Organic cotton</strong> (GOTS) in poplin, cambric, voile, twill, jersey and fleece</li>
<li><strong>Handloom cotton</strong> and natural-dyed fabrics from India’s craft clusters</li>
<li><strong>Linen and cotton-linen blends</strong></li>
<li><strong>Traceable yarns</strong> with the trail kept visible from mill to garment</li>
<li><strong>Low-impact prints</strong> including traditional hand block printing such as Bagru, Dabu and Ajrakh</li>
</ul>
<p>Fabric choice changes cost, lead time and MOQ. Tell us your target and we will shortlist options. See also <a href="handloom-block-print-embroidery-clothing-india.html">handloom and craft clothing</a>.</p>'''),
  ('Compliance documents you can expect', '''
<div class="tbl"><table><thead><tr><th>Standard</th><th>What it covers</th><th>What you receive</th></tr></thead><tbody>
<tr><th>GOTS</th><td>Organic fibre content plus environmental and social criteria through processing</td><td>Factory scope certificate; transaction certificate for certified goods</td></tr>
<tr><th>OEKO-TEX® Standard 100</th><td>Testing for harmful substances in textiles and trims</td><td>Certificate covering the relevant materials</td></tr>
<tr><th>amfori BSCI</th><td>Social compliance audit of working conditions</td><td>Audit rating and report access</td></tr>
<tr><th>WRAP</th><td>Lawful, humane and ethical production</td><td>Factory certificate</td></tr>
<tr><th>Sedex SMETA</th><td>Ethical trade audit (labour, health and safety, environment, business ethics)</td><td>Audit shared via Sedex</td></tr>
</tbody></table></div>
<p>Read <a href="guide-garment-certifications.html">garment certifications explained</a> for what each standard does and doesn’t prove.</p>'''),
 ],
 'faqs': [
  ('Are your factories GOTS certified?', 'Factories in the network are certified or audited to GOTS, OEKO-TEX® Standard 100, amfori BSCI, WRAP and Sedex SMETA. Each order is matched to units holding the certificates your brand needs; tell us which you require when you send your brief.'),
  ('Can you make organic cotton clothing at low MOQ?', 'Often, yes, especially on stock organic fabrics. Custom-dyed organic colours usually need a higher fabric minimum. A merchandiser will confirm the MOQ with your costing.'),
  ('Is Lal10 Fair Trade certified?', 'Yes. Lal10, the company that runs The Manufacturing House, is Fair Trade certified.'),
  ('How do you reduce fabric waste?', 'Lays are spread and cut to marker for every size and colourway, and small, flexible runs let brands produce closer to real demand instead of overproducing to meet a high minimum.'),
 ],
 'related': ['guide-garment-certifications', 'handloom-block-print-embroidery-clothing-india', 'clothing-manufacturer-for-european-brands', 'private-label-clothing-manufacturer-india'],
},
# ---------------------------------------------------------------------------
{
 'slug': 'garment-sampling-tech-pack-development', 'type': 'service',
 'nav': 'Garment sampling & tech packs',
 'service_type': 'Garment sampling and tech pack development',
 'title': 'Garment Sampling & Tech Pack Development in India | Samples in 15 Days | The Manufacturing House',
 'desc': 'Tech packs, CADs, patterns, fit and grading, and proto, fit and size-set samples in about 15 days from our in-house sampling atelier in India.',
 'keywords': 'garment sampling India, clothing sample maker India, tech pack development, apparel pattern making India, proto sample, fit sample, size set sample',
 'hero': 'p_atelier.jpg', 'hero_alt': 'Sampling atelier',
 'eyebrow': 'Design · Tech packs · Sampling',
 'h1': 'Tech packs and samples, in about 15 days.', 'h1_plain': 'Garment sampling and tech pack development in India',
 'lede': 'In-house designers and a sampling atelier turn a sketch, a reference garment or a target price into a production-ready tech pack and a sample in your hand.',
 'answer': '<p>The Manufacturing House develops <strong>tech packs and garment samples in India in about 15 days</strong>. In-house designers produce CADs, tech packs and bills of materials with fit and grading, and the sampling atelier makes proto, fit and size-set samples plus embroidery and print strike-offs, before bulk production starts.</p>',
 'facts': [
  ('Sample lead time', 'About 15 days'),
  ('Sample types', 'Proto, fit, size-set, pre-production; embroidery and print strike-offs'),
  ('Design deliverables', 'CADs, tech packs, bills of materials (BOMs), fit and grading'),
  ('Starting points', 'Tech pack, reference garment, sketch or target price'),
  ('Trend input', 'Trend-led line plans from TheFashionOS'),
 ],
 'offers': ['Tech pack creation', 'CAD and pattern making', 'Fit and grading', 'Proto samples', 'Fit samples', 'Size-set samples', 'Print and embroidery strike-offs'],
 'sections': [
  ('From idea to sample', '''
<ol>
<li><strong>Brief.</strong> Send whatever you have: a finished tech pack, a sketch, photos of a reference garment or just a target price and a mood.</li>
<li><strong>Design and tech pack.</strong> Our designers draw the CADs, build the tech pack and bill of materials, and shortlist fabric and trim options. Fit and grading are done in-house.</li>
<li><strong>Proto sample.</strong> The first sample checks the design, construction and fabric.</li>
<li><strong>Fit sample.</strong> Made in your base size; you return fit comments and we turn them around fast.</li>
<li><strong>Size-set sample.</strong> Selected sizes across the grade, to confirm the grading before bulk.</li>
<li><strong>Strike-offs.</strong> Print and embroidery strike-offs approve colour and placement.</li>
<li><strong>Sign-off.</strong> Tech pack and costing are signed off and the order moves into fabric sourcing and bulk, which takes about 25 days.</li>
</ol>'''),
  ('Sample types at a glance', '''
<div class="tbl"><table><thead><tr><th>Sample</th><th>Purpose</th><th>When</th></tr></thead><tbody>
<tr><th>Proto</th><td>Check design, construction and fabric handle</td><td>First round</td></tr>
<tr><th>Fit</th><td>Check fit on a model or form in the base size</td><td>After proto comments</td></tr>
<tr><th>Size-set</th><td>Confirm grading across sizes</td><td>Before bulk</td></tr>
<tr><th>Pre-production (PP)</th><td>Made in bulk fabric and trims; the reference for QC</td><td>Before cutting bulk</td></tr>
<tr><th>Strike-off</th><td>Approve print or embroidery colour and placement</td><td>Alongside fit</td></tr>
<tr><th>Photo / salesman</th><td>For your shoot, line sheet or buyer meetings</td><td>On request</td></tr>
</tbody></table></div>'''),
  ('What makes a good tech pack', '''
<p>A complete tech pack is the single biggest factor in getting the sample right first time. It should include flat sketches front and back, a measurement chart with tolerances, a grade rule, construction and stitch details, a bill of materials with fabric and trim codes, colourways, artwork placements and labelling and packing instructions. <a href="guide-tech-pack.html">Read our tech pack guide</a>, or let our designers build it for you.</p>'''),
 ],
 'faqs': [
  ('How long does a garment sample take?', 'About 15 days from tech pack sign-off for most woven and knit styles. Complex embroidery, custom-dyed fabric or new prints can add time; the merchandiser confirms the date in your timeline.'),
  ('Can you make a tech pack from a reference garment?', 'Yes. Our designers measure and analyse the reference, then produce CADs, a measurement chart, construction details and a bill of materials.'),
  ('Do I have to place a bulk order after sampling?', 'Sampling is the first step toward production. Ask your merchandiser how sampling is charged for your style and how it is treated when you go ahead with bulk.'),
  ('Do you do fit and grading in-house?', 'Yes. Fit and grading are done in-house, and fit comments are turned around fast between fit and size-set rounds.'),
 ],
 'related': ['guide-tech-pack', 'private-label-clothing-manufacturer-india', 'guide-how-to-manufacture-clothing-in-india', 'low-moq-clothing-manufacturer'],
},
# ---------------------------------------------------------------------------
{
 'slug': 'full-package-cmt-garment-production-india', 'type': 'service',
 'nav': 'Full-package & CMT production',
 'service_type': 'Full-package (FOB) and cut-make-trim garment production',
 'title': 'Full-Package & Cut-Make-Trim (CMT) Garment Production in India | The Manufacturing House',
 'desc': 'Full-package (FOB) and cut-make-trim garment production in India: mill-direct fabric, marker-planned cutting, sewing, embroidery, printing, washing, QC and shipping.',
 'keywords': 'full package garment manufacturer India, cut make trim India, CMT garment factory India, FOB garment manufacturer India, bulk clothing production India',
 'hero': 'factory-onsite-2024-10.jpg', 'hero_alt': 'A full production floor, line after line',
 'eyebrow': 'Full-package · CMT · Bulk',
 'h1': 'Full-package and CMT garment production.', 'h1_plain': 'Full-package and cut-make-trim garment production in India',
 'lede': 'Fabric, cutting, sewing, embellishment, finishing, QC and freight, on lines matched to your category, volume and price point.',
 'answer': '<p>The Manufacturing House runs <strong>full-package (FOB) garment production in India</strong>: it buys fabric and trims mill-direct, cuts to marker, sews in the best-matched factory of its 180+ certified network, adds embroidery, printing or washing, inspects inline and at final, and ships FOB or landed. Bulk takes about 25 days after sample approval.</p>',
 'facts': COMMON_FACTS + [('Value-add', 'Embroidery, printing, washing, handloom and 17+ Indian craft techniques')],
 'offers': ['Full-package FOB production', 'Cut-make-trim', 'Embroidery', 'Printing', 'Garment washing', 'Inline and final QC', 'Packing and shipping'],
 'sections': [
  ('Full-package vs CMT', '''
<div class="tbl"><table><thead><tr><th></th><th>Full-package (FOB)</th><th>Cut-make-trim (CMT)</th></tr></thead><tbody>
<tr><th>Who buys fabric and trims</th><td>We do, mill-direct</td><td>The brand supplies them</td></tr>
<tr><th>Price quoted</th><td>One price per piece covering everything to the port (or your door if landed)</td><td>Labour and factory overhead only</td></tr>
<tr><th>Your working capital</th><td>Lower; no fabric to pre-finance</td><td>Higher; you buy and ship materials</td></tr>
<tr><th>Risk of material delays</th><td>Ours</td><td>Yours</td></tr>
<tr><th>Best for</th><td>Most brands, especially those without a sourcing team in India</td><td>Brands with nominated fabric or a strong materials team</td></tr>
</tbody></table></div>
<p>Most brands work with us full-package. We can also work with nominated fabrics or trims where your brand requires it.</p>'''),
  ('Inside a bulk order', '''
<h3>Fabric sourcing</h3>
<p>Wovens, knits, yarn-dyes and prints bought mill-direct, with traceable yarn and fabric and handloom from 17+ craft techniques. You approve the bulk fabric before cutting.</p>
<h3>Cutting</h3>
<p>Every lay is spread and cut to marker for each size and colourway, with marker-planned straight-knife cutting, shade and ply control, and cutting plans that minimise fabric waste. You receive the cut-panel count by size.</p>
<h3>Sewing</h3>
<p>Your order goes to the factory in our network best suited to its category, volume and price, with line progress updates as it runs.</p>
<h3>Quality checks</h3>
<p>Inline and final inspection, measurement checks against your spec, and audits to your compliance standards, with a QC report before shipment and order tracking in the Lal10 for Brands app.</p>
<h3>Pack and ship</h3>
<p>Ticketed, bundled and packed to your spec, with tags, labels and polybags, then shipped FOB or landed to retail DCs and marketplace warehouses, with shipping documents and tracking.</p>'''),
  ('Capacity that flexes with your order book', '''
<p>Because we run 180+ factories as one operation, capacity is not capped by a single building. Large replenishment orders can be split across certified units under one merchandiser, one PO and one QC standard, while small test runs go to lines set up for short, flexible production. That is the “capacity of a conglomerate, speed of a studio” on our home page.</p>'''),
 ],
 'faqs': [
  ('What does full-package garment manufacturing include?', 'Fabric and trim sourcing, cutting, sewing, embellishment, finishing, quality control, packing and delivery to the agreed point (FOB port or, for landed orders, your warehouse), for one price per piece.'),
  ('Do you offer CMT only?', 'Most brands work with us full-package, but we can work with nominated fabrics or trims. Share your requirement and the merchandiser will advise.'),
  ('How long does bulk production take?', 'About 25 days after sample approval, depending on quantity, fabric and embellishment, plus transit time to your destination.'),
  ('How do I track production?', 'Your merchandiser shares line progress updates and a QC report before shipment, and orders can be tracked in the Lal10 for Brands app.'),
 ],
 'related': ['guide-fob-vs-landed-incoterms', 'guide-garment-costing', 'apparel-buying-house-india', 'shirt-manufacturer-india'],
},
]
