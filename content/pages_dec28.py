# 28 Dec 2026 upgrade: golf bay calculator, budget build configurator, and deeper money pages.
# Official maker figures already cited on this site, plus dated Amazon UK snapshots. No tests, no ratings.

import json
import os

_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
_PRODUCTS = {p["slug"]: p for p in json.load(open(os.path.join(_ROOT, "data", "products.json")))}

GOLF = [("Home golf", "/golf/")]
RACING = [("Sim racing", "/racing/")]


def _price(slug):
    return float(str(_PRODUCTS[slug]["price"]).replace(",", ""))


def _money(v):
    return "£{:,.2f}".format(v)


def _checked(slug):
    return _PRODUCTS[slug].get("checked") or "24 Nov 2026"


def _page(path, q, a, title, short, crumbs, desc, faq, related, body, **extra):
    d = dict(path=path, direct_answer=(q, a), title=title, short=short, crumbs=crumbs,
             type="article", description=desc, faq=faq, related=related, body=body)
    d.update(extra)
    return d


# ---------------------------------------------------------------- calculator
CALC_TOOL = '''<div class="room-tool" id="room-checker" data-bay-calculator="1">
<h2>Enter your room</h2>
<p class="small">Use metres or feet and inches. Measure the ceiling from the top of the hitting mat to the lowest beam, light or garage door track. Depth is the distance from the screen or net wall to the back wall. The results use only the SkyTrak, Rapsodo and Garmin figures already cited on this site. Conversions use 1 m = 3.28084 ft and are ours, not the maker's. Nothing is sent off this page.</p>
<fieldset class="room-units">
  <legend>Units</legend>
  <label><input type="radio" name="rm-units" value="m" checked> Metres</label>
  <label><input type="radio" name="rm-units" value="ft"> Feet and inches</label>
</fieldset>
<div class="preset-row">
  <button type="button" class="preset-btn" data-room-preset="2.40,2.80,5.00">Example 2.4 × 2.8 × 5.0 m</button>
  <button type="button" class="preset-btn" data-room-preset="2.80,5.00,5.40">Example 2.8 × 5.0 × 5.4 m</button>
  <button type="button" class="preset-btn" data-room-preset="2.40,3.20,3.80">Example 2.4 × 3.2 × 3.8 m</button>
  <button type="button" class="preset-btn" data-room-preset="3.10,3.80,5.20">Example 3.1 × 3.8 × 5.2 m</button>
</div>
<p class="small">The preset buttons fill example numbers only. They are not official UK garage or spare-room standards.</p>
<div class="room-inputs" data-unit-panel="m">
  <div class="room-field"><label for="rm-h">Ceiling height (m)</label><input id="rm-h" type="number" step="0.05" min="1.5" max="6" value="2.80" inputmode="decimal"></div>
  <div class="room-field"><label for="rm-w">Room width (m)</label><input id="rm-w" type="number" step="0.1" min="1.5" max="10" value="3.50" inputmode="decimal"></div>
  <div class="room-field"><label for="rm-d">Room depth (m)</label><input id="rm-d" type="number" step="0.1" min="1.5" max="12" value="4.90" inputmode="decimal"></div>
</div>
<div class="room-inputs" data-unit-panel="ft" hidden>
  <div class="room-field"><span>Ceiling height</span>
    <div class="room-ft-pair">
      <label for="rm-h-ft">ft</label><input id="rm-h-ft" type="number" step="1" min="0" max="20" value="9" inputmode="numeric">
      <label for="rm-h-in">in</label><input id="rm-h-in" type="number" step="1" min="0" max="11" value="2" inputmode="numeric">
    </div>
  </div>
  <div class="room-field"><span>Room width</span>
    <div class="room-ft-pair">
      <label for="rm-w-ft">ft</label><input id="rm-w-ft" type="number" step="1" min="0" max="40" value="11" inputmode="numeric">
      <label for="rm-w-in">in</label><input id="rm-w-in" type="number" step="1" min="0" max="11" value="6" inputmode="numeric">
    </div>
  </div>
  <div class="room-field"><span>Room depth</span>
    <div class="room-ft-pair">
      <label for="rm-d-ft">ft</label><input id="rm-d-ft" type="number" step="1" min="0" max="40" value="16" inputmode="numeric">
      <label for="rm-d-in">in</label><input id="rm-d-in" type="number" step="1" min="0" max="11" value="1" inputmode="numeric">
    </div>
  </div>
</div>
<div class="room-choices">
  <fieldset>
    <legend>Swing you want to clear</legend>
    <label><input type="radio" name="rm-swing" value="driver" checked> Full driver</label>
    <label><input type="radio" name="rm-swing" value="irons"> Irons and wedges only</label>
  </fieldset>
  <fieldset>
    <legend>Tallest golfer who will use the bay</legend>
    <label><input type="radio" name="rm-golfer" value="unknown" checked> Not sure</label>
    <label><input type="radio" name="rm-golfer" value="shorter"> About 5 ft 8 in (1.73 m) or under</label>
    <label><input type="radio" name="rm-golfer" value="taller"> Taller than about 5 ft 8 in</label>
  </fieldset>
  <fieldset>
    <legend>Who will use the bay</legend>
    <label><input type="radio" name="rm-hands" value="one" checked> One handedness</label>
    <label><input type="radio" name="rm-hands" value="both"> Left- and right-handed golfers</label>
  </fieldset>
  <fieldset hidden>
    <legend>Launch monitor type</legend>
    <label><input type="radio" name="rm-monitor" value="either" checked> Not sure yet</label>
  </fieldset>
</div>
<div class="bay-reco" id="bay-reco" role="status" aria-live="polite"><p class="small">Enable JavaScript to see which launch monitor type suits your room depth.</p></div>
<h3>Ceiling, width and depth against the makers' figures</h3>
<div class="room-results" id="room-fit-results" role="status" aria-live="polite"><p class="small">Enable JavaScript to compare your measurements live against the makers' figures below.</p></div>
</div>'''

