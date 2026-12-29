#!/usr/bin/env python3
"""Static site builder for Home Sim Pro (single-config rebrandable).
To swap brand name, wordmark or go-live domain: edit config.json then run:
  python3 build_assets.py && python3 build.py && python3 check_links.py
"""
import html, importlib.util, json, os, re, shutil, sys
from urllib.parse import urlparse
_minify_site = "/tmp/py-minify/lib/python3.13/site-packages"
if os.path.isdir(_minify_site) and _minify_site not in sys.path:
    sys.path.insert(0, _minify_site)
from xml.sax.saxutils import escape as xesc
from css_inline import attach_css

ROOT = os.path.dirname(os.path.abspath(__file__))
CFG_PATH = os.environ.get("HSH_CONFIG", os.path.join(ROOT, "config.json"))
OUT = os.environ.get("HSH_OUT", os.path.join(ROOT, "docs"))
CFG = json.load(open(CFG_PATH))
SECTIONS = json.load(open(os.path.join(ROOT, "sections.json")))
PRODUCTS = {p["slug"]: p for p in json.load(open(os.path.join(ROOT, "data", "products.json")))}
COMPARE_ATTRS = json.load(open(os.path.join(ROOT, "data", "compare-attrs.json")))

import affiliate_links  # central affiliate link manager (data/affiliate-links.json)

spec = importlib.util.spec_from_file_location("pages", os.path.join(ROOT, "content", "pages.py"))
pages_mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(pages_mod)
PAGES = pages_mod.PAGES

BASE_URL = CFG["base_url"].rstrip("/")
BASE_PATH = urlparse(BASE_URL).path.rstrip("/")
TAG = CFG["amazon_tag"]
STORE = CFG.get("amazon_store") or "www.amazon.co.uk"
STORE_LABEL = CFG.get("store_label") or "Amazon UK"
CURRENCY = CFG.get("currency") or "GBP"
CUR_SYM = CFG.get("currency_symbol") or "£"
LOCALE = CFG.get("locale") or "en-GB"
NAME = CFG["site_name"]
PARTS = CFG.get("brand_wordmark") or [NAME, ""]
P1 = PARTS[0]
P2 = PARTS[1] if len(PARTS) > 1 else ""
# Closed compounds such as Simgarth + ["Sim","garth"] should not insert a space.
WM_GAP = "" if (P2 and (P1 + P2) == NAME) else (" " if P2 else "")

BLOCK = re.compile(
    r"(?i)\b(best|perfect|ultimate|unbeatable|unrivall?ed|ideal|revolutionary|world.?class|unmatched|incredible|amazing|top.?notch|must.?have|superior|finest|greatest|guarantee\w*|premium|no.?compromise|precision accuracy|excellent|rock.?solid|spares no expense|complete confidence|elite sim racer|exceptional|top.?tier|top choice|high.?quality|effortless|transformative)\b"
)

def u(path):
    if path.startswith("#"):
        return path
    return BASE_PATH + path

def full(path):
    return BASE_URL + path

LINKS = affiliate_links.load(PRODUCTS, CFG.get("amazon_tag", ""), CFG.get("amazon_store") or "www.amazon.co.uk")


def buy_href(slug):
    """Outbound product URL from the central affiliate link manager."""
    return LINKS.href(slug)


def amz(asin):
    # amazon_tag is empty while there is no approved Amazon Associates account,
    # so links go straight to the product page. Add ?tag= only when a live tag is set.
    if TAG:
        return f"https://{STORE}/dp/{asin}?tag={TAG}"
    return f"https://{STORE}/dp/{asin}"

def esc(s):
    return html.escape(s, quote=True)

def sub_brand(s):
    return s.replace("[[SITE_NAME]]", NAME)

def checked_on(p):
    return p.get("checked") or CFG["price_checked"]

def price_text(p):
    return f"{CUR_SYM}{p['price']} when we checked on {checked_on(p)}. Prices change often, so check Amazon for the current price."

def og_path(path):
    if path.startswith("/golf/"):
        return "/og-golf.png"
    if path.startswith("/racing/"):
        return "/og-racing.png"
    if path.startswith("/flight/"):
        return "/og.png"
    if path.startswith("/compare/"):
        return "/og-compare.png"
    return "/og.png"

def product_card(slug):
    p = PRODUCTS[slug]
    bullets = [b for b in p["bullets"] if not BLOCK.search(b)][:3]
    lis = "".join(f"<li>{esc(b)}</li>" for b in bullets)
    facts = "; ".join(f"{esc(k)}: {esc(v)}" for k, v in p["facts"].items() if not BLOCK.search(v))
    notes = "".join(f'<p class="note">{esc(n)}</p>' for n in p["notes"])
    return (
        f'<div class="product" id="{slug}">'
        f'<div class="product-head"><h3>{esc(p["name"])}</h3><span class="price-pill">{CUR_SYM}{esc(p["price"])}</span></div>'
        f'<p class="small">{esc(STORE_LABEL)} listing: {esc(p["title"][:140])} (ASIN {p["asin"]})</p>'
        f'<p class="price">{price_text(p)}</p>'
        + (f'<p class="small">What the Amazon listing says:</p><ul>{lis}</ul>' if lis else "")
        + (f'<p class="facts">Listing details: {facts}</p>' if facts else "")
        + notes
        + f'<a class="btn" href="{buy_href(slug)}" rel="sponsored nofollow noopener" target="_blank">{esc(LINKS.button_text(slug))} &rarr;</a></div>'
    )

