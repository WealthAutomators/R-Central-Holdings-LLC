#!/usr/bin/env python3
from pathlib import Path
from textwrap import indent, dedent

def js_str(s):
    return '"' + s.replace('\\', '\\\\').replace('"', '\\"') + '"'

def js_list(items):
    return "[" + ", ".join(js_str(i) for i in items) + "]"

def js_spec(spec):
    inner = ", ".join(f"{js_str(k)}: {js_str(v)}" for k, v in spec.items())
    return f"{{ {inner} }}"

def boolish(v):
    if v is True: return "true"
    if v is False: return "false"
    return "undefined"

products = []

def add(**kwargs):
    images = kwargs["images"]
    products.append(kwargs)

# 5 reused original products (identity kept, copy/images corrected to match assets)
add(
    id="p1", slug="bath-towel-set", name="Hotel Stripe Bath Towel Set",
    category="Personal", categorySlug="personal",
    images=["/products/bath-towel-set-1.jpg"],
    description="A six-piece cotton towel set in crisp white with a gray hotel stripe. Plush, absorbent, and made for everyday bathing rather than display.",
    features=["600 GSM cotton terry", "2 bath, 2 hand, 2 washcloths", "Gray hotel stripe hem", "Machine washable"],
    specifications={"Material": "100% Cotton", "Weight": "600 GSM", "Pieces": "6", "Color": "White / Gray Stripe"},
    price=59.99, salePrice=47.99, rating=4.7, reviews=298, stock=90, badge="Sale", featured=True, bestseller=True,
    sku="RCH-PS-001",
)
add(
    id="p2", slug="yoga-mat", name="Teal Everyday Yoga Mat",
    category="Personal", categorySlug="personal",
    images=["/products/yoga-mat-1.jpg", "/products/yoga-mat-2.jpg"],
    description="A 6mm non-slip yoga mat in a clear teal finish. Extra cushioning for home practice, stretching, and quiet morning movement.",
    features=["6mm cushioning", "Closed-cell non-slip surface", "Lightweight roll-up form", "Includes carry strap"],
    specifications={"Thickness": "6mm", "Dimensions": "72×24 in", "Material": "TPE", "Color": "Teal"},
    price=34.99, rating=4.7, reviews=389, stock=100, featured=True, bestseller=True,
    sku="RCH-PS-002",
)
add(
    id="p3", slug="leather-wallet", name="Slim Leather Bifold Wallet",
    category="Personal", categorySlug="personal",
    images=["/products/leather-wallet-1.jpg", "/products/leather-wallet-2.jpg"],
    description="A compact brown leather bifold with card slots, a bill compartment, and a coin pocket. Cut for a back pocket without bulk.",
    features=["Full-grain leather", "8 card slots", "Interior coin pocket", "Slim bifold profile"],
    specifications={"Material": "Genuine Leather", "Slots": "8 card + coin + bill", "RFID": "Yes", "Color": "Dark Brown"},
    price=29.99, rating=4.5, reviews=156, stock=120, bestseller=True,
    sku="RCH-PS-003",
)
add(
    id="p4", slug="standing-desk-lamp", name="Gooseneck LED Desk Lamp",
    category="Work", categorySlug="work",
    images=["/products/standing-desk-lamp-1.jpg"],
    description="A white gooseneck desk lamp with a focused cone shade. Adjusts easily for evening reading, laptop work, or a bedside table.",
    features=["Flexible gooseneck arm", "Warm-to-cool LED", "Weighted circular base", "Touch dimming"],
    specifications={"Power": "10W LED", "Color Temp": "3000K–6500K", "Finish": "Matte White", "Height": "18 in"},
    price=39.99, rating=4.6, reviews=178, stock=85, featured=True,
    sku="RCH-WK-001",
)