CALCULATOR = _page(
    "/golf/golf-bay-calculator/",
    "Will a golf simulator fit my room, and should I use a radar or camera launch monitor?",
    "Enter the ceiling height, width and depth in metres or feet. The calculator compares them with the makers' published figures: SkyTrak says a 10 ft (3.05 m) ceiling typically offers ample clearance and many golfers say 9 ft (2.74 m) is enough, and generally suggests 12 ft (3.66 m) of width. For depth, Rapsodo's official MLM2PRO FAQ gives a little more than 15 ft (about 4.57 m) in total for a behind-the-ball radar unit, while a beside-the-ball camera unit does not need that space behind the golfer. The result suggests which launch monitor type suits the depth. It is a planning check, not a measurement of your swing.",
    "Golf bay calculator: room size, ceiling height and launch monitor type",
    "Golf bay calculator",
    GOLF,
    "Room size and ceiling height calculator for a home golf bay. Enter metres or feet, check swing clearance, and see whether a radar or camera launch monitor suits.",
    [
        ("What ceiling height does a golf simulator need?", "SkyTrak's official plan-your-space page says a 10 ft (3.05 m) ceiling typically offers ample clearance and that many golfers say 9 ft (2.74 m) is enough. Rapsodo says a 9 ft ceiling may suit golfers about 5 ft 8 in and under, and taller golfers may need 10 or 11 ft. Measure from the top of the hitting mat to the lowest thing overhead."),
        ("When does a behind-the-ball radar launch monitor fit?", "Only when the room is deep enough for the unit behind the golfer and the ball flight to the net. Garmin's R10 manual says 1.8 to 2.4 m behind the tee plus at least 2.4 m of ball flight. Rapsodo's official MLM2PRO FAQ says 7.5 ft behind the ball, at least 8 ft to the net, and a little more than 15 ft in total indoors."),
        ("When is a side-mounted camera launch monitor the better fit?", "When the room is too short for a radar unit behind the golfer but wide enough for a unit beside the tee. Garmin's R50 manual says about 0.5 m (1.5 ft) to the side of the tee. SkyTrak generally suggests 12 ft (3.66 m) of width, plus 1 to 2 ft if left- and right-handed golfers share the bay."),
        ("Does the calculator replace a swing test?", "No. Ceiling clearance depends on your height, your swing and the club. The makers suggest checking with a slow practice swing from the hitting position."),
    ],
    [
        ("/golf/room-size-guide/", "Room size guide", "The makers' figures behind this calculator, with the original room checker."),
        ("/golf/golf-simulator-ceiling-height/", "Ceiling height", "How to measure from the mat to the lowest point overhead."),
        ("/compare/radar-vs-camera-launch-monitors/", "Radar vs camera", "Behind-the-ball radar and beside-the-ball camera units compared."),
        ("/golf/budget-build-configurator/", "Budget build configurator", "Dated golf and sim racing baskets by budget band."),
        ("/golf/room-measuring-checklist/", "Measuring checklist", "A printable list of what to measure before you buy."),
    ],
    '''<p class="lede">Check whether a home golf bay fits your garage, spare room or loft, and which launch monitor type suits the depth. Enter your measurements, then compare the result with the makers' figures below.</p>
''' + CALC_TOOL + '''
<h2>How the calculator decides</h2>
<ol>
<li><strong>Swing clearance.</strong> The ceiling is compared with SkyTrak's official 9 ft (2.74 m) and 10 ft (3.05 m) wording. If you say the tallest golfer is taller than about 5 ft 8 in, the result repeats Rapsodo's note that taller golfers may need 10 or 11 ft.</li>
<li><strong>Width.</strong> Width is compared with SkyTrak's generally suggested 12 ft (3.66 m), plus 1 ft if left- and right-handed golfers share the bay.</li>
<li><strong>Depth and launch monitor type.</strong> If the depth meets Rapsodo's official total of a little more than 15 ft (about 4.57 m) for a behind-the-ball unit, either type can fit on depth. If it is shorter, a beside-the-ball camera unit is the type that does not need room behind the golfer. The result still checks the width for a side-mounted unit.</li>
</ol>
<p>The calculator does not know your swing. Stand where you would hit, make a slow practice swing with your driver, and check the ceiling, walls and lights, as SkyTrak suggests.</p>
[[svg:radar-vs-camera]]
<h2>Figures used</h2>
<div class="tbl"><table><thead><tr><th scope="col">Check</th><th scope="col">Figure</th><th scope="col">Source</th></tr></thead><tbody>
<tr><td>Ceiling, ample</td><td>10 ft (3.05 m) typically ample</td><td>SkyTrak plan-your-space page, re-read 30 Nov 2026</td></tr>
<tr><td>Ceiling, often enough</td><td>9 ft (2.74 m), many golfers say</td><td>SkyTrak plan-your-space page</td></tr>
<tr><td>Ceiling and golfer height</td><td>9 ft may suit golfers about 5 ft 8 in and under; taller golfers may need 10 or 11 ft</td><td>Rapsodo ceiling height article</td></tr>
<tr><td>Width</td><td>Generally 12 ft (3.66 m); add 1 to 2 ft for left- and right-handed golfers</td><td>SkyTrak plan-your-space page</td></tr>
<tr><td>Radar depth</td><td>1.8 to 2.4 m behind the tee plus at least 2.4 m ball flight</td><td>Garmin Approach R10 owner's manual</td></tr>
<tr><td>Radar depth, total</td><td>7.5 ft behind the ball, at least 8 ft to the net, a little more than 15 ft total</td><td>Rapsodo official golf FAQ, fetched 30 Nov 2026</td></tr>
<tr><td>Camera side placement</td><td>About 0.5 m (1.5 ft) to the side of the tee</td><td>Garmin Approach R50 owner's manual</td></tr>
<tr><td>Comfortable enclosure depth</td><td>17 ft (5.18 m), from SkyTrak's experience</td><td>SkyTrak plan-your-space page</td></tr>
</tbody></table></div>
<p>Next, price the parts with the [[link:/golf/budget-build-configurator/|budget build configurator]], or read the [[link:/golf/room-size-guide/|room size guide]] for the full explanation.</p>
<h2>Sources</h2><ul class="sources">
<li>SkyTrak, plan your space: https://www.skytrakgolf.com/pages/plan-your-space</li>
<li>Rapsodo, recommended ceiling height for golf simulators: https://rapsodo.com/blogs/golf/recommended-ceiling-height-for-golf-simulator</li>
<li>Rapsodo golf FAQ (MLM2PRO set-up and indoor space): https://rapsodo.com/pages/frequently-asked-golf-questions-faq</li>
<li>Garmin Approach R10 owner's manual, "Preparing for a Shot": https://www8.garmin.com/manuals/webhelp/GUID-E2BBF6BE-4276-436F-B697-59ABEFD61933/EN-US/GUID-88F65277-47D4-403D-8F79-719CAA256D6B.html</li>
<li>Garmin Approach R50 owner's manual (PDF): https://www8.garmin.com/manuals/webhelp/GUID-D31AA1A2-C026-46EB-9699-FA94F1E8AF0B/EN-US/Approach_R50_OM_EN-US.pdf</li>
</ul>''',
    howto={"name": "How to check a golf bay with the calculator", "steps": [
        ("Measure the ceiling from the mat", "Measure from the top of the hitting mat to the lowest beam, light or garage door track."),
        ("Measure width and depth", "Measure the width wall to wall, and the depth from the screen or net wall to the back wall."),
        ("Choose units and golfers", "Pick metres or feet and inches, the swing you want to clear, the tallest golfer and whether left- and right-handed golfers share the bay."),
        ("Read the launch monitor suggestion", "Check the suggested launch monitor type and each ceiling, width and depth card against the makers' figures."),
        ("Do a slow swing test", "Make a slow driver swing from the hitting position to confirm clearance."),
    ]},
)