SVGS = {
    "bay-hero": '''<svg viewBox="0 0 420 280" role="img" aria-label="Illustrative drawing of an indoor home golf simulator bay with an impact screen, a hitting mat and a ball-flight arc, not to scale">
<defs>
  <linearGradient id="bhScreen" x1="0" y1="0" x2="0" y2="1"><stop offset="0%" stop-color="#0f4c35"/><stop offset="100%" stop-color="#062218"/></linearGradient>
  <linearGradient id="bhArc" x1="0" y1="1" x2="1" y2="0"><stop offset="0%" stop-color="#f59e0b"/><stop offset="100%" stop-color="#4ade80"/></linearGradient>
</defs>
<rect width="420" height="280" rx="14" fill="#071e16"/>
<!-- Floor grid -->
<path d="M20 245H400M55 220H365M85 198H335" stroke="rgba(134,239,172,0.18)" stroke-width="1"/>
<path d="M90 198L30 260M155 198L125 260M210 198V260M265 198L295 260M330 198L390 260" stroke="rgba(134,239,172,0.14)" stroke-width="1"/>
<!-- Bay enclosure frame -->
<path d="M72 204V48C72 41 77 36 84 36H336C343 36 348 41 348 48V204" fill="url(#bhScreen)" stroke="#e2e8f0" stroke-width="3.5"/>
<!-- Projected fairway silhouette -->
<path d="M84 196C130 160 190 156 240 165C285 173 320 154 336 144V196H84Z" fill="rgba(34,197,94,0.22)"/>
<circle cx="290" cy="86" r="22" fill="rgba(245,158,11,0.18)"/>
<path d="M254 156V96" stroke="#94a3b8" stroke-width="1.6"/>
<path d="M254 96L274 103L254 110Z" fill="#f59e0b"/>
<!-- Hitting mat -->
<polygon points="148,248 272,248 250,214 170,214" fill="#166534" stroke="#86efac" stroke-width="1.5"/>
<!-- Launch monitor beside ball -->
<rect x="278" y="216" width="22" height="30" rx="4" fill="#1e293b" stroke="#4ade80" stroke-width="1.5"/>
<circle cx="289" cy="226" r="3" fill="#4ade80"/>
<circle cx="289" cy="236" r="3" fill="#f59e0b"/>
<!-- Flight arc -->
<path d="M210 231C214 166 236 126 268 112" fill="none" stroke="url(#bhArc)" stroke-width="3.5" stroke-linecap="round"/>
<circle cx="210" cy="231" r="4.5" fill="#f59e0b"/>
<circle cx="268" cy="112" r="6" fill="#ffffff" stroke="#4ade80" stroke-width="2"/>
<!-- Telemetry pills -->
<rect x="86" y="48" width="112" height="44" rx="8" fill="rgba(6,31,22,0.82)" stroke="rgba(134,239,172,0.3)"/>
<text x="96" y="66" font-family="system-ui,sans-serif" font-size="10" font-weight="700" fill="#86efac">ROOM CLEARANCE</text>
<text x="96" y="83" font-family="system-ui,sans-serif" font-size="13" font-weight="800" fill="#ffffff">9–10 ft H</text>
</svg>''',

    "compare-hero": '''<svg viewBox="0 0 420 260" role="img" aria-label="Illustrative drawing comparing radar launch-monitor placement behind the tee with camera placement beside the ball, not to scale">
<rect width="420" height="260" rx="14" fill="#071e16"/>
<rect x="22" y="24" width="180" height="212" rx="10" fill="rgba(255,255,255,0.06)" stroke="rgba(147,197,253,0.4)"/>
<text x="38" y="50" font-family="system-ui,sans-serif" font-size="12" font-weight="800" fill="#93c5fd">RADAR (BEHIND)</text>
<text x="38" y="68" font-family="system-ui,sans-serif" font-size="11" fill="#cbd5e1">Garmin R10 · Rapsodo</text>
<text x="38" y="84" font-family="system-ui,sans-serif" font-size="11" fill="#cbd5e1">Shot Scope · FlightScope</text>
<rect x="96" y="196" width="32" height="16" rx="4" fill="#3b82f6"/>
<line x1="112" y1="196" x2="112" y2="124" stroke="#60a5fa" stroke-width="2" stroke-dasharray="4 4"/>
<circle cx="112" cy="122" r="6" fill="#ffffff"/>
<text x="58" y="164" font-family="system-ui,sans-serif" font-size="10.5" font-weight="700" fill="#bfdbfe">1.5m – 2.7m behind</text>
<rect x="218" y="24" width="180" height="212" rx="10" fill="rgba(255,255,255,0.06)" stroke="rgba(134,239,172,0.45)"/>
<text x="234" y="50" font-family="system-ui,sans-serif" font-size="12" font-weight="800" fill="#86efac">CAMERA (BESIDE)</text>
<text x="234" y="68" font-family="system-ui,sans-serif" font-size="11" fill="#cbd5e1">Garmin R50 · SkyTrak</text>
<text x="234" y="84" font-family="system-ui,sans-serif" font-size="11" fill="#cbd5e1">Square · Bushnell · Uneekor</text>
<circle cx="290" cy="144" r="6" fill="#ffffff"/>
<rect x="336" y="130" width="24" height="32" rx="4" fill="#22c55e"/>
<line x1="298" y1="144" x2="334" y2="144" stroke="#86efac" stroke-width="2" stroke-dasharray="4 4"/>
<text x="242" y="192" font-family="system-ui,sans-serif" font-size="10.5" font-weight="700" fill="#bbf7d0">~0.4m – 0.5m beside tee</text>
</svg>''',

    "racing-hero": '''<svg viewBox="0 0 420 300" role="img" aria-label="Illustrative diagram of a sim racing cockpit footprint, using official Playseat and Next Level Racing sizes already cited on this site, not to scale">
<rect width="420" height="300" rx="14" fill="#0f172a"/>
<path d="M24 256H396" stroke="rgba(255,255,255,0.16)" stroke-width="1.5"/>
<!-- Triple screens -->
<path d="M124 104L168 94V156L124 146Z" fill="#1e293b" stroke="#94a3b8" stroke-width="2"/>
<rect x="172" y="94" width="76" height="62" rx="3" fill="#1e293b" stroke="#f8fafc" stroke-width="2.2"/>
<path d="M296 104L252 94V156L296 146Z" fill="#1e293b" stroke="#94a3b8" stroke-width="2"/>
<!-- Cockpit chassis -->
<path d="M126 236H294L280 196H212L174 168L138 236Z" fill="#334155" stroke="#e2e8f0" stroke-width="2"/>
<!-- Steering wheel + base -->
<rect x="218" y="162" width="28" height="22" rx="4" fill="#dc2626"/>
<circle cx="212" cy="173" r="14" fill="none" stroke="#f8fafc" stroke-width="3.5"/>
<!-- Bucket seat -->
<path d="M134 228L120 152C120 145 128 144 134 150L152 212H186V228H134Z" fill="#1e293b" stroke="#f87171" stroke-width="2"/>
<text x="36" y="36" font-family="system-ui,sans-serif" font-size="11" font-weight="700" fill="#fca5a5">TYPICAL COCKPIT FOOTPRINT</text>
<text x="36" y="54" font-family="system-ui,sans-serif" font-size="11" font-weight="800" fill="#ffffff">Official: Playseat 136x54x96 cm; F-GT 140-170 cm L</text>
</svg>''',

    "radar-vs-camera": '''<figure class="diagram-box"><svg viewBox="0 0 760 240" role="img" aria-label="Illustrative top-down diagram comparing official radar placement behind the tee with official camera placement beside the tee, not to scale">
<rect width="760" height="240" rx="10" fill="#f8fafc"/>
<line x1="380" y1="16" x2="380" y2="224" stroke="#cbd5e1" stroke-width="1.5" stroke-dasharray="5 5"/>
<!-- Left: Radar -->
<text x="24" y="34" font-family="system-ui,sans-serif" font-size="14" font-weight="800" fill="#0f172a">Radar unit (sits behind the ball)</text>
<text x="24" y="52" font-family="system-ui,sans-serif" font-size="12" fill="#475569">Needs room behind the tee + ball flight to net</text>
<rect x="24" y="88" width="12" height="106" rx="3" fill="#0f4c35"/>
<text x="42" y="102" font-family="system-ui,sans-serif" font-size="11" font-weight="700" fill="#0f4c35">Net / Screen</text>
<circle cx="170" cy="142" r="7" fill="#15803d"/>
<text x="155" y="168" font-family="system-ui,sans-serif" font-size="11" font-weight="700" fill="#0f172a">Tee</text>
<rect x="284" y="130" width="28" height="24" rx="4" fill="#1d4ed8"/>
<text x="262" y="172" font-family="system-ui,sans-serif" font-size="11" font-weight="700" fill="#1e40af">Radar unit</text>
<line x1="180" y1="142" x2="280" y2="142" stroke="#1d4ed8" stroke-width="2" stroke-dasharray="4 3"/>
<text x="190" y="132" font-family="system-ui,sans-serif" font-size="11" font-weight="700" fill="#1e40af">1.8–2.4 m</text>
<line x1="38" y1="142" x2="160" y2="142" stroke="#15803d" stroke-width="2"/>
<text x="50" y="132" font-family="system-ui,sans-serif" font-size="11" font-weight="700" fill="#15803d">At least 2.4 m flight (R10)</text>
<!-- Right: Camera -->
<text x="404" y="34" font-family="system-ui,sans-serif" font-size="14" font-weight="800" fill="#0f172a">Photometric camera (sits beside the ball)</text>
<text x="404" y="52" font-family="system-ui,sans-serif" font-size="12" fill="#475569">Saves depth behind you; official R50 side placement is about 0.5 m</text>
<rect x="404" y="88" width="12" height="106" rx="3" fill="#0f4c35"/>
<text x="422" y="102" font-family="system-ui,sans-serif" font-size="11" font-weight="700" fill="#0f4c35">Net / Screen</text>
<circle cx="566" cy="142" r="7" fill="#15803d"/>
<text x="556" y="128" font-family="system-ui,sans-serif" font-size="11" font-weight="700" fill="#0f172a">Tee</text>
<rect x="554" y="180" width="24" height="22" rx="4" fill="#15803d"/>
<text x="586" y="195" font-family="system-ui,sans-serif" font-size="11" font-weight="700" fill="#166534">Camera unit (~0.5 m side)</text>
<line x1="566" y1="150" x2="566" y2="178" stroke="#15803d" stroke-width="2" stroke-dasharray="4 3"/>
</svg><figcaption>Illustrative diagram drawn for this site, not to scale. Radar placement shown uses official Garmin R10 figures (1.8 to 2.4 m behind the tee and at least 2.4 m of ball flight). Official Rapsodo MLM2PRO FAQ figures, read 30 Nov 2026, are 7.5 ft behind the ball, at least 8 ft to the net, and a little more than 15 ft total. Camera side placement shown is official Garmin R50 wording of about 0.5 m beside the tee.</figcaption></figure>''',

    "bay-dimensions": '''<figure class="diagram-box"><svg viewBox="0 0 760 240" role="img" aria-label="Illustrative side-view diagram of a golf bay showing official SkyTrak ceiling figures and the official SimSpace wall gap, not to scale">
<rect width="760" height="240" rx="10" fill="#f8fafc"/>
<!-- Room outline -->
<rect x="30" y="28" width="700" height="184" fill="#ffffff" stroke="#cbd5e1" stroke-width="2"/>
<!-- Wall behind screen buffer -->
<rect x="30" y="28" width="54" height="184" fill="#fef3c7"/>
<text x="36" y="118" font-family="system-ui,sans-serif" font-size="10.5" font-weight="700" fill="#92400e">Buffer</text>
<text x="33" y="133" font-family="system-ui,sans-serif" font-size="9" fill="#92400e">12-16 in</text>
<!-- Impact screen -->
<line x1="90" y1="42" x2="90" y2="210" stroke="#0f4c35" stroke-width="5"/>
<text x="98" y="60" font-family="system-ui,sans-serif" font-size="11.5" font-weight="800" fill="#0f4c35">Impact screen &amp; padded enclosure</text>
<!-- Short-throw projector -->
<rect x="278" y="34" width="44" height="18" rx="4" fill="#1e293b"/>
<line x1="278" y1="44" x2="92" y2="54" stroke="rgba(21,128,61,0.3)" stroke-width="1.5" stroke-dasharray="4 3"/>
<line x1="278" y1="46" x2="92" y2="198" stroke="rgba(21,128,61,0.3)" stroke-width="1.5" stroke-dasharray="4 3"/>
<text x="234" y="70" font-family="system-ui,sans-serif" font-size="11" font-weight="700" fill="#334155">Short-throw projector</text>
<!-- Hitting mat -->
<rect x="320" y="200" width="130" height="12" rx="2" fill="#16a34a"/>
<text x="342" y="192" font-family="system-ui,sans-serif" font-size="11.5" font-weight="700" fill="#0f172a">Hitting mat</text>
<!-- Height callout -->
<line x1="650" y1="30" x2="650" y2="210" stroke="#d97706" stroke-width="2"/>
<text x="536" y="122" font-family="system-ui,sans-serif" font-size="12" font-weight="800" fill="#92400e">9 or 10 ft ceiling</text>
<text x="536" y="139" font-family="system-ui,sans-serif" font-size="11" fill="#78350f">Official SkyTrak figures</text>
</svg><figcaption>Illustrative side-view diagram drawn for this site, not to scale and not a survey of a real room. The wall gap shown is official SimSpace wording of 12 to 16 inches (care guide, 6 August 2024). The ceiling labels are official SkyTrak figures of 9 or 10 ft. Measure from the hitting mat under lights and door tracks.</figcaption></figure>''',
    "bay-layout-top": '''<figure class="diagram-box"><svg viewBox="0 0 800 430" role="img" aria-label="Illustrative top-down golf bay layout showing the official SimSpace wall gap and standing distance, official SkyTrak enclosure depth, and a hitting zone, not to scale">
<rect width="800" height="430" rx="10" fill="#f8fafc"/>
<rect x="36" y="48" width="728" height="300" fill="#fff" stroke="#94a3b8" stroke-width="2"/>
<rect x="36" y="48" width="48" height="300" fill="#fef3c7"/>
<text x="42" y="190" font-family="system-ui,sans-serif" font-size="11" font-weight="700" fill="#92400e" transform="rotate(-90 48 200)">12 to 16 in gap</text>
<rect x="84" y="58" width="10" height="280" fill="#0f4c35"/>
<text x="102" y="76" font-family="system-ui,sans-serif" font-size="12" font-weight="800" fill="#0f4c35">Impact screen</text>
<line x1="94" y1="200" x2="430" y2="200" stroke="#15803d" stroke-width="2"/>
<text x="118" y="188" font-family="system-ui,sans-serif" font-size="12" font-weight="700" fill="#166534">10 to 12 ft standing (SimSpace)</text>
<rect x="390" y="168" width="90" height="64" rx="4" fill="#16a34a" stroke="#14532d" stroke-width="1.5"/>
<text x="402" y="196" font-family="system-ui,sans-serif" font-size="11" font-weight="800" fill="#fff">Hitting zone</text>
<text x="408" y="212" font-family="system-ui,sans-serif" font-size="10" fill="#ecfccb">Mat / tee</text>
<line x1="740" y1="58" x2="740" y2="338" stroke="#d97706" stroke-width="2"/>
<text x="548" y="118" font-family="system-ui,sans-serif" font-size="11" font-weight="800" fill="#92400e">12 ft width suggested</text>
<text x="548" y="134" font-family="system-ui,sans-serif" font-size="10" fill="#78350f">Official SkyTrak, plus</text>
<text x="548" y="148" font-family="system-ui,sans-serif" font-size="10" fill="#78350f">1 to 2 ft if L and R share</text>
<line x1="36" y1="368" x2="620" y2="368" stroke="#1d4ed8" stroke-width="2"/>
<text x="180" y="392" font-family="system-ui,sans-serif" font-size="12" font-weight="800" fill="#1e40af">Official SkyTrak comfortable room depth: 17 ft</text>
<rect x="500" y="188" width="22" height="18" rx="3" fill="#15803d"/>
<text x="492" y="224" font-family="system-ui,sans-serif" font-size="10" font-weight="700" fill="#166534">Camera about 0.5 m beside (official R50)</text>
<rect x="700" y="188" width="26" height="18" rx="3" fill="#1d4ed8"/>
<text x="110" y="268" font-family="system-ui,sans-serif" font-size="10" fill="#1e40af">Radar depth behind the tee: Garmin R10 1.8 to 2.4 m, or Rapsodo 7.5 ft, plus official flight to the net.</text>
<text x="36" y="32" font-family="system-ui,sans-serif" font-size="13" font-weight="800" fill="#0f172a">Top-down bay (illustrative, not to scale)</text>
</svg><figcaption>Illustrative top-down diagram drawn for this site, not to scale and not a survey of a real room. Official SimSpace care guide (6 August 2024): 12 to 16 inches from the screen to any wall, and 10 to 12 ft standing distance. Official SkyTrak, re-read 30 Nov 2026: 12 ft of width generally suggested, plus 1 to 2 ft of width if left- and right-handed golfers share the bay, and a 17 ft comfortable room depth from SkyTrak's experience. Official Garmin R50: about 0.5 m beside the tee. Official Garmin R10: 1.8 to 2.4 m behind the tee and at least 2.4 m of ball flight. Official Rapsodo MLM2PRO FAQ, read 30 Nov 2026: 7.5 ft behind the ball, at least 8 ft to the net, a little more than 15 ft total.</figcaption></figure>''',
    "projector-throw": '''<figure class="diagram-box"><svg viewBox="0 0 800 340" role="img" aria-label="Illustrative projector throw diagram for a 2.4 metre wide image, using official BenQ 0.69 to 0.83 and official Optoma 0.49 to 1 throw ratios, not to scale">
<rect width="800" height="340" rx="10" fill="#f8fafc"/>
<text x="24" y="28" font-family="system-ui,sans-serif" font-size="13" font-weight="800" fill="#0f172a">Throw geometry for a 2.4 m wide 16:9 image (illustrative)</text>
<line x1="80" y1="50" x2="80" y2="250" stroke="#0f4c35" stroke-width="6"/>
<text x="24" y="156" font-family="system-ui,sans-serif" font-size="11" font-weight="800" fill="#0f4c35" transform="rotate(-90 28 160)">Screen</text>
<line x1="40" y1="50" x2="40" y2="250" stroke="#d97706" stroke-width="2"/>
<text x="16" y="270" font-family="system-ui,sans-serif" font-size="11" font-weight="700" fill="#92400e">2.4 m image</text>
<line x1="80" y1="50" x2="430" y2="140" stroke="rgba(21,128,61,0.35)" stroke-width="1.5"/>
<line x1="80" y1="250" x2="430" y2="160" stroke="rgba(21,128,61,0.35)" stroke-width="1.5"/>
<line x1="80" y1="50" x2="316" y2="140" stroke="rgba(29,78,216,0.35)" stroke-width="1.5" stroke-dasharray="5 4"/>
<line x1="80" y1="250" x2="316" y2="160" stroke="rgba(29,78,216,0.35)" stroke-width="1.5" stroke-dasharray="5 4"/>
<rect x="300" y="142" width="32" height="16" rx="3" fill="#1d4ed8"/>
<text x="300" y="128" font-family="system-ui,sans-serif" font-size="11" font-weight="700" fill="#1e40af">Optoma GT1080HDR</text>
<text x="300" y="178" font-family="system-ui,sans-serif" font-size="11" fill="#1e40af">Official 0.49:1, about 1.18 m</text>
<rect x="396" y="142" width="44" height="16" rx="3" fill="#0f4c35"/>
<text x="396" y="128" font-family="system-ui,sans-serif" font-size="11" font-weight="700" fill="#14532d">BenQ TH671ST / AH700ST</text>
<text x="396" y="178" font-family="system-ui,sans-serif" font-size="11" fill="#14532d">Official 0.69 to 0.83, about 1.66 to 1.99 m</text>
<text x="24" y="300" font-family="system-ui,sans-serif" font-size="12" fill="#334155">Planning rule already used on this site: throw distance equals official throw ratio times image width. These are planning figures, not a survey of your room.</text>
</svg><figcaption>Illustrative throw diagram drawn for this site, not to scale. Official BenQ TH671ST and AH700ST throw ratio: 0.69 to 0.83. Official Optoma GT1080HDR throw: 0.49:1 fixed. Worked distances for a 2.4 m wide 16:9 image are already published on the throw-ratio page: about 1.66 to 1.99 m (BenQ) and about 1.18 m (Optoma).</figcaption></figure>''',
    "ceiling-swing": '''<figure class="diagram-box"><svg viewBox="0 0 800 340" role="img" aria-label="Illustrative side view of official SkyTrak nine foot and ten foot ceiling figures with a hitting mat, and an illustrative driver swing arc that is not a measured swing height">
<rect width="800" height="340" rx="10" fill="#f8fafc"/>
<text x="24" y="28" font-family="system-ui,sans-serif" font-size="13" font-weight="800" fill="#0f172a">Ceiling height at the tee (illustrative, not a measured swing)</text>
<rect x="60" y="50" width="680" height="240" fill="#fff" stroke="#94a3b8" stroke-width="2"/>
<line x1="60" y1="50" x2="740" y2="50" stroke="#d97706" stroke-width="2"/>
<text x="560" y="44" font-family="system-ui,sans-serif" font-size="11" font-weight="800" fill="#92400e">10 ft official SkyTrak</text>
<line x1="60" y1="74" x2="740" y2="74" stroke="#b45309" stroke-width="1.5" stroke-dasharray="6 4"/>
<text x="560" y="90" font-family="system-ui,sans-serif" font-size="11" font-weight="800" fill="#92400e">9 ft official SkyTrak</text>
<rect x="330" y="278" width="140" height="12" rx="2" fill="#16a34a"/>
<text x="360" y="274" font-family="system-ui,sans-serif" font-size="11" font-weight="700" fill="#14532d">Hitting mat</text>
<circle cx="400" cy="210" r="12" fill="none" stroke="#334155" stroke-width="2"/>
<line x1="400" y1="222" x2="400" y2="260" stroke="#334155" stroke-width="2"/>
<line x1="400" y1="232" x2="370" y2="250" stroke="#334155" stroke-width="2"/>
<line x1="400" y1="260" x2="382" y2="278" stroke="#334155" stroke-width="2"/>
<line x1="400" y1="260" x2="418" y2="278" stroke="#334155" stroke-width="2"/>
<path d="M370 250 C 300 160, 400 100, 520 150" fill="none" stroke="#f59e0b" stroke-width="3" stroke-dasharray="7 5"/>
<text x="84" y="150" font-family="system-ui,sans-serif" font-size="12" font-weight="700" fill="#b45309">Illustrative driver arc only</text>
<text x="84" y="168" font-family="system-ui,sans-serif" font-size="11" fill="#78350f">We have not measured a swing height.</text>
<text x="84" y="186" font-family="system-ui,sans-serif" font-size="11" fill="#78350f">Measure from the mat, under lights and door tracks.</text>
</svg><figcaption>Illustrative side view drawn for this site, not to scale. The two horizontal lines are official SkyTrak ceiling figures of 9 ft and 10 ft. The swing path is an illustration only; we have not measured a driver arc. Measure ceiling height from the hitting mat to the lowest obstruction, as the ceiling-height guide says.</figcaption></figure>''',
    "racing-ergo": '''<figure class="diagram-box"><svg viewBox="0 0 800 360" role="img" aria-label="Illustrative side view of a sim racing seat and frame, labelled with official Playseat Challenge and Next Level Racing F-GT footprints, not to scale and with no invented seating angles">
<rect width="800" height="360" rx="10" fill="#f8fafc"/>
<text x="24" y="28" font-family="system-ui,sans-serif" font-size="13" font-weight="800" fill="#0f172a">Seating and official footprints (illustrative, no invented angles)</text>
<line x1="40" y1="300" x2="760" y2="300" stroke="#94a3b8" stroke-width="2"/>
<rect x="80" y="100" width="224" height="200" fill="rgba(29,78,216,0.08)" stroke="#1d4ed8" stroke-width="2"/>
<text x="88" y="118" font-family="system-ui,sans-serif" font-size="11" font-weight="800" fill="#1e40af">NLR F-GT, GT layout</text>
<text x="88" y="134" font-family="system-ui,sans-serif" font-size="11" fill="#1e40af">Official 140 x 60 x 125 cm</text>
<rect x="80" y="140" width="272" height="160" fill="none" stroke="#1d4ed8" stroke-width="1.5" stroke-dasharray="6 4"/>
<text x="200" y="156" font-family="system-ui,sans-serif" font-size="11" font-weight="700" fill="#1e40af">Formula layout 170 x 60 x 100 cm</text>
<rect x="430" y="146" width="218" height="154" fill="rgba(22,163,74,0.10)" stroke="#15803d" stroke-width="2"/>
<text x="438" y="164" font-family="system-ui,sans-serif" font-size="11" font-weight="800" fill="#166534">Playseat Challenge ActiFit</text>
<text x="438" y="180" font-family="system-ui,sans-serif" font-size="11" fill="#166534">Official 136 x 54 x 96 cm, 9 kg</text>
<circle cx="200" cy="170" r="10" fill="none" stroke="#334155" stroke-width="2"/>
<line x1="200" y1="180" x2="200" y2="230" stroke="#334155" stroke-width="2"/>
<line x1="200" y1="198" x2="250" y2="190" stroke="#334155" stroke-width="2"/>
<rect x="248" y="182" width="28" height="14" rx="3" fill="#1e293b"/>
<text x="248" y="176" font-family="system-ui,sans-serif" font-size="10" fill="#334155">Wheel</text>
<line x1="200" y1="230" x2="230" y2="270" stroke="#334155" stroke-width="2"/>
<line x1="200" y1="230" x2="170" y2="270" stroke="#334155" stroke-width="2"/>
<rect x="155" y="270" width="30" height="10" rx="2" fill="#1e293b"/>
<text x="88" y="322" font-family="system-ui,sans-serif" font-size="12" font-weight="700" fill="#1e40af">Official F-GT maximum: 130 kg</text>
<text x="430" y="322" font-family="system-ui,sans-serif" font-size="11" fill="#334155">Set a position you can hold. We do not publish a maker seating angle or medical advice.</text>
</svg><figcaption>Illustrative seating diagram drawn for this site, not to scale. Official Playseat Challenge ActiFit size: 136 x 54 x 96 cm, 9 kg. Official Next Level Racing F-GT: 140 x 60 x 125 cm in GT layout, or 170 x 60 x 100 cm in Formula layout, with a 130 kg maximum. The seated figure is an illustration only; we do not invent a joint angle. Official Logitech G PRO floor-mounted pedal guidance, already cited on the seating page, is that 30 kg is likely the maximum unless the pedals are secured.</figcaption></figure>'''
,
    "flight-desk": '''<figure class="diagram-box"><svg viewBox="0 0 800 360" role="img" aria-label="Illustrative top view of a desk flight-sim layout and a dedicated cockpit footprint, labelled with official Logitech, Honeycomb, Thrustmaster and Next Level Racing sizes, not to scale">
<rect width="800" height="360" rx="14" fill="#f8faf8" stroke="#d1e3d6"/>
<text x="24" y="28" font-family="system-ui,sans-serif" font-size="14" font-weight="800" fill="#14532d">Desk layout (illustrative)</text>
<text x="430" y="28" font-family="system-ui,sans-serif" font-size="14" font-weight="800" fill="#14532d">Dedicated frame (illustrative)</text>
<!-- desk -->
<rect x="24" y="48" width="380" height="220" rx="8" fill="#fff" stroke="#166534" stroke-width="2"/>
<rect x="120" y="70" width="124" height="186" rx="6" fill="#dcfce7" stroke="#166534"/>
<text x="132" y="160" font-family="system-ui,sans-serif" font-size="11" font-weight="700" fill="#14532d">Logitech yoke</text>
<text x="132" y="176" font-family="system-ui,sans-serif" font-size="11" fill="#334155">Official 31 x 46.4 cm</text>
<rect x="260" y="120" width="70" height="70" rx="6" fill="#e0f2fe" stroke="#1e40af"/>
<text x="268" y="150" font-family="system-ui,sans-serif" font-size="10" font-weight="700" fill="#1e40af">Throttle</text>
<text x="268" y="164" font-family="system-ui,sans-serif" font-size="10" fill="#334155">17.5 x 17.5 cm</text>
<rect x="70" y="280" width="200" height="54" rx="6" fill="#fef3c7" stroke="#92400e"/>
<text x="80" y="302" font-family="system-ui,sans-serif" font-size="11" font-weight="700" fill="#92400e">Honeycomb Charlie pedals</text>
<text x="80" y="318" font-family="system-ui,sans-serif" font-size="11" fill="#334155">Official 498 x 457 mm, under the desk</text>
<!-- cockpit -->
<rect x="430" y="48" width="346" height="250" rx="8" fill="#fff" stroke="#1e3a8a" stroke-width="2"/>
<rect x="468" y="78" width="270" height="175" rx="6" fill="#dbeafe" stroke="#1e40af"/>
<text x="500" y="150" font-family="system-ui,sans-serif" font-size="12" font-weight="700" fill="#1e3a8a">NLR-S018 official size</text>
<text x="500" y="170" font-family="system-ui,sans-serif" font-size="12" fill="#1e3a8a">153 x 99 x 122 cm, 49.5 kg</text>
<text x="500" y="188" font-family="system-ui,sans-serif" font-size="11" fill="#334155">User height 120 to 210 cm</text>
<text x="500" y="204" font-family="system-ui,sans-serif" font-size="11" fill="#334155">Supported maximum 150 kg</text>
<text x="24" y="350" font-family="system-ui,sans-serif" font-size="11" fill="#334155">Sidestick alternative: official Thrustmaster TCA 195 x 195 x 225 mm. Honeycomb Alpha: 273 x 410 mm.</text>
</svg><figcaption>Illustrative diagram drawn for this site, not to scale. Official sizes shown: Logitech UK Flight Yoke 31 cm wide x 46.4 cm long and included throttle quadrant 17.5 x 17.5 cm; Honeycomb Charlie rudder pedals 498 x 457 mm; Honeycomb Alpha 273 x 410 mm; Thrustmaster TCA Sidestick 195 x 195 x 225 mm; Next Level Racing Flight Simulator (NLR-S018) 153 x 99 x 122 cm, 49.5 kg, supported user height 120 to 210 cm, supported maximum 150 kg. All official figures were read on 30 Nov 2026. The drawing is not a room plan and does not include a monitor stand.</figcaption></figure>''',

}