# HOME
add(
    id="p5", slug="dayroom-knit-throw", name="Dayroom Ribbed Knit Throw",
    category="Home", categorySlug="home",
    images=["/products/dayroom-knit-throw-1.jpg"],
    description="A cream ribbed knit throw with a soft, substantial hand. Drape it over a sofa arm or the end of a bed for quiet warmth.",
    features=["Heavy rib knit", "Cream undyed tone", "Generous lap size", "Machine wash cold"],
    specifications={"Material": "Cotton knit", "Size": "50×60 in", "Color": "Cream", "Care": "Machine wash cold"},
    price=68.00, rating=4.8, reviews=142, stock=64, featured=True, bestseller=True,
    sku="RCH-HM-001",
)
add(
    id="p6", slug="brass-table-lamp", name="Brass Stem Table Lamp",
    category="Home", categorySlug="home",
    images=["/products/ceramic-table-lamp-2.jpg"],
    description="A slender brass table lamp with a chevron-patterned drum shade. Warm light for a console, nightstand, or reading chair.",
    features=["Antique brass stem", "Chevron fabric shade", "Standard E26 socket", "In-line switch"],
    specifications={"Finish": "Brass", "Shade": "Ivory chevron", "Height": "22 in", "Bulb": "E26, not included"},
    price=89.00, rating=4.6, reviews=96, stock=40, featured=True,
    sku="RCH-HM-002",
)
add(
    id="p7", slug="tripod-floor-lamp", name="Rust Tripod Floor Lamp",
    category="Home", categorySlug="home",
    images=["/products/tripod-floor-lamp-1.jpg"],
    description="A mid-century tripod floor lamp in a rust powder-coat. The angled cone shade throws a focused pool of light beside a sofa or desk.",
    features=["Tripod steel base", "Adjustable cone shade", "Rust powder-coat", "8-foot cloth cord"],
    specifications={"Finish": "Rust", "Height": "58 in", "Material": "Powder-coated steel", "Bulb": "E26, not included"},
    price=179.00, rating=4.7, reviews=71, stock=28, featured=True, newArrival=True,
    sku="RCH-HM-003",
)
add(
    id="p8", slug="celadon-ceramic-vase", name="Celadon Bud Vase",
    category="Home", categorySlug="home",
    images=["/products/stoneware-floor-vase-1.jpg"],
    description="A small celadon ceramic vase with a pale celadon glaze and a quietly irregular handmade form. Sized for a few stems on a table or shelf.",
    features=["Celadon glaze", "Hand-thrown stoneware", "Narrow neck", "Unglazed foot ring"],
    specifications={"Material": "Stoneware", "Height": "6 in", "Color": "Pale celadon", "Origin": "Studio glazed"},
    price=42.00, rating=4.8, reviews=88, stock=52,
    sku="RCH-HM-004",
)
add(
    id="p9", slug="oak-floating-shelf", name="Oak Floating Shelf",
    category="Home", categorySlug="home",
    images=["/products/oak-floating-shelf-1.jpg"],
    description="A clean oak floating shelf for books, ceramics, and everyday objects. Hidden hardware keeps the line simple on the wall.",
    features=["Solid oak face", "Hidden mounting bar", "18-pound rating", "Natural oil finish"],
    specifications={"Material": "Oak", "Length": "36 in", "Depth": "8 in", "Finish": "Natural oil"},
    price=54.00, rating=4.5, reviews=119, stock=70,
    sku="RCH-HM-005",
)
add(
    id="p10", slug="round-entry-mirror", name="Round Hanging Entry Mirror",
    category="Home", categorySlug="home",
    images=["/products/round-entry-mirror-1.jpg"],
    description="A round black-frame mirror hung from a leather-and-rope loop. Light enough for an entry, dressing corner, or above a console.",
    features=["Thin black metal frame", "Rope hanging loop", "Beveled edge glass", "Ready to hang"],
    specifications={"Diameter": "16 in", "Frame": "Matte black metal", "Hanging": "Rope loop", "Glass": "Beveled"},
    price=64.00, rating=4.6, reviews=134, stock=48, featured=True, bestseller=True,
    sku="RCH-HM-006",
)
add(
    id="p11", slug="walnut-side-table", name="Hardwood Console Table",
    category="Home", categorySlug="home",
    images=["/products/walnut-side-table-1.jpg"],
    description="A slim hardwood console with a rectangular top and quietly traditional joinery. Works as an entry table, sofa console, or bedside surface.",
    features=["Hardwood construction", "Slim rectangular top", "Mortise-and-tenon stretchers", "Oil-rubbed finish"],
    specifications={"Material": "Hardwood", "Dimensions": "36×14×30 in", "Finish": "Oil-rubbed walnut tone", "Weight": "22 lb"},
    price=249.00, rating=4.7, reviews=54, stock=18, featured=True,
    sku="RCH-HM-007",
)
add(
    id="p12", slug="washed-linen-bedding", name="Washed White Bedding Set",
    category="Home", categorySlug="home",
    images=["/products/washed-linen-bedding-1.jpg"],
    description="Crisp white washed bedding with a hotel-smooth drape. The set includes a fitted sheet, flat sheet, and two pillowcases.",
    features=["Washed cotton percale", "Queen set", "Breathable weave", "White throughout"],
    specifications={"Material": "Cotton percale", "Size": "Queen", "Includes": "Fitted, flat, 2 cases", "Color": "White"},
    price=128.00, salePrice=108.00, rating=4.8, reviews=211, stock=36, badge="Sale", featured=True, bestseller=True,
    sku="RCH-HM-008",
)
add(
    id="p13", slug="brass-taper-holders", name="Brass Taper Candle Holders",
    category="Home", categorySlug="home",
    images=["/products/brass-taper-holders-1.jpg"],
    description="A pair of turned brass taper holders with a quiet, sculptural profile. For the dining table or a mantel, with standard tapers.",
    features=["Solid brass", "Standard taper fit", "Weighted base", "Sold as a pair"],
    specifications={"Material": "Brass", "Height": "6 in", "Fit": "7/8 in taper", "Set": "Pair"},
    price=48.00, rating=4.6, reviews=77, stock=60, newArrival=True,
    sku="RCH-HM-009",
)
add(
    id="p14", slug="ceramic-planter", name="Matte Ceramic Planter",
    category="Home", categorySlug="home",
    images=["/products/ceramic-planter-1.jpg"],
    description="A matte ceramic planter with a drainage hole and saucer. Sized for a tabletop plant or a kitchen herb.",
    features=["Matte glaze", "Drainage hole + saucer", "Indoor use", "6-inch opening"],
    specifications={"Material": "Ceramic", "Opening": "6 in", "Color": "Warm gray", "Indoor": "Yes"},
    price=36.00, rating=4.5, reviews=102, stock=80,
    sku="RCH-HM-010",
)
add(
    id="p15", slug="reed-home-diffuser", name="Reed Home Diffuser",
    category="Home", categorySlug="home",
    images=["/products/reed-home-diffuser-1.jpg"],
    description="A glass reed diffuser with a restrained botanical scent. Set it on an entry table or bathroom shelf for a steady, low-key fragrance.",
    features=["Alcohol-free oil", "Rattan reeds", "Lasts 8–10 weeks", "Cedar and bergamot notes"],
    specifications={"Volume": "4 oz", "Scent": "Cedar & bergamot", "Reeds": "8 rattan", "Duration": "8–10 weeks"},
    price=32.00, rating=4.4, reviews=91, stock=75,
    sku="RCH-HM-011",
)
add(
    id="p16", slug="woven-storage-basket", name="Woven Storage Basket",
    category="Home", categorySlug="home",
    images=["/products/woven-storage-basket-1.jpg", "/products/woven-storage-basket-2.jpg"],
    description="A sturdy woven basket for throws, kindling, or laundry overflow. Neutral fiber that sits comfortably in a living room or closet.",
    features=["Natural fiber weave", "Reinforced handles", "Collapsible rim", "Open-top access"],
    specifications={"Material": "Seagrass / rattan", "Size": "16×12×10 in", "Handles": "Integrated", "Color": "Natural"},
    price=44.00, rating=4.6, reviews=163, stock=58, bestseller=True,
    sku="RCH-HM-012",
)
add(
    id="p17", slug="quiet-landscape-print", name="Studio Decorative Print",
    category="Home", categorySlug="home",
    images=["/products/quiet-landscape-print-1.jpg"],
    description="An archival decorative print in an Art Nouveau studio style. A graphic, collected piece for a hallway, study, or dining wall.",
    features=["Archival pigment print", "Heavyweight paper", "Unframed", "11×14 in"],
    specifications={"Size": "11×14 in", "Paper": "Archival 300gsm", "Frame": "Sold separately", "Style": "Art Nouveau studio"},
    price=38.00, rating=4.5, reviews=64, stock=45, newArrival=True,
    sku="RCH-HM-013",
)
add(
    id="p18", slug="glass-bud-vase-set", name="Glass Bud Bottle Set",
    category="Home", categorySlug="home",
    images=["/products/glass-bud-vase-1.jpg"],
    description="A set of four clear glass bottles for single stems. Mix swing-top and open necks along a table or windowsill.",
    features=["Set of four", "Clear recycled glass", "Single-stem scale", "Swing-top and open forms"],
    specifications={"Pieces": "4", "Material": "Clear glass", "Height": "5–8 in", "Use": "Bud stems"},
    price=46.00, rating=4.7, reviews=83, stock=50, newArrival=True,
    sku="RCH-HM-014",
)