# ---------------------------------------------------------------- configurator
GOLF_TIERS = [
    dict(id="g1", band="Around £1,000", name="Garage or spare-room net",
         items=["square-golf-indoor", "simspace-deluxe-net", "giraffyco-hitting-mat"],
         note="Beside-the-ball camera launch monitor with a framed net and a stance mat. No projector or screen.",
         alt=("rapsodo-mlm2pro", "hillman-pgm-3m-cage", "giraffyco-hitting-mat")),
    dict(id="g3", band="Around £3,000", name="Mid-tier projected garage bay",
         items=["garmin-approach-r10", "simspace-enclosure", "gosports-impact-screen", "benq-th671st", "giraffyco-hitting-mat"],
         note="Projected enclosure bay with a behind-the-ball radar unit, so the garage needs the official radar depth.",
         alt=("skytrak-st-max", "simspace-deluxe-net", "giraffyco-hitting-mat")),
    dict(id="g7", band="Around £7,000", name="Full enclosure with laser projector",
         items=["skytrak-st-max", "simspace-enclosure", "gosports-impact-screen", "benq-ah700st", "giraffyco-hitting-mat"],
         note="Beside-the-ball camera unit, enclosure, impact screen and the BenQ AH700ST laser projector.",
         alt=("square-golf-omni", "simspace-enclosure", "gosports-impact-screen", "benq-ah700st", "giraffyco-hitting-mat")),
    dict(id="g15", band="£15,000+ studio", name="Studio bay starting point",
         items=["garmin-approach-r50", "simspace-enclosure", "gosports-impact-screen", "benq-ah700st", "giraffyco-hitting-mat"],
         note="The highest dated launch monitor on this site, with the same enclosure, screen, laser projector and mat.",
         alt=None),
]
RACE_TIERS = [
    dict(id="r1", band="Under £500", name="Wheel stand and geared kit",
         items=["grefinity-wheel-stand", "logitech-g923"],
         note="You still need your own chair, and a desk or the stand's tray for the wheel.", alt=None),
    dict(id="r2", band="Under £500", name="Folding seat and geared kit",
         items=["playseat-challenge", "logitech-g923"],
         note="Official Playseat Challenge ActiFit size: 136 x 54 x 96 cm, 9 kg, folds away.", alt=None),
    dict(id="r3", band="Around £700", name="Foldable cockpit and direct drive bundle",
         items=["nlr-gtlite-pro", "moza-r5-bundle"],
         note="Official MOZA pages list the R5 at 5.5 Nm, for PC.", alt=None),
    dict(id="r4", band="Around £1,000", name="Frame, seat, direct drive and pedals",
         items=["gt-omega-prime-lite", "gt-omega-inertia-seat", "fanatec-csl-dd", "fanatec-csl-elite-pedals-v2"],
         note="Official Fanatec pages: the listed CSL DD is a PC base.", alt=None),
    dict(id="r5", band="Around £2,500", name="Cockpit, direct drive kit and triple screens",
         items=["nlr-f-gt", "logitech-g-pro-wheel", "logitech-g-pro-pedals", "nlr-elite-triple-stand", "asus-vg27aqml5a", "asus-vg27aqml5a", "asus-vg27aqml5a"],
         note="Logitech G PRO pedals are separate from the wheel kit. The triple stand is officially for three monitors from 21 to 43 inches.", alt=None),
]