def html_sitemap_markup():
    """Grouped list of every public page, used by the /sitemap/ page."""
    groups = [
        ("Home", lambda path: path == "/"),
        ("Home golf", lambda path: path.startswith("/golf/")),
        ("Compare", lambda path: path.startswith("/compare/")),
        ("Sim racing", lambda path: path.startswith("/racing/")),
        ("Flight sim", lambda path: path.startswith("/flight/")),
        ("About this site", lambda path: path in {
            "/about/", "/how-we-research/", "/editorial-policy/", "/affiliate-disclosure/", "/privacy/", "/contact/", "/sitemap/", "/faq/", "/updated/",
        }),
    ]
    by_path = {pg["path"]: pg for pg in PAGES if pg["path"] != "/404.html"}
    parts = [
        '<p class="lede">Every page on [[SITE_NAME]], grouped by section.</p>'
    ]
    for heading, match in groups:
        items = [pg for path, pg in by_path.items() if match(path)]
        items.sort(key=lambda pg: (pg["path"].count("/"), pg["path"]))
        if not items:
            continue
        parts.append(f"<h2>{heading}</h2><ul>")
        for pg in items:
            label = "Home" if pg["path"] == "/" else sub_brand(pg.get("short") or pg["title"])
            desc = esc(sub_brand(pg["description"]))
            parts.append(f"<li>[[link:{pg['path']}|{label}]] — {desc}</li>")
        parts.append("</ul>")
    return "\n".join(parts)