# KITCHEN
add(
    id="p19", slug="copper-stovetop-kettle", name="Hammered Copper Kettle",
    category="Kitchen", categorySlug="kitchen",
    images=["/products/electric-kettle-1.jpg"],
    description="A hammered copper stovetop kettle with a gooseneck spout and brass-capped lid. Built for daily tea, not decoration alone.",
    features=["Hammered copper body", "Gooseneck pour", "Swing handle", "Stovetop safe"],
    specifications={"Material": "Copper", "Capacity": "1.5 L", "Handle": "Copper / brass", "Use": "Gas and electric coil"},
    price=78.00, rating=4.7, reviews=129, stock=34, featured=True, bestseller=True,
    sku="RCH-KT-001",
)
add(
    id="p20", slug="celadon-dinner-plates", name="Celadon Fluted Serving Plate",
    category="Kitchen", categorySlug="kitchen",
    images=["/products/stoneware-dinner-plates-1.jpg"],
    description="A celadon-glazed plate with a fluted rim and a quiet floral stamp at the well. Use as a dinner plate or a serving dish.",
    features=["Celadon glaze", "Fluted rim", "Dishwasher safe", "10.5-inch diameter"],
    specifications={"Material": "Stoneware", "Diameter": "10.5 in", "Color": "Celadon green", "Care": "Dishwasher safe"},
    price=28.00, rating=4.8, reviews=74, stock=96, featured=True,
    sku="RCH-KT-002",
)
add(
    id="p21", slug="everyday-ceramic-mug", name="Everyday White Ceramic Mugs",
    category="Kitchen", categorySlug="kitchen",
    images=["/products/everyday-ceramic-mug-1.jpg"],
    description="A pair of simple white ceramic mugs with a comfortable handle and a slightly tapered body. The daily cup, without extra design.",
    features=["Sold as a pair", "12 oz capacity", "Chip-resistant glaze", "Microwave and dishwasher safe"],
    specifications={"Material": "Ceramic", "Capacity": "12 oz", "Set": "2 mugs", "Color": "White"},
    price=24.00, rating=4.6, reviews=248, stock=140, bestseller=True,
    sku="RCH-KT-003",
)
add(
    id="p22", slug="walnut-cutting-board", name="Walnut Serving Board",
    category="Kitchen", categorySlug="kitchen",
    images=["/products/walnut-cutting-board-1.jpg", "/products/walnut-cutting-board-2.jpg"],
    description="A thick walnut serving board for bread, cheese, or a quiet dinner spread. Oil-finished and sized for a kitchen island.",
    features=["Solid walnut", "Juice groove", "Oil finish", "Reversible surface"],
    specifications={"Material": "Walnut", "Size": "18×12 in", "Thickness": "1 in", "Care": "Hand wash, oil monthly"},
    price=58.00, rating=4.7, reviews=167, stock=42, featured=True, bestseller=True,
    sku="RCH-KT-004",
)
add(
    id="p23", slug="cast-iron-skillet", name="10-Inch Cast Iron Skillet",
    category="Kitchen", categorySlug="kitchen",
    images=["/products/cast-iron-skillet-1.jpg"],
    description="A pre-seasoned 10-inch cast iron skillet for weeknight dinners, cornbread, and anything that benefits from a hard sear.",
    features=["Pre-seasoned", "Helper handle", "Oven safe to 500°F", "Made for stovetop and oven"],
    specifications={"Material": "Cast iron", "Diameter": "10 in", "Seasoning": "Vegetable oil", "Oven": "To 500°F"},
    price=42.00, salePrice=36.00, rating=4.9, reviews=412, stock=55, badge="Sale", featured=True, bestseller=True,
    sku="RCH-KT-005",
)
add(
    id="p24", slug="glass-storage-canisters", name="Glass Storage Canisters",
    category="Kitchen", categorySlug="kitchen",
    images=["/products/glass-storage-canisters-1.jpg", "/products/glass-storage-canisters-2.jpg"],
    description="Clear glass canisters with airtight lids for coffee, grains, and pantry staples. A cleaner look than plastic, and easier to scan.",
    features=["Airtight lid", "Clear borosilicate glass", "Set of two sizes", "Dishwasher-safe jars"],
    specifications={"Material": "Glass", "Set": "2 canisters", "Capacities": "34 oz / 54 oz", "Lid": "Airtight"},
    price=36.00, rating=4.5, reviews=133, stock=72,
    sku="RCH-KT-006",
)
add(
    id="p25", slug="pour-over-coffee-set", name="Pour-Over Coffee Set",
    category="Kitchen", categorySlug="kitchen",
    images=["/products/pour-over-coffee-set-1.jpg"],
    description="A ceramic dripper, glass carafe, and double-wall glass for a slower morning brew. Includes a scale-friendly carafe that sits cleanly on the counter.",
    features=["Ceramic dripper", "Glass carafe", "Double-wall serving glass", "Fits #2 filters"],
    specifications={"Includes": "Dripper, carafe, glass", "Carafe": "600 ml", "Dripper": "Ceramic", "Filters": "#2, not included"},
    price=64.00, rating=4.8, reviews=188, stock=47, featured=True, newArrival=True,
    sku="RCH-KT-007",
)
add(
    id="p26", slug="matte-flatware-set", name="Matte Flatware Set",
    category="Kitchen", categorySlug="kitchen",
    images=["/products/matte-flatware-set-1.jpg"],
    description="A five-piece place setting in a matte stainless finish. Quiet enough for everyday, considered enough for guests.",
    features=["18/10 stainless", "Matte finish", "5-piece place setting", "Dishwasher safe"],
    specifications={"Material": "18/10 stainless", "Finish": "Matte", "Pieces": "5 per setting", "Service": "1 place setting"},
    price=32.00, rating=4.6, reviews=95, stock=110,
    sku="RCH-KT-008",
)
add(
    id="p27", slug="stoneware-teapot", name="Black Stoneware Teapot",
    category="Kitchen", categorySlug="kitchen",
    images=["/products/stoneware-teapot-1.jpg"],
    description="A round black stoneware teapot with a russet rim. Holds enough for two cups and pours without dripping.",
    features=["Stoneware body", "Built-in strainer", "24 oz capacity", "Russet rim detail"],
    specifications={"Material": "Stoneware", "Capacity": "24 oz", "Color": "Black / russet", "Strainer": "Integrated"},
    price=48.00, rating=4.7, reviews=81, stock=39,
    sku="RCH-KT-009",
)
add(
    id="p28", slug="stemmed-wine-glasses", name="Stemmed Wine Glasses",
    category="Kitchen", categorySlug="kitchen",
    images=["/products/stemmed-wine-glasses-1.jpg"],
    description="A pair of clear stemmed wine glasses with a classic bowl. Light in the hand, and dishwasher-safe for weeknights as well as weekends.",
    features=["Lead-free crystal", "Sold as a pair", "14 oz bowl", "Dishwasher safe"],
    specifications={"Material": "Lead-free crystal", "Capacity": "14 oz", "Set": "2 glasses", "Stem": "Classic"},
    price=34.00, rating=4.5, reviews=109, stock=88,
    sku="RCH-KT-010",
)
add(
    id="p29", slug="spice-jar-set", name="Glass Spice Jar Set",
    category="Kitchen", categorySlug="kitchen",
    images=["/products/spice-jar-set-1.jpg"],
    description="Twelve glass spice jars with uniform lids and blank labels. Line a drawer or a shallow shelf and finally see what you have.",
    features=["Set of 12", "Airtight lids", "Blank labels included", "Square footprint"],
    specifications={"Jars": "12", "Capacity": "4 oz each", "Material": "Glass", "Labels": "Included"},
    price=29.00, rating=4.4, reviews=156, stock=67,
    sku="RCH-KT-011",
)
add(
    id="p30", slug="milk-glass-shakers", name="Milk Glass Salt & Pepper Set",
    category="Kitchen", categorySlug="kitchen",
    images=["/products/salt-pepper-shakers-1.jpg"],
    description="A pair of milk-glass shakers with pewter lids and classic salt and pepper marks. Small, useful, and easy to live with.",
    features=["Milk glass bodies", "Pewter lids", "Labeled pair", "3-inch height"],
    specifications={"Material": "Milk glass / pewter", "Set": "Salt + pepper", "Height": "3 in", "Fill": "Bottom"},
    price=22.00, rating=4.5, reviews=73, stock=84,
    sku="RCH-KT-012",
)

