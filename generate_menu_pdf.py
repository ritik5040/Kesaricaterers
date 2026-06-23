#!/usr/bin/env python3
"""Kesari Caterers – Premium Menu PDF  v2  (Complete Redesign)"""

import math, os, tempfile
from PIL import Image
from reportlab.pdfgen import canvas as RL
from reportlab.lib.pagesizes import A4
from reportlab.lib.colors import HexColor
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont

W, H = A4   # 595.27 × 841.89 pt

# ── Colors ────────────────────────────────────────────────────────────────────
GOLD    = HexColor('#C9A227')
GOLD_L  = HexColor('#E8D48A')
GOLD_P  = HexColor('#F5EDD8')
MAROON  = HexColor('#7B2D42')
MAROON_D= HexColor('#4A0E20')
CREAM   = HexColor('#FFF9F0')
CREAM_D = HexColor('#F0E6D0')
TEXT_D  = HexColor('#2C1810')
TEXT_M  = HexColor('#5C3A2A')
WHITE   = HexColor('#FFFFFF')

# ── Paths ─────────────────────────────────────────────────────────────────────
BASE   = r"E:\Antigravity\Projects\Kesari caterers"
OUT    = os.path.join(BASE, 'Kesari_Caterers_Menu.pdf')
GANESH = os.path.join(BASE, 'art-worship-person-prayer.png')
LOGO   = os.path.join(BASE, 'kesari caters logo no bg.png')
PHONE  = "+91 99284 40016"

BG_POOL = [
    os.path.join(BASE, 'wedding-setup.png'),
    os.path.join(BASE, 'hero-spread.png'),
    os.path.join(BASE, 'chef-action.png'),
    os.path.join(BASE, 'our-story.jpeg'),
]

# ── Fonts ─────────────────────────────────────────────────────────────────────
FP = 'C:/Windows/Fonts/'
pdfmetrics.registerFont(TTFont('CG-R',  FP+'CormorantGaramond-Regular.ttf'))
pdfmetrics.registerFont(TTFont('CG-B',  FP+'CormorantGaramond-Bold.ttf'))
pdfmetrics.registerFont(TTFont('CG-I',  FP+'CormorantGaramond-Italic.ttf'))
pdfmetrics.registerFont(TTFont('CG-BI', FP+'CormorantGaramond-BoldItalic.ttf'))
pdfmetrics.registerFont(TTFont('CG-SB', FP+'CormorantGaramond-SemiBold.ttf'))
pdfmetrics.registerFont(TTFont('Ar',    FP+'arial.ttf'))
pdfmetrics.registerFont(TTFont('ArB',   FP+'arialbd.ttf'))
pdfmetrics.registerFont(TTFont('ArI',   FP+'ariali.ttf'))

F  = 'CG-R'
FB = 'CG-B'
FI = 'CG-I'
FS = 'CG-SB'
FA = 'Ar'
FAB= 'ArB'
FAI= 'ArI'