def _tier_json():
    out = {"golf": [], "racing": []}
    for key, tiers in (("golf", GOLF_TIERS), ("racing", RACE_TIERS)):
        for t in tiers:
            items = []
            for slug in t["items"]:
                p = _PRODUCTS[slug]
                items.append({"slug": slug, "name": p["name"], "price": _price(slug), "checked": _checked(slug),
                              "href": "[[aff:" + slug + "]]"})
            row = {"id": t["id"], "band": t["band"], "name": t["name"], "note": t["note"], "items": items,
                   "total": round(sum(_price(s) for s in t["items"]), 2)}
            if t.get("alt"):
                row["alt"] = {"items": [_PRODUCTS[s]["name"] for s in t["alt"]],
                              "total": round(sum(_price(s) for s in t["alt"]), 2)}
            out[key].append(row)
    return json.dumps(out, ensure_ascii=True)


def _tier_table(tiers, alt_label):
    rows = []
    for t in tiers:
        parts = " + ".join(f'[[buy:{s}|{_PRODUCTS[s]["name"]}]] ({_money(_price(s))})' for s in t["items"])
        total = _money(sum(_price(s) for s in t["items"]))
        alt = ""
        if t.get("alt"):
            alt = " Alternative: " + " + ".join(_PRODUCTS[s]["name"] for s in t["alt"]) + f' ({_money(sum(_price(s) for s in t["alt"]))}).'
        rows.append(f'<tr><th scope="row">{t["band"]}: {t["name"]}</th><td>{parts}</td><td>{total}</td><td>{t["note"]}{alt}</td></tr>')
    return ('<div class="tbl"><table><thead><tr><th scope="col">Band</th><th scope="col">Dated parts</th>'
            '<th scope="col">Dated total</th><th scope="col">Notes</th></tr></thead><tbody>' + "".join(rows) + "</tbody></table></div>")


_G = {t["id"]: _money(sum(_price(s) for s in t["items"])) for t in GOLF_TIERS}
_R = {t["id"]: _money(sum(_price(s) for s in t["items"])) for t in RACE_TIERS}