# EVERYDAY
add(
    id="p31", slug="cable-knit-wool-scarf", name="Cable Knit Wool Scarf",
    category="Everyday", categorySlug="everyday",
    images=["/products/merino-wool-scarf-1.jpg"],
    description="A gray cable-knit wool scarf with generous length for wrapping. The winter layer that actually gets worn.",
    features=["Wool blend knit", "Cable stitch", "70-inch length", "Gray heather"],
    specifications={"Material": "Wool blend", "Length": "70 in", "Color": "Gray heather", "Care": "Hand wash"},
    price=48.00, rating=4.6, reviews=121, stock=61, featured=True,
    sku="RCH-EV-001",
)
add(
    id="p32", slug="compact-umbrella", name="Compact Everyday Umbrella",
    category="Everyday", categorySlug="everyday",
    images=["/products/compact-umbrella-1.jpg"],
    description="A compact umbrella that lives in a bag or the car. Wind-resistant canopy, comfortable grip, and a cover that actually stays on.",
    features=["Wind-resistant ribs", "Auto open", "Fits a tote", "Cover included"],
    specifications={"Canopy": "42 in", "Closed": "11 in", "Frame": "Fiberglass", "Color": "Navy"},
    price=28.00, rating=4.4, reviews=204, stock=95,
    sku="RCH-EV-002",
)
add(
    id="p33", slug="tanned-leather-belt", name="Vegetable-Tanned Leather Belt",
    category="Everyday", categorySlug="everyday",
    images=["/products/tanned-leather-belt-1.jpg"],
    description="A vegetable-tanned leather belt with a simple brass buckle. It will darken with wear, which is the point.",
    features=["Vegetable-tanned leather", "Brass buckle", "1.25-inch width", "Sizes 30–42"],
    specifications={"Material": "Leather", "Width": "1.25 in", "Buckle": "Brass", "Color": "Tan"},
    price=52.00, rating=4.7, reviews=98, stock=50,
    sku="RCH-EV-003",
)
add(
    id="p34", slug="organic-cotton-tee", name="Cotton Knit Tee Set",
    category="Everyday", categorySlug="everyday",
    images=["/products/organic-cotton-tee-1.jpg"],
    description="A five-pack of cotton knit tees in mixed neutrals — gray, navy, rust, sage, and white. The everyday stack, already folded.",
    features=["5-pack", "Cotton knit jersey", "Crew neck", "Mixed neutrals"],
    specifications={"Material": "Cotton", "Pack": "5 tees", "Fit": "Regular", "Colors": "Gray, navy, rust, sage, white"},
    price=68.00, rating=4.5, reviews=176, stock=80, bestseller=True,
    sku="RCH-EV-004",
)
add(
    id="p35", slug="everyday-knit-sweaters", name="Everyday Knit Sweaters",
    category="Everyday", categorySlug="everyday",
    images=["/products/merino-crew-sweater-1.jpg"],
    description="A set of midweight knit sweaters in heather, navy, charcoal, and rust. Layer them through fall and winter without thinking twice.",
    features=["Midweight knit", "Crew neck", "Four colorways", "Machine washable"],
    specifications={"Material": "Cotton / wool blend", "Fit": "Regular", "Colors": "Heather, navy, charcoal, rust", "Care": "Machine wash cold"},
    price=88.00, rating=4.6, reviews=87, stock=44, newArrival=True,
    sku="RCH-EV-005",
)
add(
    id="p36", slug="everyday-court-sneakers", name="Everyday Court Sneakers",
    category="Everyday", categorySlug="everyday",
    images=["/products/everyday-court-sneakers-1.jpg", "/products/everyday-court-sneakers-2.jpg"],
    description="Low court sneakers in a clean leather-and-canvas mix. Built for walking the neighborhood, travel days, and the rest of the week.",
    features=["Cushioned insole", "Rubber cupsole", "Leather overlays", "Unisex sizing"],
    specifications={"Upper": "Leather / canvas", "Sole": "Rubber", "Color": "Off-white / gray", "Sizes": "6–13 US"},
    price=78.00, salePrice=68.00, rating=4.5, reviews=154, stock=62, badge="Sale",
    sku="RCH-EV-006",
)
add(
    id="p37", slug="leather-key-tray", name="Leather Catchall Tray",
    category="Everyday", categorySlug="everyday",
    images=["/products/leather-key-tray-1.jpg"],
    description="A stitched leather tray for keys, a watch, and the day's loose change. Keep one by the door and another on the dresser.",
    features=["Vegetable-tanned leather", "Stitched rim", "7×5 in", "Unlined interior"],
    specifications={"Material": "Leather", "Size": "7×5 in", "Color": "Tan", "Use": "Entry / dresser"},
    price=26.00, rating=4.6, reviews=119, stock=90,
    sku="RCH-EV-007",
)
add(
    id="p38", slug="clear-frame-sunglasses", name="Clear Frame Everyday Sunglasses",
    category="Everyday", categorySlug="everyday",
    images=["/products/clear-frame-sunglasses-1.jpg"],
    description="Clear acetate frames with gray lenses. A simple pair for driving, walking, and keeping on a desk between errands.",
    features=["Clear acetate frames", "Gray lenses", "UV400", "Includes pouch"],
    specifications={"Frame": "Acetate", "Lens": "Gray, UV400", "Style": "Wayfarer", "Fit": "Medium"},
    price=38.00, rating=4.3, reviews=92, stock=74,
    sku="RCH-EV-008",
)