def budget_json():
    cats = {
        "launch-monitor": "Launch monitors",
        "net": "Nets and cages",
        "mat": "Hitting mats",
        "enclosure": "Enclosures",
        "screen": "Impact screens",
        "projector": "Projectors",
        "putting-mat": "Putting mats",
        "monitor": "Monitors",
        "vr": "VR headsets",
        "wheel": "Wheel bases and kits",
        "pedals": "Pedals",
        "cockpit": "Cockpits",
        "seat": "Seats",
        "stand": "Wheel stands",
        "monitor-stand": "Monitor stands",
    }
    items = []
    for slug, p in PRODUCTS.items():
        raw = str(p["price"]).replace(",", "")
        items.append({
            "slug": slug,
            "name": p["name"],
            "cat": p["cat"],
            "cat_label": cats.get(p["cat"], p["cat"]),
            "price": raw,
            "currency": "GBP",
            "checked": checked_on(p),
            "source": f"{STORE_LABEL} listing snapshot",
        })
    items.extend(software_budget_items())
    return json.dumps(items, ensure_ascii=True)


def software_budget_items():
    """Dated official software or credit prices already cited on this site. Not Amazon snapshots."""
    return [
        {"slug": "gspro-annual", "name": "GSPro annual subscription", "cat": "software", "cat_label": "Software and credits", "price": "250.00", "currency": "USD", "checked": "30 Nov 2026", "source": "Official GSPro page", "period": "per year", "note": "US dollars as published. We have not converted this figure to sterling."},
        {"slug": "skytrak-essential", "name": "SkyTrak membership, Essential", "cat": "software", "cat_label": "Software and credits", "price": "99.99", "currency": "USD", "checked": "30 Nov 2026", "source": "Official SkyTrak membership page", "period": "per year", "note": "US dollars as published. We have not converted this figure to sterling. The ST MAX Amazon listing included one year of software when checked on 24 Nov 2026."},
        {"slug": "skytrak-core-foresight", "name": "SkyTrak membership, Core Foresight", "cat": "software", "cat_label": "Software and credits", "price": "299.99", "currency": "USD", "checked": "30 Nov 2026", "source": "Official SkyTrak membership page", "period": "per year", "note": "US dollars as published. We have not converted this figure to sterling."},
        {"slug": "skytrak-core-trackman", "name": "SkyTrak membership, Core Trackman", "cat": "software", "cat_label": "Software and credits", "price": "349.99", "currency": "USD", "checked": "30 Nov 2026", "source": "Official SkyTrak membership page", "period": "per year", "note": "US dollars as published. We have not converted this figure to sterling."},
        {"slug": "skytrak-elite", "name": "SkyTrak membership, Elite", "cat": "software", "cat_label": "Software and credits", "price": "599.99", "currency": "USD", "checked": "30 Nov 2026", "source": "Official SkyTrak membership page", "period": "per year", "note": "US dollars as published. We have not converted this figure to sterling."},
        {"slug": "square-credits-100", "name": "Square Golf course-play credits, 100", "cat": "software", "cat_label": "Software and credits", "price": "2.99", "currency": "GBP", "checked": "30 Nov 2026", "source": "Official Square Golf UK pricing page", "period": "100 credits (1 credit = 1 hole for 1 player)", "note": "Official Square UK pricing has no monthly subscription. A purchase includes 1,000 welcome credits. Practice modes are included."},
        {"slug": "square-credits-1000", "name": "Square Golf course-play credits, 1,000", "cat": "software", "cat_label": "Software and credits", "price": "19.99", "currency": "GBP", "checked": "30 Nov 2026", "source": "Official Square Golf UK pricing page", "period": "1,000 credits", "note": "Official Square UK pricing has no monthly subscription. A purchase includes 1,000 welcome credits."},
        {"slug": "shot-scope-lm1-app", "name": "Shot Scope LM1 mobile app", "cat": "software", "cat_label": "Software and credits", "price": "0.00", "currency": "GBP", "checked": "24 Nov 2026", "source": "Official Shot Scope UK LM1 page, recorded with the 24 Nov 2026 hardware check", "period": "no subscription for range and net data", "note": "Official wording is that the app is free with no subscription for range and net data, not virtual course play."},
    ]




SETTING_LABELS = {
    "both": "Indoor and outdoor",
    "indoor": "Indoor only",
    "outdoor": "Outdoor only",
    "check": "Check official page",
    "n/a": "n/a",
}

def compare_rows(kind):
    key = "launch_monitors" if kind == "lm" else "wheels"
    rows = []
    for item in COMPARE_ATTRS[key]:
        slug = item["slug"]
        p = PRODUCTS[slug]
        price_raw = str(p["price"]).replace(",", "")
        checked = checked_on(p)
        setting_key = item.get("setting_key", "")
        setting_label = SETTING_LABELS.get(setting_key, item.get("setting", ""))
        platforms = " ".join(item.get("platform_keys") or [])
        href = buy_href(slug)
        name = p["name"]
        if kind == "lm":
            rows.append(
                "<tr "
                f'data-name="{esc(name)}" data-price="{esc(price_raw)}" '
                f'data-checked="{esc(checked)}" data-placement="{esc(item["placement_key"])}" '
                f'data-setting="{esc(setting_key)}">'
                f'<td><a href="{href}" rel="sponsored nofollow noopener" target="_blank">{esc(name)}</a></td>'
                f"<td>{CUR_SYM}{esc(p['price'])}</td>"
                f"<td>{esc(checked)}</td>"
                f"<td>{esc(item['placement'])}</td>"
                f"<td>{esc(setting_label)}</td>"
                f"<td>{esc(item.get('platform', ''))}</td>"
                "</tr>"
            )
        else:
            rows.append(
                "<tr "
                f'data-name="{esc(name)}" data-price="{esc(price_raw)}" '
                f'data-checked="{esc(checked)}" data-platform="{esc(platforms)}" '
                f'data-placement="{esc(item.get("placement_key", ""))}">'
                f'<td><a href="{href}" rel="sponsored nofollow noopener" target="_blank">{esc(name)}</a></td>'
                f"<td>{CUR_SYM}{esc(p['price'])}</td>"
                f"<td>{esc(checked)}</td>"
                f"<td>{esc(item.get('placement', ''))}</td>"
                f"<td>{esc(item.get('platform', ''))}</td>"
                "</tr>"
            )
    return "\n".join(rows)


def page_excerpt(text, limit=180):
    text = re.sub(r"\[\[[^\]]*\]\]|<[^>]+>", " ", text)
    text = re.sub(r"\s+", " ", text).strip()
    if len(text) <= limit:
        return text
    cut = text[: limit + 1]
    if " " in cut:
        cut = cut.rsplit(" ", 1)[0]
    return cut.rstrip(" ,.;:") + "…"


def build_search_index():
    pages = []
    for pg in PAGES:
        if pg["path"] in ("/404.html",):
            continue
        title = sub_brand(pg["title"])
        desc = sub_brand(pg.get("description") or "")
        excerpt = page_excerpt(sub_brand(pg.get("body") or ""))
        pages.append({
            "title": title,
            "url": pg["path"],
            "description": desc,
            "excerpt": excerpt,
            "short": sub_brand(pg.get("short") or title),
        })
    return {"base": BASE_PATH, "pages": pages}



def page_short_title(path):
    for pg in PAGES:
        if pg["path"] == path:
            return sub_brand(pg.get("short") or pg["title"])
    return path


def page_blurb(path):
    for pg in PAGES:
        if pg["path"] == path:
            desc = sub_brand(pg.get("description") or "")
            if desc:
                return page_excerpt(desc, 140)
    return "A guide on this site."


def body_link_targets(body):
    targets = set(re.findall(r"\[\[link:([^|\]]+)\|", body))
    targets |= set(re.findall(r'href="\[\[BP\]\]([^"]+)"', body))
    return targets