CONFIGURATOR = _page(
    "/golf/budget-build-configurator/",
    "What does a home golf simulator or sim racing rig cost at each budget?",
    f"Using Amazon UK prices dated on each product card, the example golf baskets add up to {_G['g1']} for a camera launch monitor and framed net, {_G['g3']} for a projected garage bay with a Garmin R10, {_G['g7']} for a full enclosure with a SkyTrak ST MAX and laser projector, and {_G['g15']} for a studio starting point with a Garmin Approach R50. Example sim racing baskets run from {_R['r1']} for a wheel stand and Logitech G923 to {_R['r5']} for a cockpit, direct drive kit and triple screens. These are planning snapshots, not kits we have built.",
    "Budget build configurator: golf and sim racing tiers (UK)",
    "Budget build configurator",
    GOLF,
    "Pick a budget band for a home golf simulator or sim racing rig and see a dated UK parts basket, from a £1,000 net to a studio bay, plus sim racing tiers.",
    [
        ("How much is a basic home golf net setup?", f"The dated example of a Square Golf indoor launch monitor, SimSpace Deluxe net and GIRAFFYCO mat adds up to {_G['g1']}. A Rapsodo MLM2PRO with a 3 m cage and the same mat adds up to less. Prices are dated snapshots and exclude delivery."),
        ("Why is the £15,000+ studio basket lower than £15,000?", f"The dated parts on this site for that tier add up to {_G['g15']}. A studio budget above that would go on items we have not priced, such as a computer, installation, flooring, acoustic treatment or a larger enclosure. We have not invented prices for them."),
        ("Are software subscriptions included?", "No. Some launch monitors need a membership for virtual rounds. For example, the Amazon listings for the Garmin R10 and R50 say virtual rounds need an active Garmin Golf membership. Software prices we have dated are on the budget builder."),
        ("Do the sim racing tiers include a PC or console?", "No. The racing baskets are wheel, cockpit, seat and display hardware only. Check platform support for your PC, PlayStation or Xbox before you buy."),
    ],
    [
        ("/golf/budget-builder/", "Budget builder", "Pick individual parts and add up a dated basket."),
        ("/golf/budget-golf-simulator-builds/", "Budget golf simulator builds", "Example baskets by UK price band."),
        ("/racing/sim-racing-budget-tiers/", "Sim racing budget tiers", "Dated rig and wheel baskets."),
        ("/golf/golf-bay-calculator/", "Golf bay calculator", "Check ceiling, width and depth before choosing a tier."),
    ],
    '''<p class="lede">Choose golf or sim racing, then a budget band. The configurator shows an example basket built only from Amazon UK prices already dated on this site. It runs in your browser and nothing is sent off this page.</p>
<div class="callout">Totals are hardware only, at the dated snapshot price on each product card. They exclude delivery, software subscriptions, a computer, console or tablet, and installation. These are not kits we have built or tested.</div>
<div class="room-tool build-config" id="build-config">
<h2>Configure a dated basket</h2>
<fieldset class="room-units">
  <legend>What are you planning?</legend>
  <label><input type="radio" name="bc-hobby" value="golf" checked> Home golf simulator</label>
  <label><input type="radio" name="bc-hobby" value="racing"> Sim racing</label>
</fieldset>
<div class="bc-tiers" id="bc-tiers" role="group" aria-label="Budget band"></div>
<div class="bc-result" id="bc-result" role="status" aria-live="polite"><p class="small">Enable JavaScript to switch bands, or use the tables below.</p></div>
<script type="application/json" id="bc-data">[[BUILD_TIERS_JSON]]</script>
</div>
<h2>Golf simulator tiers (dated Amazon UK prices)</h2>
''' + _tier_table(GOLF_TIERS, "") + f'''
<p class="small">The £7,000 band is a planning band. The dated full-enclosure basket adds up to {_G['g7']}, which leaves room in that band for a computer, delivery or accessories we have not priced. The £15,000+ studio basket adds up to {_G['g15']} from dated parts; anything above that is for items we have not priced, so no figure is invented for them.</p>
<h2>Sim racing tiers (dated Amazon UK prices)</h2>
''' + _tier_table(RACE_TIERS, "") + '''
<h2>Before you copy a basket</h2>
<ul>
<li>Check the room first with the [[link:/golf/golf-bay-calculator/|golf bay calculator]]. A behind-the-ball radar unit needs the official depth behind the golfer.</li>
<li>Check the current price and seller, not only the dated snapshot.</li>
<li>Check software terms on the [[link:/golf/golf-simulator-software/|software and subscriptions]] guide.</li>
<li>For racing, check platform support on [[link:/racing/sim-racing-wheels-ps5-xbox-pc/|wheels for PS5, Xbox and PC]].</li>
</ul>
<p>To swap individual parts, use the [[link:/golf/budget-builder/|budget builder]].</p>
<h2>Sources</h2><ul class="sources">
<li>Amazon UK listings for each item, checked on the date shown on its product card (site-wide check 24 Nov 2026).</li>
<li>Playseat Challenge ActiFit official page: https://www.playseat.com/en-gb/products/playseat-challenge-actifit</li>
<li>SkyTrak, plan your space: https://www.skytrakgolf.com/pages/plan-your-space</li>
</ul>''',
)