# WORK
add(
    id="p39", slug="hardcover-notebook", name="Kraft Hardcover Notebook",
    category="Work", categorySlug="work",
    images=["/products/hardcover-notebook-1.jpg"],
    description="A kraft-cover notebook with blank cream pages. Lies open flat for lists, sketches, and the notes you actually keep.",
    features=["192 blank pages", "Lies flat", "Elastic closure", "Inner pocket"],
    specifications={"Pages": "192", "Size": "A5", "Paper": "100gsm cream", "Cover": "Kraft hardcover"},
    price=18.00, rating=4.7, reviews=231, stock=150, bestseller=True,
    sku="RCH-WK-002",
)
add(
    id="p40", slug="brass-fountain-pen", name="Brass Fountain Pen",
    category="Work", categorySlug="work",
    images=["/products/brass-fountain-pen-1.jpg"],
    description="A brass fountain pen that darkens with use. Medium nib, cartridge or converter fill, and a weight that stays put on the desk.",
    features=["Brass barrel", "Medium steel nib", "Cartridge / converter", "Cap posts while writing"],
    specifications={"Material": "Brass", "Nib": "Medium steel", "Fill": "Cartridge or converter", "Length": "5.4 in"},
    price=42.00, rating=4.6, reviews=76, stock=40, newArrival=True,
    sku="RCH-WK-003",
)
add(
    id="p41", slug="weekly-desk-planner", name="Weekly Desk Planner",
    category="Work", categorySlug="work",
    images=["/products/weekly-desk-planner-1.jpg"],
    description="An undated weekly planner with a clean grid and room for the actual week. Cloth-bound, and sized for a bag as well as a desk.",
    features=["Undated weeks", "Cloth-bound cover", "Lay-flat binding", "Notes pages at back"],
    specifications={"Format": "Weekly, undated", "Size": "8×10 in", "Cover": "Cloth hardcover", "Pages": "128"},
    price=24.00, rating=4.5, reviews=143, stock=88,
    sku="RCH-WK-004",
)
add(
    id="p42", slug="leather-messenger-bag", name="Leather Messenger Bag",
    category="Work", categorySlug="work",
    images=["/products/leather-messenger-bag-1.jpg"],
    description="A tan leather messenger with a flap closure and a padded 15-inch laptop sleeve. For the commute, the office, and the train.",
    features=["Full-grain leather", "15-inch laptop sleeve", "Adjustable strap", "Interior organizer"],
    specifications={"Material": "Leather", "Laptop": "Up to 15 in", "Color": "Tan", "Strap": "Adjustable"},
    price=168.00, rating=4.7, reviews=89, stock=26, featured=True, bestseller=True,
    sku="RCH-WK-005",
)
add(
    id="p43", slug="linen-laptop-sleeve", name="Canvas Laptop Sleeve",
    category="Work", categorySlug="work",
    images=["/products/linen-laptop-sleeve-1.jpg"],
    description="A padded canvas sleeve for a 13- or 14-inch laptop. Slim enough to slide into a tote, structured enough to stand on a desk.",
    features=["Quilted padding", "13–14 in fit", "Zip closure", "Canvas exterior"],
    specifications={"Fits": "13–14 in laptops", "Material": "Canvas / foam", "Closure": "Zip", "Color": "Stone"},
    price=36.00, rating=4.5, reviews=118, stock=71,
    sku="RCH-WK-006",
)
add(
    id="p44", slug="mesh-desk-caddy", name="Mesh Desk Caddy",
    category="Work", categorySlug="work",
    images=["/products/ceramic-pen-cup-1.jpg"],
    description="A black mesh desk caddy for pens, pencils, and the small tools that otherwise scatter. Simple, and easy to live with.",
    features=["Steel mesh", "Weighted base", "Holds pens and notes", "4-inch diameter"],
    specifications={"Material": "Steel mesh", "Diameter": "4 in", "Color": "Black", "Use": "Desk organizer"},
    price=12.00, rating=4.3, reviews=201, stock=160,
    sku="RCH-WK-007",
)