_PILLAR_MAP_PATH = os.path.join(ROOT, "data", "pillar-map.json")
_PILLAR_RAW = json.load(open(_PILLAR_MAP_PATH)) if os.path.exists(_PILLAR_MAP_PATH) else {"clusters": []}


def _join_link_phrases(links):
    if not links:
        return ""
    if len(links) == 1:
        return links[0]
    if len(links) == 2:
        return f"{links[0]} and {links[1]}"
    return f"{', '.join(links[:-1])} and {links[-1]}"


def _insert_before_sources(body, html):
    m = re.search(r'(?is)<h2[^>]*>\s*(?:Sources|Official sources)\b', body)
    if m:
        return body[:m.start()] + html + body[m.start():]
    return body.rstrip() + "\n" + html


def resolve_clusters():
    known = {pg["path"] for pg in PAGES if pg["path"] != "/404.html"}
    out = []
    for raw in _PILLAR_RAW.get("clusters") or []:
        pillar = raw["pillar"]
        children = raw.get("children")
        if isinstance(children, str) and children.startswith("auto:"):
            prefix = children[5:]
            children = sorted(p for p in known if p.startswith(prefix) and p != pillar)
        else:
            children = [p for p in (children or []) if p in known and p != pillar]
        out.append({
            "id": raw.get("id") or pillar,
            "pillar": pillar,
            "label": raw.get("label") or pillar,
            "kind": raw.get("kind") or "topic",
            "children": children,
        })
    return out


CLUSTERS = resolve_clusters()


def _page_targets(pg, body):
    """Count only links that already appear in the page body.

    The related-card list is capped at three items, so a path sitting in
    pg['related'] is not necessarily rendered. Pillar completeness has to
    look at the body itself.
    """
    return body_link_targets(body)


def ensure_cluster_links(pg, body):
    """Make sure each pillar links to its children, and each child links back
    to its topic pillar and to two or three siblings. Section-root back-links
    are left to breadcrumbs, which already point at /golf/, /racing/, /flight/
    and /compare/.
    """
    path = pg["path"]
    if path in ("/", "/404.html"):
        return body
    additions = []
    for cluster in CLUSTERS:
        if cluster["pillar"] != path:
            continue
        have = _page_targets(pg, body)
        missing = [ch for ch in cluster["children"] if ch not in have]
        if not missing:
            continue
        items = "".join(
            f"<li>[[link:{ch}|{page_short_title(ch)}]]</li>" for ch in missing
        )
        additions.append(
            "<h2>More guides in this cluster</h2>\n"
            "<p>Further guides that belong with this page:</p>\n"
            f"<ul>\n{items}</ul>\n"
        )
    for cluster in CLUSTERS:
        if path not in cluster["children"]:
            continue
        have = _page_targets(pg, body)
        # Section roots already appear in breadcrumbs; do not repeat that back-link.
        needs_back = cluster["kind"] != "section" and cluster["pillar"] not in have
        siblings = [ch for ch in cluster["children"] if ch != path]
        have_sibs = [ch for ch in siblings if ch in have]
        want = 3 if len(have_sibs) == 0 else max(0, 2 - len(have_sibs))
        extra = [ch for ch in siblings if ch not in have][:want]
        if not needs_back and not extra:
            continue
        extra_links = [f"[[link:{ch}|{page_short_title(ch)}]]" for ch in extra]
        if needs_back and extra_links:
            sentence = (
                f'This guide sits in the [[link:{cluster["pillar"]}|{page_short_title(cluster["pillar"])}]] '
                f"cluster, alongside {_join_link_phrases(extra_links)}."
            )
        elif needs_back:
            sentence = (
                f'This guide sits in the [[link:{cluster["pillar"]}|{page_short_title(cluster["pillar"])}]] cluster.'
            )
        else:
            sentence = f"Other guides in this cluster include {_join_link_phrases(extra_links)}."
        additions.append(f"<p>{sentence}</p>\n")
    if not additions:
        return body
    return _insert_before_sources(body, "\n".join(additions))



def section_link_fallbacks(path):
    if path == "/404.html":
        return ["/golf/", "/racing/", "/flight/", "/tools/", "/search/", "/sitemap/"]
    if path.startswith("/racing/"):
        return [
            "/racing/sim-racing-room-size/",
            "/racing/sim-racing-for-beginners/",
            "/racing/wheel-stands-vs-cockpits/",
            "/racing/sim-racing-budget-tiers/",
            "/compare/",
        ]
    if path.startswith("/compare/"):
        return [
            "/compare/",
            "/compare/launch-monitors-and-wheels/",
            "/golf/room-size-guide/",
            "/racing/sim-racing-budget-tiers/",
        ]
    if path.startswith("/golf/"):
        return [
            "/golf/room-size-guide/",
            "/golf/planning-a-home-golf-simulator/",
            "/golf/golf-simulator-for-beginners/",
            "/golf/golf-simulators-under-1000/",
        ]
    if path.startswith("/flight/"):
        return [
            "/flight/start-here/",
            "/flight/room-and-desk-setup/",
            "/flight/msfs-2024-vs-x-plane-12/",
            "/flight/cockpit-rig-footprint/",
        ]
    return [
        "/about/",
        "/sitemap/",
        "/affiliate-disclosure/",
        "/privacy/",
        "/contact/",
        "/faq/",
        "/golf/",
        "/racing/",
        "/flight/",
        "/updated/",
    ]


def related_candidates(pg):
    items = []
    for row in pg.get("related") or []:
        items.append((row[0], row[1], row[2] if len(row) > 2 else page_blurb(row[0])))
    for href in section_link_fallbacks(pg["path"]):
        if href == pg["path"]:
            continue
        items.append((href, page_short_title(href), page_blurb(href)))
    return items


def ensure_related(pg):
    have = {pg["path"]}
    out = []
    for href, title, blurb in related_candidates(pg):
        if href in have:
            continue
        out.append((href, title, blurb))
        have.add(href)
        if len(out) >= 3:
            break
    return out


def ensure_contextual_links(pg, body):
    path = pg["path"]
    if path in ("/", "/404.html"):
        return body
    targets = body_link_targets(body)
    targets.discard(path)
    extras = []
    for href, title, _blurb in related_candidates(pg):
        if href in targets or href == path:
            continue
        extras.append((href, title))
        targets.add(href)
        if len(targets) >= 3:
            break
    if not extras:
        return body
    links = [f"[[link:{href}|{title}]]" for href, title in extras]
    if len(links) == 1:
        sentence = f"See also {links[0]}."
    elif len(links) == 2:
        sentence = f"See also {links[0]} and {links[1]}."
    else:
        sentence = f"See also {', '.join(links[:-1])} and {links[-1]}."
    return body.rstrip() + f"\n<p>{sentence}</p>\n"



def fix_table_headers(html_text):
    """Give matrix tables a header on the first column, and row headers."""
    def one(table):
        thead = re.search(r"<thead>.*?</thead>", table, flags=re.S)
        if not thead:
            return table
        head = thead.group(0)
        if not re.search(r"<tr[^>]*>\s*<th(?:\s[^>]*)?></th>", head):
            def add_col(m):
                tag = m.group(0)
                return tag if "scope=" in tag else tag[:-1] + ' scope="col">'
            head2 = re.sub(r"<th\b[^>]*>", add_col, head)
            return table[: thead.start()] + head2 + table[thead.end() :]
        head2 = re.sub(r"<th(?:\s[^>]*)?></th>", '<th scope="col">Topic</th>', head, count=1)
        def add_col(m):
            tag = m.group(0)
            return tag if "scope=" in tag else tag[:-1] + ' scope="col">'
        head2 = re.sub(r"<th\b[^>]*>", add_col, head2)
        table = table[: thead.start()] + head2 + table[thead.end() :]

        def tbody_fn(m):
            body = m.group(0)
            def row_fn(r):
                row = r.group(0)
                row = re.sub(r"(<tr[^>]*>)\s*<td>", r'\1<th scope="row">', row, count=1)
                # first close of the cell we just opened as a header
                row = re.sub(r"</td>", "</th>", row, count=1)
                return row
            return re.sub(r"<tr\b.*?</tr>", row_fn, body, flags=re.S)
        return re.sub(r"<tbody>.*?</tbody>", tbody_fn, table, flags=re.S)

    return re.sub(r"<table\b.*?</table>", lambda m: one(m.group(0)), html_text, flags=re.S)


def minify_asset(name, text):
    try:
        if name.endswith(".css"):
            import csscompressor
            return csscompressor.compress(text)
        if name.endswith(".js"):
            import rjsmin
            return rjsmin.jsmin(text)
    except Exception:
        return text
    return text



def annotate_priced_tables(body):
    """Add a visible last-checked caption to every table that shows a dated price."""

    def repl(m):
        table = m.group(0)
        if re.search(r"<caption\b", table, re.I):
            return table
        slugs = re.findall(r"\[\[price:([\w-]+)\]\]", table)
        dates = []
        seen = set()
        for slug in slugs:
            if slug not in PRODUCTS:
                continue
            d = checked_on(PRODUCTS[slug])
            if d not in seen:
                seen.add(d)
                dates.append(d)
        has_price = bool(slugs) or ("£" in table) or bool(re.search(r"data-checked=", table))
        if not has_price:
            return table
        if dates:
            if len(dates) == 1:
                note = (
                    f"Amazon UK prices in this table were last checked on {dates[0]}. "
                    "Prices change often, so confirm the live listing before you buy."
                )
            else:
                note = (
                    "Amazon UK prices in this table were last checked on "
                    + ", ".join(dates)
                    + ", depending on the item. Prices change often, so confirm the live listing before you buy."
                )
        elif re.search(r"data-checked=", table):
            note = (
                "Amazon UK prices in this table include a last-checked date in the date column. "
                "Prices change often, so confirm the live listing before you buy."
            )
        else:
            note = (
                "Where this table shows a sterling price, treat it as a dated snapshot "
                f"(site-wide hardware check {CFG['price_checked']}, unless a later date is given next to the item). "
                "Prices change often, so confirm the live listing before you buy."
            )
        return re.sub(
            r"(<table\b[^>]*>)",
            r'\1<caption class="table-price-note">' + note + "</caption>",
            table,
            count=1,
            flags=re.I,
        )

    return re.sub(r"<table\b.*?</table>", repl, body, flags=re.S | re.I)


_CHECK_SEG = re.compile(r"(</p>|</li>|</tr>|</h[1-6]>|(?<=[.?!])\s+(?=[A-Z<\[]))")

def resolve_checked_dates(body):
    """Round 14: give [[checked]] the product card's own date.

    Within one sentence, list item, paragraph or table row, if [[checked]]
    sits next to one or more [[price:ID]] macros, use that product's own
    check date (or a neutral pointer to the cards if the dates differ).
    Segments with no price macro keep the original site-wide check date.
    """
    body = re.sub(r"\[\[checked:([\w-]+)\]\]", lambda m: checked_on(PRODUCTS[m.group(1)]), body)
    if "[[checked]]" not in body:
        return body
    parts = _CHECK_SEG.split(body)
    out = []
    for seg in parts:
        if seg and "[[checked]]" in seg:
            ids = re.findall(r"\[\[price:([\w-]+)\]\]", seg)
            dates = {checked_on(PRODUCTS[i]) for i in ids if i in PRODUCTS}
            if len(dates) == 1:
                seg = seg.replace("[[checked]]", dates.pop())
            elif len(dates) > 1:
                seg = seg.replace("[[checked]]", "the date on each product card")
        out.append(seg)
    return "".join(out)