# ── Menu ──────────────────────────────────────────────────────────────────────
MENU = [
  ("Beverages", [
    ("JUICES", [
      "Anar Juice","Orange Juice","Black Grapes Juice","Aloo Bukhara (Plum) Juice",
      "Falsa Juice","Watermelon Juice","Pineapple Juice","Anar Mix Fruits Juice",
      "Apple Real Juice","Mix Fruits Juice","Kiwi Juice","Guava Real Juice",
      "Litchi Real Juice","Mango Real Juice","Tomato Juice","Blackberry Real Juice",
    ]),
    ("SHAKES", [
      "Kesar Badam Shake","Badam Shake","Kaju Anjeer Shake","Kesariya Thandai",
      "Strawberry Shake","Chocolate Shake","Khus Shake","Black Currant Shake",
      "Sitafal Shake","Iced Tea","Mango Shake","Kaju Drakh Shake","Khajoor Shake",
      "Pista Shake","Shake Limoni","Orange Shake","Miranda Shake","Cold Coffee",
      "Cold Coffee with Ice Cream","Shake Gulab","Kesar Pista Shake",
    ]),
    ("MOCKTAILS", [
      "Virgin Mary","Fruit Punch","Strawberry Daiquiri","Blue Lagoon",
      "Midnight Beauty","Green River","Litchi Cordial","Pina Colada",
      "Hawaiian Beach Cooler","Tender Berry","Peach Pina Colada","Litchi Lime Float",
      "Orange Blossom","Guava Orange Blossom","Ice on Fire","Narial Limoni Water",
      "Angel Kiss (Coffee & Mint)","Lemon Ice Tea","Mint Ice Tea","Strawberry Lassi",
      "Kiwi Blossom","Ice Cream Soda Limoni","Khatta Mitha Imli Pani",
      "Pineapple Slush","Kala Khatta Slush","Coconut Lagoon",
    ]),
    ("SOUPS", [
      "Cream of Tomato Soup","Tomato Basil Soup","Tomato Coriander Agarwals Soup",
      "Tamatar Dhaniya Shorba","Tomato Rasam","Minestrone Soup","Almond Soup",
      "Badam Vegetable Soup","Sweet Corn Soup","Hot & Sour Soup",
    ]),
  ]),
  ("Starters & Live Stalls", [
    ("APPETIZERS", [
      "P.P. Samosa","Kalmi Wada","Kaju Kastoori Kabab","Paneer Papad Lapeta",
      "Papad Churi","Crispy Corn Shot","Malai Broccoli","Najakati Paneer",
      "Lemon Spring Roll","Dahi Kebab","Peri Peri Fries","Dry Fruit Shots",
      "Mini Burger","Cheese Ball","Baked Canopy",
    ]),
    ("LIVE CHAAT COUNTER", [
      "Golgappe","Ambala Ke Golgappe","Delhi Ka Khomcha","Raj Kachori",
      "Laccha Tokri","Aloo Papdi Chaat","Dahi Gujiya","Dahi Bhalla",
      "Palak Patta Chaat","Kanji Wada","Dahi Ka Rajbhog","Dahi Ghewar Chaat",
      "Dahi Ke Golgappe","Bhel Puri","Sev Puri","Chinese Bhel",
      "Haldwani Tikki Roll","Tikki Agarwals","Dal Paneer Ki Tikki","Kele Ki Tikki",
      "Sindhi Dal Pakwan","Indore Ki Khichdi","Pav Bhaji","Dabeli","Veg Burger",
      "Dal Ki Pakori","Samosa","Dahi Jhunjhun Chaat","Khati Roll","Khati Kabad",
      "Rumali Roti Counter","Mini Fry Idli","Mini Dosa","Mini Uttapam",
      "Idli Taka Tak","Mysore Bada","Kaju Fry Chaat","Mushroom Taka-Tak with Pav",
      "Soyabean Chaap with Rumali Roti","Soya Keema Matar with Rumali Roti",
      "Roasted Khazana","Munakka Anjeer Chaat","Sizzler Pizza",
      "Stuffed Paneer Sizzler","Idli Pizza","Baked Garlic Bread","French Fries",
    ]),
  ]),
  ("World Cuisine", [
    ("SOUTH INDIAN", [
      "Dosa","Idli","Vada","Spring Dosa","Cheese Dosa","Rava Dosa",
      "Curd Rice","Lemon Rice","Appe Sooji","Uttapam","Tomato Chutney",
      "Coconut Chutney","Rasam","Sambhar","Appam with Coconut Vegetables","Shahi Pongal",
    ]),
    ("ITALIAN", [
      "Herbs Fettuccini Pasta","Penne Rigate Pasta","Fusilli Pasta",
      "Farfalle Tri-Colour Pasta","Arrabbiata Sauce","Cheese & Cream Sauce",
      "Olio Peperoncino Sauce","Basil & Walnut Pesto Sauce","Pizza Coc",
      "Pizza Romano","Margherita Pizza","Bruschetta","Garlic Bread",
    ]),
    ("CHINESE", [
      "Hakka Noodles","American Chopsuey","Chowmein","Longlife Flat Noodles",
      "Burnt Garlic Noodles","Fried Rice","Ginger Fried Rice","Szechwan Fried Rice",
      "Chilli Paneer","Paneer Baby Corn with Spinach Almonds","Paneer Szechwan",
      "Honeyed Szechwan Paneer with Sesame","Crispy Baby Corn & Paneer in Hot Sauce",
      "Vegetable Manchurian","Chilli Baby Corn","Mandarin Ginger Paneer",
      "Vegetable in Hunan Sauce","Sweet & Sour Crisp Vegetables",
    ]),
  ]),
  ("Main Course", [
    ("SALADS", [
      "Green Fresh Live Salad Counter","Sirka Pyaz","Masala Onion Rings",
      "Mix Kachumar","Pickles","Murabba","Sprouted Salad","Russian Salad",
      "Pasta Salad","Macaroni Salad","Veg Chopped Salad",
    ]),
    ("CURD & RAITA", [
      "Dahi Bada","Dahi Meva Gujiya","Shekhawati Dahi Bada","Boondi Raita",
      "Pineapple Raita","Vegetable Raita","Mix Fruit Raita","Bathue Ka Raita",
      "Pittor Ka Raita","Dahi Pakori","Potato Raita","Hyderabadi Raita",
      "Lauki Ka Raita","Fry Mirch Curd","Dahi Mehfil Agarwals",
      "Fresh Dahi Kunda","Kesar Dahi Kunda",
    ]),
    ("PANEER SPECIALITIES", [
      "Stuffed Paneer","Paneer Lababdar","Kadai Paneer","Paneer Butter Masala",
      "Shahi Paneer","Khoya Paneer","Paneer Pasanda","Paneer Lucknowi",
      "Palak Paneer","Matar Paneer","Laccha Paneer","Paneer Malai Khurchan",
      "Paneer Taka-Tak","Live Paneer Counter","Paneer Amritsari (Live)",
    ]),
    ("ALOO SPECIALITIES", [
      "Rajasthani Aloo Pyaz","Dum Aloo","Stuffed Coriander Potato","Aloo Bhojpuri",
      "Dum Aloo Achari","Cherry Potato","Dum Aloo Kashmiri","Zeera Aloo","Aloo Sikampuri",
    ]),
    ("KOFTA SPECIALITIES", [
      "Kashmiri Kofta","Nargisi Kofta","Malai Kofta","Makhmali Kofta",
      "Vegetable Kofta","Kofta Mughlai (Live)","Kofta Akbari (Live)","Gulab Jamun Kofta (Live)",
    ]),
    ("PALAK & CHANA SPECIALITIES", [
      "French Corn Palak","Corn Methi Malai","Palak Baby Corn","Mootia Palak",
      "Pindi Chana","Khoya Chana Sunhari","Amritsari Chana","Kala Chana","Chana Darbari",
    ]),
    ("GATTA SPECIALITIES", [
      "Govind Gatta","Gatta Do Pyaza","Jodhpuri Gatta","Jaipuri Gatta",
      "Besania Do Pyaza","Jodhpuri Chakki","Chakki Do Pyaza",
    ]),
  ]),
  ("Breads & Accompaniments", [
    ("BREADS", [
      "Plain Naan","Stuffed Naan","Paneer Naan","Family Naan","Baby Naan",
      "Khandhari Naan","Gilafi Naan","Garlic Naan","Laccha Paratha",
      "Pudina Paratha","Reshmi Laccha","Stuffed Paratha","Plain Kulcha",
      "Stuffed Kulcha","Paneer Kulcha","Butter Ajwain Tandoori","Tandoori Roti","Khasta Missi",
    ]),
    ("PAPAD", [
      "Roasted Bikaneri Papad","Fry Papad","Lijjat Papad","Sindhi Papad",
      "Papad Ki Churi","Chane Ka Papad","Sabudana Papad","Pola Papad (Kheeche)",
      "Masala Onion Papad","Aloo Ka Papad",
    ]),
    ("NAMKEEN", [
      "Khasta Kachori","Agra Kachori","Samosa","Matar Samosa","Kalmi Bada",
      "Dal Ki Pakodi","Paneer Pakoda","Mirchi Bada Coin","Paneer Roll",
      "Sabudana Tikki","Kele Ke Cutlets","Shahi Namkeen","Ker Sangri/Fali/Kachri",
      "Potato Chips","Aloo Ka Laccha",
    ]),
  ]),
  ("Sweets & Desserts", [
    ("DRY FRUIT SWEETS", [
      "Pista Lounge","Pista Rainbow","Pista Ball","Pista Softy","Pista Fancy Agarwals",
      "Pista Badam Boat","Badam Katli","Badam Pista Katli","Badam Fancy",
      "Badam Pista Sangam Katli","Baked Badam Roll","Kaju Katli","Kesaria Kaju Katli",
      "Kaju Pista Roll","Kaju Pista Coin","Kaju Anjeer Roll","Kaju Fancy",
      "Tirangi Barfi","Baked Dry Fruit","Til Dry Fruit Live","Kaju Pista Tarbooz",
      "Kaju Pista Kalash","Kaju Anjeer Cutlet","Kaju Pista Jalebi","Kaju Pista Gujiya",
      "Kaju Pista Mango","Kaju Pista Strawberry","Kaju Diamond Cake",
      "Kaju Pista Surajmukhi","Kaju Gulkand Paan","Kaju Chocolate Katli","Kaju Pista Honey Dew",
    ]),
    ("DESI GHEE SWEETS", [
      "Baked Malpua","Baked Boondi","Dil Jani","Rabdi Ke Malpue","Stuffed Gulab Jamun",
      "Kala Jamun","Delhi Ka Jamun (Pantua)","Mini Ghewar","Moong Rasbhari",
      "Kesar Imarti","Kesar Jalebi","Fruit Jalebi","Baked Motia Kaju","Meva Gujiya",
      "Mawa Ki Kachori","Meva Bati","Halwai Ke Dane","Baked Jamun","Half Gulab Jamun",
      "Shahi Kheer","Khajoor Gud Rasgulla","Mini Fini","Mishri Mawa",
      "Makkhan Bada (Balushahi)","Soan Papdi","Kanpuri Ladoo","Doda Burfi","Patisa",
    ]),
    ("COLD SWEETS", [
      "Rasgulla","Orange Rasgulla","Rajbhog","White Rajbhog","Cham Cham",
      "Malai Gori","Malai Paan","Petha Gilori","Petha Mango Sandwich","Petha Pista Roll",
      "Pista Rainbow","Kesar Rasmalai","Strawberry Rasmalai","Amrit Bhog Agarwals",
      "Chinese Rasgulla","Indrani Fruit","Fruit Indrani","Badam Mishri Mawa",
      "Litchi Almond Agarwals","Kulhad Vanilla Roll","Bengali Fancy Agarwals",
      "Mango Rabdi","Sitafal Rabdi","Litchi Rabdi","Badam Rabdi","Fruit Rabdi",
      "Fruit Cream","Kesar Pista Shreekhand","Mango Risotto","Mango Bengali Ball",
      "Aam Ka Kalakand","Anurodh Sandesh","Pineapple Barfi","Kaccha Gulla",
      "Kesar Angoor","Petha Pista Ball","Chenna Toast","Stuffed Litchi",
      "Khajoor Ki Rabdi","Banarsi Khurchan","Makkhan Samosa","Makkhan Tarbuj",
      "Makkhan Santara","Makkhan Pakiza","Akshay Bhog","Makkhan Chikoo",
      "Dolat Ka Jhag","Sandesh (Sugar Free)","Raspberry","Mini Rasgulla",
      "Chena Sandwich","Cherry Bhog","Orange Bhog","Sandesh Pista",
      "Kheer Puri in Sarai","Fruit Cup",
    ]),
    ("HALWA SPECIALITIES", [
      "Badam Halwa","Badam Dal Halwa","Moong Dal Halwa","Tiranga Halwa",
      "Bikaneri Gond Pak","Badam Pak","Kesar Pista Badam Pak","Gajar Halwa",
      "Sooji Halwa","Pineapple Sooji Halwa","Pista Halwa",
    ]),
    ("DESSERTS", [
      "Matka Kulfi","Tan-Tan Kulfi","Kesar Pista Kulfi","Mango Kulfi",
      "Ice Cream (Choice of Flavours and Brand)",
    ]),
  ]),
]