DEC28_PAGES = [CALCULATOR, CONFIGURATOR]


def _insert_before_sources(body, html):
    body = body or ""
    marker = "<h2>Sources</h2>"
    if html.strip() in body:
        return body
    if marker in body:
        return body.replace(marker, html + "\n" + marker, 1)
    return body + html


def _add_related(page, rows):
    rel = page.setdefault("related", [])
    have = {r[0] for r in rel}
    for r in rows:
        if r[0] not in have:
            rel.append(r)
            have.add(r[0])


def _lm_table():
    rows = [
        ("shot-scope-lm1", "Behind the ball, about 1.4 to 1.5 m (55 in)", "Home net or range use, as described on the Shot Scope UK page", "Shot Scope app; no subscription on the terms we recorded"),
        ("garmin-approach-r10", "Behind the tee, 1.8 to 2.4 m, ball at least 2.4 m from the net", "Indoors or driving range (listing); IPX7 on the listing", "Garmin Golf app; virtual rounds need a Garmin Golf membership (listing)"),
        ("rapsodo-mlm2pro", "7.5 ft behind the ball; at least 8 ft to the net; a little more than 15 ft total", "Indoor and outdoor use discussed on official Rapsodo pages", "Rapsodo app; membership for full simulation tiers"),
        ("square-golf-indoor", "Beside the ball; official UK Home page placement figures", "Indoor only (official Square UK Home page)", "Square Golf software; official UK pricing page says no monthly fee"),
        ("square-golf-omni", "Beside the golfer; retailer figure about 14 to 20 in from the tee", "Indoor and outdoor (official Square UK comparison)", "Square Golf software"),
        ("skytrak-st-max", "Beside the ball", "Check official ST MAX placement and lighting notes", "SkyTrak app and membership plans; listing included 1 year of software when checked"),
        ("bushnell-lpi", "Indoor camera unit; 7 x 10 inch hitting zone on the official page", "Indoor only (official Bushnell LPi page)", "Foresight software"),
        ("garmin-approach-r50", "About 0.5 m (1.5 ft) to the side of the tee", "Check Garmin's current official pages", "Built-in 10 inch touchscreen (listing); virtual rounds need a Garmin Golf membership (listing)"),
    ]
    out = []
    for slug, place, setting, soft in rows:
        kind = "Behind-the-ball radar" if slug in ("shot-scope-lm1", "garmin-approach-r10", "rapsodo-mlm2pro") else "Beside-the-ball camera"
        out.append(f'<tr><th scope="row">[[buy:{slug}|{_PRODUCTS[slug]["name"]}]]</th><td>{kind}</td><td>{place}</td><td>{setting}</td><td>{soft}</td><td>{_money(_price(slug))}</td><td>{_checked(slug)}</td></tr>')
    return ('<div class="tbl table-scroll"><table><thead><tr><th scope="col">Model</th><th scope="col">Type</th><th scope="col">Where it sits (maker)</th>'
            '<th scope="col">Setting</th><th scope="col">Software and subscriptions</th><th scope="col">Amazon UK snapshot</th><th scope="col">Checked</th></tr></thead><tbody>'
            + "".join(out) + "</tbody></table></div>")


LM_DEEP = '''<!-- dec28 -->
<h2>Launch monitor comparison table: type, placement, software and dated price</h2>
<p>This table puts the eight launch monitors listed on this page side by side. Placement, setting and software notes come from the makers' pages and the Amazon UK listings already cited on this site. We have not tested any of them, and the order follows the dated price, not a ranking.</p>
''' + _lm_table() + '''
<h2>Which type suits your room?</h2>
<ul>
<li><strong>Shorter rooms:</strong> a beside-the-ball camera unit does not need the official radar distance behind the golfer. Check the width instead: SkyTrak generally suggests 12 ft (3.66 m).</li>
<li><strong>Deeper garages:</strong> a behind-the-ball radar unit can work if the depth meets the official figures, such as Rapsodo's little more than 15 ft total indoors.</li>
<li><strong>Garden or range use:</strong> check the maker's indoor and outdoor notes in the table. Some camera units are listed as indoor only.</li>
</ul>
<p>Enter your own measurements in the [[link:/golf/golf-bay-calculator/|golf bay calculator]] to see which type suits your depth, or price a full bay with the [[link:/golf/budget-build-configurator/|budget build configurator]].</p>'''