def render(body):

    body = body.replace("[[HTML_SITEMAP]]", html_sitemap_markup())
    body = body.replace("[[BUDGET_JSON]]", budget_json())
    if "[[BUILD_TIERS_JSON]]" in body:
        body = body.replace("[[BUILD_TIERS_JSON]]", pages_mod._mod_d28.build_tiers_json())
    body = body.replace("[[LM_COMPARE_ROWS]]", compare_rows("lm"))
    body = body.replace("[[WH_COMPARE_ROWS]]", compare_rows("wh"))
    body = sub_brand(body)
    body = re.sub(r"\[\[p:([\w-]+)\]\]", lambda m: product_card(m.group(1)), body)
    body = re.sub(
        r"\[\[btn:([\w-]+)\|([^\]]+)\]\]",
        lambda m: f'<a class="btn" href="{buy_href(m.group(1))}" rel="sponsored nofollow noopener" target="_blank">{esc(m.group(2))} &rarr;</a>',
        body,
    )
    body = re.sub(
        r"\[\[buy:([\w-]+)\|([^\]]+)\]\]",
        lambda m: f'<a href="{buy_href(m.group(1))}" rel="sponsored nofollow noopener" target="_blank">{esc(m.group(2))}</a>',
        body,
    )
    body = re.sub(r"\[\[aff:([\w-]+)\]\]", lambda m: html.escape(buy_href(m.group(1)), quote=True), body)
    body = annotate_priced_tables(body)
    body = resolve_checked_dates(body)
    body = re.sub(r"\[\[price:([\w-]+)\]\]", lambda m: f"{CUR_SYM}{PRODUCTS[m.group(1)]['price']}", body)
    body = re.sub(r"\[\[link:([^|\]]+)\|([^\]]+)\]\]", lambda m: f'<a href="{u(m.group(1))}">{esc(m.group(2))}</a>', body)
    body = re.sub(r"\[\[svg:([\w-]+)\]\]", lambda m: SVGS[m.group(1)], body)
    body = body.replace("[[checked]]", CFG["price_checked"]).replace("[[BP]]", BASE_PATH)
    body = re.sub(
        r'(?<![">=/])(https?://[^\s<]+[^\s<.,)])',
        lambda m: f'<a href="{m.group(1)}" rel="noopener" target="_blank">{m.group(1)}</a>',
        body,
    )
    body = body.replace("<th>", '<th scope="col">')
    return fix_table_headers(body)

LOGO_ICON = '''<svg viewBox="0 0 64 64" aria-hidden="true"><defs>
<linearGradient id="cBg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#0d4a33"/><stop offset="1" stop-color="#03150e"/></linearGradient>
<linearGradient id="cArc" x1="0" y1="1" x2="1" y2="0"><stop offset="0" stop-color="#f6e3a1"/><stop offset="1" stop-color="#d9a93a"/></linearGradient>
</defs>
<rect x="1.5" y="1.5" width="61" height="61" rx="18" fill="url(#cBg)"/>
<rect x="1.5" y="1.5" width="61" height="61" rx="18" fill="none" stroke="#d4a437" stroke-opacity="0.45" stroke-width="1.4"/>
<circle cx="32" cy="32" r="21" fill="none" stroke="#ffffff" stroke-width="2.4"/>
<path d="M32 11v4.5M32 48.5V53M11 32h4.5M48.5 32H53" stroke="#ffffff" stroke-width="2.4" stroke-linecap="round"/>
<circle cx="32" cy="32" r="13.5" fill="none" stroke="#34d399" stroke-opacity="0.8" stroke-width="1.6" stroke-dasharray="2.4 3.4"/>
<path d="M18.5 43C22 29 30.5 21.5 45 19" fill="none" stroke="url(#cArc)" stroke-width="3.6" stroke-linecap="round"/>
<circle cx="18.5" cy="43" r="3" fill="#ffffff"/>
<circle cx="45.5" cy="18.8" r="3" fill="#f6e3a1"/>
<circle cx="32" cy="32" r="2.6" fill="#34d399"/></svg>'''

DISC_SHORT = (
    'Amazon UK links on this page go straight to Amazon and carry no affiliate tag. '
    'The UK Associates account was closed on 30 Nov 2026, so those links do not currently earn a commission. '
    '<a href="{dl}">How this works</a>.'
)

def build_faq_html(faq):
    if not faq:
        return ""
    items = []
    for q, a in faq:
        items.append(
            f'<details class="faq-item"><summary>{esc(sub_brand(q))}</summary>'
            f'<div class="faq-body"><p>{render(a)}</p></div></details>'
        )
    return '<section class="faq-sec" aria-label="Frequently asked questions"><h2>Frequently asked questions</h2>' + "".join(items) + "</section>"

def build_related_html(rel):
    if not rel:
        return ""
    cards = []
    for path, title, blurb in rel:
        cards.append(
            f'<a class="card tile" href="{u(path)}"><div><h3>{esc(sub_brand(title))}</h3><p>{esc(sub_brand(blurb))}</p></div>'
            f'<span class="tile-cta">Read guide &rarr;</span></a>'
        )
    return '<section class="related-sec"><h2>Related guides &amp; comparisons</h2><div class="cards three">' + "".join(cards) + "</div></section>"


def locale_switch_html():
    """List live editions only. Do not emit links or hreflang for unbuilt locales."""
    locales = CFG.get("locales") or [{"code": LOCALE, "label": "UK", "live": True}]
    live_parts = []
    pending = []
    for loc in locales:
        label = loc.get("label") or loc.get("code")
        if loc.get("live"):
            if loc.get("code") == LOCALE:
                live_parts.append(f'<span aria-current="true">{esc(label)}</span>')
            elif loc.get("url"):
                live_parts.append(f'<a href="{esc(loc["url"])}">{esc(label)}</a>')
            else:
                live_parts.append(esc(label))
        else:
            pending.append(label)
    html_parts = ['<nav class="locale-switch" aria-label="Site edition">']
    if live_parts:
        html_parts.append(" · ".join(live_parts) if len(live_parts) > 1 else "".join(live_parts))
    if pending:
        if len(pending) == 1:
            note = f"{pending[0]} edition is not available yet"
        elif len(pending) == 2:
            note = f"{pending[0]} and {pending[1]} editions are not available yet"
        else:
            note = f"{', '.join(pending[:-1])} and {pending[-1]} editions are not available yet"
        html_parts.append(f'<span class="locale-soon">{esc(note)}</span>')
    html_parts.append("</nav>")
    return "".join(html_parts)


def hreflang_tags(path):
    """Only emit hreflang when at least two editions are live and have a URL."""
    locales = [loc for loc in (CFG.get("locales") or []) if loc.get("live") and loc.get("url")]
    if len(locales) < 2:
        return ""
    tags = []
    for loc in locales:
        href = loc["url"].rstrip("/") + path
        tags.append(f'<link rel="alternate" hreflang="{esc(loc.get("code") or "")}" href="{esc(href)}">')
    return "".join(tags)


def validate_json_ld(out_dir):
    """Parse every application/ld+json block and reject Review schema."""
    import pathlib
    errors = []
    for html_path in pathlib.Path(out_dir).rglob("*.html"):
        if html_path.name.startswith("google") and html_path.name.endswith(".html"):
            continue
        text = html_path.read_text()
        blocks = re.findall(r'<script type="application/ld\+json">(.*?)</script>', text, flags=re.S)
        if not blocks:
            errors.append(f"{html_path}: no JSON-LD blocks")
            continue
        has_faq_html = 'class="faq-sec"' in text
        has_faq_ld = False
        for raw in blocks:
            try:
                obj = json.loads(raw)
            except json.JSONDecodeError as exc:
                errors.append(f"{html_path}: JSON-LD parse error: {exc}")
                continue
            if not isinstance(obj, dict) or "@context" not in obj or "@type" not in obj:
                errors.append(f"{html_path}: JSON-LD missing @context or @type")
                continue
            typ = obj.get("@type")
            if typ in ("Review", "AggregateRating"):
                errors.append(f"{html_path}: forbidden Review/AggregateRating schema")
            if typ == "FAQPage":
                has_faq_ld = True
        if has_faq_html and not has_faq_ld:
            errors.append(f"{html_path}: FAQ section without FAQPage JSON-LD")
    if errors:
        raise SystemExit("JSON-LD check failed:\n" + "\n".join(errors))
    print(f"JSON-LD parse check: all blocks valid under {out_dir}")