# TRAVEL
add(
    id="p45", slug="canvas-weekender", name="Canvas Weekender Duffel",
    category="Travel", categorySlug="travel",
    images=["/products/canvas-weekender-1.jpg"],
    description="A tan canvas weekender with leather handles and a shoulder strap. Sized for two nights away without checking a bag.",
    features=["Waxed canvas", "Leather handles", "Detachable strap", "Interior zip pocket"],
    specifications={"Material": "Canvas / leather", "Capacity": "40 L", "Color": "Tan", "Carry-on": "Yes"},
    price=128.00, rating=4.8, reviews=147, stock=33, featured=True, bestseller=True,
    sku="RCH-TR-001",
)
add(
    id="p46", slug="mustard-travel-backpack", name="Mustard Travel Backpack",
    category="Travel", categorySlug="travel",
    images=["/products/mustard-travel-backpack-1.jpg"],
    description="A structured mustard backpack with a front pocket and padded straps. Easy to spot on a train platform, and comfortable for a full day.",
    features=["Padded straps", "Front organizer pocket", "Laptop sleeve", "Water-resistant canvas"],
    specifications={"Material": "Canvas", "Capacity": "20 L", "Color": "Mustard", "Laptop": "13 in sleeve"},
    price=78.00, rating=4.6, reviews=132, stock=41, featured=True, newArrival=True,
    sku="RCH-TR-002",
)
add(
    id="p47", slug="leather-luggage-tag", name="Leather Luggage Tag",
    category="Travel", categorySlug="travel",
    images=["/products/leather-luggage-tag-1.jpg"],
    description="A leather luggage tag with a privacy window for your details. Strap it to a weekender, a suitcase, or a camera bag.",
    features=["Full-grain leather", "Privacy window", "Stamped ID card", "Buckle strap"],
    specifications={"Material": "Leather", "Color": "Cognac", "Card": "Included", "Strap": "Buckle"},
    price=18.00, rating=4.5, reviews=86, stock=120,
    sku="RCH-TR-003",
)
add(
    id="p48", slug="insulated-travel-tumbler", name="Insulated Travel Tumbler",
    category="Travel", categorySlug="travel",
    images=["/products/insulated-travel-tumbler-1.jpg"],
    description="A stainless travel tumbler that keeps coffee hot through the commute. Fits a car cup holder and a backpack side pocket.",
    features=["Double-wall stainless", "Leak-resistant lid", "16 oz", "Cup-holder fit"],
    specifications={"Capacity": "16 oz", "Material": "Stainless steel", "Insulation": "Vacuum", "Color": "Brushed steel"},
    price=28.00, rating=4.6, reviews=274, stock=99, bestseller=True,
    sku="RCH-TR-004",
)
add(
    id="p49", slug="canvas-daypack", name="Canvas Daypack",
    category="Travel", categorySlug="travel",
    images=["/products/canvas-daypack-1.jpg"],
    description="A compact canvas daypack for errands, a museum afternoon, or a short hike that still needs a water bottle and a sweater.",
    features=["Draw-top with flap", "Interior sleeve", "Adjustable straps", "Waxed canvas"],
    specifications={"Material": "Waxed canvas", "Capacity": "16 L", "Color": "Olive / charcoal", "Bottle": "Side pocket"},
    price=72.00, rating=4.5, reviews=101, stock=38,
    sku="RCH-TR-005",
)
add(
    id="p50", slug="leather-crossbody", name="Leather Crossbody Bag",
    category="Travel", categorySlug="travel",
    images=["/products/leather-crossbody-1.jpg", "/products/leather-crossbody-2.jpg"],
    description="A compact leather crossbody for phone, wallet, and keys. Hands-free for travel days, markets, and walking the neighborhood.",
    features=["Leather body", "Adjustable strap", "Zip top", "Interior card slot"],
    specifications={"Material": "Leather", "Color": "Cognac", "Strap": "Adjustable", "Size": "9×6×3 in"},
    price=84.00, rating=4.7, reviews=158, stock=46, featured=True,
    sku="RCH-TR-006",
)

# OUTDOOR
add(
    id="p51", slug="weekend-picnic-blanket", name="Weekend Picnic Blanket",
    category="Outdoor", categorySlug="outdoor",
    images=["/products/weekend-picnic-blanket-1.jpg", "/products/weekend-picnic-blanket-2.jpg"],
    description="A washable picnic blanket with a water-resistant backing. For a park lawn, a backyard, or the first warm Saturday of the year.",
    features=["Water-resistant backing", "Machine washable face", "Carrying strap", "60×70 in"],
    specifications={"Size": "60×70 in", "Face": "Woven cotton blend", "Back": "Water-resistant", "Carry": "Strap included"},
    price=54.00, rating=4.6, reviews=139, stock=52, featured=True,
    sku="RCH-OD-001",
)
add(
    id="p52", slug="enamel-watering-can", name="Red Garden Watering Can",
    category="Outdoor", categorySlug="outdoor",
    images=["/products/enamel-watering-can-1.jpg"],
    description="A glossy red watering can with a brass rose. Holds enough for a patio of pots without feeling clumsy.",
    features=["1.5-gallon capacity", "Brass rose", "Balanced handle", "Indoor/outdoor use"],
    specifications={"Capacity": "1.5 gal", "Color": "Red", "Rose": "Brass", "Material": "Powder-coated steel"},
    price=36.00, rating=4.7, reviews=94, stock=57,
    sku="RCH-OD-002",
)
add(
    id="p53", slug="cotton-patio-hammock", name="Cotton Patio Hammock",
    category="Outdoor", categorySlug="outdoor",
    images=["/products/backyard-hammock-1.jpg", "/products/backyard-hammock-2.jpg"],
    description="A striped cotton hammock with fringe and a generously wide bed. Hang it on a porch, between trees, or indoors on a slow afternoon.",
    features=["Cotton weave", "Fringed edges", "Spreader-bar option", "Weight rating 250 lb"],
    specifications={"Material": "Cotton", "Length": "80 in", "Color": "Ivory / charcoal stripe", "Rating": "250 lb"},
    price=89.00, rating=4.6, reviews=77, stock=24, newArrival=True,
    sku="RCH-OD-003",
)
add(
    id="p54", slug="insulated-weekend-bottle", name="Insulated Weekend Bottle",
    category="Outdoor", categorySlug="outdoor",
    images=["/products/insulated-weekend-bottle-1.jpg"],
    description="A 24-ounce insulated bottle for walks, sideline Saturdays, and the commute. Keeps water cold and tea hot.",
    features=["24 oz", "Vacuum insulation", "Leak-proof cap", "Fits most car cup holders"],
    specifications={"Capacity": "24 oz", "Material": "Stainless steel", "Color": "Matte black", "Insulation": "Vacuum"},
    price=32.00, rating=4.6, reviews=219, stock=86, bestseller=True,
    sku="RCH-OD-004",
)
add(
    id="p55", slug="garden-hand-tools", name="Garden Hand Tool Set",
    category="Outdoor", categorySlug="outdoor",
    images=["/products/garden-hand-tools-1.jpg"],
    description="A three-piece hand tool set — trowel, transplanter, and cultivator — with comfortable grips for patio pots and a small garden bed.",
    features=["3-piece set", "Rust-resistant heads", "Comfort grips", "Hanging holes"],
    specifications={"Pieces": "3", "Heads": "Stainless", "Handles": "Composite", "Use": "Pots and beds"},
    price=28.00, rating=4.5, reviews=112, stock=73,
    sku="RCH-OD-005",
)
add(
    id="p56", slug="woven-picnic-basket", name="Woven Picnic Basket",
    category="Outdoor", categorySlug="outdoor",
    images=["/products/woven-picnic-basket-1.jpg"],
    description="A lined wicker picnic basket with a sturdy handle. Pack lunch for a park, a backyard, or a Saturday drive.",
    features=["Wicker body", "Removable lining", "Folding handle", "Interior ties"],
    specifications={"Material": "Wicker", "Lining": "Cotton stripe", "Size": "16×11×9 in", "Handle": "Folding"},
    price=58.00, rating=4.5, reviews=68, stock=31,
    sku="RCH-OD-006",
)
add(
    id="p57", slug="cedar-bird-feeder", name="Hanging Seed Bird Feeder",
    category="Outdoor", categorySlug="outdoor",
    images=["/products/cedar-bird-feeder-1.jpg"],
    description="A hanging seed feeder with a clear hopper and a green roof. Fill it once and watch the yard from the kitchen window.",
    features=["Clear seed hopper", "Weatherproof roof", "Hanging cable", "Holds 3 lb of seed"],
    specifications={"Capacity": "3 lb seed", "Roof": "Forest green", "Hopper": "Clear acrylic", "Hang": "Included cable"},
    price=34.00, rating=4.7, reviews=151, stock=49,
    sku="RCH-OD-007",
)