GARAGE_DEEP = '''<!-- dec28 -->
<h2>Garage golf simulator setups compared (dated Amazon UK prices)</h2>
<p>These are example hardware baskets already added up on this site, grouped by the kind of garage setup. They are planning snapshots, not builds we have tested. Check the ceiling under the door track first.</p>
<div class="tbl table-scroll"><table><thead><tr><th scope="col">Garage setup</th><th scope="col">Example dated parts</th><th scope="col">Dated total</th><th scope="col">Room check that still applies</th></tr></thead><tbody>
<tr><th scope="row">Net bay, camera monitor</th><td>[[buy:square-golf-indoor|Square Golf indoor]] + [[buy:simspace-deluxe-net|SimSpace Deluxe net]] + [[buy:giraffyco-hitting-mat|GIRAFFYCO mat]]</td><td>''' + _G["g1"] + '''</td><td>Side space for the camera unit; ceiling from the mat</td></tr>
<tr><th scope="row">Projected bay, radar monitor</th><td>[[buy:garmin-approach-r10|Garmin Approach R10]] + [[buy:simspace-enclosure|SimSpace enclosure]] + [[buy:gosports-impact-screen|GoSports screen]] + [[buy:benq-th671st|BenQ TH671ST]] + mat</td><td>''' + _G["g3"] + '''</td><td>Official radar depth: 1.8 to 2.4 m behind the tee plus at least 2.4 m of ball flight</td></tr>
<tr><th scope="row">Projected bay, camera monitor</th><td>[[buy:skytrak-st-max|SkyTrak ST MAX]] + SimSpace enclosure + GoSports screen + [[buy:benq-th671st|BenQ TH671ST]] + mat</td><td>£4,027.86</td><td>Side space beside the tee; SkyTrak comfortable depth 17 ft, from SkyTrak's experience</td></tr>
<tr><th scope="row">Full enclosure, laser projector</th><td>SkyTrak ST MAX + SimSpace enclosure + GoSports screen + [[buy:benq-ah700st|BenQ AH700ST]] + mat</td><td>''' + _G["g7"] + '''</td><td>Enclosure frame size against width and height; official SimSpace SIM 2 frame 3 x 2.5 x 1.5 m</td></tr>
<tr><th scope="row">Studio starting point</th><td>[[buy:garmin-approach-r50|Garmin Approach R50]] + SimSpace enclosure + GoSports screen + BenQ AH700ST + mat</td><td>''' + _G["g15"] + '''</td><td>Garmin R50 about 0.5 m to the side of the tee; space for a full swing with each club</td></tr>
</tbody></table></div>
<p>Switch bands and see each part in the [[link:/golf/budget-build-configurator/|budget build configurator]], and check your garage measurements in the [[link:/golf/golf-bay-calculator/|golf bay calculator]].</p>
<h2>Garage details that change the setup</h2>
<ul>
<li><strong>Door tracks and openers:</strong> measure to the lowest track or opener, not the roof line.</li>
<li><strong>Shared with a car:</strong> a net or folding screen can be moved; see [[link:/golf/golf-simulator-in-a-shared-garage/|a shared UK garage]].</li>
<li><strong>Cold or damp:</strong> see [[link:/golf/golf-simulator-in-a-cold-garage/|cold garages]] and [[link:/golf/damp-garage-golf-simulator/|damp garages]].</li>
<li><strong>Power:</strong> new sockets or lighting are work for a qualified electrician; see [[link:/golf/garage-electrics-for-a-golf-simulator/|garage electrics]].</li>
</ul>'''

COCKPIT_DEEP = '''<!-- dec28 -->
<h2>Sim racing cockpits and direct drive bundles by dated budget</h2>
<p>Cockpit and wheel prices are separate on most listings, so this table pairs dated cockpits with dated wheel kits already on this site. These are planning sums, not bundles sold together, and we have not tested them.</p>
<div class="tbl table-scroll"><table><thead><tr><th scope="col">Example pairing</th><th scope="col">Dated parts</th><th scope="col">Dated total</th><th scope="col">Official note</th></tr></thead><tbody>
<tr><th scope="row">Stand and geared kit</th><td>[[buy:grefinity-wheel-stand|Grefinity stand]] + [[buy:logitech-g923|Logitech G923]]</td><td>''' + _R["r1"] + '''</td><td>Needs your own chair</td></tr>
<tr><th scope="row">Folding seat and geared kit</th><td>[[buy:playseat-challenge|Playseat Challenge ActiFit]] + Logitech G923</td><td>''' + _R["r2"] + '''</td><td>Official 136 x 54 x 96 cm, 9 kg</td></tr>
<tr><th scope="row">Foldable cockpit and direct drive bundle</th><td>[[buy:nlr-gtlite-pro|Next Level Racing GTLite Pro]] + [[buy:moza-r5-bundle|MOZA R5 bundle]]</td><td>''' + _R["r3"] + '''</td><td>MOZA R5 5.5 Nm, PC</td></tr>
<tr><th scope="row">Profile frame, seat, direct drive and pedals</th><td>[[buy:gt-omega-prime-lite|GT Omega PRIME Lite]] + [[buy:gt-omega-inertia-seat|GT Omega INERTIA seat]] + [[buy:fanatec-csl-dd|Fanatec CSL DD]] + [[buy:fanatec-csl-elite-pedals-v2|CSL Elite Pedals V2]]</td><td>''' + _R["r4"] + '''</td><td>CSL DD 5 Nm, or 8 Nm with the optional Boost Kit 180; PC base on the listing</td></tr>
<tr><th scope="row">Fixed cockpit, direct drive kit and triple screens</th><td>[[buy:nlr-f-gt|Next Level Racing F-GT]] + [[buy:logitech-g-pro-wheel|Logitech G PRO Racing Wheel]] + [[buy:logitech-g-pro-pedals|Logitech G PRO pedals]] + triple stand + three 27 inch monitors</td><td>''' + _R["r5"] + '''</td><td>Official F-GT 140 x 60 x 125 cm GT or 170 x 60 x 100 cm Formula; Logitech G PRO 11 Nm</td></tr>
</tbody></table></div>
<p>Pick a tier in the [[link:/golf/budget-build-configurator/|budget build configurator]], and check the wheel bases on [[link:/racing/direct-drive-wheels/|direct drive and geared wheels]].</p>'''