def layout(pg, body):
    path = pg["path"]
    raw_title = sub_brand(pg["title"])
    title = raw_title if (path == "/" or NAME in raw_title) else f"{raw_title} | {NAME}"
    if len(title) > 60:
        title = raw_title
    desc = sub_brand(pg["description"])
    h1_text = sub_brand(pg["h1"] if "h1" in pg else pg["title"])
    # 404 stays noindex even after go-live; every other page follows config.json.
    robots = '<meta name="robots" content="noindex, nofollow">' if (CFG["noindex"] or path == "/404.html") else '<meta name="robots" content="index, follow">'
    live = [s for s in SECTIONS if s["live"]]

    def cur(p):
        return ' aria-current="page"' if path.startswith(p) and p != "/" else ""

    nav_links = []
    for s in live:
        cls = ' class="nav-hi"' if s.get("highlight") else ""
        nav_links.append(f'<a href="{u(s["path"])}"{cls}{cur(s["path"])}>{esc(s["name"])}</a>')
    nav_links.append(f'<a href="{u("/about/")}"{cur("/about/")}>About</a>')
    nav = "".join(nav_links)

    crumbs = pg.get("crumbs", [])
    crumb_html = ""
    ld = [
        {"@context": "https://schema.org", "@type": "Organization", "name": NAME, "url": full("/"), "logo": full("/logo.png")},
        {"@context": "https://schema.org", "@type": "WebSite", "name": NAME, "url": full("/"), "inLanguage": "en-GB", "dateModified": CFG["updated"]},
    ]
    if path != "/":
        items = [("Home", "/")] + crumbs + [(sub_brand(pg.get("short", raw_title)), path)]
        crumb_html = (
            '<p class="crumbs">'
            + " &rsaquo; ".join(
                (f'<a href="{u(p)}">{esc(n)}</a>' if i < len(items) - 1 else esc(n))
                for i, (n, p) in enumerate(items)
            )
            + "</p>"
        )
        ld.append(
            {
                "@context": "https://schema.org",
                "@type": "BreadcrumbList",
                "itemListElement": [
                    {"@type": "ListItem", "position": i + 1, "name": n, "item": full(p)}
                    for i, (n, p) in enumerate(items)
                ],
            }
        )
    if pg.get("type") == "article":
        ld.append(
            {
                "@context": "https://schema.org",
                "@type": "Article",
                "headline": raw_title,
                "description": desc,
                "datePublished": CFG["published"],
                "dateModified": CFG["updated"],
                "inLanguage": "en-GB",
                "author": {"@type": "Organization", "name": NAME, "url": full("/")},
                "publisher": {"@type": "Organization", "name": NAME, "logo": {"@type": "ImageObject", "url": full("/logo.png")}},
                "mainEntityOfPage": full(path),
                "image": full(og_path(path)),
            }
        )
    if pg.get("faq"):
        ld.append(
            {
                "@context": "https://schema.org",
                "@type": "FAQPage",
                "mainEntity": [
                    {
                        "@type": "Question",
                        "name": sub_brand(q),
                        "acceptedAnswer": {
                            "@type": "Answer",
                            "text": re.sub(r"<[^>]+>", "", render(a)),
                        },
                    }
                    for q, a in pg["faq"]
                ],
            }
        )
    if pg.get("itemlist"):
        ld.append(
            {
                "@context": "https://schema.org",
                "@type": "ItemList",
                "name": raw_title,
                "itemListElement": [
                    {
                        "@type": "ListItem",
                        "position": i + 1,
                        "name": sub_brand(n),
                        "url": target if target.startswith("http") else full(target),
                    }
                    for i, (n, target) in enumerate(pg["itemlist"])
                ],
            }
        )

    if pg.get("tool"):
        ld.append(
            {
                "@context": "https://schema.org",
                "@type": "WebApplication",
                "name": raw_title,
                "description": desc,
                "url": full(path),
                "applicationCategory": "UtilitiesApplication",
                "operatingSystem": "Any",
                "inLanguage": "en-GB",
                "offers": {"@type": "Offer", "price": "0", "priceCurrency": "GBP"},
            }
        )
    if pg.get("howto"):
        ht = pg["howto"]
        ld.append(
            {
                "@context": "https://schema.org",
                "@type": "HowTo",
                "name": sub_brand(ht["name"]),
                "description": desc,
                "step": [
                    {"@type": "HowToStep", "position": i + 1, "name": sub_brand(st_name), "text": sub_brand(st_text)}
                    for i, (st_name, st_text) in enumerate(ht["steps"])
                ],
            }
        )
    ldjson = "".join(f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>' for x in ld)
    has_links = f"{STORE}/dp/" in body or pg.get("disclosure", True)
    disc = f'<div class="disc-bar"><div class="wrap">{DISC_SHORT.format(name=esc(NAME), dl=u("/affiliate-disclosure/"))}</div></div>' if has_links else ""
    try:
        updated_display = __import__("datetime").datetime.strptime(CFG["updated"], "%Y-%m-%d").strftime("%-d %b %Y")
    except ValueError:
        updated_display = CFG["updated"]
    dated = (
        f'<p class="meta">Last updated <time datetime="{CFG["updated"]}">{updated_display}</time>. '
        f'{STORE_LABEL} prices were checked on the date shown on each product card (site-wide check {CFG["price_checked"]}) and can change. '
        f"Researched from makers' published documents and {STORE_LABEL} listings. We have not tested these products.</p>"
        if path != "/404.html"
        else ""
    )
    da_html = ""
    if pg.get("direct_answer"):
        dq, da_body = pg["direct_answer"]
        da_html = (
            f'<section class="aeo-answer" aria-label="Quick answer">'
            f'<span class="aeo-label">Quick answer</span>'
            f'<h2>{esc(sub_brand(dq))}</h2>'
            f'<p>{render(da_body)}</p></section>'
        )
    hero_html = ""
    h1_block = f"<h1>{esc(h1_text)}</h1>"
    if pg.get("hero"):
        hero = pg["hero"]
        variant = f' {hero["variant"]}' if hero.get("variant") else ""
        ctas = ""
        if hero.get("cta_primary"):
            lbl, href = hero["cta_primary"]
            ctas += f'<a class="btn-hero" href="{u(href)}">{esc(lbl)} &rarr;</a>'
        if hero.get("cta_secondary"):
            lbl, href = hero["cta_secondary"]
            ctas += f'<a class="btn-hero-sec" href="{u(href)}">{esc(lbl)}</a>'
        stats = "".join(f"<span><strong>{esc(v)}</strong> {esc(k)}</span>" for v, k in hero.get("stats", []))
        art = f'<div class="hero-art">{SVGS[hero["svg"]]}</div>' if hero.get("svg") else ""
        hero_html = (
            f'<section class="hero{variant}"><div class="wrap"><div class="hero-grid">'
            f'<div><div class="eyebrow">{esc(sub_brand(hero["eyebrow"]))}</div>'
            f'<h1>{esc(h1_text)}</h1>'
            f'<p class="hero-lede">{esc(sub_brand(hero["lede"]))}</p>'
            + (f'<div class="hero-actions">{ctas}</div>' if ctas else "")
            + (f'<div class="hero-stats">{stats}</div>' if stats else "")
            + f'</div>{art}</div></div></section>'
        )
        h1_block = ""

    faq_html = build_faq_html(pg.get("faq"))
    rel_html = build_related_html(ensure_related(pg))
    foot_nav = "".join(
        f'<a href="{u(p)}">{n}</a>'
        for n, p in [
            ("Home golf", "/golf/"),
            ("Compare brands", "/compare/"),
            ("Sim racing", "/racing/"),
            ("Flight sim", "/flight/"),
            ("Updates", "/updated/"),
            ("Feeds", "/updated/#feeds"),
            ("About", "/about/"),
            ("How we research", "/how-we-research/"),
            ("Editorial policy", "/editorial-policy/"),
            ("Affiliate disclosure", "/affiliate-disclosure/"),
            ("Privacy", "/privacy/"),
            ("Sitemap", "/sitemap/"),
            ("Search", "/search/"),
            ("Tools", "/tools/"),
            ("Contact", "/contact/"),
        ]
    )
    wordmark_html = (
        f'<span>{esc(P1)}</span>{WM_GAP}<span class="brand-accent">{esc(P2)}</span>'
        if P2 else f'<span>{esc(P1)}</span>'
    )
    needs_js = path == "/search/" or any(
        marker in body
        for marker in (
            'class="room-tool',
            "data-filter",
            "data-sort",
            'id="search-results"',
            'id="print-checklist"',
            "throw-tool",
            "data-bsc",
            "data-fbc",
            "data-rbc",
            "data-spp",
            'id="guide-quiz"',
            'id="budget-calculator"',
            'id="bay-budget"',
            'id="build-config"',
            'id="setup-plan"',
        )
    )
    js_tag = f'<script src="{u("/app.js")}" defer></script>' if needs_js else ""

    return f'''<!DOCTYPE html>
<html lang="{esc(LOCALE)}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{esc(title)}</title><meta name="description" content="{esc(desc)}">{robots}
<link rel="canonical" href="{full(path)}">
{feed_link_tags(path)}<meta property="og:type" content="{"article" if pg.get("type")=="article" else "website"}"><meta property="og:site_name" content="{esc(NAME)}">
<meta property="og:title" content="{esc(raw_title)}"><meta property="og:description" content="{esc(desc)}">
<meta name="theme-color" content="#07261a">
<meta property="og:url" content="{full(path)}"><meta property="og:image" content="{full(og_path(path))}"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta property="og:locale" content="{esc(LOCALE.replace("-", "_"))}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{esc(raw_title)}"><meta name="twitter:description" content="{esc(desc)}"><meta name="twitter:image" content="{full(og_path(path))}">
<link rel="icon" href="{u("/favicon.svg")}" type="image/svg+xml"><link rel="apple-touch-icon" href="{u("/logo.png")}">{hreflang_tags(path)}[[CSS_TAGS]]
{ldjson}</head><body>
<a class="skip-link" href="#main-content">Skip to main content</a>
<header class="site"><div class="wrap"><a class="logo" href="{u("/")}">{LOGO_ICON}<span>{wordmark_html}</span></a><input class="nav-open" id="nav-open" type="checkbox"><label class="nav-toggle" for="nav-open">Menu</label><div class="nav-panel-body"><nav class="main" aria-label="Main">{nav}</nav>
<form class="site-search" role="search" action="{u("/search/")}" method="get">
<label class="visually-hidden" for="site-q">Search guides</label>
<input type="search" id="site-q" name="q" maxlength="120" autocomplete="off" placeholder="Search guides">
<button type="submit">Search</button>
</form></div></div></header>
{disc}{hero_html}
<main id="main-content"><div class="wrap">{crumb_html}<article>{h1_block}{dated}{da_html}{body}{faq_html}{rel_html}</article></div></main>
<footer class="site"><div class="wrap"><strong>{esc(NAME)}</strong> &middot; {esc(sub_brand(CFG["tagline"]))}<nav aria-label="Footer">{foot_nav}</nav>
{locale_switch_html()}
<p>Amazon UK links on this site go straight to Amazon and carry no affiliate tag. The UK Associates account was closed on 30 Nov 2026, so those links do not earn a commission. The original site-wide {esc(STORE_LABEL)} price check was {esc(CFG["price_checked"])}. Products added or re-checked later show their own date on the product card. Official store prices, when dated, are shown separately and stay in the currency the official page published. Prices and availability can change at any time; the price on Amazon at the time of purchase applies. We research products from makers' published documents and {esc(STORE_LABEL)} listings and have not tested them ourselves. See also <a href="{u("/how-we-research/")}">how we research</a> and the <a href="{u("/editorial-policy/")}">editorial policy</a>.</p>
<p>Amazon and the Amazon logo are trademarks of Amazon.com, Inc. or its affiliates.</p></div></footer>
{js_tag}</body></html>'''


def feed_section(path):
    if path.startswith("/golf/"):
        return "golf"
    if path.startswith("/racing/"):
        return "racing"
    if path.startswith("/flight/"):
        return "flight"
    if path.startswith("/compare/"):
        return "compare"
    return None


def feed_link_tags(path):
    """Alternate links for section RSS/Atom and the changelog JSON Feed."""
    tags = []
    sec = feed_section(path)
    labels = {
        "golf": "Home golf",
        "racing": "Sim racing",
        "flight": "Flight sim",
        "compare": "Compare",
    }
    if sec:
        tags.append(
            f'<link rel="alternate" type="application/rss+xml" title="{esc(NAME)} {labels[sec]} RSS" href="{full(f"/feeds/{sec}.xml")}">'
        )
        tags.append(
            f'<link rel="alternate" type="application/atom+xml" title="{esc(NAME)} {labels[sec]} Atom" href="{full(f"/feeds/{sec}.atom")}">'
        )
    if path in {"/", "/updated/", "/sitemap/"}:
        tags.append(
            f'<link rel="alternate" type="application/feed+json" title="{esc(NAME)} updates JSON Feed" href="{full("/feeds/updated.json")}">'
        )
    return ("\n".join(tags) + "\n") if tags else ""


def rfc3339_date(iso_day):
    """Turn a YYYY-MM-DD config date into an RFC 3339 timestamp."""
    return f"{iso_day}T00:00:00+00:00"


def rfc822_date(iso_day):
    from email.utils import format_datetime
    from datetime import datetime, timezone
    y, m, d = (int(x) for x in iso_day.split("-"))
    return format_datetime(datetime(y, m, d, tzinfo=timezone.utc))


def write_feeds():
    """Per-section RSS and Atom feeds, plus a JSON Feed for the changelog."""
    from datetime import datetime, timezone
    sections = [
        ("golf", "Home golf", lambda path: path.startswith("/golf/")),
        ("racing", "Sim racing", lambda path: path.startswith("/racing/")),
        ("flight", "Flight sim", lambda path: path.startswith("/flight/")),
        ("compare", "Compare", lambda path: path.startswith("/compare/")),
    ]
    feed_dir = os.path.join(OUT, "feeds")
    os.makedirs(feed_dir, exist_ok=True)
    public = [pg for pg in PAGES if pg["path"] != "/404.html"]
    updated = rfc3339_date(CFG["updated"])
    published = rfc3339_date(CFG["published"])
    rss_updated = rfc822_date(CFG["updated"])
    for slug, label, match in sections:
        items = [pg for pg in public if match(pg["path"])]
        items.sort(key=lambda pg: pg["path"])
        # RSS 2.0
        rss = [
            '<?xml version="1.0" encoding="UTF-8"?>',
            '<rss version="2.0" xmlns:atom="http://www.w3.org/2005/Atom">',
            "<channel>",
            f"<title>{xesc(NAME)} — {xesc(label)}</title>",
            f"<link>{xesc(full('/' + slug + '/'))}</link>",
            f"<description>{xesc(f'UK home-simulator guides in the {label} section of {NAME}. Official or dated figures only.')}</description>",
            f"<language>{xesc(LOCALE.lower())}</language>",
            f"<lastBuildDate>{xesc(rss_updated)}</lastBuildDate>",
            f'<atom:link href="{xesc(full(f"/feeds/{slug}.xml"))}" rel="self" type="application/rss+xml"/>',
        ]
        for pg in items:
            rss.extend([
                "<item>",
                f"<title>{xesc(sub_brand(pg['title']))}</title>",
                f"<link>{xesc(full(pg['path']))}</link>",
                f"<guid isPermaLink=\"true\">{xesc(full(pg['path']))}</guid>",
                f"<pubDate>{xesc(rss_updated)}</pubDate>",
                f"<description>{xesc(sub_brand(pg['description']))}</description>",
                "</item>",
            ])
        rss.extend(["</channel>", "</rss>", ""])
        open(os.path.join(feed_dir, f"{slug}.xml"), "w").write("\n".join(rss))
        # Atom 1.0
        atom = [
            '<?xml version="1.0" encoding="UTF-8"?>',
            f'<feed xmlns="http://www.w3.org/2005/Atom">',
            f"<title>{xesc(NAME)} — {xesc(label)}</title>",
            f'<link href="{xesc(full("/" + slug + "/"))}" rel="alternate"/>',
            f'<link href="{xesc(full(f"/feeds/{slug}.atom"))}" rel="self"/>',
            f"<id>{xesc(full('/' + slug + '/'))}</id>",
            f"<updated>{xesc(updated)}</updated>",
        ]
        for pg in items:
            atom.extend([
                "<entry>",
                f"<title>{xesc(sub_brand(pg['title']))}</title>",
                f'<link href="{xesc(full(pg["path"]))}"/>',
                f"<id>{xesc(full(pg['path']))}</id>",
                f"<updated>{xesc(updated)}</updated>",
                f"<published>{xesc(published)}</published>",
                f"<summary>{xesc(sub_brand(pg['description']))}</summary>",
                "</entry>",
            ])
        atom.extend(["</feed>", ""])
        open(os.path.join(feed_dir, f"{slug}.atom"), "w").write("\n".join(atom))

    changelog_path = os.path.join(ROOT, "data", "changelog.json")
    if os.path.exists(changelog_path):
        changelog = json.load(open(changelog_path))
    else:
        changelog = {"items": []}
    jf = {
        "version": "https://jsonfeed.org/version/1.1",
        "title": f"{NAME} updates",
        "home_page_url": full("/updated/"),
        "feed_url": full("/feeds/updated.json"),
        "description": f"Dated changelog for {NAME}. Prices remain snapshots; official figures keep the date they were read.",
        "language": LOCALE,
        "items": [],
    }
    for item in changelog.get("items", []):
        jf["items"].append({
            "id": item.get("id") or item.get("url") or item.get("title"),
            "url": full(item.get("url") or "/updated/"),
            "title": item.get("title"),
            "content_text": item.get("content_text"),
            "date_published": item.get("date_published"),
        })
    open(os.path.join(feed_dir, "updated.json"), "w").write(json.dumps(jf, ensure_ascii=True, indent=2) + "\n")


def main():
    global SOURCE_CSS
    SOURCE_CSS = open(os.path.join(ROOT, "static", "style.css")).read()
    deferred_css = {}
    preserved = []
    if os.path.exists(OUT):
        for name in os.listdir(OUT):
            if name.startswith("google") and name.endswith(".html"):
                preserved.append((name, open(os.path.join(OUT, name), "rb").read()))
        shutil.rmtree(OUT)
    os.makedirs(OUT)
    for f in os.listdir(os.path.join(ROOT, "static")):
        src = os.path.join(ROOT, "static", f)
        dest = os.path.join(OUT, f)
        if f.endswith((".css", ".js")):
            open(dest, "w").write(minify_asset(f, open(src).read()))
        else:
            shutil.copy(src, dest)
    for src_dir in (os.path.join(ROOT, "static"), ROOT):
        for name in os.listdir(src_dir) if os.path.isdir(src_dir) else []:
            if name.startswith("google") and name.endswith(".html"):
                shutil.copy(os.path.join(src_dir, name), os.path.join(OUT, name))
    for name, data in preserved:
        dest = os.path.join(OUT, name)
        if not os.path.exists(dest):
            open(dest, "wb").write(data)
    open(os.path.join(OUT, ".nojekyll"), "w").close()
    urls = []
    for pg in PAGES:
        body = render(ensure_contextual_links(pg, ensure_cluster_links(pg, pg["body"])))
        da = pg.get("direct_answer")
        da_text = (da[0] + " " + da[1]) if da else ""
        faq_text = " ".join(q + " " + a for q, a in pg.get("faq", [])) + " " + da_text
        raw_check = sub_brand(
            re.sub(r"\[\[[^\]]*\]\]|<[^>]+>", " ", pg["body"])
            + " " + pg["title"]
            + " " + pg["description"]
            + " " + faq_text
        )
        m = BLOCK.search(raw_check)
        assert not m, f"blocked word in {pg['path']}: {m.group(0) if m else ''}"
        doc = layout(pg, body)
        doc, css_name, css_text = attach_css(doc, SOURCE_CSS, u)
        if css_name:
            deferred_css[css_name] = css_text
        target = (
            os.path.join(OUT, pg["path"].strip("/"), "index.html")
            if pg["path"] != "/404.html"
            else os.path.join(OUT, "404.html")
        )
        os.makedirs(os.path.dirname(target), exist_ok=True)
        open(target, "w").write(doc)
        if pg["path"] != "/404.html":
            urls.append(pg["path"])
    sm = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    for p in urls:
        sm.append(f"<url><loc>{xesc(full(p))}</loc><lastmod>{CFG['updated']}</lastmod></url>")
    sm.append("</urlset>")
    open(os.path.join(OUT, "sitemap.xml"), "w").write("\n".join(sm) + "\n")
    write_feeds()
    if CFG["noindex"]:
        robots = (
            "# Preview build: keep search and AI crawlers out until the real domain is live.\n"
            "# At go-live (noindex=false), Googlebot, Bingbot, OAI-SearchBot, ChatGPT-User, GPTBot, PerplexityBot, ClaudeBot, Claude-SearchBot, Applebot and Google-Extended are explicitly allowed (see robots.launch.txt).\n"
            "User-agent: *\nDisallow: /\n"
        )
    else:
        ai_bots = ["Googlebot", "Bingbot", "OAI-SearchBot", "ChatGPT-User", "GPTBot", "PerplexityBot", "ClaudeBot", "Claude-SearchBot", "Applebot", "Google-Extended"]
        bot_rules = "\n".join(f"User-agent: {b}\nAllow: /\n" for b in ai_bots)
        robots = f"{bot_rules}\nUser-agent: *\nAllow: /\n\nSitemap: {full('/sitemap.xml')}\n"
    open(os.path.join(OUT, "robots.txt"), "w").write(robots)

    llms_lines = [
        f"# {NAME}",
        f"> {sub_brand(CFG['tagline'])}. Last updated {CFG['updated']}.",
        "",
        f"{NAME} publishes factual UK buying and room-sizing guides for home golf simulator bays, sim racing rigs and home flight simulators. "
        f"Every measurement and specification is cited from manufacturers' manuals, official product pages, and {STORE_LABEL} listings. The site-wide price check was {CFG['price_checked']}; later snapshots are dated on the product card. "
        "We do not test products hands-on and do not publish star ratings or review scores.",
        "",
    ]
    # Group the directory so AI search tools can find comparisons, tools and each topic quickly.
    llms_groups = [
        ("Home and comparison hubs", []),
        ("Interactive tools", []),
        ("Golf simulator guides", []),
        ("Sim racing guides", []),
        ("Flight simulator guides", []),
        ("Site information", []),
    ]
    llms_tools = {
        "/tools/",
        "/search/",
        "/golf/golf-bay-calculator/",
        "/golf/budget-build-configurator/",
        "/golf/budget-builder/",
        "/golf/garage-room-fit-checker/",
        "/golf/screen-and-throw-calculator/",
        "/golf/first-year-cost-planner/",
        "/golf/beginner-setup-checklist/",
        "/racing/room-fit-checker/",
        "/golf/viewing-distance-planner/",
        "/golf/room-darkness-planner/",
        "/racing/seating-and-pedal-planner/",
        "/golf/golf-simulator-acoustics/",
        "/flight/room-fit-checker/",
        "/flight/beginner-setup-checklist/",
        "/racing/beginner-setup-checklist/",
        "/tools/setup-plan/",
    }
    llms_info = {"/faq/", "/sitemap/", "/glossary/", "/updated/", "/how-we-research/", "/editorial-policy/",
                 "/about/", "/affiliate-disclosure/", "/privacy/", "/contact/"}
    for pg in PAGES:
        path = pg["path"]
        if path == "/404.html":
            continue
        p_title = sub_brand(pg["title"])
        p_desc = sub_brand(pg["description"])
        line = f"- [{p_title}]({full(path)}): {p_desc}"
        if path in llms_tools:
            idx = 1
        elif path in llms_info:
            idx = 5
        elif path == "/" or path.startswith("/compare/"):
            idx = 0
        elif path.startswith("/golf/"):
            idx = 2
        elif path.startswith("/racing/"):
            idx = 3
        elif path.startswith("/flight/"):
            idx = 4
        else:
            idx = 5
        llms_groups[idx][1].append(line)
    for g_title, g_lines in llms_groups:
        if not g_lines:
            continue
        if llms_lines[-1] != "":
            llms_lines.append("")
        llms_lines.append(f"## {g_title}")
        llms_lines.extend(g_lines)
    llms_lines.extend(["", "## Sitemap", "", f"- [sitemap.xml]({full('/sitemap.xml')})"])
    open(os.path.join(OUT, "llms.txt"), "w").write("\n".join(llms_lines) + "\n")
    if CFG.get("custom_domain") and not CFG["noindex"]:
        open(os.path.join(OUT, "CNAME"), "w").write(CFG["custom_domain"] + "\n")
    css_dir = os.path.join(OUT, "css")
    if deferred_css:
        os.makedirs(css_dir, exist_ok=True)
        for name, text in deferred_css.items():
            open(os.path.join(css_dir, name), "w").write(text)
    validate_json_ld(OUT)
    index = build_search_index()
    open(os.path.join(OUT, "search-index.json"), "w").write(json.dumps(index, ensure_ascii=True, indent=2) + "\n")
    print(f"Built {len(urls)} pages into docs/ (noindex={CFG['noindex']}, base={BASE_URL}, name={NAME}, search={len(index['pages'])}, css={len(deferred_css)} deferred)")

if __name__ == "__main__":
    main()