# PERSONAL
add(
    id="p58", slug="scented-soy-candle", name="Soy Amber Candle",
    category="Personal", categorySlug="personal",
    images=["/products/scented-soy-candle-1.jpg", "/products/scented-soy-candle-2.jpg"],
    description="A soy wax candle in amber glass with a tobacco-leaf and citrus scent. Burns cleanly for about 45 hours.",
    features=["Soy wax", "Cotton wick", "45-hour burn", "Amber glass jar"],
    specifications={"Wax": "Soy", "Burn": "45 hours", "Scent": "Tobacco leaf & citrus", "Jar": "Amber glass"},
    price=26.00, rating=4.6, reviews=187, stock=92, bestseller=True,
    sku="RCH-PS-004",
)
add(
    id="p59", slug="cedar-grooming-kit", name="Travel Grooming Kit",
    category="Personal", categorySlug="personal",
    images=["/products/cedar-grooming-kit-1.jpg"],
    description="A compact grooming kit with trimmer, scissors, and a nail set in a zip case. For the bathroom drawer and the weekender.",
    features=["Stainless tools", "Zip travel case", "Trimmer and scissors", "Fits a dopp kit"],
    specifications={"Tools": "7 pieces", "Case": "Zippered", "Material": "Stainless", "Use": "Home and travel"},
    price=36.00, rating=4.5, reviews=104, stock=66,
    sku="RCH-PS-005",
)
add(
    id="p60", slug="analog-wristwatch", name="Analog Leather Wristwatch",
    category="Personal", categorySlug="personal",
    images=["/products/analog-wristwatch-1.jpg", "/products/analog-wristwatch-2.jpg"],
    description="A simple analog watch with a leather strap and a clean dial. Built to wear every day, not only on the weekend.",
    features=["Japanese quartz", "Leather strap", "Mineral crystal", "Water resistant 50m"],
    specifications={"Movement": "Quartz", "Strap": "Leather", "Case": "40 mm", "Water": "50 m"},
    price=128.00, rating=4.6, reviews=93, stock=29, featured=True,
    sku="RCH-PS-006",
)
add(
    id="p61", slug="ceramic-jewelry-dish", name="Ceramic Jewelry Dish",
    category="Personal", categorySlug="personal",
    images=["/products/ceramic-jewelry-dish-1.jpg"],
    description="A small ceramic dish for rings, earrings, and the watch you take off at the sink. Keeps the nightstand from becoming a pile.",
    features=["Glazed ceramic", "4-inch dish", "Raised rim", "Unglazed foot"],
    specifications={"Material": "Ceramic", "Diameter": "4 in", "Color": "Ivory", "Use": "Rings and small jewelry"},
    price=16.00, rating=4.7, reviews=126, stock=110,
    sku="RCH-PS-007",
)
add(
    id="p62", slug="linen-soap-set", name="Botanical Bar Soap Set",
    category="Personal", categorySlug="personal",
    images=["/products/linen-soap-set-1.jpg"],
    description="A set of three botanical bar soaps — oat, citrus, and cedar. Wrapped for the guest bath or a small gift.",
    features=["3 bars", "Plant oils", "Oat, citrus, cedar", "Wrapped individually"],
    specifications={"Bars": "3", "Weight": "4 oz each", "Base": "Olive and coconut oils", "Scents": "Oat, citrus, cedar"},
    price=22.00, rating=4.5, reviews=98, stock=84,
    sku="RCH-PS-008",
)
add(
    id="p63", slug="gold-bangle-set", name="Gold Bangle Set",
    category="Personal", categorySlug="personal",
    images=["/products/gold-bangle-set-1.jpg"],
    description="A stacked set of gold-tone bangles. Wear three or the full stack; they sit lightly and do not shout.",
    features=["Set of 5", "Gold-tone finish", "Hinged closures", "Gift box included"],
    specifications={"Pieces": "5", "Finish": "Gold tone", "Closure": "Hinged", "Size": "Standard"},
    price=48.00, rating=4.4, reviews=71, stock=58, newArrival=True,
    sku="RCH-PS-009",
)