WHEEL_DEEP = '''<!-- dec28 -->
<h2>Direct drive bundles: what to check before pairing with a cockpit</h2>
<ul>
<li><strong>Base only or bundle:</strong> the Fanatec CSL DD listing is a base only, so a wheel rim and pedals are extra. The MOZA R5 bundle includes a wheel and pedals. The Logitech G PRO Racing Wheel kit does not include pedals.</li>
<li><strong>Platform:</strong> the Fanatec CSL DD listing is PC; the Fanatec Gran Turismo DD Pro listing names PC, PS5 and PS4; the Logitech RS50 and G PRO listings name PS5 and PC.</li>
<li><strong>Mounting:</strong> a direct drive base puts more force through the mount than a geared kit. Check that the cockpit or stand maker lists your base as supported.</li>
<li><strong>Desk use:</strong> official Logitech G PRO pedal guidance says 30 kg is likely the maximum unless the pedals are secured.</li>
</ul>
<p>Example cockpit and bundle pairings with dated totals are on [[link:/racing/cockpits-and-rigs/|sim racing cockpits and rigs]].</p>'''


def apply_dec28(pages):
    by = {p["path"]: p for p in pages}
    plan = {
        "/golf/launch-monitors/": (LM_DEEP, [("/golf/golf-bay-calculator/", "Golf bay calculator", "Check ceiling, width and depth, and which launch monitor type suits."),
                                            ("/golf/budget-build-configurator/", "Budget build configurator", "Dated golf and sim racing baskets by budget band.")]),
        "/golf/garage-golf-simulator/": (GARAGE_DEEP, [("/golf/golf-bay-calculator/", "Golf bay calculator", "Check ceiling, width and depth, and which launch monitor type suits."),
                                                      ("/golf/budget-build-configurator/", "Budget build configurator", "Dated golf and sim racing baskets by budget band.")]),
        "/racing/cockpits-and-rigs/": (COCKPIT_DEEP, [("/golf/budget-build-configurator/", "Budget build configurator", "Dated golf and sim racing baskets by budget band.")]),
        "/racing/direct-drive-wheels/": (WHEEL_DEEP, [("/racing/cockpits-and-rigs/", "Cockpits and rigs", "Cockpits, seats and monitor stands with dated prices."),
                                                     ("/golf/budget-build-configurator/", "Budget build configurator", "Dated golf and sim racing baskets by budget band.")]),
        "/golf/room-size-guide/": ("", [("/golf/golf-bay-calculator/", "Golf bay calculator", "Metric and imperial calculator with a launch monitor type suggestion.")]),
        "/golf/budget-builder/": ("", [("/golf/budget-build-configurator/", "Budget build configurator", "Dated golf and sim racing baskets by budget band.")]),
        "/": ("", [("/golf/golf-bay-calculator/", "Golf bay calculator", "Check ceiling, width and depth, and which launch monitor type suits."),
                   ("/golf/budget-build-configurator/", "Budget build configurator", "Dated golf and sim racing baskets by budget band.")]),
    }
    for path, (html, rel) in plan.items():
        page = by.get(path)
        if not page:
            continue
        if html:
            page["body"] = _insert_before_sources(page.get("body") or "", html)
        _add_related(page, rel)
    # Link the two tools to each other from the room guide text as well.
    rg = by.get("/golf/room-size-guide/")
    if rg:
        rg["body"] = _insert_before_sources(rg["body"], '<p>For a launch monitor type suggestion from your measurements, use the [[link:/golf/golf-bay-calculator/|golf bay calculator]].</p>')


def build_tiers_json():
    return _tier_json()