SECTION_COLORS = {
    "Beverages":                (HexColor('#1B5278'), HexColor('#0D2E45')),
    "Starters & Live Stalls":   (HexColor('#7B1A2F'), MAROON_D),
    "World Cuisine":            (HexColor('#1B5C2A'), HexColor('#0D3015')),
    "Main Course":              (HexColor('#7B3A10'), HexColor('#3D1A05')),
    "Breads & Accompaniments":  (HexColor('#5C4010'), HexColor('#2E1E05')),
    "Sweets & Desserts":        (HexColor('#6B1070'), HexColor('#350838')),
}

CAT_ICON = {
    "JUICES":                    'drink',
    "SHAKES":                    'drink',
    "MOCKTAILS":                 'drink',
    "SOUPS":                     'bowl',
    "APPETIZERS":                'plate',
    "LIVE CHAAT COUNTER":        'plate',
    "SOUTH INDIAN":              'leaf',
    "ITALIAN":                   'swirl',
    "CHINESE":                   'chop',
    "SALADS":                    'leaf',
    "CURD & RAITA":              'bowl',
    "PANEER SPECIALITIES":       'flame',
    "ALOO SPECIALITIES":         'flame',
    "KOFTA SPECIALITIES":        'flame',
    "PALAK & CHANA SPECIALITIES":'leaf',
    "GATTA SPECIALITIES":        'flame',
    "BREADS":                    'bread',
    "PAPAD":                     'disc',
    "NAMKEEN":                   'star',
    "DRY FRUIT SWEETS":          'star',
    "DESI GHEE SWEETS":          'star',
    "COLD SWEETS":               'crystal',
    "HALWA SPECIALITIES":        'bowl',
    "DESSERTS":                  'star',
}

# ── PIL helpers ───────────────────────────────────────────────────────────────
_bg_cache = {}