# GIFTS
add(
    id="p64", slug="central-gift-box", name="The Central Gift Box",
    category="Gifts", categorySlug="gifts",
    images=["/products/central-gift-box-1.jpg", "/products/central-gift-box-2.jpg"],
    description="A black gift box tied in gold ribbon, packed with a candle, a notebook, and a bar of soap. Ready to give without another stop.",
    features=["Candle, notebook, soap", "Black box, gold ribbon", "Card included", "Ready to ship"],
    specifications={"Includes": "3 items", "Box": "Black / gold ribbon", "Card": "Blank enclosed", "Occasion": "Any"},
    price=64.00, salePrice=54.00, rating=4.8, reviews=119, stock=40, badge="Sale", featured=True, bestseller=True,
    sku="RCH-GF-001",
)
add(
    id="p65", slug="porcelain-tea-set", name="Porcelain Tea Gift Set",
    category="Gifts", categorySlug="gifts",
    images=["/products/porcelain-tea-set-1.jpg"],
    description="A porcelain teapot with two cups, packed as a gift. For the person who already has enough mugs and still wants a better pour.",
    features=["Teapot + 2 cups", "Porcelain", "Gift boxed", "Holds 20 oz"],
    specifications={"Material": "Porcelain", "Includes": "Pot and 2 cups", "Capacity": "20 oz", "Box": "Yes"},
    price=58.00, rating=4.6, reviews=66, stock=27, newArrival=True,
    sku="RCH-GF-002",
)
add(
    id="p66", slug="walnut-chess-set", name="Ivory & Amber Chess Set",
    category="Gifts", categorySlug="gifts",
    images=["/products/walnut-chess-set-1.jpg"],
    description="A weighted chess set in ivory and amber-red. The pieces have a classic Staunton profile and a satisfying hand.",
    features=["Weighted pieces", "Staunton profile", "Ivory and amber-red", "Felted bases"],
    specifications={"Pieces": "32", "King height": "3.75 in", "Colors": "Ivory / amber-red", "Board": "Sold separately"},
    price=96.00, rating=4.8, reviews=58, stock=22, featured=True,
    sku="RCH-GF-003",
)
add(
    id="p67", slug="botanical-oil-set", name="Botanical Essential Oil Set",
    category="Gifts", categorySlug="gifts",
    images=["/products/botanical-oil-set-1.jpg"],
    description="A six-bottle set of essential oils — lavender, lemon, peppermint, eucalyptus, orange, and cedarwood. For a diffuser or a linen spray.",
    features=["6 pure oils", "10 ml bottles", "Amber glass", "Includes droppers"],
    specifications={"Bottles": "6 × 10 ml", "Oils": "Lavender, lemon, peppermint, eucalyptus, orange, cedarwood", "Glass": "Amber", "Use": "Diffuser"},
    price=34.00, rating=4.5, reviews=141, stock=63,
    sku="RCH-GF-004",
)
add(
    id="p68", slug="linen-playing-cards", name="Linen Playing Cards",
    category="Gifts", categorySlug="gifts",
    images=["/products/linen-playing-cards-1.jpg"],
    description="A linen-finish deck that shuffles cleanly and holds up to a long evening. A small gift that actually gets used.",
    features=["Linen finish", "Standard poker size", "Two jokers", "Tuck box"],
    specifications={"Finish": "Linen", "Size": "Poker", "Cards": "54", "Box": "Tuck"},
    price=12.00, rating=4.6, reviews=88, stock=140,
    sku="RCH-GF-005",
)

out = Path("/Users/solomon/Documents/LLC Websites/R Central Holdings LLC/data/products.ts")
chunks = ['import { Product } from "@/types";\n', "export const products: Product[] = [\n"]
for p in products:
    lines = [
        "  {",
        f'    id: {js_str(p["id"])},',
        f'    slug: {js_str(p["slug"])},',
        f'    name: {js_str(p["name"])},',
        f'    category: {js_str(p["category"])},',
        f'    categorySlug: {js_str(p["categorySlug"])},',
        f'    images: {js_list(p["images"])},',
        f'    description: {js_str(p["description"])},',
        f'    features: {js_list(p["features"])},',
        f'    specifications: {js_spec(p["specifications"])},',
        f'    price: {p["price"]},',
    ]
    if p.get("salePrice"):
        lines.append(f'    salePrice: {p["salePrice"]},')
    lines += [
        f'    rating: {p["rating"]},',
        f'    reviews: {p["reviews"]},',
        f'    stock: {p["stock"]},',
    ]
    if p.get("badge"):
        lines.append(f'    badge: {js_str(p["badge"])},')
    if p.get("featured"):
        lines.append("    featured: true,")
    if p.get("bestseller"):
        lines.append("    bestseller: true,")
    if p.get("newArrival"):
        lines.append("    newArrival: true,")
    lines.append(f'    sku: {js_str(p["sku"])},')
    lines.append("  },")
    chunks.append("\n".join(lines) + "\n")
chunks.append("];\n\n")
chunks.append(dedent("""\
export function getProductBySlug(slug: string): Product | undefined {
  return products.find((p) => p.slug === slug);
}

export function getProductById(id: string): Product | undefined {
  return products.find((p) => p.id === p.id && p.id === id);
}

export function getProductsByCategory(categorySlug: string): Product[] {
  return products.filter((p) => p.categorySlug === categorySlug);
}

export function getProductsBySlugs(slugs: readonly string[]): Product[] {
  return slugs
    .map((slug) => products.find((p) => p.slug === slug))
    .filter((p): p is Product => p !== undefined);
}

export function getFeaturedProducts(): Product[] {
  return products.filter((p) => p.featured);
}

export function getBestsellerProducts(): Product[] {
  return products.filter((p) => p.bestseller);
}

export function getNewArrivals(): Product[] {
  return products.filter((p) => p.newArrival);
}

export function getDealProducts(): Product[] {
  return products.filter((p) => p.salePrice);
}

export function searchProducts(query: string): Product[] {
  const q = query.toLowerCase().trim();
  if (!q) return products;
  return products.filter(
    (p) =>
      p.name.toLowerCase().includes(q) ||
      p.category.toLowerCase().includes(q) ||
      p.description.toLowerCase().includes(q)
  );
}

export function getRelatedProducts(product: Product, limit = 8): Product[] {
  return products
    .filter((p) => p.categorySlug === product.categorySlug && p.id !== product.id)
    .slice(0, limit);
}

export function getEffectivePrice(product: Product): number {
  return product.salePrice ?? product.price;
}
"""))
# Fix the silly getProductById I wrote
text = "".join(chunks).replace(
    "return products.find((p) => p.id === p.id && p.id === id);",
    "return products.find((p) => p.id === id);",
)
out.write_text(text)
print(f"Wrote {len(products)} products to {out}")
from collections import Counter
print(Counter(p["categorySlug"] for p in products))
missing=[]
pub=Path("/Users/solomon/Documents/LLC Websites/R Central Holdings LLC/public")
for p in products:
    for img in p["images"]:
        if not (pub / img.lstrip("/")).exists():
            missing.append((p["slug"], img))
print("missing", missing)
print("reused slugs", [p["slug"] for p in products if p["slug"] in {"bath-towel-set","yoga-mat","leather-wallet","standing-desk-lamp"}])