def make_bg(src, opacity=0.12):
    """Cream + image blended at given opacity; cached as temp JPEG."""
    key = (src, opacity)
    if key not in _bg_cache:
        base = Image.new('RGB', (int(W), int(H)), (255, 249, 240))
        img  = Image.open(src).convert('RGB')
        # crop to fill A4 aspect
        iw, ih = img.size
        a4_aspect = W / H
        if iw / ih > a4_aspect:
            new_w = int(ih * a4_aspect)
            img = img.crop(((iw - new_w) // 2, 0, (iw + new_w) // 2, ih))
        else:
            new_h = int(iw / a4_aspect)
            img = img.crop((0, (ih - new_h) // 2, iw, (ih + new_h) // 2))
        img = img.resize((int(W), int(H)), Image.LANCZOS)
        result = Image.blend(base, img, opacity)
        tmp = tempfile.NamedTemporaryFile(suffix='.jpg', delete=False)
        result.save(tmp.name, 'JPEG', quality=90)
        _bg_cache[key] = tmp.name
    return _bg_cache[key]

def make_banner(src, out_w, out_h, brightness=0.55):
    """Darker cropped image for banner use (top of about page)."""
    img = Image.open(src).convert('RGB')
    iw, ih = img.size
    aspect = out_w / out_h
    if iw / ih > aspect:
        new_w = int(ih * aspect)
        img = img.crop(((iw - new_w) // 2, 0, (iw + new_w) // 2, ih))
    else:
        new_h = int(iw / aspect)
        img = img.crop((0, (ih - new_h) // 2, iw, (ih + new_h) // 2))
    img = img.resize((int(out_w), int(out_h)), Image.LANCZOS)
    # darken for text overlay
    dark = Image.new('RGB', img.size, (30, 10, 10))
    img = Image.blend(img, dark, 1 - brightness)
    tmp = tempfile.NamedTemporaryFile(suffix='.jpg', delete=False)
    img.save(tmp.name, 'JPEG', quality=90)
    return tmp.name

# ── Canvas path helpers ───────────────────────────────────────────────────────

def gem(c, x, y, sz=6):
    """Tiny gold diamond."""
    c.setFillColor(GOLD)
    p = c.beginPath()
    p.moveTo(x,      y + sz)
    p.lineTo(x + sz, y)
    p.lineTo(x,      y - sz)
    p.lineTo(x - sz, y)
    p.close()
    c.drawPath(p, fill=1, stroke=0)

def star_path(c, cx, cy, r_out, r_in, n=6):
    """Draw an n-pointed star."""
    pts = []
    for i in range(n * 2):
        r = r_out if i % 2 == 0 else r_in
        a = math.pi * i / n - math.pi / 2
        pts.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    p = c.beginPath()
    p.moveTo(*pts[0])
    for pt in pts[1:]:
        p.lineTo(*pt)
    p.close()
    return p

def divider_line(c, x, y, w, color=GOLD):
    cx = x + w / 2
    c.setFillColor(color)
    c.setStrokeColor(color)
    c.setLineWidth(0.7)
    c.line(x + 14, y, cx - 20, y)
    c.line(cx + 20, y, x + w - 14, y)
    c.setLineWidth(0)
    c.circle(cx - 20, y, 2.5, fill=1, stroke=0)
    c.circle(cx + 20, y, 2.5, fill=1, stroke=0)
    p = star_path(c, cx, y, 6, 2.5, n=6)
    c.drawPath(p, fill=1, stroke=0)

def ornate_border(c, m=14):
    c.setStrokeColor(GOLD)
    c.setLineWidth(1.6)
    c.rect(m, m, W - 2*m, H - 2*m, stroke=1, fill=0)
    c.setLineWidth(0.4)
    c.rect(m+5, m+5, W-2*(m+5), H-2*(m+5), stroke=1, fill=0)
    for bx, by in [(m+5, m+5), (W-m-5, m+5), (m+5, H-m-5), (W-m-5, H-m-5)]:
        gem(c, bx, by, 6)

# ── Category icons (drawn) ─────────────────────────────────────────────────────

def draw_cat_icon(c, icon, cx, cy, s=10):
    """Draw a small icon centred at (cx,cy), size ≈ 2s × 2s pt."""
    c.saveState()
    c.translate(cx, cy)
    c.setFillColor(GOLD_L)
    c.setStrokeColor(GOLD)
    c.setLineWidth(0.8)

    if icon == 'drink':
        # stylised glass
        p = c.beginPath()
        p.moveTo(-s*.65, s*.9)
        p.lineTo( s*.65, s*.9)
        p.lineTo( s*.4,  -s*.9)
        p.lineTo(-s*.4,  -s*.9)
        p.close()
        c.drawPath(p, fill=1, stroke=1)
        # liquid band
        c.setFillColor(GOLD)
        p2 = c.beginPath()
        p2.moveTo(-s*.65, s*.9)
        p2.lineTo( s*.65, s*.9)
        p2.lineTo( s*.52, s*.3)
        p2.lineTo(-s*.52, s*.3)
        p2.close()
        c.drawPath(p2, fill=1, stroke=0)

    elif icon == 'bowl':
        # half-circle bowl with steam
        c.setLineWidth(1.0)
        # bowl arc using bezier
        p = c.beginPath()
        p.moveTo(-s*.9, s*.1)
        p.curveTo(-s*.9, s*1.2, s*.9, s*1.2, s*.9, s*.1)
        p.close()
        c.drawPath(p, fill=1, stroke=1)
        # rim
        c.ellipse(-s*.9, -s*.05, s*.9, s*.25, fill=0, stroke=1)
        # steam lines
        c.setLineWidth(0.6)
        c.setStrokeColor(GOLD_L)
        for dx in [-s*.3, 0, s*.3]:
            c.line(dx, s*.3, dx + s*.15, s*.8)

    elif icon == 'plate':
        # plate + fork silhouette
        c.ellipse(-s*.9, -s*.3, s*.9, s*.3, fill=1, stroke=1)
        c.ellipse(-s*.65, -s*.15, s*.65, s*.15, fill=0, stroke=1)
        c.setStrokeColor(GOLD)
        c.setLineWidth(1.0)
        c.line(s*.55, -s*.55, s*.35, s*.55)  # knife
        c.line(s*.75, -s*.55, s*.65, s*.55)  # fork handle
        for d in [-s*.04, 0, s*.04]:          # fork prongs
            c.line(s*.65 + d, s*.15, s*.65 + d, s*.55)

    elif icon == 'leaf':
        # leaf / lotus petal
        p = c.beginPath()
        p.moveTo(0, s*.95)
        p.curveTo( s*.7, s*.5,  s*.7, -s*.5, 0, -s*.95)
        p.curveTo(-s*.7, -s*.5, -s*.7,  s*.5, 0,  s*.95)
        p.close()
        c.drawPath(p, fill=1, stroke=1)
        c.setStrokeColor(GOLD)
        c.setLineWidth(0.5)
        c.line(0, s*.7, 0, -s*.7)
        # veins
        for frac in [0.4, 0.1, -0.2]:
            c.line(0, s * frac, s*.45, s * frac + s*.25)
            c.line(0, s * frac, -s*.45, s * frac + s*.25)

    elif icon == 'swirl':
        # pasta swirl
        c.setLineWidth(1.1)
        c.setStrokeColor(GOLD)
        # concentric arcs
        for r in [s*.3, s*.55, s*.8]:
            c.arc(-r, -r, r, r, startAng=0, extent=270)
        c.circle(0, 0, 2, fill=1, stroke=0)

    elif icon == 'chop':
        # chopsticks
        c.setStrokeColor(GOLD)
        c.setLineWidth(1.4)
        c.line(-s*.3, s*.9, -s*.05, -s*.9)
        c.line( s*.05, s*.9,  s*.3, -s*.9)
        # small rice bowl
        c.setLineWidth(0.7)
        p = c.beginPath()
        p.moveTo(-s*.6, -s*.5)
        p.curveTo(-s*.6, s*.1, s*.6, s*.1, s*.6, -s*.5)
        p.close()
        c.drawPath(p, fill=1, stroke=1)

    elif icon == 'flame':
        # flame shape
        c.setFillColor(HexColor('#E8A020'))
        p = c.beginPath()
        p.moveTo(0, s*.95)
        p.curveTo( s*.5, s*.5,  s*.6,  s*.1, s*.2, -s*.3)
        p.curveTo( s*.5, s*.0,  s*.3, -s*.7, 0, -s*.95)
        p.curveTo(-s*.3, -s*.7, -s*.5,  s*.0,-s*.2, -s*.3)
        p.curveTo(-s*.6,  s*.1, -s*.5,  s*.5, 0,  s*.95)
        p.close()
        c.drawPath(p, fill=1, stroke=0)
        # inner lighter flame
        c.setFillColor(GOLD_L)
        p2 = c.beginPath()
        p2.moveTo(0, s*.55)
        p2.curveTo( s*.25, s*.25, s*.2, -s*.1, 0, -s*.5)
        p2.curveTo(-s*.2, -s*.1,-s*.25,  s*.25, 0,  s*.55)
        p2.close()
        c.drawPath(p2, fill=1, stroke=0)

    elif icon == 'bread':
        # naan / bread oval
        c.setFillColor(HexColor('#E8C870'))
        c.ellipse(-s*.85, -s*.45, s*.85, s*.75, fill=1, stroke=1)
        # texture dots
        c.setFillColor(HexColor('#B8902A'))
        for dx, dy in [(-s*.3, s*.1),(s*.25, s*.2),(0, -s*.15)]:
            c.circle(dx, dy, 2.5, fill=1, stroke=0)

    elif icon == 'disc':
        # papad disc
        c.ellipse(-s*.9, -s*.2, s*.9, s*.2, fill=1, stroke=1)
        # spice dots
        c.setFillColor(GOLD)
        for dx in [-s*.5, -s*.25, 0, s*.25, s*.5]:
            c.circle(dx, 0, 1.5, fill=1, stroke=0)

    elif icon == 'star':
        # 6-pt star
        p = star_path(c, 0, 0, s*.9, s*.4, n=6)
        c.drawPath(p, fill=1, stroke=0)

    elif icon == 'crystal':
        # snowflake / cold
        c.setStrokeColor(GOLD)
        c.setLineWidth(1.0)
        for angle in range(0, 180, 60):
            rad = math.radians(angle)
            c.line(-s*.85*math.cos(rad), -s*.85*math.sin(rad),
                    s*.85*math.cos(rad),  s*.85*math.sin(rad))
        c.circle(0, 0, s*.2, fill=1, stroke=0)
        for angle in range(0, 360, 60):
            rad = math.radians(angle)
            c.circle(s*.6*math.cos(rad), s*.6*math.sin(rad), 2.5, fill=1, stroke=0)

    c.restoreState()

# ── Standard page chrome ──────────────────────────────────────────────────────

def menu_header(c, section, sec_colors):
    light, dark = sec_colors
    # Full-width header bar
    c.setFillColor(dark)
    c.rect(0, H - 52, W, 52, fill=1, stroke=0)
    # Gold accent stripe
    c.setFillColor(GOLD)
    c.rect(0, H - 55, W, 3, fill=1, stroke=0)
    # Logo
    try:
        c.drawImage(LOGO, 14, H-48, width=40, height=40,
                    preserveAspectRatio=True, mask='auto')
    except Exception:
        pass
    # Section title
    c.setFont(FB, 18)
    c.setFillColor(HexColor('#FFE89A'))
    c.drawCentredString(W/2, H-33, section.upper())
    # Contact
    c.setFont(FA, 7.5)
    c.setFillColor(GOLD_L)
    c.drawRightString(W-16, H-22, PHONE)
    # Side accent strips
    c.setFillColor(light)
    c.rect(0, H-55, 4, 55, fill=1, stroke=0)
    c.rect(W-4, H-55, 4, 55, fill=1, stroke=0)

def menu_footer(c, pg):
    c.setFillColor(MAROON_D)
    c.rect(0, 0, W, 36, fill=1, stroke=0)
    c.setFillColor(GOLD)
    c.rect(0, 36, W, 2, fill=1, stroke=0)
    c.setFont(FI, 9.5)
    c.setFillColor(GOLD_L)
    c.drawCentredString(W/2, 13, "Where Every Meal is a Celebration  ~  Kesari Caterers")
    c.setFont(FA, 7.5)
    c.setFillColor(GOLD)
    c.drawRightString(W-18, 13, f"— {pg} —")
    c.drawString(18, 13, PHONE)

# ── Category block renderer ───────────────────────────────────────────────────
ROW_H   = 16   # px per item row
CAT_HDR = 30   # category header bar height
CAT_PAD = 20   # vertical padding after each category block

def cat_block_height(items, cols=3):
    rows = math.ceil(len(items) / cols)
    return CAT_HDR + rows * ROW_H + CAT_PAD

def draw_category(c, y, cat_name, items, sec_colors, cols=3):
    """Draw one category block; return new y after block."""
    light, dark = sec_colors
    icon = CAT_ICON.get(cat_name, 'star')

    # ── Header bar ──────────────────────────────────────────────────────
    c.setFillColor(dark)
    c.rect(22, y - CAT_HDR + 8, W - 44, CAT_HDR, fill=1, stroke=0)
    # Left / right gold accent
    c.setFillColor(GOLD)
    c.rect(22, y - CAT_HDR + 8, 5, CAT_HDR, fill=1, stroke=0)
    c.rect(W - 27, y - CAT_HDR + 8, 5, CAT_HDR, fill=1, stroke=0)

    # Icon circle (left side of header)
    ic_cx = 22 + 5 + 20
    ic_cy = y - CAT_HDR//2 + 8
    c.setFillColor(light)
    c.circle(ic_cx, ic_cy, 13, fill=1, stroke=0)
    draw_cat_icon(c, icon, ic_cx, ic_cy, s=8)

    # Category title
    c.setFont(FAB, 10)
    c.setFillColor(HexColor('#FFE89A'))
    c.drawCentredString(W/2, y - CAT_HDR//2 + 10, cat_name)

    y -= CAT_HDR   # move y to top of items area (8pt gap already baked into rect)

    # ── Items grid ──────────────────────────────────────────────────────
    cw        = (W - 48) / cols
    num_rows  = math.ceil(len(items) / cols)

    # Pass 1: row tints (draw BEFORE any bullets/text so nothing is overwritten)
    for row in range(num_rows):
        if row % 2 == 0:
            iy = y - row * ROW_H
            c.setFillColor(HexColor('#FBF2E4'))
            c.rect(22, iy - ROW_H * 0.65, W - 44, ROW_H * 0.9, fill=1, stroke=0)

    # Pass 2: bullets + text on top
    c.setFont(FA, 8.5)
    for idx, item in enumerate(items):
        col = idx % cols
        row = idx // cols
        ix  = 24 + col * cw
        iy  = y - row * ROW_H

        # Diamond bullet
        c.setFillColor(GOLD)
        bx, by = ix + 5, iy + 3
        p = c.beginPath()
        p.moveTo(bx,       by + 3.5)
        p.lineTo(bx + 3.5, by)
        p.lineTo(bx,       by - 3.5)
        p.lineTo(bx - 3.5, by)
        p.close()
        c.drawPath(p, fill=1, stroke=0)

        # Item text (truncate if overflows col)
        c.setFillColor(TEXT_D)
        text = item
        max_w = cw - 17
        while c.stringWidth(text, FA, 8.5) > max_w and len(text) > 4:
            text = text[:-1]
        if text != item:
            text = text[:-2] + '..'
        c.drawString(ix + 12, iy, text)

    rows = math.ceil(len(items) / cols)
    y -= rows * ROW_H + CAT_PAD
    return y

# ── Section layout engine ─────────────────────────────────────────────────────

TOP_Y  = H - 62   # just below header
BOT_Y  = 42       # just above footer

def paginate_section(categories):
    """Split categories into page-groups that fit within available height."""
    avail = TOP_Y - BOT_Y
    pages, current, used = [], [], 0
    for cat_name, items in categories:
        h = cat_block_height(items)
        if used + h > avail and current:
            pages.append(current)
            current, used = [(cat_name, items)], h
        else:
            current.append((cat_name, items))
            used += h
    if current:
        pages.append(current)
    return pages

def render_menu_section(c, section_name, categories, pg, bg_path):
    sec_colors = SECTION_COLORS.get(section_name, (MAROON, MAROON_D))
    pages = paginate_section(categories)

    for page_cats in pages:
        # Background
        try:
            c.drawImage(bg_path, 0, 0, width=W, height=H)
        except Exception:
            c.setFillColor(CREAM)
            c.rect(0, 0, W, H, fill=1, stroke=0)

        menu_header(c, section_name, sec_colors)
        menu_footer(c, pg)

        # Pre-calculate total content height for this page
        total_h = sum(cat_block_height(items) for _, items in page_cats)
        avail   = TOP_Y - BOT_Y
        n       = len(page_cats)

        # Even distribution: clamp gap between 10 and 40 pt
        if n > 1:
            gap_between = min(max((avail - total_h) / (n + 1), 10), 40)
        else:
            gap_between = min((avail - total_h) / 2, 50)  # centre single block

        y = TOP_Y - gap_between

        for cat_name, items in page_cats:
            y = draw_category(c, y, cat_name, items, sec_colors)
            y -= gap_between   # extra breathing room between categories

        c.showPage()
        pg += 1

    return pg

# ══════════════════════════════════════════════════════════════════════════════
#  BUILD PDF
# ══════════════════════════════════════════════════════════════════════════════

c = RL.Canvas(OUT, pagesize=A4)

# Pre-generate blurred backgrounds
print("Preparing background images …")
bg_paths = [make_bg(p, opacity=0.11) for p in BG_POOL]

# ── PAGE 1: COVER ─────────────────────────────────────────────────────────────
print("Cover …")
c.setFillColor(CREAM)
c.rect(0, 0, W, H, fill=1, stroke=0)

# Subtle cream-dark top & bottom panels
c.setFillColor(CREAM_D)
c.rect(0, H-20, W, 20, fill=1, stroke=0)
c.rect(0, 0,    W, 20, fill=1, stroke=0)

ornate_border(c, 14)

# ── Ganesh image (large, centred) ─────────────────────────────────────────────
#  Image is 2000×1333 (landscape). On A4 we make it ~500 pt wide → 333 pt tall
ganesh_w = 500
ganesh_h = int(ganesh_w * 1333 / 2000)    # ≈ 333
ganesh_x = (W - ganesh_w) / 2
ganesh_y = H - 22 - ganesh_h - 10         # 22 top border + 10 gap

try:
    c.drawImage(GANESH, ganesh_x, ganesh_y,
                width=ganesh_w, height=ganesh_h,
                preserveAspectRatio=True, mask='auto')
except Exception as e:
    print("  Ganesh load error:", e)
    c.setFont(FB, 36); c.setFillColor(MAROON_D)
    c.drawCentredString(W/2, H*0.62, "🙏")

# ── Invocation text (inside a semi-transparent bar over Ganesh bottom) ─────────
inv_y = ganesh_y + 20
c.setFillColor(HexColor('#4A0E20'))
c.saveState()
c.setFillAlpha(0.82)
c.rect(22, inv_y - 5, W-44, 28, fill=1, stroke=0)
c.restoreState()
c.setFont(FS, 11)
c.setFillColor(HexColor('#FFE89A'))
c.drawCentredString(W/2, inv_y + 7, "|| Shree Ganeshaya Namah  •  Shree Ganeshaya Namah ||")

# ── Kesari Caterers logo centred below Ganesh ─────────────────────────────────
logo_w = 200
logo_y = ganesh_y - logo_w - 8
try:
    c.drawImage(LOGO, (W - logo_w)/2, logo_y,
                width=logo_w, height=logo_w,
                preserveAspectRatio=True, mask='auto')
except Exception as e:
    print("  Logo load error:", e)

# ── Tagline ───────────────────────────────────────────────────────────────────
tag_y = logo_y - 22
divider_line(c, 55, tag_y, W-110)

c.setFont(FI, 16)
c.setFillColor(MAROON)
c.drawCentredString(W/2, tag_y - 20, "Premium Catering for Every Celebration")

c.setFont(FA, 8.5)
c.setFillColor(TEXT_M)
c.drawCentredString(W/2, tag_y - 36,
    "WEDDINGS  •  CORPORATE  •  FESTIVALS  •  RELIGIOUS FUNCTIONS")

divider_line(c, 55, tag_y - 50, W-110)

# ── Contact box ───────────────────────────────────────────────────────────────
cbox_y = tag_y - 55
cbox_h = cbox_y - 20

c.setFillColor(MAROON_D)
c.rect(22, 20, W-44, cbox_h, fill=1, stroke=0)
c.setFillColor(GOLD)
c.rect(22, 20, W-44, 3, fill=1, stroke=0)
c.rect(22, 20+cbox_h-3, W-44, 3, fill=1, stroke=0)

contact_cy = 20 + cbox_h/2
c.setFont(FI, 10)
c.setFillColor(GOLD_L)
c.drawCentredString(W/2, contact_cy + 14, "For Bookings & Enquiries")
c.setFont(FB, 21)
c.setFillColor(HexColor('#FFE89A'))
c.drawCentredString(W/2, contact_cy - 4, PHONE)
c.setFont(FI, 9.5)
c.setFillColor(GOLD_L)
c.drawCentredString(W/2, contact_cy - 20, "\"Where Every Meal is a Celebration\"")

c.showPage()

# ── PAGE 2: ABOUT US ──────────────────────────────────────────────────────────
print("About …")

# Hero banner (top ~240 pt)
banner_h = 242
banner_path = make_banner(BG_POOL[0], W, banner_h, brightness=0.5)
try:
    c.drawImage(banner_path, 0, H-banner_h, width=W, height=banner_h)
except Exception:
    c.setFillColor(MAROON_D)
    c.rect(0, H-banner_h, W, banner_h, fill=1, stroke=0)

# Logo on banner
try:
    c.drawImage(LOGO, 20, H-banner_h+15, width=60, height=60,
                preserveAspectRatio=True, mask='auto')
except Exception:
    pass

# Banner text overlay
c.setFont(FB, 30)
c.setFillColor(HexColor('#FFE89A'))
c.drawCentredString(W/2, H-100, "KESARI CATERERS")
c.setFont(FI, 14)
c.setFillColor(GOLD_L)
c.drawCentredString(W/2, H-122, "Excellence in Every Bite")
c.setFont(FA, 9)
c.setFillColor(GOLD_L)
c.drawCentredString(W/2, H-140, "WEDDINGS  •  CORPORATE  •  FESTIVALS  •  PRIVATE PARTIES")

# Gold stripe below banner
c.setFillColor(GOLD)
c.rect(0, H-banner_h-3, W, 3, fill=1, stroke=0)

# Cream background for text area
c.setFillColor(CREAM)
c.rect(0, 0, W, H-banner_h, fill=1, stroke=0)
c.setFillColor(CREAM_D)
c.rect(0, 0, W, 6, fill=1, stroke=0)
c.rect(0, H-banner_h, W, 6, fill=1, stroke=0)

# Side strips
c.setFillColor(CREAM_D)
c.rect(0, 0, 6, H-banner_h, fill=1, stroke=0)
c.rect(W-6, 0, 6, H-banner_h, fill=1, stroke=0)

menu_footer(c, 2)

y = H - banner_h - 22

divider_line(c, 50, y, W-100)
y -= 18

c.setFont(FB, 18)
c.setFillColor(MAROON_D)
c.drawCentredString(W/2, y, "ABOUT US")
c.setFillColor(GOLD)
c.rect(W/2-45, y-5, 90, 1.5, fill=1, stroke=0)
y -= 22

about_lines = [
    "Kesari Caterers is a premier culinary service dedicated to bringing",
    "the finest flavors of India to your most cherished occasions.",
    "With decades of expertise and a deep passion for authentic taste,",
    "we craft unforgettable dining experiences for every celebration —",
    "from intimate family gatherings to grand wedding banquets.",
    "",
    "Our team of skilled chefs and hospitality professionals ensures every",
    "event is handled with precision, care, and the warmth of traditional",
    "Indian hospitality. We take pride in sourcing fresh ingredients and",
    "preserving age-old recipes that bring joy with every bite.",
]
c.setFont(F, 11.5)
c.setFillColor(TEXT_D)
for ln in about_lines:
    c.drawCentredString(W/2, y, ln)
    y -= 16
y -= 8

divider_line(c, 50, y, W-100)
y -= 22

# Highlights row
highlights = [
    ("100%\nVegetarian",  'leaf'),
    ("Authentic\nRecipes", 'star'),
    ("Expert\nChefs",      'flame'),
    ("Fresh\nIngredients", 'leaf'),
    ("Timely\nService",    'disc'),
    ("Custom\nMenus",      'star'),
]
hw = (W - 40) / len(highlights)
for i, (label, icon) in enumerate(highlights):
    hx = 20 + i * hw + hw/2
    # Circle background
    c.setFillColor(GOLD_P)
    c.circle(hx, y-2, 22, fill=1, stroke=0)
    c.setStrokeColor(GOLD)
    c.setLineWidth(1)
    c.circle(hx, y-2, 22, fill=0, stroke=1)
    draw_cat_icon(c, icon, hx, y-2, s=10)
    c.setFont(FA, 7.5)
    c.setFillColor(MAROON_D)
    for j, part in enumerate(label.split('\n')):
        c.drawCentredString(hx, y - 30 - j*10, part)
y -= 65

c.showPage()

# ── PAGE 3: SERVICES ─────────────────────────────────────────────────────────
print("Services …")

banner_path2 = make_banner(BG_POOL[2], W, 190, brightness=0.45)
try:
    c.drawImage(banner_path2, 0, H-190, width=W, height=190)
except Exception:
    c.setFillColor(MAROON_D); c.rect(0, H-190, W, 190, fill=1, stroke=0)

try:
    c.drawImage(LOGO, 20, H-175, width=55, height=55,
                preserveAspectRatio=True, mask='auto')
except Exception:
    pass

c.setFont(FB, 26)
c.setFillColor(HexColor('#FFE89A'))
c.drawCentredString(W/2, H - 90, "OUR SERVICES")
c.setFont(FI, 12)
c.setFillColor(GOLD_L)
c.drawCentredString(W/2, H - 112, "Crafted for Every Occasion, Perfected with Every Bite")

c.setFillColor(GOLD)
c.rect(0, H-193, W, 3, fill=1, stroke=0)

c.setFillColor(CREAM)
c.rect(0, 0, W, H-193, fill=1, stroke=0)
c.setFillColor(CREAM_D)
c.rect(0, 0, W, 6, fill=1, stroke=0)
c.rect(0, H-193, W, 6, fill=1, stroke=0)
c.rect(0, 0, 6, H-193, fill=1, stroke=0)
c.rect(W-6, 0, 6, H-193, fill=1, stroke=0)

menu_footer(c, 3)

services = [
    ("Wedding Catering",          "leaf",   "Lavish customized menus for your dream wedding day"),
    ("Corporate Events",          "plate",  "Professional spreads for meetings & conferences"),
    ("Live Counter Stations",     "flame",  "Interactive live cooking for immersive dining"),
    ("Religious Functions",       "star",   "Pure veg for pujas, bhajans & ceremonies"),
    ("Birthday & Anniversary",    "drink",  "Bespoke menus tailored for intimate celebrations"),
    ("Festival Catering",         "leaf",   "Authentic traditional food for every festival"),
    ("VIP & Private Parties",     "star",   "Exclusive white-glove service for premium guests"),
    ("Outdoor & Venue Catering",  "bread",  "Full setup & service anywhere in the region"),
]

y = H - 193 - 28
divider_line(c, 50, y, W-100)
y -= 20

cw = (W - 48) / 2
for i, (title, icon, desc) in enumerate(services):
    col = i % 2
    row = i // 2
    sx  = 24 + col * (cw + 0)
    sy  = y - row * 72

    # Card background
    c.setFillColor(GOLD_P)
    c.roundRect(sx, sy - 60, cw - 4, 68, 6, fill=1, stroke=0)
    c.setStrokeColor(GOLD)
    c.setLineWidth(0.6)
    c.roundRect(sx, sy - 60, cw - 4, 68, 6, fill=0, stroke=1)

    # Left accent
    c.setFillColor(GOLD)
    c.roundRect(sx, sy - 60, 5, 68, 3, fill=1, stroke=0)

    # Icon circle
    c.setFillColor(MAROON_D)
    c.circle(sx + 22, sy - 26, 16, fill=1, stroke=0)
    draw_cat_icon(c, icon, sx + 22, sy - 26, s=9)

    # Title
    c.setFont(FAB, 10)
    c.setFillColor(MAROON_D)
    c.drawString(sx + 44, sy - 16, title)

    # Description
    c.setFont(FI, 9)
    c.setFillColor(TEXT_M)
    words = desc.split()
    line1, rest = "", []
    for w in words:
        test = (line1 + " " + w).strip()
        if c.stringWidth(test, FI, 9) < cw - 58:
            line1 = test
        else:
            rest.append(w)
    c.drawString(sx + 44, sy - 31, line1)
    if rest:
        c.drawString(sx + 44, sy - 43, " ".join(rest))

y -= 4 * 72 + 16
divider_line(c, 50, y, W-100)
y -= 20

c.setFont(FI, 12)
c.setFillColor(MAROON)
c.drawCentredString(W/2, y,
    "\"From the first morsel to the last, we promise an experience you'll never forget.\"")

c.showPage()

# ── MENU PAGES ────────────────────────────────────────────────────────────────
print("Menu pages …")
pg = 4
bg_idx = 0

for section_name, categories in MENU:
    bg_path = bg_paths[bg_idx % len(bg_paths)]
    bg_idx += 1
    print(f"  {section_name} …")
    pg = render_menu_section(c, section_name, categories, pg, bg_path)

# ── SAVE ─────────────────────────────────────────────────────────────────────
c.save()
print(f"\nDone!  PDF saved to: {OUT}")
print(f"Total pages: {pg - 1}")
