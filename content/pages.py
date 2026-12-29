# Page content for Home Sim Pro. Markers:
#   [[SITE_NAME]] -> config.json site_name
#   [[p:slug]] -> Amazon UK product card
#   [[buy:slug|text]] -> inline Amazon UK affiliate link
#   [[price:slug]] -> checked price
#   [[link:/path/|text]] -> internal link
#   [[svg:key]] -> inline technical SVG diagram
#   [[checked]] -> price_checked date
#   [[BP]] -> base path

import os, importlib.util
_dir = os.path.dirname(os.path.abspath(__file__))
_spec = importlib.util.spec_from_file_location("pages_compare", os.path.join(_dir, "pages_compare.py"))
_mod = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_mod)
COMPARE_PAGES = _mod.COMPARE_PAGES

_spec_g = importlib.util.spec_from_file_location("pages_guides", os.path.join(_dir, "pages_guides.py"))
_mod_g = importlib.util.module_from_spec(_spec_g)
_spec_g.loader.exec_module(_mod_g)
GUIDE_PAGES = _mod_g.GUIDE_PAGES
RACING_GUIDE_PAGES = _mod_g.RACING_GUIDE_PAGES

_spec_m = importlib.util.spec_from_file_location("pages_more", os.path.join(_dir, "pages_more.py"))
_mod_m = importlib.util.module_from_spec(_spec_m)
_spec_m.loader.exec_module(_mod_m)
MORE_GOLF_PAGES = _mod_m.MORE_GOLF_PAGES
MORE_RACING_PAGES = _mod_m.MORE_RACING_PAGES
MORE_HUB_PAGES = _mod_m.MORE_HUB_PAGES

_spec_r3 = importlib.util.spec_from_file_location("pages_round3", os.path.join(_dir, "pages_round3.py"))
_mod_r3 = importlib.util.module_from_spec(_spec_r3)
_spec_r3.loader.exec_module(_mod_r3)
ROUND3_PAGES = _mod_r3.ROUND3_PAGES

_spec_r4 = importlib.util.spec_from_file_location("pages_round4", os.path.join(_dir, "pages_round4.py"))
_mod_r4 = importlib.util.module_from_spec(_spec_r4)
_spec_r4.loader.exec_module(_mod_r4)
ROUND4_PAGES = _mod_r4.ROUND4_PAGES

_spec_r5 = importlib.util.spec_from_file_location("pages_round5", os.path.join(_dir, "pages_round5.py"))
_mod_r5 = importlib.util.module_from_spec(_spec_r5)
_spec_r5.loader.exec_module(_mod_r5)
ROUND5_PAGES = _mod_r5.ROUND5_PAGES

_spec_r5b = importlib.util.spec_from_file_location("pages_round5_more", os.path.join(_dir, "pages_round5_more.py"))
_mod_r5b = importlib.util.module_from_spec(_spec_r5b)
_spec_r5b.loader.exec_module(_mod_r5b)
ROUND5_MORE_PAGES = _mod_r5b.ROUND5_MORE_PAGES

_spec_r6 = importlib.util.spec_from_file_location("pages_round6", os.path.join(_dir, "pages_round6.py"))
_mod_r6 = importlib.util.module_from_spec(_spec_r6)
_spec_r6.loader.exec_module(_mod_r6)
ROUND6_PAGES = _mod_r6.ROUND6_PAGES

_spec_r7 = importlib.util.spec_from_file_location("pages_round7", os.path.join(_dir, "pages_round7.py"))
_mod_r7 = importlib.util.module_from_spec(_spec_r7)
_spec_r7.loader.exec_module(_mod_r7)
ROUND7_PAGES = _mod_r7.ROUND7_PAGES

_spec_r7b = importlib.util.spec_from_file_location("pages_round7_more", os.path.join(_dir, "pages_round7_more.py"))
_mod_r7b = importlib.util.module_from_spec(_spec_r7b)
_spec_r7b.loader.exec_module(_mod_r7b)
ROUND7_MORE_PAGES = _mod_r7b.ROUND7_MORE_PAGES

_spec_r8 = importlib.util.spec_from_file_location("pages_round8", os.path.join(_dir, "pages_round8.py"))
_mod_r8 = importlib.util.module_from_spec(_spec_r8)
_spec_r8.loader.exec_module(_mod_r8)
ROUND8_PAGES = _mod_r8.ROUND8_PAGES

_spec_r8b = importlib.util.spec_from_file_location("pages_round8_more", os.path.join(_dir, "pages_round8_more.py"))
_mod_r8b = importlib.util.module_from_spec(_spec_r8b)
_spec_r8b.loader.exec_module(_mod_r8b)
ROUND8_MORE_PAGES = _mod_r8b.ROUND8_MORE_PAGES

_spec_r9 = importlib.util.spec_from_file_location("pages_round9", os.path.join(_dir, "pages_round9.py"))
_mod_r9 = importlib.util.module_from_spec(_spec_r9)
_spec_r9.loader.exec_module(_mod_r9)
ROUND9_PAGES = _mod_r9.ROUND9_PAGES

_spec_r10 = importlib.util.spec_from_file_location("pages_round10", os.path.join(_dir, "pages_round10.py"))
_mod_r10 = importlib.util.module_from_spec(_spec_r10)
_spec_r10.loader.exec_module(_mod_r10)
ROUND10_PAGES = _mod_r10.ROUND10_PAGES

_spec_r11 = importlib.util.spec_from_file_location("pages_round11", os.path.join(_dir, "pages_round11.py"))
_mod_r11 = importlib.util.module_from_spec(_spec_r11)
_spec_r11.loader.exec_module(_mod_r11)
ROUND11_PAGES = _mod_r11.ROUND11_PAGES

_spec_r12 = importlib.util.spec_from_file_location("pages_round12", os.path.join(_dir, "pages_round12.py"))
_mod_r12 = importlib.util.module_from_spec(_spec_r12)
_spec_r12.loader.exec_module(_mod_r12)
ROUND12_PAGES = _mod_r12.ROUND12_PAGES

_spec_r12d = importlib.util.spec_from_file_location("pages_round12_depth", os.path.join(_dir, "pages_round12_depth.py"))
_mod_r12d = importlib.util.module_from_spec(_spec_r12d)
_spec_r12d.loader.exec_module(_mod_r12d)
ROUND12_DEPTH_PAGES = _mod_r12d.ROUND12_DEPTH_PAGES

_spec_r13 = importlib.util.spec_from_file_location("pages_round13", os.path.join(_dir, "pages_round13.py"))
_mod_r13 = importlib.util.module_from_spec(_spec_r13)
_spec_r13.loader.exec_module(_mod_r13)
ROUND13_PAGES = _mod_r13.ROUND13_PAGES

_spec_r13q = importlib.util.spec_from_file_location("pages_round13_quality", os.path.join(_dir, "pages_round13_quality.py"))
_mod_r13q = importlib.util.module_from_spec(_spec_r13q)
_spec_r13q.loader.exec_module(_mod_r13q)
ROUND13_QUALITY_PAGES = _mod_r13q.ROUND13_QUALITY_PAGES

_spec_r14 = importlib.util.spec_from_file_location("pages_round14", os.path.join(_dir, "pages_round14.py"))
_mod_r14 = importlib.util.module_from_spec(_spec_r14)
_spec_r14.loader.exec_module(_mod_r14)

_spec_r14f = importlib.util.spec_from_file_location("pages_round14_factcheck", os.path.join(_dir, "pages_round14_factcheck.py"))
_mod_r14f = importlib.util.module_from_spec(_spec_r14f)
_spec_r14f.loader.exec_module(_mod_r14f)

_spec_r16 = importlib.util.spec_from_file_location("pages_round16", os.path.join(_dir, "pages_round16.py"))
_mod_r16 = importlib.util.module_from_spec(_spec_r16)
_spec_r16.loader.exec_module(_mod_r16)
ROUND16_PAGES = _mod_r16.ROUND16_PAGES

_spec_d23 = importlib.util.spec_from_file_location("pages_dec23", os.path.join(_dir, "pages_dec23.py"))
_mod_d23 = importlib.util.module_from_spec(_spec_d23)
_spec_d23.loader.exec_module(_mod_d23)
DEC23_PAGES = _mod_d23.DEC23_PAGES

_spec_d28 = importlib.util.spec_from_file_location("pages_dec28", os.path.join(_dir, "pages_dec28.py"))
_mod_d28 = importlib.util.module_from_spec(_spec_d28)
_spec_d28.loader.exec_module(_mod_d28)
DEC28_PAGES = _mod_d28.DEC28_PAGES

_spec_exp = importlib.util.spec_from_file_location("pages_expansion", os.path.join(_dir, "pages_expansion.py"))
_mod_exp = importlib.util.module_from_spec(_spec_exp)
_spec_exp.loader.exec_module(_mod_exp)
EXPANSION_PAGES = _mod_exp.EXPANSION_PAGES

_spec_ovn = importlib.util.spec_from_file_location("pages_overnight", os.path.join(_dir, "pages_overnight.py"))
_mod_ovn = importlib.util.module_from_spec(_spec_ovn)
_spec_ovn.loader.exec_module(_mod_ovn)
OVERNIGHT_PAGES = _mod_ovn.OVERNIGHT_PAGES

_spec_ovn2 = importlib.util.spec_from_file_location("pages_overnight2", os.path.join(_dir, "pages_overnight2.py"))
_mod_ovn2 = importlib.util.module_from_spec(_spec_ovn2)
_spec_ovn2.loader.exec_module(_mod_ovn2)
OVERNIGHT2_PAGES = _mod_ovn2.OVERNIGHT2_PAGES

_spec_ovn3 = importlib.util.spec_from_file_location("pages_overnight3", os.path.join(_dir, "pages_overnight3.py"))
_mod_ovn3 = importlib.util.module_from_spec(_spec_ovn3)
_spec_ovn3.loader.exec_module(_mod_ovn3)
OVERNIGHT3_PAGES = _mod_ovn3.OVERNIGHT3_PAGES

_spec_ovn4 = importlib.util.spec_from_file_location("pages_overnight4", os.path.join(_dir, "pages_overnight4.py"))
_mod_ovn4 = importlib.util.module_from_spec(_spec_ovn4)
_spec_ovn4.loader.exec_module(_mod_ovn4)
OVERNIGHT4_PAGES = _mod_ovn4.OVERNIGHT4_PAGES

_spec_ovn5 = importlib.util.spec_from_file_location("pages_overnight5", os.path.join(_dir, "pages_overnight5.py"))
_mod_ovn5 = importlib.util.module_from_spec(_spec_ovn5)
_spec_ovn5.loader.exec_module(_mod_ovn5)
OVERNIGHT5_PAGES = _mod_ovn5.OVERNIGHT5_PAGES

_spec_ovn6 = importlib.util.spec_from_file_location("pages_overnight6", os.path.join(_dir, "pages_overnight6.py"))
_mod_ovn6 = importlib.util.module_from_spec(_spec_ovn6)
_spec_ovn6.loader.exec_module(_mod_ovn6)
OVERNIGHT6_PAGES = _mod_ovn6.OVERNIGHT6_PAGES

_spec_ovn7 = importlib.util.spec_from_file_location("pages_overnight7", os.path.join(_dir, "pages_overnight7.py"))
_mod_ovn7 = importlib.util.module_from_spec(_spec_ovn7)
_spec_ovn7.loader.exec_module(_mod_ovn7)
OVERNIGHT7_PAGES = _mod_ovn7.OVERNIGHT7_PAGES

_spec_ovn8 = importlib.util.spec_from_file_location("pages_overnight8", os.path.join(_dir, "pages_overnight8.py"))
_mod_ovn8 = importlib.util.module_from_spec(_spec_ovn8)
_spec_ovn8.loader.exec_module(_mod_ovn8)
OVERNIGHT8_PAGES = _mod_ovn8.OVERNIGHT8_PAGES

_spec_ovn9 = importlib.util.spec_from_file_location("pages_overnight9", os.path.join(_dir, "pages_overnight9.py"))
_mod_ovn9 = importlib.util.module_from_spec(_spec_ovn9)
_spec_ovn9.loader.exec_module(_mod_ovn9)
OVERNIGHT9_PAGES = _mod_ovn9.OVERNIGHT9_PAGES

_spec_ovn10 = importlib.util.spec_from_file_location("pages_overnight10", os.path.join(_dir, "pages_overnight10.py"))
_mod_ovn10 = importlib.util.module_from_spec(_spec_ovn10)
_spec_ovn10.loader.exec_module(_mod_ovn10)
OVERNIGHT10_PAGES = _mod_ovn10.OVERNIGHT10_PAGES


GOLF = [("Home golf", "/golf/")]
RACE = [("Sim racing", "/racing/")]

SRC_GOLF = '''<h2>Sources</h2><ul class="sources">
<li>Garmin Approach R10 owner's manual, "Preparing for a Shot": https://www8.garmin.com/manuals/webhelp/GUID-E2BBF6BE-4276-436F-B697-59ABEFD61933/EN-US/GUID-88F65277-47D4-403D-8F79-719CAA256D6B.html</li>
<li>Garmin Approach R50 owner's manual (PDF): https://www8.garmin.com/manuals/webhelp/GUID-D31AA1A2-C026-46EB-9699-FA94F1E8AF0B/EN-US/Approach_R50_OM_EN-US.pdf</li>
<li>Garmin forum reply from Garmin staff on R50 room space: https://forums.garmin.com/outdoor-recreation/golf/f/approach-r50/404415/room-dimensions</li>
<li>Rapsodo golf FAQ (MLM2PRO set-up and indoor space): https://rapsodo.com/pages/frequently-asked-golf-questions-faq</li>
<li>Rapsodo, recommended ceiling height for golf simulators: https://rapsodo.com/blogs/golf/recommended-ceiling-height-for-golf-simulator</li>
<li>SkyTrak ST MAX user guide (PDF): https://resources.skytrakgolf.com/hubfs/ST%20MAX%20USER%20GUIDE.pdf</li>
<li>SkyTrak, plan your space: https://www.skytrakgolf.com/pages/plan-your-space</li>
<li>Shop Indoor Golf (retailer) Square Golf Omni specs: https://shopindoorgolf.com/products/square-omni-launch-monitor</li>
<li>Shot Scope LM1 UK product page and specifications: https://shotscope.com/uk/shop/products/golf-launch-monitors/lm1-launch-monitor/</li>
</ul>'''

PAGES = [
# ---------------- HOME ----------------
dict(
    path="/",
    direct_answer=("What does [[SITE_NAME]] cover?", "[[SITE_NAME]] compares 8 home golf launch monitor brands, UK room size requirements (2.74 m to 3.05 m+ ceilings), golf nets, mats, projectors and sim racing rigs using makers' manuals and 46 Amazon UK listings (37 checked on [[checked]], plus 9 added on 30 Nov 2026)."),
    title="[[SITE_NAME]]: UK Home Golf Bays, Brand Hub & Sim Racing",
    short="Home",
    description="UK guides to home golf simulators and sim racing rigs: compare 8 launch monitor brands, check room sizes from makers' manuals, and compare Amazon UK gear.",
    h1="Plan a home golf bay or sim rig that actually fits your room",
    hero=dict(
        eyebrow="UK Home Simulator Guides",
        lede="[[SITE_NAME]] compares launch monitor brands, room dimensions and Amazon UK bay hardware using makers' own manuals and verified listings — with zero guesswork and zero fake reviews.",
        cta_primary=("Compare golf brands", "/compare/"),
        cta_secondary=("Room size guide", "/golf/room-size-guide/"),
        stats=[("8", "launch monitor brands"), ("37", "Amazon UK items checked"), ("0", "invented scores or ratings")],
        svg="bay-hero",
    ),
    js=True,
    related=[
        ("/compare/", "Compare brands hub", "Side-by-side matrix of Garmin, Rapsodo, SkyTrak, Bushnell/Foresight, Uneekor, FlightScope, Square Golf and Shot Scope."),
        ("/golf/room-size-guide/", "Golf room size guide", "Ceiling height, width and depth from Garmin, Rapsodo and SkyTrak manuals."),
        ("/golf/launch-monitors-under-1000/", "Launch monitors under £1,000", "Budget-friendly radar and indoor units listed on Amazon UK."),
        ("/golf/budget-golf-simulator-builds/", "Budget golf simulator builds", "Example hardware baskets by UK price band, using dated Amazon prices."),
        ("/golf/golf-simulator-ceiling-height/", "Ceiling height guide", "How to measure from the hitting mat to the lowest obstruction."),
        ("/golf/planning-a-home-golf-simulator/", "Planning order", "Measure first, then monitor type, then net or enclosure, then software."),
        ("/golf/start-here/", "Home golf: start here", "Every golf guide in a logical reading order."),
        ("/racing/start-here/", "Sim racing: start here", "Every racing guide in a logical reading order."),
    ],
    faq=[
        ("What does this site cover?", "UK home golf bays and sim racing rigs. The golf side compares launch monitor brands, room sizes from official manuals, nets, mats and projectors. The racing side covers wheels, pedals, cockpits and stands. Prices are Amazon UK figures checked on a stated date."),
        ("Have you tested the products?", "No. Figures come from makers' manuals and official pages, and from Amazon UK listings. We do not give star ratings or scores."),
        ("Where should you start?", "Start with [[link:/golf/start-here/|home golf: start here]] or [[link:/racing/start-here/|sim racing: start here]]. Measure the room first, then choose a launch monitor type, then a net or enclosure. Use the printable [[link:/golf/room-measuring-checklist/|room measuring checklist]] and the [[link:/golf/room-size-guide/|room size guide]]. For winter practice, see [[link:/golf/winter-golf-practice-at-home/|winter golf practice at home]]."),
    ],
    body='''<h2>Compare brands before you buy</h2>
<div class="callout"><strong>New:</strong> Use our [[link:/compare/|Compare brands hub]] to compare radar vs camera launch monitors, subscription policies, room depth needs, and UK price bands across Garmin, Rapsodo, SkyTrak, Square Golf, Shot Scope, Bushnell/Foresight, Uneekor and FlightScope, plus nets, mats and projectors.</div>
<h2>Choose your simulator path</h2>
<div class="cards three">
<a class="card tile" href="[[BP]]/compare/">
  <div><span class="card-tag gold">Brand hub</span><h3>Compare brands</h3><p>Side-by-side comparison of 8 launch monitor brands plus nets, enclosures, hitting mats and projectors.</p></div>
  <span class="tile-cta">Open brand matrix &rarr;</span>
</a>
<a class="card tile" href="[[BP]]/golf/">
  <div><span class="card-tag">Golf bay</span><h3>Home golf guides</h3><p>Launch monitors, indoor bays, impact screens, garden nets, hitting mats and UK room clearances.</p></div>
  <span class="tile-cta">Explore home golf &rarr;</span>
</a>
<a class="card tile" href="[[BP]]/racing/">
  <div><span class="card-tag slate">Motorsport</span><h3>Sim racing rigs</h3><p>Geared vs direct drive wheel bases, load-cell pedals, folding stands, cockpits and monitor mounts.</p></div>
  <span class="tile-cta">Explore sim racing &rarr;</span>
</a>
</div>
<h2>Quick setup summary (UK)</h2>
<div class="tbl"><table>
<thead><tr><th>Setup type</th><th>Key space check</th><th>Example gear (checked [[checked]])</th><th>Start here</th></tr></thead>
<tbody>
<tr><td><strong>Garden net &amp; entry monitor</strong></td><td>Outdoor swing room + clearance behind net</td><td>FORZA / Amazon Basics net + Shot Scope LM1 or Garmin R10</td><td>[[link:/golf/start-here/|Golf: start here]] &middot; [[link:/golf/golf-nets-for-the-garden/|Garden nets]]</td></tr>
<tr><td><strong>Compact indoor camera bay</strong></td><td>Saves ~2 m behind golfer; ~0.4–0.5 m beside tee</td><td>Square Golf, SkyTrak ST MAX, Uneekor or Garmin R50</td><td>[[link:/compare/radar-vs-camera-launch-monitors/|Radar vs camera]]</td></tr>
<tr><td><strong>Full garage simulator bay</strong></td><td>Official 9 to 10 ft (2.74 to 3.05 m) ceiling figures already cited; official SimSpace screen gap 12 to 16 in from the wall</td><td>SimSpace enclosure + impact screen + BenQ / Optoma projector</td><td>[[link:/golf/garage-golf-simulator/|Garage guide]] &middot; [[link:/golf/golf-simulator-projectors/|Projectors]]</td></tr>
<tr><td><strong>Home sim racing rig</strong></td><td>~136 x 54 cm (folding) to 170 x 60 cm (cockpit)</td><td>Logitech, Thrustmaster, Fanatec or MOZA + Playseat / NLR</td><td>[[link:/racing/start-here/|Racing: start here]] &middot; [[link:/compare/sim-racing-brands/|Compare racing brands]]</td></tr>
</tbody>
</table></div>
<h2>Popular UK planning guides</h2>
<div class="cards two">
<a class="card tile" href="[[BP]]/golf/start-here/"><div><h3>Home golf: start here</h3><p>A reading order from measuring the room to software, including official compatibility lists.</p></div><span class="tile-cta">Start with golf &rarr;</span></a>
<a class="card tile" href="[[BP]]/racing/start-here/"><div><h3>Sim racing: start here</h3><p>A reading order from platform and room size to wheels, pedals and dated budgets.</p></div><span class="tile-cta">Start with racing &rarr;</span></a>
<a class="card tile" href="[[BP]]/golf/room-size-guide/"><div><h3>How much room do you need for a golf simulator?</h3><p>Metre and foot clearances for ceilings, swing width, radar depth behind the ball and camera units beside the tee.</p></div><span class="tile-cta">Check room sizes &rarr;</span></a>
<a class="card tile" href="[[BP]]/golf/garage-golf-simulator/"><div><h3>Setting up a golf simulator in a UK garage</h3><p>Step-by-step check for garage door tracks, launch monitor placement, padded enclosures and short-throw projectors.</p></div><span class="tile-cta">Read garage guide &rarr;</span></a>
<a class="card tile" href="[[BP]]/golf/garmin-r50-vs-skytrak-st-max/"><div><h3>Garmin Approach R50 vs SkyTrak ST MAX</h3><p>Camera launch monitors beside the ball compared on price, screen, software terms and footprint.</p></div><span class="tile-cta">Compare both models &rarr;</span></a>
<a class="card tile" href="[[BP]]/golf/bushnell-lpi-vs-garmin-r50/"><div><h3>Bushnell LPi vs Garmin Approach R50</h3><p>Two indoor camera units compared from official pages, with prices dated 24 and 30 Nov 2026.</p></div><span class="tile-cta">Compare both models &rarr;</span></a>
<a class="card tile" href="[[BP]]/racing/room-and-setup-guide/"><div><h3>Sim racing room and set-up guide</h3><p>Exact footprints from Playseat, Next Level Racing and wheel stand listings.</p></div><span class="tile-cta">Check rig footprints &rarr;</span></a>
<a class="card tile" href="[[BP]]/golf/golf-simulator-ceiling-height/"><div><h3>Golf simulator ceiling height</h3><p>Measure from the hitting mat to the lowest garage door track or beam, using SkyTrak and Rapsodo figures.</p></div><span class="tile-cta">Check ceiling height &rarr;</span></a>
<a class="card tile" href="[[BP]]/golf/budget-golf-simulator-builds/"><div><h3>Budget golf simulator builds</h3><p>Example UK hardware baskets from a garden net to a garage bay, summed from dated Amazon prices.</p></div><span class="tile-cta">See price-band baskets &rarr;</span></a>
</div>

<h2>Find a guide that fits your room</h2>
<div class="room-tool guide-quiz" id="guide-quiz">
<p>Answer a few questions. Matching guides appear in this page, in your browser only. Nothing is sent to us, and this is not a product ranking.</p>
<fieldset>
<legend>What are you setting up?</legend>
<label><input type="radio" name="qz-sport" value="golf"> A home golf bay</label>
<label><input type="radio" name="qz-sport" value="racing"> A sim racing rig</label>
</fieldset>
<div class="quiz-pane" data-quiz-pane="golf" hidden>
<fieldset>
<legend>Where will it go?</legend>
<label><input type="radio" name="qz-room" value="garage"> Garage</label>
<label><input type="radio" name="qz-room" value="spare"> Spare room or small room</label>
<label><input type="radio" name="qz-room" value="loft"> Loft</label>
<label><input type="radio" name="qz-room" value="garden"> Garden room or shed</label>
<label><input type="radio" name="qz-room" value="unsure"> Not sure yet</label>
</fieldset>
<fieldset>
<legend>What catch are you starting with?</legend>
<label><input type="radio" name="qz-catch" value="net"> A practice net, without a projector</label>
<label><input type="radio" name="qz-catch" value="screen"> An impact screen and a projected picture</label>
<label><input type="radio" name="qz-catch" value="unsure"> Not sure yet</label>
</fieldset>
<fieldset>
<legend>Hardware budget you have in mind (hardware only, dated snapshots)</legend>
<label><input type="radio" name="qz-budget" value="1000"> Under £1,000</label>
<label><input type="radio" name="qz-budget" value="2500"> Under £2,500</label>
<label><input type="radio" name="qz-budget" value="more"> Above £2,500, or not sure</label>
</fieldset>
</div>
<div class="quiz-pane" data-quiz-pane="racing" hidden>
<fieldset>
<legend>How do you want to sit?</legend>
<label><input type="radio" name="qz-rig" value="stand"> A wheel stand, with my own chair</label>
<label><input type="radio" name="qz-rig" value="fold"> A folding seat or foldable cockpit</label>
<label><input type="radio" name="qz-rig" value="cockpit"> A full cockpit frame</label>
<label><input type="radio" name="qz-rig" value="unsure"> Not sure yet</label>
</fieldset>
<fieldset>
<legend>What will you look at?</legend>
<label><input type="radio" name="qz-display" value="single"> A single monitor or TV</label>
<label><input type="radio" name="qz-display" value="triple"> Triple screens</label>
<label><input type="radio" name="qz-display" value="vr"> VR</label>
<label><input type="radio" name="qz-display" value="unsure"> Not sure yet</label>
</fieldset>
</div>
<button type="button" class="btn" id="qz-go">Show matching guides</button>
<div id="qz-results" class="room-results" role="status" aria-live="polite"></div>
</div>
<h2>How we research every page</h2>
<p>We work from makers' published user manuals, official UK product pages and Amazon UK listings checked on [[checked]]. We do not test products ourselves, do not publish star ratings, and name the exact source for every dimension and price.</p>'''),

*COMPARE_PAGES,

# ---------------- GOLF HUB ----------------
dict(
    path="/golf/",
    direct_answer=("What do you need for a UK home golf setup?", "Start with a protective hitting mat and net (from £46.74) plus a launch monitor (from £172.00 for Shot Scope LM1 or £429.00 for Garmin R10), or step up to a full indoor bay with a padded enclosure, impact screen and short-throw projector."),
    title="Home golf simulators and practice set-ups (UK)",
    short="Home golf",
    description="Everything that goes into a home golf bay in the UK: launch monitors, nets and impact screens, hitting mats, enclosures, projectors and room sizes.",
    h1="Home golf bays, launch monitors and practice set-ups",
    hero=dict(
        eyebrow="Home Golf Section",
        lede="Whether you want a garden net and mat or a full indoor bay with an impact screen and projector, start with the room dimensions and choose hardware that fits.",
        cta_primary=("Compare golf brands", "/compare/"),
        cta_secondary=("Room size guide", "/golf/room-size-guide/"),
        stats=[("24", "Amazon UK golf items checked"), ("8", "launch monitors"), ("6", "nets & enclosures")],
        svg="bay-hero",
    ),
    related=[
        ("/compare/", "Compare golf simulator brands", "Side-by-side matrix of Garmin, Rapsodo, SkyTrak, Uneekor, FlightScope and Bushnell."),
        ("/golf/room-size-guide/", "Room size guide", "Ceiling height, width and depth from official manuals."),
        ("/golf/garage-golf-simulator/", "Garage golf simulator guide", "Step-by-step check for UK garages."),
        ("/golf/planning-a-home-golf-simulator/", "Planning order", "Measure the room, then choose a monitor type, then a net or enclosure."),
        ("/golf/start-here/", "Start here", "Every golf guide in a logical reading order."),
        ("/compare/golf-simulator-software-compatibility/", "Software compatibility", "Official GSPro, E6 CONNECT, Awesome Golf and TGC 2019 lists."),
    ],
    faq=[
        ("What do you need for a UK home golf set-up?", "A hitting mat and a net or screen, plus a launch monitor if you want shot numbers. A projected bay also needs an impact screen and a short-throw projector. Start with the official room figures, not with the kit."),
        ("How should you measure the room?", "Measure ceiling height from the hitting mat to the lowest obstruction, then width and depth. Official SkyTrak, Garmin and Rapsodo figures are on the [[link:/golf/room-size-guide/|room size guide]] and the [[link:/golf/room-measuring-checklist/|printable measuring checklist]]."),
        ("Radar or camera launch monitor?", "Radar units sit behind the tee and need that official behind-the-ball distance. Camera units sit beside the tee. See [[link:/golf/how-launch-monitors-work/|how launch monitors work]] and [[link:/compare/radar-vs-camera-launch-monitors/|radar vs camera]]."),
    ],
    body='''<p class="lede">A home golf set-up can be as simple as a net and a mat in the garden, or a full indoor bay with a launch monitor, impact screen and projector. This section covers each part.</p>
<h2>Explore home golf</h2>
<div class="cards two">
<a class="card tile" href="[[BP]]/golf/start-here/"><div><h3>Start here</h3><p>Every golf guide in a logical reading order, from measuring the room to software.</p></div><span class="tile-cta">Start here &rarr;</span></a>
<a class="card tile" href="[[BP]]/tools/"><div><h3>Planning tools</h3><p>Room fit, screen throw, dated costs and a beginner checklist. The homepage stays a short starting point.</p></div><span class="tile-cta">Open the tools &rarr;</span></a>
<a class="card tile" href="[[BP]]/golf/launch-monitors/"><div><h3>Launch monitors</h3><p>The device that measures each shot. Radar units sit behind you; camera units sit beside the ball.</p></div><span class="tile-cta">See launch monitors &rarr;</span></a>
<a class="card tile" href="[[BP]]/golf/simulators/"><div><h3>Home simulator bays</h3><p>Enclosures, impact screens and projectors that turn a launch monitor into a simulator.</p></div><span class="tile-cta">See simulator bays &rarr;</span></a>
<a class="card tile" href="[[BP]]/golf/nets-and-mats/"><div><h3>Nets and mats</h3><p>Practice nets for the garden or garage, and hitting mats.</p></div><span class="tile-cta">See nets and mats &rarr;</span></a>
<a class="card tile" href="[[BP]]/golf/room-size-guide/"><div><h3>Room size guide</h3><p>Ceiling height, width and depth, using the makers' published figures.</p></div><span class="tile-cta">Check room sizes &rarr;</span></a>
<a class="card tile" href="[[BP]]/golf/golf-simulator-ceiling-height/"><div><h3>Ceiling height</h3><p>How to measure from the hitting mat to garage door tracks, beams and lights.</p></div><span class="tile-cta">Check ceiling height &rarr;</span></a>
<a class="card tile" href="[[BP]]/compare/golf-simulator-software-compatibility/"><div><h3>Software compatibility</h3><p>Official GSPro, E6 CONNECT, Awesome Golf and TGC 2019 lists, dated where we read them.</p></div><span class="tile-cta">Open the matrix &rarr;</span></a>
<a class="card tile" href="[[BP]]/golf/gspro/"><div><h3>GSPro</h3><p>Official support and the $250 a year price, read 30 Nov 2026.</p></div><span class="tile-cta">Open the GSPro hub &rarr;</span></a>
<a class="card tile" href="[[BP]]/golf/e6-connect/"><div><h3>E6 CONNECT</h3><p>What the official E6 CONNECT manual lists, with no invented licence price.</p></div><span class="tile-cta">Open the E6 CONNECT hub &rarr;</span></a>
<a class="card tile" href="[[BP]]/golf/awesome-golf/"><div><h3>Awesome Golf</h3><p>Official device list and dated UK price, read 30 Nov 2026.</p></div><span class="tile-cta">Open the Awesome Golf hub &rarr;</span></a>
<a class="card tile" href="[[BP]]/golf/tgc-2019/"><div><h3>TGC 2019</h3><p>Official ProTee setup guides we can point to, and no invented licence price.</p></div><span class="tile-cta">Open the TGC 2019 hub &rarr;</span></a>
<a class="card tile" href="[[BP]]/golf/golf-simulator-software/"><div><h3>Software and subscriptions</h3><p>Which brands include a free app and which gate course play behind a membership.</p></div><span class="tile-cta">See software terms &rarr;</span></a>
</div>
<h2>Buying guides &amp; comparisons</h2>
<div class="cards two">
<a class="card tile" href="[[BP]]/compare/"><div><span class="card-tag gold">Brand matrix</span><h3>Compare all golf simulator brands</h3><p>Garmin, Rapsodo, SkyTrak, Square Golf, Shot Scope, Bushnell/Foresight, Uneekor and FlightScope compared.</p></div><span class="tile-cta">Compare brands &rarr;</span></a>
<a class="card tile" href="[[BP]]/golf/launch-monitor-vs-simulator/"><div><h3>Launch monitor vs simulator explained</h3><p>What comes in the box with a launch monitor vs what you add for projected course play.</p></div><span class="tile-cta">Read guide &rarr;</span></a>
<a class="card tile" href="[[BP]]/golf/launch-monitors-under-1000/"><div><h3>Launch monitors under £1,000</h3><p>Shot Scope LM1, Garmin R10, Rapsodo MLM2PRO and Square Golf indoor compared.</p></div><span class="tile-cta">Read guide &rarr;</span></a>
<a class="card tile" href="[[BP]]/golf/garage-golf-simulator/"><div><h3>Setting up a golf simulator in a garage</h3><p>Step-by-step plan for garage ceiling clearance, enclosures, mats and projectors.</p></div><span class="tile-cta">Read guide &rarr;</span></a>
<a class="card tile" href="[[BP]]/golf/garmin-r50-vs-skytrak-st-max/"><div><h3>Garmin Approach R50 vs SkyTrak ST MAX</h3><p>Two beside-the-ball camera systems compared on price, screen and software.</p></div><span class="tile-cta">Read comparison &rarr;</span></a>
<a class="card tile" href="[[BP]]/golf/golf-nets-for-the-garden/"><div><h3>Golf nets for the garden</h3><p>Pop-up nets and 3m practice cages compared by listing size.</p></div><span class="tile-cta">Read guide &rarr;</span></a>
<a class="card tile" href="[[BP]]/golf/benq-th671st/"><div><h3>BenQ TH671ST</h3><p>Official 0.69 to 0.83 throw and the dated Amazon UK price.</p></div><span class="tile-cta">Open the TH671ST hub &rarr;</span></a>
<a class="card tile" href="[[BP]]/golf/benq-ah700st/"><div><h3>BenQ AH700ST</h3><p>The laser short-throw model, official 0.69 to 0.83 throw, and the dated price.</p></div><span class="tile-cta">Open the AH700ST hub &rarr;</span></a>
<a class="card tile" href="[[BP]]/golf/optoma-gt1080hdr/"><div><h3>Optoma GT1080HDR</h3><p>Official 0.49:1 throw and the dated Amazon UK price.</p></div><span class="tile-cta">Open the GT1080HDR hub &rarr;</span></a>
<a class="card tile" href="[[BP]]/golf/golf-simulator-projectors/"><div><h3>Golf simulator projectors</h3><p>BenQ TH671ST, AH700ST and Optoma GT1080HDR throw ratios and lumens compared.</p></div><span class="tile-cta">Read guide &rarr;</span></a>
<a class="card tile" href="[[BP]]/golf/side-netting-and-enclosure-padding/"><div><h3>Side netting and padding</h3><p>Official Garmin padding notes and dated SimSpace net and enclosure listings.</p></div><span class="tile-cta">Read the notes &rarr;</span></a>
<a class="card tile" href="[[BP]]/golf/golf-simulator-enclosures/"><div><h3>Golf simulator enclosures</h3><p>How a framed bay differs from a practice net, plus the SimSpace frame size.</p></div><span class="tile-cta">Read guide &rarr;</span></a>
<a class="card tile" href="[[BP]]/golf/golf-simulator-impact-screens/"><div><h3>Impact screens</h3><p>Checked screen sizes and how width changes projector distance.</p></div><span class="tile-cta">Read guide &rarr;</span></a>
<a class="card tile" href="[[BP]]/golf/budget-golf-simulator-builds/"><div><h3>Budget builds by price band</h3><p>Example hardware baskets from a garden net to a full garage bay, using dated prices.</p></div><span class="tile-cta">Read guide &rarr;</span></a>
<a class="card tile" href="[[BP]]/golf/garmin-r10-vs-rapsodo-mlm2pro/"><div><h3>Garmin R10 vs Rapsodo MLM2PRO</h3><p>Two behind-the-ball units under £400 compared on placement, depth and software.</p></div><span class="tile-cta">Read comparison &rarr;</span></a>
<a class="card tile" href="[[BP]]/golf/shot-scope-lm1-vs-garmin-r10/"><div><h3>Shot Scope LM1 vs Garmin R10</h3><p>The two lowest-priced behind-the-ball units compared on software terms and placement.</p></div><span class="tile-cta">Read comparison &rarr;</span></a>
<a class="card tile" href="[[BP]]/golf/golf-hitting-mats/"><div><h3>Hitting mats</h3><p>Strike strips versus stance mats, listed sizes and thickness.</p></div><span class="tile-cta">Read guide &rarr;</span></a>
</div>
<h2>Planning, rooms and safety</h2>
<div class="cards two">
<a class="card tile" href="[[BP]]/golf/planning-a-home-golf-simulator/"><div><h3>Planning order</h3><p>Measure the room first, then choose a monitor type, then a net or enclosure, then software.</p></div><span class="tile-cta">Read guide &rarr;</span></a>
<a class="card tile" href="[[BP]]/golf/square-golf-vs-skytrak-st-max/"><div><h3>Square Golf vs SkyTrak ST MAX</h3><p>Two beside-the-ball indoor units compared from official placement and software notes.</p></div><span class="tile-cta">Read comparison &rarr;</span></a>
<a class="card tile" href="[[BP]]/golf/golf-simulator-small-rooms/"><div><h3>Small rooms and spare rooms</h3><p>When ceiling height rules out a driver, and which monitor type fits a short room.</p></div><span class="tile-cta">Read guide &rarr;</span></a>
<a class="card tile" href="[[BP]]/golf/golf-simulator-lighting-and-glare/"><div><h3>Lighting and glare</h3><p>Keeping light off the screen and the swing area visible.</p></div><span class="tile-cta">Read guide &rarr;</span></a>
<a class="card tile" href="[[BP]]/golf/room-darkness-planner/"><div><h3>Room darkness planner</h3><p>Official sunlight notes and cited projector lumens, with no invented lux figure.</p></div><span class="tile-cta">Open the planner &rarr;</span></a>
<a class="card tile" href="[[BP]]/golf/viewing-distance-planner/"><div><h3>Viewing distance planner</h3><p>Official standing distance from the screen, and leftover spectator depth.</p></div><span class="tile-cta">Open the planner &rarr;</span></a>
<a class="card tile" href="[[BP]]/golf/golf-simulator-acoustics/"><div><h3>Acoustics and projector noise</h3><p>Official projector fan ratings, with no invented impact figure.</p></div><span class="tile-cta">Open the acoustics tool &rarr;</span></a>
<a class="card tile" href="[[BP]]/golf/left-handed-golf-simulator-setup/"><div><h3>Left-handed setup</h3><p>Official width notes and camera placement for a left-handed or shared bay.</p></div><span class="tile-cta">Read guide &rarr;</span></a>
<a class="card tile" href="[[BP]]/golf/golf-simulators-under-1000/"><div><h3>Simulators under £1,000</h3><p>Dated net-and-monitor hardware baskets under £1,000. Projected bays sat above this band.</p></div><span class="tile-cta">See baskets &rarr;</span></a>
<a class="card tile" href="[[BP]]/golf/golf-simulators-under-2500/"><div><h3>Simulators under £2,500</h3><p>The next band, including some projected set-ups from dated Amazon UK prices.</p></div><span class="tile-cta">See baskets &rarr;</span></a>
<a class="card tile" href="[[BP]]/golf/golf-simulator-running-costs/"><div><h3>Running and upkeep costs</h3><p>Official software and credit prices only. Electricity is not estimated.</p></div><span class="tile-cta">Read guide &rarr;</span></a>
<a class="card tile" href="[[BP]]/golf/impact-screen-care/"><div><h3>Impact screen care</h3><p>Unpacking, wall gap, cleaning and replacement from SimSpace's official guide.</p></div><span class="tile-cta">Read guide &rarr;</span></a>
<a class="card tile" href="[[BP]]/golf/projector-throw-ratio-and-room-depth/"><div><h3>Throw ratio and room depth</h3><p>Official short-throw distances for 2.0 m, 2.4 m and 2.9 m image widths.</p></div><span class="tile-cta">Read guide &rarr;</span></a>
<a class="card tile" href="[[BP]]/golf/garage-vs-spare-room-vs-loft/"><div><h3>Garage, spare room or loft</h3><p>The same official space figures, and what else to measure in each room type.</p></div><span class="tile-cta">Compare rooms &rarr;</span></a>
<a class="card tile" href="[[BP]]/golf/enclosure-vs-open-bay/"><div><h3>Enclosure vs open bay</h3><p>A framed enclosure compared with a net or cage, using dated prices.</p></div><span class="tile-cta">Compare layouts &rarr;</span></a>
<a class="card tile" href="[[BP]]/golf/golf-net-vs-impact-screen/"><div><h3>Net vs impact screen</h3><p>Where a beginner might start, and what a projected picture adds.</p></div><span class="tile-cta">Compare surfaces &rarr;</span></a>
<a class="card tile" href="[[BP]]/golf/hitting-strip-replacements/"><div><h3>Hitting strip replacements</h3><p>Dated strike and stance mats, plus official Garmin mat-height wording.</p></div><span class="tile-cta">Read replacements &rarr;</span></a>
<a class="card tile" href="[[BP]]/golf/golf-mats-compared/"><div><h3>Hitting mats compared</h3><p>Strike strip versus stance mats, at prices checked 24 Nov 2026.</p></div><span class="tile-cta">Compare mats &rarr;</span></a>
<a class="card tile" href="[[BP]]/golf/alignment-sticks/"><div><h3>Alignment sticks</h3><p>Official SKLZ putting guides and listed COSTWAY pack sticks. No invented standalone price.</p></div><span class="tile-cta">Read the notes &rarr;</span></a>
<a class="card tile" href="[[BP]]/golf/putting-green-sizes/"><div><h3>Putting green sizes</h3><p>Official and listed mat lengths of 9 ft, 11 ft and 4 m, dated 30 Nov 2026.</p></div><span class="tile-cta">See sizes &rarr;</span></a>
<a class="card tile" href="[[BP]]/golf/golf-simulator-garden-room/"><div><h3>Garden rooms and sheds</h3><p>Garden nets versus a dry enclosed bay, and indoor-only launch monitors.</p></div><span class="tile-cta">Read guide &rarr;</span></a>
<a class="card tile" href="[[BP]]/golf/putting-at-home/"><div><h3>Putting at home</h3><p>Official SkyTrak putting modes and Square Golf full-swing-and-putting notes.</p></div><span class="tile-cta">Read guide &rarr;</span></a>
<a class="card tile" href="[[BP]]/golf/golf-simulator-safety-and-neighbours/"><div><h3>Safety and neighbours</h3><p>Ball rebound, padded frames, lighting for camera units, and courtesy to neighbours.</p></div><span class="tile-cta">Read guide &rarr;</span></a>
<a class="card tile" href="[[BP]]/golf/garage-electrics-for-a-golf-simulator/"><div><h3>UK garage electrics</h3><p>Registered electricians, extension leads, and when a new circuit may be notifiable.</p></div><span class="tile-cta">Read guide &rarr;</span></a>
<a class="card tile" href="[[BP]]/golf/launch-monitor-glossary/"><div><h3>Launch monitor glossary</h3><p>Smash factor, carry, spin axis and other numbers, defined from makers' data lists.</p></div><span class="tile-cta">Read glossary &rarr;</span></a>
<a class="card tile" href="[[BP]]/golf/how-launch-monitors-work/"><div><h3>How launch monitors work</h3><p>Radar and photometric systems, described from makers' own documents.</p></div><span class="tile-cta">Read the explainer &rarr;</span></a>
<a class="card tile" href="[[BP]]/golf/room-measuring-checklist/"><div><h3>Room measuring checklist</h3><p>A printable pre-purchase list against official SkyTrak, Garmin and Rapsodo figures.</p></div><span class="tile-cta">Open the checklist &rarr;</span></a>
<a class="card tile" href="[[BP]]/golf/golf-simulator-power-and-ventilation/"><div><h3>Power and ventilation</h3><p>Sockets, leads and fresh air, with a qualified electrician for any new circuit.</p></div><span class="tile-cta">Read the checklist &rarr;</span></a>
<a class="card tile" href="[[BP]]/golf/golf-simulator-noise-and-neighbours/"><div><h3>Noise and neighbours</h3><p>Shared walls and late practice, without invented decibel figures or legal limits.</p></div><span class="tile-cta">Read the guide &rarr;</span></a>
<a class="card tile" href="[[BP]]/golf/winter-golf-practice-at-home/"><div><h3>Winter practice at home</h3><p>Indoor nets, putting mats and a January planning path for UK winter evenings.</p></div><span class="tile-cta">Read the guide &rarr;</span></a>
<a class="card tile" href="[[BP]]/glossary/"><div><h3>Glossary hub</h3><p>Golf launch monitor terms and sim racing terms in one place.</p></div><span class="tile-cta">Open the hub &rarr;</span></a>
<a class="card tile" href="[[BP]]/golf/golf-simulator-projector-placement/"><div><h3>Projector placement</h3><p>Throw-ratio distances and what to check before a ceiling or shelf mount.</p></div><span class="tile-cta">Read guide &rarr;</span></a>
<a class="card tile" href="[[BP]]/golf/how-to-measure-a-golf-simulator-room/"><div><h3>How to measure a room</h3><p>Ceiling, width and depth from the hitting mat, then a slow driver swing test.</p></div><span class="tile-cta">Read the how-to &rarr;</span></a>
<a class="card tile" href="[[BP]]/golf/golf-balls-for-a-simulator/"><div><h3>Golf balls for a simulator</h3><p>Official RPT, RCT, ST MAX and Square Golf ball notes. No ball prices or tests.</p></div><span class="tile-cta">Read ball notes &rarr;</span></a>
<a class="card tile" href="[[BP]]/golf/golf-simulator-in-a-uk-flat/"><div><h3>Golf simulator in a UK flat</h3><p>The same official space figures, plus lease, neighbours and safety notes.</p></div><span class="tile-cta">Read guide &rarr;</span></a>
<a class="card tile" href="[[BP]]/golf/damp-garage-golf-simulator/"><div><h3>Damp UK garages</h3><p>Official keep-dry and screen-care notes, with no invented humidity figure.</p></div><span class="tile-cta">Read guide &rarr;</span></a>
<a class="card tile" href="[[BP]]/golf/used-golf-launch-monitors/"><div><h3>Used launch monitors</h3><p>A checklist for model, accounts, firmware and accessories. No used prices.</p></div><span class="tile-cta">Read checklist &rarr;</span></a>
<a class="card tile" href="[[BP]]/golf/launch-monitor-setup-and-alignment/"><div><h3>Setup and alignment</h3><p>Official placement and alignment notes for the monitors we cover. No invented SkyTrak side-distance.</p></div><span class="tile-cta">Read alignment notes &rarr;</span></a>
<a class="card tile" href="[[BP]]/golf/golf-simulator-flooring/"><div><h3>Flooring and mats</h3><p>Official hitting-mat and level-surface notes, with no invented thickness or noise figure.</p></div><span class="tile-cta">Read flooring notes &rarr;</span></a>
<a class="card tile" href="[[BP]]/golf/short-game-and-chipping-into-a-net/"><div><h3>Short game into a net</h3><p>Official high-loft and software notes. No invented shorter chip distance.</p></div><span class="tile-cta">Read short-game notes &rarr;</span></a>
<a class="card tile" href="[[BP]]/golf/garmin-approach-r10/"><div><h3>Garmin Approach R10</h3><p>Official behind-the-tee placement and the Amazon UK price checked 24 Nov 2026.</p></div><span class="tile-cta">Open the R10 hub &rarr;</span></a>
<a class="card tile" href="[[BP]]/golf/garmin-approach-r50/"><div><h3>Garmin Approach R50</h3><p>Official side-of-tee placement, built-in screen, and the dated Amazon UK price.</p></div><span class="tile-cta">Open the R50 hub &rarr;</span></a>
<a class="card tile" href="[[BP]]/golf/skytrak-st-max/"><div><h3>SkyTrak ST MAX</h3><p>Official space figures and the dated Amazon UK price. This is ST MAX, not SkyTrak+.</p></div><span class="tile-cta">Open the ST MAX hub &rarr;</span></a>
<a class="card tile" href="[[BP]]/golf/rapsodo-mlm2pro/"><div><h3>Rapsodo MLM2PRO</h3><p>Official set-up and RPT spin notes, with the dated Amazon UK price.</p></div><span class="tile-cta">Open the MLM2PRO hub &rarr;</span></a>
<a class="card tile" href="[[BP]]/golf/skytrak-st-max-vs-rapsodo-mlm2pro/"><div><h3>ST MAX vs MLM2PRO</h3><p>Camera versus behind-the-ball, official specs and dated prices side by side.</p></div><span class="tile-cta">Compare the two &rarr;</span></a>
<a class="card tile" href="[[BP]]/golf/faq/"><div><h3>Golf FAQ</h3><p>Short answers on planning, rooms, monitors, putting, safety and electrics.</p></div><span class="tile-cta">Read questions &rarr;</span></a>
<a class="card tile" href="[[BP]]/golf/golf-simulator-for-beginners/"><div><h3>Golf simulator for beginners</h3><p>Measure first, then start with a monitor, mat and net. Add a projected bay later if you want one.</p></div><span class="tile-cta">Read the beginner path &rarr;</span></a>
<a class="card tile" href="[[BP]]/golf/budget-builder/"><div><h3>Budget builder</h3><p>Add up a dated monitor, net or screen, mat, projector and official software prices.</p></div><span class="tile-cta">Open the builder &rarr;</span></a>
<a class="card tile" href="[[BP]]/golf/golf-simulator-gifts/"><div><h3>Christmas gift ideas</h3><p>Checked nets, mats and launch monitors, with dated Amazon UK prices for Christmas 2026.</p></div><span class="tile-cta">See gift ideas &rarr;</span></a>
<a class="card tile" href="[[BP]]/golf/new-year-practice-plan/"><div><h3>New year practice plan</h3><p>A January practice order using official placement and dated putting mats, not a coaching programme.</p></div><span class="tile-cta">Read the plan &rarr;</span></a>
<a class="card tile" href="[[BP]]/golf/january-golf-simulator-setup/"><div><h3>January set-up plan</h3><p>A four-week planning order for starting a UK bay in January.</p></div><span class="tile-cta">Read the plan &rarr;</span></a>

<a class="card tile" href="[[BP]]/golf/square-golf/"><div><h3>Square Golf</h3><p>Official UK Home placement, indoor-only and credit notes, plus dated prices.</p></div><span class="tile-cta">Open the Square hub &rarr;</span></a>
<a class="card tile" href="[[BP]]/golf/shot-scope-lm1/"><div><h3>Shot Scope LM1</h3><p>Official 1.4 to 1.5 m placement, free-app terms, and the dated Amazon UK price.</p></div><span class="tile-cta">Open the LM1 hub &rarr;</span></a>
<a class="card tile" href="[[BP]]/golf/garmin-approach-r10-vs-r50/"><div><h3>Garmin R10 vs R50</h3><p>Official placement, screen and ball notes for the two Garmin units.</p></div><span class="tile-cta">Compare the two &rarr;</span></a>
<a class="card tile" href="[[BP]]/golf/how-to-choose-a-golf-launch-monitor/"><div><h3>How to choose a launch monitor</h3><p>A decision order: measure official placement, then software, then dated prices.</p></div><span class="tile-cta">Read the order &rarr;</span></a>
<a class="card tile" href="[[BP]]/golf/golf-simulator-in-a-shared-garage/"><div><h3>Shared garage</h3><p>Measure the remaining floor when a car still parks there, against official figures.</p></div><span class="tile-cta">Read the garage notes &rarr;</span></a>
<a class="card tile" href="[[BP]]/golf/golf-simulator-computer-and-devices/"><div><h3>Computers and devices</h3><p>Official GSPro Windows 10 or 11 wording, plus phone, tablet and built-in screens.</p></div><span class="tile-cta">Read device notes &rarr;</span></a>

</div>'''),

# ---------------- LAUNCH MONITORS HUB ----------------
dict(
    path="/golf/launch-monitors/",
    direct_answer=("What launch monitors are listed on Amazon UK?", "Checked Amazon UK models run from £172.00 (Shot Scope LM1), £399.00 (Rapsodo MLM2PRO) and £429.00 (Garmin Approach R10), up to £649.00–£1,699.00 (Square Golf, SkyTrak ST MAX) and £4,787.24 (Garmin Approach R50 with built-in 10 inch touchscreen). A later check on 30 Nov 2026 added the Bushnell Golf LPi Circle B Edition at £1,285.90."),
    title="Golf launch monitors on Amazon UK",
    short="Launch monitors",
    crumbs=GOLF,
    type="article",
    description="How home golf launch monitors differ, where each one sits, and the launch monitors listed on Amazon UK with prices checked 24 Nov 2026.",
    itemlist=[
        ("Shot Scope LM1", "/golf/launch-monitors/#shot-scope-lm1"),
        ("Garmin Approach R10", "/golf/launch-monitors/#garmin-approach-r10"),
        ("Rapsodo MLM2PRO", "/golf/launch-monitors/#rapsodo-mlm2pro"),
        ("Square Golf indoor launch monitor", "/golf/launch-monitors/#square-golf-indoor"),
        ("Square Golf Omni", "/golf/launch-monitors/#square-golf-omni"),
        ("SkyTrak ST MAX", "/golf/launch-monitors/#skytrak-st-max"),
        ("Garmin Approach R50", "/golf/launch-monitors/#garmin-approach-r50"),
        ("Bushnell Golf LPi Circle B Edition", "/golf/launch-monitors/#bushnell-lpi"),
    ],
    faq=[
        ("Where does a radar launch monitor sit compared with a camera unit?", "Radar units such as the Garmin R10, Rapsodo MLM2PRO and Shot Scope LM1 sit 1.4 to 2.6 m behind the ball. Camera units such as the Garmin R50, SkyTrak ST MAX and Square Golf Omni sit beside the ball."),
        ("Do all launch monitors need a subscription?", "No. Shot Scope LM1 uses the free Shot Scope app with no subscription. Other units, such as the Garmin R10 and R50, require an active subscription for virtual course play."),
    ],
    related=[
        ("/compare/", "Compare all 8 launch monitor brands", "Includes Bushnell/Foresight, Uneekor and FlightScope alongside Amazon UK models."),
        ("/golf/room-size-guide/", "Room size guide", "Full ceiling, width and depth checklist."),
        ("/golf/launch-monitors-under-1000/", "Launch monitors under £1,000", "Focused look at entry-level units."),
        ("/golf/garmin-r10-vs-rapsodo-mlm2pro/", "Garmin R10 vs Rapsodo MLM2PRO", "Two behind-the-ball units compared on placement and software."),
        ("/golf/square-golf-vs-skytrak-st-max/", "Square Golf vs SkyTrak ST MAX", "Two beside-the-ball indoor units, from official placement figures."),
        ("/golf/bushnell-lpi-vs-garmin-r50/", "Bushnell LPi vs Garmin R50", "Indoor camera units compared from official pages and dated prices."),
        ("/golf/launch-monitor-glossary/", "Launch monitor glossary", "Smash factor, carry, spin and other official data terms."),
    ],
    body='''<p class="lede">A launch monitor measures what happens when you hit the ball, such as ball speed and launch angle. Many also link to simulator software so you can play virtual courses.</p>
[[svg:radar-vs-camera]]
<h2>Behind the ball or beside it</h2>
<p>Where a launch monitor sits decides how much room it needs.</p>
<ul>
<li>Radar units such as the Garmin Approach R10, Rapsodo MLM2PRO and Shot Scope LM1 sit on the floor behind the golfer. Garmin's R10 manual says to place it 1.8 to 2.4 m (6 to 8 ft) behind the tee. The official Rapsodo golf FAQ, fetched 30 Nov 2026, says 7.5 ft behind the ball for the MLM2PRO, with at least 8 ft to the net and a little more than 15 ft in total. Shot Scope's UK spec puts the LM1 around 1.4 to 1.5 m (55 in) behind the ball.</li>
<li>Camera units such as the Garmin Approach R50, SkyTrak ST MAX, Square Golf Omni and the Bushnell LPi sit in an indoor bay. Garmin's R50 manual says about 0.5 m (1.5 ft) to the side of the tee, facing it. Official Bushnell LPi pages list a 7 x 10 inch hitting zone.</li>
</ul>
<p>See the [[link:/golf/room-size-guide/|room size guide]] for each maker's figures, or open the [[link:/compare/|brand comparison hub]] to include Uneekor, FlightScope and Bushnell/Foresight.</p>
<h2>Launch monitors listed on Amazon UK</h2>
<div class="tbl"><table><thead><tr><th>Model</th><th>Price checked [[checked]]</th><th>Where it sits (maker)</th></tr></thead><tbody>
<tr><td>[[buy:shot-scope-lm1|Shot Scope LM1]]</td><td>[[price:shot-scope-lm1]]</td><td>1.4 to 1.5 m (55 in) behind the ball (Shot Scope UK spec)</td></tr>
<tr><td>[[buy:garmin-approach-r10|Garmin Approach R10]]</td><td>[[price:garmin-approach-r10]]</td><td>1.8 to 2.4 m behind the tee</td></tr>
<tr><td>[[buy:rapsodo-mlm2pro|Rapsodo MLM2PRO]]</td><td>[[price:rapsodo-mlm2pro]]</td><td>7.5 ft behind the ball; a little more than 15 ft total (official FAQ, 30 Nov 2026)</td></tr>
<tr><td>[[buy:square-golf-indoor|Square Golf indoor launch monitor]]</td><td>[[price:square-golf-indoor]]</td><td>Official UK Home page: hitting-area centre 42 cm in front and 23 cm to the right; 15 x 15 cm zone. Do not assume this for Omni</td></tr>
<tr><td>[[buy:square-golf-omni|Square Golf Omni]]</td><td>[[price:square-golf-omni]]</td><td>Beside the golfer, about 14 to 20 in from the tee (retailer figure)</td></tr>
<tr><td>[[buy:skytrak-st-max|SkyTrak ST MAX]]</td><td>[[price:skytrak-st-max]]</td><td>Beside the ball</td></tr>
<tr><td>[[buy:garmin-approach-r50|Garmin Approach R50]]</td><td>[[price:garmin-approach-r50]] (24 Nov 2026)</td><td>About 0.5 m to the side of the tee</td></tr>
<tr><td>[[buy:bushnell-lpi|Bushnell Golf LPi Circle B Edition]]</td><td>[[price:bushnell-lpi]] (30 Nov 2026)</td><td>Official page lists a 7 x 10 inch hitting zone; no side-distance figure on that page</td></tr>
</tbody></table></div>
<p class="small">Most prices were checked on [[checked]]. The Bushnell LPi was fetched on 30 Nov 2026. Prices change often. Check Amazon for the current price.</p>
[[p:garmin-approach-r10]][[p:rapsodo-mlm2pro]][[p:shot-scope-lm1]][[p:square-golf-indoor]][[p:square-golf-omni]][[p:skytrak-st-max]][[p:garmin-approach-r50]][[p:bushnell-lpi]]
<h2>Subscriptions</h2>
<p>Some features need a paid subscription. For example, the Amazon listings for the Garmin R10 and R50 say virtual rounds need an active Garmin Golf membership or subscription. By contrast, Shot Scope states its LM1 mobile app is free with no subscription. Check each maker's current terms before you buy, or see the [[link:/golf/golf-simulator-software/|software and subscriptions guide]] and the [[link:/golf/garmin-r10-vs-rapsodo-mlm2pro/|Garmin R10 vs Rapsodo MLM2PRO]] comparison.</p>
''' + SRC_GOLF),

# ---------------- SIMULATOR HUB ----------------
dict(
    path="/golf/simulators/",
    direct_answer=("What components go into a home golf simulator bay?", "A complete bay combines 6 parts: a launch monitor, an impact screen, a padded enclosure with side netting, a hitting mat, a short-throw projector, and simulator software."),
    faq=[
        ("Do I need a short-throw projector for a home golf bay?", "Short-throw projectors such as the BenQ AH700ST, BenQ TH671ST and Optoma GT1080HDR mount closer to the impact screen so your body does not cast a shadow over the image."),
        ("How much space should be left behind an impact screen or net?", "Leave the clearance the screen, net or enclosure maker states. Official SimSpace care guidance, already cited on this site, is to install a SimSpace screen 12 to 16 inches from any wall, to prevent damage. That official figure is for SimSpace screens. If the maker of the screen or net you actually use publishes a different clearance, follow that."),
    ],
    title="Home golf simulator bays: enclosures, screens and projectors",
    short="Simulator bays",
    crumbs=GOLF,
    type="article",
    description="What goes into a home golf simulator bay in the UK: launch monitor, impact screen or net, enclosure, hitting mat, projector and software.",
    itemlist=[
        ("SimSpace golf simulator enclosure", "/golf/simulators/#simspace-enclosure"),
        ("SimSpace Deluxe impact screen", "/golf/simulators/#simspace-impact-screen"),
        ("GoSports golf simulator impact screen", "/golf/simulators/#gosports-impact-screen"),
        ("BenQ AH700ST projector", "/golf/simulators/#benq-ah700st"),
        ("BenQ TH671ST projector", "/golf/simulators/#benq-th671st"),
        ("Optoma GT1080HDR projector", "/golf/simulators/#optoma-gt1080hdr"),
    ],
    related=[
        ("/golf/garage-golf-simulator/", "Garage golf simulator guide", "Fitting a full bay inside a UK garage."),
        ("/golf/room-size-guide/", "Room size guide", "Ceiling height and ball-to-screen clearances."),
        ("/compare/", "Compare bay brands", "SimSpace, GoSports, BenQ and Optoma side by side."),
    ],
    body='''<p class="lede">A home simulator bay puts a picture of the shot in front of you. It needs a launch monitor plus a few other parts.</p>
[[svg:bay-dimensions]]
<h2>The parts of a home bay</h2>
<ol>
<li><strong>Launch monitor</strong> to measure the shot. See [[link:/golf/launch-monitors/|launch monitors]].</li>
<li><strong>Impact screen or net</strong> to stop the ball. A screen also takes the projected picture.</li>
<li><strong>Enclosure</strong>, a frame with side netting that holds the screen and catches mishits.</li>
<li><strong>Hitting mat</strong> to protect the floor. See [[link:/golf/nets-and-mats/|nets and mats]].</li>
<li><strong>Projector</strong>, usually a short-throw model so it can sit close to the screen.</li>
<li><strong>Software</strong>, from the launch monitor maker or a third party, sometimes on subscription.</li>
</ol>
<p>Garmin's launch monitor manuals ask for adequate free space behind the net or screen, a net or screen high and wide enough for high or wayward shots, and padding on enclosure frames to reduce ricochet.</p>
<h2>Enclosures</h2>
[[p:simspace-enclosure]]
<h2>Impact screens</h2>
[[p:simspace-impact-screen]][[p:gosports-impact-screen]]
<h2>Projectors</h2>
<p>Check the projector maker's throw distance and mounting guidance against your room before buying, or see our [[link:/golf/golf-simulator-projectors/|projector throw ratio comparison]].</p>
[[p:benq-ah700st]][[p:benq-th671st]][[p:optoma-gt1080hdr]]
<p>Next: [[link:/golf/golf-simulator-enclosures/|enclosures]], [[link:/golf/golf-simulator-impact-screens/|impact screens]], [[link:/golf/golf-simulator-software/|software]], [[link:/golf/garage-golf-simulator/|setting up a simulator in a garage]] and the [[link:/golf/room-size-guide/|room size guide]].</p>
''' + SRC_GOLF),

# ---------------- NETS AND MATS HUB ----------------
dict(
    path="/golf/nets-and-mats/",
    direct_answer=("What do you need for simple net-and-mat home golf practice?", "Pair a 2.1 m to 3 m practice net or steel cage (such as FORZA, Amazon Basics, SimSpace or Hillman PGM) with a protective hitting mat and leave the net maker's recommended clearance behind the fabric."),
    faq=[
        ("Where should a radar launch monitor sit relative to a hitting mat?", "Garmin's Approach R10 manual notes that the bottom edge of the launch monitor should sit above the top surface of the hitting mat."),
        ("Do I need a hitting mat if I use a golf net in the garden?", "Yes. A hitting mat protects your lawn from divots and gives a level, repeatable surface for launch monitor shots."),
    ],
    title="Golf nets, practice cages and hitting mats (UK)",
    short="Nets and mats",
    crumbs=GOLF,
    type="article",
    description="Golf practice nets, cages and hitting mats listed on Amazon UK, with sizes from each listing and prices checked 24 Nov 2026.",
    itemlist=[
        ("Amazon Basics portable golf net", "/golf/nets-and-mats/#amazon-basics-golf-net"),
        ("FORZA 7ft x 7ft pop-up net", "/golf/nets-and-mats/#forza-7ft-net"),
        ("SimSpace Deluxe Home Driving Net", "/golf/nets-and-mats/#simspace-deluxe-net"),
        ("Hillman PGM 3m practice cage", "/golf/nets-and-mats/#hillman-pgm-3m-cage"),
        ("Spurk Winter Strike Mat", "/golf/nets-and-mats/#spurk-winter-strike-mat"),
        ("COSTWAY golf hitting mat", "/golf/nets-and-mats/#costway-hitting-mat"),
        ("GIRAFFYCO 1.5 x 1.2 m hitting mat", "/golf/nets-and-mats/#giraffyco-hitting-mat"),
    ],
    related=[
        ("/golf/golf-nets-for-the-garden/", "Garden golf nets", "Outdoor sizing and safety tips."),
        ("/golf/simulators/", "Simulator bays & screens", "Stepping up from a net to a projected bay."),
        ("/compare/", "Compare brands hub", "Compare net and mat brands alongside launch monitors."),
    ],
    body='''<p class="lede">A net and a mat are the simplest home practice set-up, and they're also part of most indoor simulator bays.</p>
<h2>Nets and practice cages</h2>
<p>Sizes below are from each Amazon listing. Check the net maker's guidance on how much free space to leave behind the net.</p>
[[p:amazon-basics-golf-net]][[p:forza-7ft-net]][[p:simspace-deluxe-net]][[p:hillman-pgm-3m-cage]]
<h2>Hitting mats</h2>
<p>If you use a radar launch monitor on a mat, Garmin's R10 manual notes that the bottom edge of the launch monitor should sit above the mat.</p>
[[p:spurk-winter-strike-mat]][[p:costway-hitting-mat]][[p:giraffyco-hitting-mat]]
<p>More: [[link:/golf/golf-nets-for-the-garden/|golf nets for the garden]] and a closer look at [[link:/golf/golf-hitting-mats/|hitting mats]].</p>
''' + SRC_GOLF),

# ---------------- GUIDE: PROJECTORS ----------------
dict(
    path="/golf/golf-simulator-projectors/",
    direct_answer=("Which short-throw projector throw ratios fit a UK bay?", "For a 2.4 m wide 16:9 impact screen, the BenQ TH671ST (£738.99, 3,000 lm) and laser BenQ AH700ST (£1,749.00, 4,000 lm) mount roughly 1.66 to 1.99 m away (0.69–0.83 throw ratio), while the Optoma GT1080HDR (£795.99, 3,800 lm) mounts around 1.18 m away (0.49:1 fixed)."),
    title="Golf simulator projectors: throw ratios and brightness (UK)",
    short="Simulator projectors",
    crumbs=GOLF,
    type="article",
    description="Short-throw golf simulator projectors on Amazon UK compared by official throw ratio, lumens, lamp vs laser light source and placement distance.",
    itemlist=[
        ("BenQ TH671ST short-throw projector", "/golf/golf-simulator-projectors/#benq-th671st"),
        ("Optoma GT1080HDR short-throw projector", "/golf/golf-simulator-projectors/#optoma-gt1080hdr"),
        ("BenQ AH700ST laser golf projector", "/golf/golf-simulator-projectors/#benq-ah700st"),
    ],
    faq=[
        ("How far from the impact screen does a short-throw projector sit?", "Multiply your screen width by the projector's throw ratio. For a 2.4 m wide image, a 0.69 to 0.83 lens (BenQ TH671ST and AH700ST) sits roughly 1.66 m to 1.99 m from the screen, whereas a 0.49 lens (Optoma GT1080HDR) sits around 1.18 m away."),
        ("Is 3,000 to 4,000 lumens bright enough for a garage golf simulator?", "BenQ notes 3,000 ANSI lumens on the TH671ST keeps the image visible with room lights on, while the laser AH700ST increases output to 4,000 ANSI lumens."),
    ],
    related=[
        ("/golf/simulators/", "Home simulator bays", "Enclosures, impact screens and full bay parts."),
        ("/golf/garage-golf-simulator/", "Garage golf simulator guide", "Checking ceiling tracks and screen clearance."),
        ("/compare/", "Compare all simulator brands", "Compare launch monitors, bays, mats and projectors side by side."),
        ("/golf/golf-simulator-impact-screens/", "Impact screens", "Screen widths used to work out throw distance."),
        ("/golf/golf-simulator-projector-placement/", "Projector placement and mounting", "Throw-ratio distances and what to check before you drill."),
        ("/golf/benq-th671st/", "BenQ TH671ST", "Official 0.69 to 0.83 throw and the dated Amazon UK price."),
        ("/golf/benq-ah700st/", "BenQ AH700ST", "The laser short-throw model with the same official throw range."),
        ("/golf/optoma-gt1080hdr/", "Optoma GT1080HDR", "Official 0.49:1 throw and the dated Amazon UK price."),
    ],
    body='''<p class="lede">A short-throw projector lets you mount the unit ahead of or just above the hitting area so the golfer does not cast a shadow onto the impact screen. Three 1080p models were listed on Amazon UK when we checked on [[checked]].</p>
<h2>Throw ratios &amp; screen distances compared</h2>
<p>To find the approximate throw distance for a 16:9 image, multiply the image width by the maker's throw ratio.</p>
<div class="tbl"><table><thead><tr><th>Model</th><th>Light source</th><th>Brightness (maker)</th><th>Throw ratio</th><th>Approx. distance for 2.4 m wide screen</th><th>Price checked</th></tr></thead><tbody>
<tr><td>BenQ TH671ST</td><td>Lamp (up to 15,000 h LampSave)</td><td>3,000 ANSI lm</td><td>0.69 – 0.83 (1.2x zoom)</td><td>1.66 – 1.99 m</td><td>[[price:benq-th671st]]</td></tr>
<tr><td>Optoma GT1080HDR</td><td>Lamp (up to 15,000 h Eco+)</td><td>3,800 lm</td><td>0.49:1 (fixed)</td><td>~1.18 m</td><td>[[price:optoma-gt1080hdr]]</td></tr>
<tr><td>BenQ AH700ST</td><td>Laser (20,000 h)</td><td>4,000 ANSI lm</td><td>0.69 – 0.83 (1.2x zoom)</td><td>1.66 – 1.99 m</td><td>[[price:benq-ah700st]]</td></tr>
</tbody></table></div>
<p class="small">Throw distances above are calculated from the makers' published throw ratios for a 2.4 m wide 16:9 image. Always verify exact ceiling offset and mount clearance in the maker's manual before drilling.</p>
<h2>Checked models on Amazon UK</h2>
[[p:benq-th671st]][[p:optoma-gt1080hdr]][[p:benq-ah700st]]
<h2>Choosing between zoom and fixed lenses</h2>
<ul>
<li><strong>1.2x optical zoom (BenQ TH671ST / AH700ST):</strong> Gives placement flexibility across a 1.66 to 1.99 m range for a 2.4 m wide screen, helpful if ceiling joists sit in a fixed position.</li>
<li><strong>0.49:1 fixed short-throw (Optoma GT1080HDR):</strong> Sits closer to the screen (~1.18 m for 2.4 m width), keeping it further ahead of a tall golfer's driver swing, with exact positioning set by mount distance.</li>
<li><strong>Keystone &amp; screen fill:</strong> BenQ's AH700ST adds 2D horizontal/vertical keystone (&plusmn;30&deg;) and Screen Fill presets (16:9, 16:10, 4:3, 1:1) for non-widescreen enclosures.</li>
</ul>
<h2>Sources</h2><ul class="sources">
<li>BenQ AH700ST specifications: https://www.benq.com/en-us/projector/golf/ah700st/spec.html</li>
<li>BenQ TH671ST specifications &amp; golf projector page: https://www.benq.com/en-us/projector/home-projectors/th671st/spec.html</li>
<li>Optoma GT1080HDR official specifications: https://www.optomausa.com/product/gt1080hdr</li>
<li>Amazon UK listings checked on [[checked]].</li>
</ul>''',
),

# ---------------- ROOM SIZE GUIDE ----------------
dict(
    path="/golf/room-size-guide/",
    direct_answer=("How much space does a UK home golf simulator need?", "Makers cite official ceiling and placement figures. SkyTrak's official plan-your-space page, re-read 30 Nov 2026, says a 10 ft (3.05 m) ceiling typically offers ample clearance and that many golfers say 9 ft (2.74 m) is enough, measured from the top of the hitting mat, generally suggests 12 ft (3.66 m) of width, and, from SkyTrak's experience, a 17 ft (5.18 m) room depth offers a comfortable and spacious setting. Official behind-the-ball radar totals include a little more than 15 ft (about 4.57 m+) on the Rapsodo golf FAQ fetched 30 Nov 2026, or the Garmin R10 layout of 1.8 to 2.4 m behind the tee plus at least 2.4 m of ball flight."),
    howto=dict(
        name="How to check if a golf simulator fits your UK room",
        steps=[
            ("Measure ceiling height from the hitting mat", "Measure from the top of your hitting mat to the lowest overhead beam, light or garage door track (makers cite 2.74 m to 3.05 m+)."),
            ("Measure room width and depth", "Check width for full swings (SkyTrak suggests 10 ft minimum, 12 ft comfortable, plus 1-2 ft if sharing left and right-handed) and depth for radar vs camera placement."),
            ("Check net or enclosure clearance", "Verify the net, screen or enclosure dimensions and leave the maker's stated buffer behind the fabric."),
            ("Do a slow driver swing test", "Stand at the intended tee position and make a slow driver swing to verify full clearance."),
        ],
    ),
    title="How much room do you need for a golf simulator? (UK guide)",
    short="Room size guide",
    crumbs=GOLF,
    type="article",
    js=True,
    description="Ceiling height, width and depth for a home golf simulator, using Garmin, Rapsodo and SkyTrak published figures, converted to metres for UK rooms.",
    faq=[
        ("What ceiling height do you need for an indoor golf simulator?", "SkyTrak says a 10 ft (3.05 m) ceiling typically offers ample clearance and many golfers manage with 9 ft (2.74 m). Rapsodo says 9 ft may suit golfers around 5 ft 8 in and under, while taller players may need 10 or 11 ft. Measure from the top of your hitting mat to the lowest overhead obstruction."),
        ("How much room depth does a radar unit need vs a camera unit?", "The Garmin R10 sits 6 to 8 ft (1.8 to 2.4 m) behind the tee with at least 8 ft of ball flight. The official Rapsodo golf FAQ, fetched 30 Nov 2026, places the MLM2PRO 7.5 ft behind the ball, with at least 8 ft to the net, a little more than 15 ft in total. Camera units sit beside the ball, saving behind-the-golfer depth. SkyTrak's official plan-your-space page, re-read 30 Nov 2026, says that, from SkyTrak's experience, a 17 ft room depth offers a comfortable and spacious setting."),
        ("What extra width is needed for both left- and right-handed golfers?", "SkyTrak suggests adding 1 to 2 ft of extra width when both left- and right-handed golfers use the bay. Beside-the-ball camera units also need moving to the opposite side of the hitting area."),
    ],
    related=[
        ("/compare/", "Compare launch monitor brands", "See placement and room space across 8 brands."),
        ("/golf/garage-golf-simulator/", "Garage golf simulator guide", "Practical UK garage measurements and layout."),
        ("/golf/launch-monitors/", "Launch monitors on Amazon UK", "Compare behind-the-ball vs beside-the-ball units."),
        ("/golf/golf-simulator-ceiling-height/", "Ceiling height guide", "How to measure from the mat to the lowest obstruction."),
        ("/golf/room-measuring-checklist/", "Room measuring checklist", "A printable pre-purchase list against the same official figures."),
    ],
    body='''<p class="lede">A UK home golf bay is decided by three measurements: ceiling height from the top of the hitting mat, room width, and room depth. Enter yours in the checker, then compare them with the Garmin, Rapsodo and SkyTrak figures in the table.</p>
<div class="callout">The quickest check, which SkyTrak suggests: stand where you'd hit, take a slow practice swing with your driver, and see whether you clear the ceiling, walls and lights.</div>
<div class="room-tool" id="room-checker">
<h2>Check your room against makers' published figures</h2>
<p class="small">Enter your room dimensions in metres or in feet and inches, measured from the top of the hitting mat to the lowest beam, light or door track. The results use only the SkyTrak, Rapsodo and Garmin figures already cited in the table below. Conversions use 1 m = 3.28084 ft and are ours, not the maker's. Nothing is sent off this page.</p>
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
    <legend>Launch monitor type</legend>
    <label><input type="radio" name="rm-monitor" value="either" checked> Not sure yet</label>
    <label><input type="radio" name="rm-monitor" value="radar"> Behind-the-ball radar</label>
    <label><input type="radio" name="rm-monitor" value="camera"> Beside-the-ball camera</label>
  </fieldset>
  <fieldset>
    <legend>Who will use the bay</legend>
    <label><input type="radio" name="rm-hands" value="one" checked> One handedness</label>
    <label><input type="radio" name="rm-hands" value="both"> Left- and right-handed golfers</label>
  </fieldset>
</div>
<div class="room-results" id="room-fit-results" role="status" aria-live="polite"><p class="small">Enable JavaScript to compare your measurements live against the makers' figures below.</p></div>
</div>
[[svg:radar-vs-camera]]
<h2>Makers' published figures</h2>
<div class="tbl"><table><thead><tr><th>Launch monitor</th><th>Where it sits</th><th>Ball to net or screen</th><th>Other figures</th></tr></thead><tbody>
<tr><td>Garmin Approach R10</td><td>On the ground 6 to 8 ft (1.8 to 2.4 m) behind the tee</td><td>At least 8 ft (2.4 m) indoors</td><td>Garmin asks for adequate ceiling height and nothing obstructing the backswing or follow-through</td></tr>
<tr><td>Rapsodo MLM2PRO</td><td>7.5 ft behind the ball (official FAQ, 30 Nov 2026)</td><td>At least 8 ft</td><td>Official FAQ, fetched 30 Nov 2026: a little more than 15 ft in total indoors. Taller players may need to place the device further back to capture their entire swing video</td></tr>
<tr><td>Garmin Approach R50</td><td>About 1.5 ft (0.5 m) to the side of the tee, facing it</td><td>Not stated in the manual</td><td>A Garmin staff reply says the room needs space for a full swing with each club plus 2 x 2 ft clear in front of the R50</td></tr>
<tr><td>SkyTrak ST MAX</td><td>Beside the ball</td><td>Not stated in the user guide</td><td>Minimum unobstructed area 10 ft long by 10 ft wide; ceiling height varies with your height and club length</td></tr>
<tr><td>Square Golf Omni</td><td>Beside the golfer, about 14 to 20 in from the tee (retailer figure, not a Square official measurement)</td><td>Not stated on Square's official Home or FAQ pages cited here</td><td>Not a Square official room-size figure. Retailer Shop Indoor Golf recommends 9 ft high, 10 ft wide and 12 ft deep</td></tr>
</tbody></table></div>
<p class="small">Feet are the makers' units. Metric conversions are ours: 7.5 ft is about 2.29 m, 8 ft about 2.4 m, 9 ft about 2.7 m, 10 ft about 3.05 m, 12 ft about 3.7 m and 15 ft about 4.57 m.</p>
<h2>Ceiling height</h2>
<p>None of these makers gives one ceiling height that suits everyone, because it depends on your height, your swing and the club. SkyTrak says a 10 ft ceiling typically offers ample clearance and that many golfers say 9 ft is enough. Rapsodo says a 9 ft ceiling may suit golfers about 5 ft 8 in and under, taller golfers may need 10 or 11 ft, and suggests allowing 6 to 9 in above the highest point of your swing.</p>
<p>Measure from the top of your hitting mat, not the floor, and to the lowest thing overhead, such as a beam, light or garage door track.</p>
<h2>Width</h2>
<p>SkyTrak says its screens and nets range from 8 to 13 ft wide and suggests a 12 ft room width for a more spacious feel, plus an extra 1 to 2 ft if both left- and right-handed golfers will use it. Camera units that sit beside the ball need moving to the other side for a left-handed golfer.</p>
<h2>Depth</h2>
<p>Depth is where radar and camera units differ most.</p>
<ul>
<li>Radar behind the golfer: add the space behind the ball for the unit to the ball-to-net distance. For the Garmin R10, that's 6 to 8 ft plus at least 8 ft. For the Rapsodo MLM2PRO, the official golf FAQ fetched 30 Nov 2026 puts the indoor total at a little more than 15 ft (7.5 ft behind the ball plus at least 8 ft to the net).</li>
<li>Camera beside the ball: the unit takes no extra depth behind you, but you still need room for your stance and backswing, the ball-to-screen distance, and the screen maker's clearance behind the screen. SkyTrak suggests 17 ft of room depth for a comfortable set-up, and gives a minimum of 16 ft for its Studio 10 enclosure.</li>
</ul>
<h2>Before you buy</h2>
<ol>
<li>Measure ceiling height, width and depth in metres and feet.</li>
<li>Check the launch monitor maker's set-up page for the exact model.</li>
<li>Check the net, screen or enclosure listing for its own size and the space it needs behind it.</li>
<li>Do the slow driver swing test in the space.</li>
</ol>
<p>Related: [[link:/golf/launch-monitor-vs-simulator/|launch monitor vs simulator]], [[link:/golf/garage-golf-simulator/|garage simulator set-up]].</p>
''' + SRC_GOLF),

# ---------------- LM vs SIM ----------------
dict(
    path="/golf/launch-monitor-vs-simulator/",
    direct_answer=("What is the difference between a launch monitor and a golf simulator?", "A launch monitor measures shot data such as ball speed, launch angle and carry on its own screen or mobile app. A full simulator adds an impact screen, padded enclosure, hitting mat, short-throw projector and course software."),
    title="Launch monitor vs golf simulator: what's the difference?",
    short="Launch monitor vs simulator",
    crumbs=GOLF,
    type="article",
    description="A launch monitor measures your shots; a golf simulator adds an impact screen, software and an enclosure. See how they differ and what you need in the UK.",
    faq=[
        ("Can I start with a launch monitor and net, then add a screen later?", "Yes. Many golfers start with a launch monitor, hitting mat and practice net using a phone or tablet, then add an impact screen, enclosure and short-throw projector later."),
        ("Do launch monitors include simulator courses?", "Some include trial or bundled driving range features, while full virtual course play often requires an active brand subscription or third-party simulator software."),
        ("Does a built-in screen make the R50 a full simulator bay?", "No. The Garmin R50 listing describes a built-in 10 inch touchscreen, which can show data and, with a subscription, virtual rounds on that screen. A projected garage bay still needs an enclosure, an impact screen and a projector or a separate large display."),
        ("Where does the Bushnell LPi sit on this split?", "Official Bushnell LPi pages describe an indoor camera unit with no on-unit display, built for simulation with Foresight Premier software. A gaming PC and a software membership are not included in the hardware. We fetched the Amazon UK listing on 30 Nov 2026; see the LPi vs R50 page."),
    ],
    related=[
        ("/compare/", "Compare launch monitor brands", "See subscription policies and bundled software by brand."),
        ("/golf/launch-monitors-under-1000/", "Launch monitors under £1,000", "Entry-level options to start with."),
        ("/golf/simulators/", "Home simulator bays", "Enclosures, impact screens and short-throw projectors."),
        ("/golf/planning-a-home-golf-simulator/", "Planning order", "Measure, then monitor type, then net or enclosure, then software."),
    ],
    body='''<p class="lede">A launch monitor is the measuring device. A simulator is a full set-up built around one, with a screen and software that show the shot and let you play virtual courses.</p>
<h2>Launch monitor on its own</h2>
<p>On its own, a launch monitor shows numbers, such as ball speed, launch angle and carry, on its own screen or a phone app. You can use one at a driving range, or at home into a net.</p>
<h2>A full simulator</h2>
<p>A home simulator adds an impact screen or net, an enclosure to catch mishits, a hitting mat, a projector or TV, and software. Some launch monitors include simulator features, sometimes on a subscription. For example, the Rapsodo MLM2PRO listing describes it as a "mobile launch monitor + golf simulator", and the Garmin R50 listing says it has a built-in 10 inch touchscreen and that virtual rounds need a subscription.</p>
<div class="tbl"><table><thead><tr><th></th><th>Launch monitor only</th><th>Full simulator</th></tr></thead><tbody>
<tr><td>What you see</td><td>Shot numbers on a device or phone</td><td>The shot on a screen, plus numbers</td></tr>
<tr><td>Space</td><td>Depends on the unit; radar units need room behind the ball</td><td>The unit's space plus room for the screen or enclosure</td></tr>
<tr><td>Extra parts</td><td>Net and mat for home use</td><td>Screen, enclosure, mat, projector, software</td></tr>
</tbody></table></div>
<h2>Which to start with</h2>
<p>You can start with a launch monitor, a net and a mat, and add a screen and projector later. If you plan to build a bay, check the [[link:/golf/room-size-guide/|room size guide]] first, then the [[link:/golf/simulators/|simulator bay parts]].</p>
<h2>What "simulator" on a product page often means</h2>
<p>Makers sometimes use the word simulator for an app that shows a driving range or a short course on a phone or on the unit's own screen. That is not the same as a garage bay with an impact screen and a projector. The Rapsodo MLM2PRO listing calls the unit a mobile launch monitor and golf simulator; you still need space, a net or screen, and you should read the current software terms. The Garmin Approach R50 listing includes a 10 inch touchscreen and says virtual rounds need a subscription. The Bushnell LPi official pages describe indoor simulation with Foresight Premier software, a required membership for data, and a gaming PC that is not included.</p>
<h2>Room and software checks that sit between the two</h2>
<ul>
<li>Radar units need depth behind the golfer; camera units sit beside the ball. See [[link:/compare/radar-vs-camera-launch-monitors/|radar vs camera]].</li>
<li>Course play is often a paid plan on top of the hardware. See [[link:/golf/golf-simulator-software/|software and subscriptions]].</li>
<li>A putting mode in software (for example SkyTrak Auto Putt or Putt It Out) is not the same as a floor putting mat. Mats we fetched on 30 Nov 2026 are on [[link:/golf/putting-at-home/|putting at home]].</li>
<li>A projector is only needed if you want a large projected image. We did not add new projector listings in the 30 Nov 2026 fetch; the three short-throw models already on this site remain the ones we have checked.</li>
</ul>
<p>If you are starting out, [[link:/golf/golf-simulator-for-beginners/|golf simulator for beginners]] sets out a first mat-and-net path, then a later projected bay.</p>
''' + SRC_GOLF),

# ---------------- GUIDE: UNDER 1000 ----------------
dict(
    path="/golf/launch-monitors-under-1000/",
    direct_answer=("Which golf launch monitors under £1,000 were listed on Amazon UK?", "Four models were under £1,000 when checked on [[checked]]: Shot Scope LM1 (£172.00), Garmin Approach R10 (£429.00), Rapsodo MLM2PRO (£399.00) and Square Golf indoor (£649.00)."),
    faq=[
        ("Which launch monitor under £1,000 has no subscription?", "Shot Scope LM1 uses the free Shot Scope mobile app with no subscription and includes a 3.5 inch colour screen on the unit."),
        ("Which under-£1,000 unit saves the most room depth?", "The Square Golf indoor unit is a camera launch monitor rather than a behind-the-ball radar unit, though you should verify its exact set-up guide before ordering."),
    ],
    title="Golf launch monitors under £1,000 on Amazon UK",
    short="Under £1,000",
    crumbs=GOLF,
    type="article",
    description="Launch monitors under £1,000 listed on Amazon UK, compared by where they sit and how much room the maker says they need. Prices checked 24 Nov 2026.",
    itemlist=[
        ("Shot Scope LM1", "/golf/launch-monitors-under-1000/#shot-scope-lm1"),
        ("Garmin Approach R10", "/golf/launch-monitors-under-1000/#garmin-approach-r10"),
        ("Rapsodo MLM2PRO", "/golf/launch-monitors-under-1000/#rapsodo-mlm2pro"),
        ("Square Golf indoor launch monitor", "/golf/launch-monitors-under-1000/#square-golf-indoor"),
    ],
    related=[
        ("/compare/", "Compare all 8 brands", "See how budget models stack up against SkyTrak, Uneekor and FlightScope."),
        ("/golf/room-size-guide/", "Room size guide", "Check depth before buying a behind-the-ball unit."),
        ("/golf/nets-and-mats/", "Nets and mats", "Pair an entry launch monitor with a net and mat."),
        ("/golf/garmin-r10-vs-rapsodo-mlm2pro/", "Garmin R10 vs Rapsodo MLM2PRO", "The two closest-priced behind-the-ball units compared."),
        ("/golf/budget-golf-simulator-builds/", "Budget builds", "Example nets, mats and monitors added up at dated prices."),
    ],
    body='''<p class="lede">These four launch monitors were listed on Amazon UK under £1,000 when we checked on [[checked]]. We've set out where each one sits and what the maker says about space, so you can check them against your room.</p>
<div class="tbl"><table><thead><tr><th>Model</th><th>Price checked</th><th>Placement</th><th>Indoor space (maker)</th></tr></thead><tbody>
<tr><td>Shot Scope LM1</td><td>[[price:shot-scope-lm1]]</td><td>Behind the ball, ~1.4 to 1.5 m (55 in)</td><td>Check Shot Scope guide + net clearance</td></tr>
<tr><td>Garmin Approach R10</td><td>[[price:garmin-approach-r10]]</td><td>Behind the ball, 1.8 to 2.4 m</td><td>Ball at least 2.4 m from the net</td></tr>
<tr><td>Rapsodo MLM2PRO</td><td>[[price:rapsodo-mlm2pro]]</td><td>Behind the ball, 7.5 ft (official FAQ, 30 Nov 2026)</td><td>At least 8 ft to the net; a little more than 15 ft in total</td></tr>
<tr><td>Square Golf indoor</td><td>[[price:square-golf-indoor]]</td><td>Beside the ball (check maker guide)</td><td>Check maker set-up guide</td></tr>
</tbody></table></div>
<h2>The four models</h2>
[[p:shot-scope-lm1]][[p:garmin-approach-r10]][[p:rapsodo-mlm2pro]][[p:square-golf-indoor]]
<h2>Things to check</h2>
<ul>
<li>Room depth, if the unit sits behind you. See the [[link:/golf/room-size-guide/|room size guide]].</li>
<li>Whether simulator features need a subscription.</li>
<li>Which phone or tablet the app works with.</li>
<li>Seller and returns details on the Amazon listing.</li>
</ul>
''' + SRC_GOLF),

# ---------------- GUIDE: GARAGE ----------------
dict(
    path="/golf/garage-golf-simulator/",
    direct_answer=("What checks come first for a UK garage golf simulator?", "Measure the lowest overhead obstruction — usually a garage door track, opener or beam — from the top of your hitting mat, leave the official SimSpace 12 to 16 in gap behind the screen, and pick a beside-the-ball camera monitor if total depth is under a little more than 15 ft (about 4.57 m), the official Rapsodo indoor total fetched 30 Nov 2026."),
    howto=dict(
        name="How to set up a golf simulator in a UK garage",
        steps=[
            ("Measure ceiling height, width and depth", "Measure from the mat surface to any garage door track, opener or roof beam."),
            ("Pick a launch monitor for your depth", "Choose a behind-the-ball radar unit if you have 4.5 m+ depth, or a beside-the-ball camera unit to save depth."),
            ("Choose a padded enclosure or impact screen", "Check frame width and height against your garage walls and leave free space behind the screen."),
            ("Add a hitting mat and short-throw projector", "Position a short-throw projector based on its throw ratio so the golfer does not cast a shadow."),
        ],
    ),
    title="Setting up a golf simulator in a UK garage",
    short="Garage simulator",
    crumbs=GOLF,
    type="article",
    description="A step-by-step guide to fitting a home golf simulator into a UK garage: measuring, picking a launch monitor for the depth, screens, mats and projectors.",
    faq=[
        ("Does a golf simulator fit in a UK single garage?", "This site does not publish a standard UK garage size. Measure ceiling height from the hitting mat to the lowest beam or door track, then width and depth, and compare those numbers with official SkyTrak, Rapsodo and Garmin figures. Always test a slow driver swing from your intended hitting spot before ordering an enclosure."),
        ("Why use a short-throw projector in a garage bay?", "Short-throw models like the BenQ AH700ST mount closer to the impact screen, reducing the chance of your body or club casting a shadow on the image."),
    ],
    related=[
        ("/golf/room-size-guide/", "Room size guide", "Full ceiling, width and depth checklist."),
        ("/compare/", "Compare brands hub", "Compare beside-the-ball camera units vs radar units for garage layouts."),
        ("/golf/simulators/", "Enclosures & projectors", "Full list of screens, bays and short-throw projectors."),
        ("/golf/golf-simulator-ceiling-height/", "Ceiling height guide", "Measuring door tracks and beams from the hitting mat."),
        ("/golf/budget-golf-simulator-builds/", "Budget garage baskets", "Example dated hardware totals for a projected bay."),
        ("/golf/garage-electrics-for-a-golf-simulator/", "UK garage electrics", "Registered electricians, leads, and new circuits."),
        ("/golf/golf-simulator-safety-and-neighbours/", "Safety and neighbours", "Rebound, padding, lighting and courtesy hours."),
    ],
    body='''<p class="lede">A garage can have more depth than a spare room, which helps with launch monitors that sit behind the golfer. Check the ceiling height carefully, including any garage door track or opener.</p>
[[svg:bay-dimensions]]
<h2>1. Measure the space</h2>
<p>Measure the lowest point overhead, including any garage door track, opener or beam, then the width and depth. Use the [[link:/golf/room-size-guide/|room size guide]] to compare your figures with each maker's.</p>
<h2>2. Pick a launch monitor that suits the depth</h2>
<p>Radar units sit behind the golfer and need more depth. Garmin's R10 manual puts it 1.8 to 2.4 m behind the tee, with the ball at least 2.4 m from the net. Camera units such as the Garmin R50 or SkyTrak ST MAX sit beside the ball, which saves depth.</p>
[[p:garmin-approach-r10]][[p:skytrak-st-max]]
<h2>3. Choose a screen or enclosure</h2>
<p>An enclosure holds the impact screen and side netting. Check its frame size against your width and height, and leave the clearance the maker asks for behind the screen.</p>
[[p:simspace-enclosure]][[p:gosports-impact-screen]]
<h2>4. Add a mat</h2>
[[p:giraffyco-hitting-mat]]
<h2>5. Add a projector</h2>
<p>A short-throw projector can sit nearer the screen. Check the projector maker's throw distance for your screen size.</p>
[[p:benq-ah700st]]
<h2>6. Safety checks</h2>
<ul>
<li>Garmin's manuals ask for adequate ceiling height, nothing obstructing the swing, free space behind the net or screen, and padding on enclosure frames.</li>
<li>Keep cars, windows and anything fragile away from the hitting area.</li>
</ul>
''' + SRC_GOLF),

# ---------------- GUIDE: R50 vs ST MAX ----------------
dict(
    path="/golf/garmin-r50-vs-skytrak-st-max/",
    direct_answer=("How do the Garmin Approach R50 and SkyTrak ST MAX differ?", "Both sit beside the ball to save room depth. The Garmin R50 (£4,787.24) includes a built-in 10 inch touchscreen and 3-camera tracking, while the SkyTrak ST MAX (£1,699.00) costs less than half as much and includes 1 year of software in its Amazon UK listing."),
    faq=[
        ("Do you need a separate PC or tablet for the Garmin Approach R50?", "The Amazon UK listing notes the Garmin Approach R50 includes a built-in 10 inch colour touchscreen display, though virtual course rounds still require an active Garmin Golf membership."),
        ("What software is included with the SkyTrak ST MAX?", "The Amazon UK listing checked on 24 Nov 2026 states 1 year of software is included with the SkyTrak ST MAX."),
    ],
    title="Garmin Approach R50 vs SkyTrak ST MAX",
    short="R50 vs ST MAX",
    crumbs=GOLF,
    type="article",
    description="Garmin Approach R50 and SkyTrak ST MAX compared side by side using Amazon UK listing details and each maker's set-up guidance. Prices checked 24 Nov 2026.",
    related=[
        ("/compare/", "Compare all 8 launch monitor brands", "See how R50 and ST MAX compare with Uneekor, Bushnell, FlightScope and Square Golf."),
        ("/golf/room-size-guide/", "Room size guide", "Room clearance rules for camera units."),
    ],
    body='''<p class="lede">Both of these are camera-based launch monitors that sit beside the ball. Here's how they compare on the details their makers and Amazon UK listings publish.</p>
<div class="tbl"><table><thead><tr><th></th><th>Garmin Approach R50</th><th>SkyTrak ST MAX</th></tr></thead><tbody>
<tr><td>Price checked [[checked]]</td><td>[[price:garmin-approach-r50]]</td><td>[[price:skytrak-st-max]]</td></tr>
<tr><td>Where it sits</td><td>About 0.5 m to the side of the tee, facing it (Garmin manual)</td><td>Beside the ball (SkyTrak)</td></tr>
<tr><td>Space figures</td><td>Room for a full swing with each club plus 2 x 2 ft clear in front of the unit (Garmin staff)</td><td>Minimum unobstructed area 10 ft by 10 ft; ceiling varies (SkyTrak user guide)</td></tr>
<tr><td>Screen</td><td>Built-in 10 inch touchscreen (Amazon listing)</td><td>Not stated in the listing</td></tr>
<tr><td>Measuring system (listing)</td><td>3-camera system</td><td>Dual Doppler radar plus photometric cameras</td></tr>
<tr><td>Software</td><td>Virtual rounds need an active Garmin Golf membership (listing)</td><td>Listing title says 1 year of software included</td></tr>
<tr><td>Size and weight (listing)</td><td>26.9 x 19.1 x 41.9 cm; 9 lb</td><td>Package 34.11 x 29.39 x 14.1 cm; 2.27 kg</td></tr>
</tbody></table></div>
<h2>Amazon UK product details</h2>
[[p:garmin-approach-r50]][[p:skytrak-st-max]]
<h2>How to choose between them</h2>
<ul>
<li>Price: the R50 was more than twice the ST MAX's price when we checked.</li>
<li>Screen: the R50 has its own screen; check what device the ST MAX needs for its software.</li>
<li>Subscriptions: compare each maker's current software terms.</li>
<li>Left- and right-handed players: both sit beside the ball, so the unit moves to the other side for a left-hander.</li>
</ul>
''' + SRC_GOLF),

# ---------------- GUIDE: GARDEN NETS ----------------
dict(
    path="/golf/golf-nets-for-the-garden/",
    direct_answer=("What garden golf net sizes are available on Amazon UK?", "Checked options span 7 ft x 7 ft pop-up nets (FORZA £59.49) and 2.44 x 2.44 m portable nets (Amazon Basics £46.74) up to 2.5 x 2.5 x 3.84 m frames (SimSpace £209.99) and 3 x 3 m steel cages (Hillman PGM £251.99)."),
    faq=[
        ("How wide should a garden golf net be for full swings?", "Checked Amazon UK listings range from 7 ft x 7 ft (FORZA pop-up) and 2.44 m x 2.44 m (Amazon Basics) up to 2.5 m x 2.5 m x 3.84 m (SimSpace) and 3 m x 3 m (Hillman PGM cage)."),
        ("Can a pop-up garden net stay outside all year?", "Check each maker's listing: lighter pop-up nets are typically designed to pack away between sessions, whereas heavier steel-framed cages are built for semi-permanent garden use."),
    ],
    title="Golf nets for the garden: sizes and options on Amazon UK",
    short="Garden golf nets",
    crumbs=GOLF,
    type="article",
    description="Golf practice nets and cages for UK gardens, compared by the sizes given in each Amazon UK listing, with prices checked 24 Nov 2026.",
    itemlist=[
        ("Amazon Basics portable golf net", "/golf/golf-nets-for-the-garden/#amazon-basics-golf-net"),
        ("FORZA 7ft x 7ft pop-up net", "/golf/golf-nets-for-the-garden/#forza-7ft-net"),
        ("SimSpace Deluxe Home Driving Net", "/golf/golf-nets-for-the-garden/#simspace-deluxe-net"),
        ("Hillman PGM 3m practice cage", "/golf/golf-nets-for-the-garden/#hillman-pgm-3m-cage"),
    ],
    related=[
        ("/golf/nets-and-mats/", "All nets and hitting mats", "Includes hitting mats to protect your lawn."),
        ("/golf/launch-monitors-under-1000/", "Launch monitors under £1,000", "Portable radar monitors to pair with a garden net."),
    ],
    body='''<p class="lede">A net is the simplest way to practise full swings at home. These are listed on Amazon UK, from pop-up nets to steel-framed cages.</p>
<div class="tbl"><table><thead><tr><th>Net</th><th>Size (listing)</th><th>Price checked</th></tr></thead><tbody>
<tr><td>Amazon Basics portable golf net</td><td>2.44 m x 2.44 m</td><td>[[price:amazon-basics-golf-net]]</td></tr>
<tr><td>FORZA pop-up net</td><td>7 ft x 7 ft</td><td>[[price:forza-7ft-net]]</td></tr>
<tr><td>SimSpace Deluxe Home Driving Net</td><td>2.5 m x 2.5 m x 3.84 m</td><td>[[price:simspace-deluxe-net]]</td></tr>
<tr><td>Hillman PGM practice cage</td><td>3 m x 3 m</td><td>[[price:hillman-pgm-3m-cage]]</td></tr>
</tbody></table></div>
<h2>Checked garden nets</h2>
[[p:amazon-basics-golf-net]][[p:forza-7ft-net]][[p:simspace-deluxe-net]][[p:hillman-pgm-3m-cage]]
<h2>Before you buy</h2>
<ul>
<li>Leave free space behind the net, as the net maker advises.</li>
<li>Think about neighbours, windows and anything a wayward shot could reach.</li>
<li>Check whether the net is meant to stay up outdoors or to be packed away.</li>
<li>Add a [[link:/golf/nets-and-mats/|hitting mat]] to protect the lawn.</li>
</ul>'''),

*GUIDE_PAGES,
*MORE_GOLF_PAGES,

# ---------------- RACING HUB ----------------
dict(
    path="/racing/",
    direct_answer=("What do you need for a home sim racing rig?", "You need a wheel base and pedals (from £199.99 geared kits to £264.99–£504.95 direct drive), a sturdy desk clamp, folding seat (~136 x 54 cm) or fixed cockpit (up to 170 x 60 cm), and a TV or monitor stand."),
    title="Sim racing at home: wheels, pedals, cockpits and stands (UK)",
    short="Sim racing",
    description="UK guides to a home sim racing set-up: wheel bases, pedals, cockpits and rigs, seats and monitor stands, with Amazon UK prices checked 24 Nov 2026.",
    h1="Sim racing wheels, pedals and cockpits for UK rooms",
    hero=dict(
        variant="hero-racing",
        eyebrow="Sim Racing Section",
        lede="From a folding seat that tucks into a corner to an aluminium profile rig with direct drive force feedback, compare footprints and Amazon UK hardware.",
        cta_primary=("Room & set-up guide", "/racing/room-and-setup-guide/"),
        cta_secondary=("Direct drive wheels", "/racing/direct-drive-wheels/"),
        stats=[("22", "Amazon UK racing items checked"), ("~136x54 cm", "folding seat footprint"), ("7", "racing brands")],
        svg="racing-hero",
    ),
    related=[
        ("/compare/", "Compare all brands", "Includes Logitech, Thrustmaster, Fanatec, MOZA, Playseat, NLR and GT Omega."),
        ("/golf/", "Home golf bays", "Explore launch monitors, nets and simulator bays."),
        ("/racing/wheels-by-budget/", "Wheels by budget", "Dated Amazon UK price bands for kits and direct drive bases."),
        ("/racing/start-here/", "Start here", "Every sim racing guide in a logical reading order."),
    ],
    faq=[
        ("What do you need for a home sim racing rig?", "A wheel base and pedals, a way to hold them (a clamp, a wheel stand or a cockpit), and a screen. Folding seats and full cockpits have different footprints, which are listed from official and dated product pages on the room and set-up guide."),
        ("Where are sim racing terms defined?", "On the [[link:/racing/sim-racing-glossary/|sim racing glossary]], and on the [[link:/glossary/|glossary hub]] that also links to golf launch monitor terms."),
        ("How do you choose a budget band?", "Use the dated Amazon UK baskets on [[link:/racing/sim-racing-budget-tiers/|budget tiers]] and [[link:/racing/wheels-by-budget/|wheels by budget]]. Prices were checked on the date shown on those pages."),
    ],
    body='''<p class="lede">A sim racing set-up needs a wheel and pedals, something solid to mount them on, and a screen in front of you. This section covers each part and how much room it takes.</p>
<h2>Explore sim racing</h2>
<div class="cards two">
<a class="card tile" href="[[BP]]/racing/start-here/"><div><h3>Start here</h3><p>Every sim racing guide in a logical reading order, from platform to dated budgets.</p></div><span class="tile-cta">Start here &rarr;</span></a>
<a class="card tile" href="[[BP]]/racing/room-fit-checker/"><div><h3>Room fit checker</h3><p>Compare a measured floor with official Playseat and Next Level Racing footprints.</p></div><span class="tile-cta">Open the checker &rarr;</span></a>
<a class="card tile" href="[[BP]]/racing/sim-racing-gifts/"><div><h3>Sim racing gifts</h3><p>Dated wheels, stands and cockpits for Christmas 2026, with official footprints.</p></div><span class="tile-cta">See gift ideas &rarr;</span></a>
<a class="card tile" href="[[BP]]/racing/room-and-setup-guide/"><div><h3>Room and set-up guide</h3><p>Floor space for desk, stand and cockpit set-ups, using makers' dimensions.</p></div><span class="tile-cta">Check footprints &rarr;</span></a>
<a class="card tile" href="[[BP]]/racing/sim-racing-room-size/"><div><h3>Sim racing room size</h3><p>Clearance, doorway checks, monitor-stand height and triples, from official footprints.</p></div><span class="tile-cta">Read guide &rarr;</span></a>
<a class="card tile" href="[[BP]]/racing/direct-drive-wheels/"><div><h3>Wheels and pedals</h3><p>Direct drive and geared wheels on Amazon UK, plus pedal sets.</p></div><span class="tile-cta">See wheels &amp; pedals &rarr;</span></a>
<a class="card tile" href="[[BP]]/racing/cockpits-and-rigs/"><div><h3>Cockpits, seats and stands</h3><p>Foldable seats, full cockpits, wheel stands and monitor stands.</p></div><span class="tile-cta">See cockpits &rarr;</span></a>
<a class="card tile" href="[[BP]]/racing/pedals/"><div><h3>Pedals</h3><p>Standalone Fanatec and Logitech sets, plus bundles that already include pedals.</p></div><span class="tile-cta">See pedals &rarr;</span></a>
<a class="card tile" href="[[BP]]/racing/wheel-stands-vs-cockpits/"><div><h3>Wheel stands vs cockpits</h3><p>Footprints for a stand, a folding seat and a fixed or profile cockpit.</p></div><span class="tile-cta">Compare mounts &rarr;</span></a>
<a class="card tile" href="[[BP]]/racing/budget-sim-racing-rigs/"><div><h3>Budget sim racing rigs</h3><p>Example UK hardware baskets from a wheel stand to a profile frame, using dated prices.</p></div><span class="tile-cta">See price-band baskets &rarr;</span></a>
<a class="card tile" href="[[BP]]/racing/sim-racing-wheels-ps5-xbox-pc/"><div><h3>Wheels by platform</h3><p>Official maker notes and checked listing titles for PS5, Xbox and PC.</p></div><span class="tile-cta">Check platforms &rarr;</span></a>
<a class="card tile" href="[[BP]]/racing/wheels-by-budget/"><div><h3>Wheels by budget</h3><p>Kits and direct drive bases grouped by Amazon UK prices checked on a stated date.</p></div><span class="tile-cta">See price bands &rarr;</span></a>
<a class="card tile" href="[[BP]]/racing/direct-drive-vs-belt/"><div><h3>Direct drive vs belt</h3><p>Official wording from Fanatec, Logitech and Thrustmaster on how the motor drives the rim.</p></div><span class="tile-cta">Read the difference &rarr;</span></a>
<a class="card tile" href="[[BP]]/racing/monitors-triple-screens-vr/"><div><h3>Monitors, triples and VR</h3><p>Official Next Level Racing triple-stand sizes, plus 27 inch monitors and a PlayStation VR2 bundle fetched on 30 Nov 2026.</p></div><span class="tile-cta">Read display options &rarr;</span></a>
<a class="card tile" href="[[BP]]/racing/fanatec-csl-dd-vs-moza-r5-vs-logitech-g-pro/"><div><h3>CSL DD vs R5 vs G PRO</h3><p>Official peak torque and platforms for three direct drive options, including a 30 Nov 2026 Logitech kit.</p></div><span class="tile-cta">Compare three wheels &rarr;</span></a>
<a class="card tile" href="[[BP]]/racing/next-level-racing-vs-playseat/"><div><h3>Next Level Racing vs Playseat</h3><p>Official footprints for folding seats and the F-GT, with dated Amazon UK prices.</p></div><span class="tile-cta">Compare cockpits &rarr;</span></a>
<a class="card tile" href="[[BP]]/racing/sim-racing-glossary/"><div><h3>Sim racing glossary</h3><p>Direct drive, load cell, newton-metres, VESA and other listing terms defined.</p></div><span class="tile-cta">Read glossary &rarr;</span></a>
<a class="card tile" href="[[BP]]/racing/faq/"><div><h3>Sim racing FAQ</h3><p>Short answers on drive types, platforms, prices, floor space and screens.</p></div><span class="tile-cta">Read questions &rarr;</span></a>
<a class="card tile" href="[[BP]]/racing/sim-racing-for-beginners/"><div><h3>Sim racing for beginners</h3><p>Check the platform first, then a wheel kit and a mount. Add a stronger base later if you want one.</p></div><span class="tile-cta">Read the beginner path &rarr;</span></a>
<a class="card tile" href="[[BP]]/racing/sim-racing-cable-management-and-power/"><div><h3>Cables and power</h3><p>General planning for cable routing and sockets around a rig.</p></div><span class="tile-cta">Read guide &rarr;</span></a>
<a class="card tile" href="[[BP]]/racing/sim-racing-seating-position/"><div><h3>Seating position</h3><p>A checklist for pedals, wheel and screen positions.</p></div><span class="tile-cta">Read guide &rarr;</span></a>
<a class="card tile" href="[[BP]]/racing/seating-and-pedal-planner/"><div><h3>Seating and pedal planner</h3><p>Official footprints and pedal-force notes, with no invented seating angle.</p></div><span class="tile-cta">Open the planner &rarr;</span></a>
<a class="card tile" href="[[BP]]/racing/sim-racing-noise-and-neighbours/"><div><h3>Noise and neighbours</h3><p>Courtesy notes for a racing rig, without invented wheel or pedal decibels.</p></div><span class="tile-cta">Read the guide &rarr;</span></a>
<a class="card tile" href="[[BP]]/racing/planning-a-sim-racing-setup/"><div><h3>Planning a sim racing setup</h3><p>Platform first, then wheel, pedals, mount, display, then floor space and power.</p></div><span class="tile-cta">Read the order &rarr;</span></a>
<a class="card tile" href="[[BP]]/racing/desk-setup-vs-cockpit/"><div><h3>Desk setup vs cockpit</h3><p>Official footprints and a Logitech note on floor-mounted load-cell pedals.</p></div><span class="tile-cta">Compare mounts &rarr;</span></a>
<a class="card tile" href="[[BP]]/racing/folding-sim-racing-rigs/"><div><h3>Folding sim racing rigs</h3><p>Official Playseat Challenge size, plus the listed GTLite Pro, with no invented packed figure.</p></div><span class="tile-cta">Read guide &rarr;</span></a>
<a class="card tile" href="[[BP]]/racing/load-cell-vs-potentiometer-pedals/"><div><h3>Load-cell pedals explained</h3><p>Official Fanatec and Logitech force figures for the two standalone sets we list.</p></div><span class="tile-cta">Read the difference &rarr;</span></a>
<a class="card tile" href="[[BP]]/racing/cockpit-accessories/"><div><h3>Cockpit accessories</h3><p>Official shifter, handbrake and quick-release notes, with dated pedals where we have them.</p></div><span class="tile-cta">Open the accessories hub &rarr;</span></a>
<a class="card tile" href="[[BP]]/racing/shifters-and-handbrakes/"><div><h3>Shifters and handbrakes</h3><p>Official Fanatec, Logitech, MOZA and Thrustmaster notes. No accessory prices.</p></div><span class="tile-cta">Read official notes &rarr;</span></a>
<a class="card tile" href="[[BP]]/racing/wheel-quick-release/"><div><h3>Wheel quick release</h3><p>Official Fanatec QR2 and Logitech RS QR notes. Both sides have to match.</p></div><span class="tile-cta">Read QR notes &rarr;</span></a>
<a class="card tile" href="[[BP]]/racing/sim-racing-games-and-platforms/"><div><h3>Games and platforms</h3><p>Official iRacing, F1 25, GT7, Forza and ACC notes, plus wheel-platform checks.</p></div><span class="tile-cta">Read game notes &rarr;</span></a>
<a class="card tile" href="[[BP]]/racing/used-sim-racing-kit/"><div><h3>Used sim racing kit</h3><p>A checklist for model, platform, quick release and accessories. No used prices.</p></div><span class="tile-cta">Read checklist &rarr;</span></a>
<a class="card tile" href="[[BP]]/racing/sim-racing-in-a-uk-flat/"><div><h3>Sim racing in a UK flat</h3><p>Official footprints and neighbour courtesy, with no invented decibel figure.</p></div><span class="tile-cta">Read the flat guide &rarr;</span></a>
<a class="card tile" href="[[BP]]/racing/sim-racing-in-a-garage/"><div><h3>Sim racing in a garage</h3><p>Official Logitech temperature notes and cockpit weights. No invented humidity figure.</p></div><span class="tile-cta">Read the garage guide &rarr;</span></a>
<a class="card tile" href="[[BP]]/racing/fanatec/"><div><h3>Fanatec</h3><p>CSL DD, GT DD Pro and CSL Elite Pedals V2, official figures and dated prices.</p></div><span class="tile-cta">Open the Fanatec hub &rarr;</span></a>
<a class="card tile" href="[[BP]]/racing/moza-r5/"><div><h3>MOZA R5</h3><p>Official 5.5 Nm and the dated Amazon UK bundle price.</p></div><span class="tile-cta">Open the R5 hub &rarr;</span></a>
<a class="card tile" href="[[BP]]/racing/logitech-g/"><div><h3>Logitech G</h3><p>G923, RS50 and G PRO, official torque notes and dated Amazon UK prices.</p></div><span class="tile-cta">Open the Logitech hub &rarr;</span></a>
<a class="card tile" href="[[BP]]/racing/thrustmaster-t300-rs-gt/"><div><h3>Thrustmaster T300 RS GT</h3><p>Official belt-drive note and the dated Amazon UK price.</p></div><span class="tile-cta">Open the T300 hub &rarr;</span></a>
<a class="card tile" href="[[BP]]/racing/moza-r5-vs-logitech-g923/"><div><h3>MOZA R5 vs Logitech G923</h3><p>Direct drive bundle versus a geared kit, official specs and dated prices.</p></div><span class="tile-cta">Compare the two &rarr;</span></a>
<a class="card tile" href="[[BP]]/racing/gt-vs-formula-seating/"><div><h3>GT vs Formula seating</h3><p>Official F-GT footprints for the two sitting positions, with no invented angles.</p></div><span class="tile-cta">Compare positions &rarr;</span></a>
<a class="card tile" href="[[BP]]/racing/logitech-g923-vs-thrustmaster-t300/"><div><h3>G923 vs T300 RS GT</h3><p>Official drive-type wording and dated Amazon UK prices for the two kits.</p></div><span class="tile-cta">Compare the two &rarr;</span></a>
<a class="card tile" href="[[BP]]/racing/wheelbase-torque/"><div><h3>Wheelbase torque</h3><p>Official newton-metre figures, and a clear note where no official Nm was recorded.</p></div><span class="tile-cta">See official Nm &rarr;</span></a>
<a class="card tile" href="[[BP]]/racing/sim-racing-in-a-spare-room/"><div><h3>Sim racing in a spare room</h3><p>Official footprints and door-swing checks for a UK box room.</p></div><span class="tile-cta">Read the spare-room notes &rarr;</span></a>
<a class="card tile" href="[[BP]]/racing/golf-and-sim-racing-in-one-room/"><div><h3>Golf and racing in one room</h3><p>Official golf placement and official racing footprints, measured separately.</p></div><span class="tile-cta">Read the shared-room notes &rarr;</span></a>
<a class="card tile" href="[[BP]]/racing/sim-racing-budget-tiers/"><div><h3>Budget tiers</h3><p>Dated rig-and-wheel baskets, plus later monitor and VR add-ons.</p></div><span class="tile-cta">See tiers &rarr;</span></a>

</div>
<h2>The parts of a sim racing set-up</h2>
<ol>
<li><strong>Wheel base and wheel</strong>, either geared or belt-driven, or direct drive.</li>
<li><strong>Pedals</strong>, often bundled with the wheel; some upgrades use a load cell brake.</li>
<li><strong>Mount</strong>: a desk clamp, a wheel stand, or a full cockpit with a seat.</li>
<li><strong>Screen</strong>: a TV, one monitor or three, often on a monitor stand.</li>
<li><strong>Extras</strong> such as a shifter or handbrake.</li>
</ol>
<p>Check that each part works with your console or PC. Official game and publisher notes are on [[link:/racing/sim-racing-games-and-platforms/|games and platforms]]; shifter, handbrake and quick-release notes are on the new official-source guides; hardware platform details are on [[link:/racing/sim-racing-wheels-ps5-xbox-pc/|wheels for PS5, Xbox and PC]] and in each Amazon listing title.</p>'''),

# ---------------- RACING ROOM GUIDE ----------------
dict(
    path="/racing/room-and-setup-guide/",
    direct_answer=("How much floor space does a home sim racing setup need?", "A wheel stand takes roughly 57 x 48 cm, a folding Playseat Challenge ActiFit unfolds to 136 x 54 cm (9 kg), and a dual-position Next Level Racing F-GT cockpit measures 140 x 60 cm in GT mode or 170 x 60 cm in Formula mode."),
    title="Sim racing room and set-up guide: how much space you need",
    short="Room and set-up guide",
    crumbs=RACE,
    type="article",
    description="How much floor space a sim racing set-up takes, from a wheel stand to a full cockpit, using Playseat, Next Level Racing and Amazon UK listing dimensions.",
    faq=[
        ("How much floor space does a foldable racing cockpit take?", "Playseat lists the Challenge ActiFit at 136 x 54 x 96 cm (L x W x H) when unfolded, weighing 9 kg, and folds away between sessions."),
        ("Can a folding stand handle a direct drive wheel?", "Some folding frames flex under high torque. Next Level Racing states its F-GT includes wheel and pedal strengthening kits for direct drive wheels; always verify wheel base compatibility on the cockpit maker's site."),
    ],
    related=[
        ("/racing/direct-drive-wheels/", "Wheels and pedals", "Compare geared kits vs direct drive bases."),
        ("/racing/cockpits-and-rigs/", "Cockpits, seats and stands", "Full comparison of stands, folding seats and frames."),
    ],
    body='''<p class="lede">A sim racing set-up takes much less space than a golf bay. The floor space depends on how you mount the wheel, from a folding stand to a full cockpit.</p>
<h2>Footprints from makers and listings</h2>
<div class="tbl"><table><thead><tr><th>Set-up</th><th>Dimensions</th><th>Source</th></tr></thead><tbody>
<tr><td>Grefinity height-adjustable wheel stand</td><td>57.4 x 48 x 80 cm; 10.1 kg</td><td>Amazon UK listing</td></tr>
<tr><td>Playseat Challenge ActiFit (foldable)</td><td>136 x 54 x 96 cm (L x W x H); 9 kg; recommended driver length at least 120 cm</td><td>Playseat FAQ</td></tr>
<tr><td>Next Level Racing F-GT, Formula position</td><td>170 x 60 x 100 cm; maximum supported weight 130 kg</td><td>Next Level Racing support page</td></tr>
<tr><td>Next Level Racing F-GT, GT position</td><td>140 x 60 x 125 cm</td><td>Next Level Racing support page</td></tr>
<tr><td>Next Level Racing F-GT monitor stand</td><td>20.32 x 60.96 x 114.3 cm; 9.07 kg</td><td>Amazon UK listing</td></tr>
</tbody></table></div>
<p class="small">Add room to get in and out of the seat, and the depth of your screen or monitor stand in front of the wheel.</p>
<h2>Three ways to mount a wheel</h2>
<h3>Desk clamp</h3>
<p>Many geared wheels clamp to a desk. It takes no extra floor space, but the desk needs to stay put under force, and your chair needs to stay still when you brake.</p>
<h3>Wheel stand</h3>
<p>A folding stand holds the wheel and pedals and can be stored away. You sit on your own chair or sofa.</p>
[[p:grefinity-wheel-stand]]
<h3>Cockpit</h3>
<p>A cockpit fixes the seat, wheel and pedals together, so nothing moves under braking. Next Level Racing says the F-GT now includes pedal and wheel strengthening kits for direct drive wheels and high-load brake pedals.</p>
[[p:playseat-challenge]][[p:nlr-f-gt]]
<h2>Screens</h2>
<p>Single and triple monitor stands sit in front of the cockpit. The Next Level Racing Elite triple stand listing says it holds three 21 to 43 inch screens.</p>
[[p:nlr-f-gt-monitor-stand]]
<h2>Before you buy</h2>
<ol>
<li>Measure the floor area and leave space to get in and out.</li>
<li>Check the cockpit's supported wheel bases and pedals on the maker's page.</li>
<li>Check the cockpit's weight limit and recommended driver height.</li>
<li>Check console or PC compatibility for the wheel and pedals.</li>
</ol>
<p>For doorway checks, monitor-stand height and triples, see the companion [[link:/racing/sim-racing-room-size/|sim racing room size]] page.</p>
<h2>Sources</h2><ul class="sources">
<li>Playseat Challenge ActiFit FAQ: https://www.playseat.com/en-us/pages/faq-challenge-actifit</li>
<li>Next Level Racing F-GT Cockpit (NLR-S010) support page: https://support.nextlevelracing.com/hc/en-us/articles/13018208861199-Next-Level-Racing-F-GT-Cockpit-NLR-S010</li>
<li>Amazon UK listings linked on this page, checked [[checked]].</li>
</ul>'''),

# ---------------- RACING: WHEELS ----------------
dict(
    path="/racing/direct-drive-wheels/",
    direct_answer=("Which sim racing wheels and direct drive bases are listed on Amazon UK?", "Checked Amazon UK listings run from geared and belt kits (Logitech G923 £199.99, Thrustmaster T300 RS GT £296.99) up to direct drive bases (Fanatec CSL DD £264.99 PC-only, MOZA R5 bundle £389.00, Logitech G RS50 £499.99, Fanatec GT DD Pro £504.95)."),
    faq=[
        ("What is the difference between geared and direct drive sim racing wheels?", "In a direct drive base such as the Fanatec CSL DD, MOZA R5 or Logitech G RS50, the wheel rim mounts directly to the motor shaft. Entry kits like the Logitech G923 drive the rim through internal gears."),
        ("Do direct drive wheel bases work on PS5 as well as PC?", "Only console-licensed models such as the Fanatec Gran Turismo DD Pro and Logitech G RS50 list PS5/PS4 compatibility; PC-only bases like the Fanatec CSL DD (PC) do not."),
    ],
    title="Direct drive and geared sim racing wheels on Amazon UK",
    short="Wheels and pedals",
    crumbs=RACE,
    type="article",
    description="Sim racing wheel bases and pedal sets on Amazon UK, from geared wheels to direct drive bases, with listing details and prices checked 24 Nov 2026.",
    itemlist=[
        ("Logitech G923", "/racing/direct-drive-wheels/#logitech-g923"),
        ("Thrustmaster T300 RS GT", "/racing/direct-drive-wheels/#thrustmaster-t300-rs-gt"),
        ("Fanatec CSL DD", "/racing/direct-drive-wheels/#fanatec-csl-dd"),
        ("MOZA R5 bundle", "/racing/direct-drive-wheels/#moza-r5-bundle"),
        ("Logitech G RS50", "/racing/direct-drive-wheels/#logitech-rs50"),
        ("Fanatec Gran Turismo DD Pro", "/racing/direct-drive-wheels/#fanatec-gt-dd-pro"),
        ("Logitech G PRO Racing Wheel", "/racing/direct-drive-wheels/#logitech-g-pro-wheel"),
    ],
    related=[
        ("/racing/cockpits-and-rigs/", "Cockpits and rigs", "Pair your wheel base with a suitable stand or rig."),
        ("/racing/room-and-setup-guide/", "Sim racing room guide", "Check floor footprint before ordering."),
    ],
    body='''<p class="lede">A direct drive wheel base has the wheel mounted straight onto the motor. Other wheels drive the rim through gears or a belt. The table shows how each Amazon UK listing describes the product.</p>
<h2>Wheels and bases compared</h2>
<div class="tbl"><table><thead><tr><th>Product</th><th>Type (listing)</th><th>Platforms (listing title)</th><th>Price checked</th></tr></thead><tbody>
<tr><td>Logitech G923</td><td>Wheel and pedals kit</td><td>PS5, PC</td><td>[[price:logitech-g923]]</td></tr>
<tr><td>Thrustmaster T300 RS GT</td><td>Wheel and 3-pedal set</td><td>PS5, PS4, PC</td><td>[[price:thrustmaster-t300-rs-gt]]</td></tr>
<tr><td>Fanatec CSL DD</td><td>Direct drive wheel base</td><td>PC</td><td>[[price:fanatec-csl-dd]]</td></tr>
<tr><td>MOZA R5 bundle</td><td>Direct drive base with pedals</td><td>See listing</td><td>[[price:moza-r5-bundle]]</td></tr>
<tr><td>Logitech G RS50</td><td>Direct drive 8Nm base and wheel</td><td>PS5, PC</td><td>[[price:logitech-rs50]] (24 Nov 2026)</td></tr>
<tr><td>Logitech G PRO Racing Wheel</td><td>Direct drive 11 Nm base and wheel kit (pedals sold separately)</td><td>PS5, PC (listing also mentions PS4)</td><td>[[price:logitech-g-pro-wheel]] (30 Nov 2026; usually 3 to 7 months dispatch)</td></tr>
<tr><td>Fanatec Gran Turismo DD Pro</td><td>Direct drive bundle</td><td>PC, PS5, PS4</td><td>[[price:fanatec-gt-dd-pro]]</td></tr>
</tbody></table></div>
<h2>Wheel and pedal kits</h2>
[[p:logitech-g923]][[p:thrustmaster-t300-rs-gt]]
<h2>Direct drive</h2>
<p>Before buying a direct drive base, check that your cockpit, stand or desk maker lists it as supported.</p>
[[p:fanatec-csl-dd]][[p:moza-r5-bundle]][[p:logitech-rs50]][[p:fanatec-gt-dd-pro]][[p:logitech-g-pro-wheel]]
<h2>Pedals</h2>
[[p:fanatec-csl-elite-pedals-v2]][[p:logitech-g-pro-pedals]]
<h2>Things to check</h2>
<ul>
<li>Console or PC compatibility, from the listing title and the maker's page.</li>
<li>Whether the wheel rim and pedals are included or sold separately.</li>
<li>How you'll mount it: see the [[link:/racing/room-and-setup-guide/|room and set-up guide]].</li>
</ul>'''),

# ---------------- RACING: COCKPITS ----------------
dict(
    path="/racing/cockpits-and-rigs/",
    direct_answer=("What sim racing cockpits and stands were checked on Amazon UK?", "Options range from the Grefinity wheel stand (£49.99, no seat) and foldable Playseat Challenge ActiFit (£141.55) / NLR GTLite Pro (£279.00) up to rigid cockpits like the Playseat Trophy (£370.99), NLR F-GT (£439.99) and GT Omega PRIME Lite (£359.90, frame only)."),
    faq=[
        ("Which sim racing cockpits come without a seat?", "Frames such as the GT Omega PRIME Lite and wheel stands like the Grefinity stand are sold without a seat, so you either use your own chair or add a separate bucket seat."),
        ("Can a foldable cockpit store away after racing?", "Yes. Both the Playseat Challenge ActiFit and Next Level Racing GTLite Pro are designed to fold between sessions."),
    ],
    title="Sim racing cockpits, rigs and seats on Amazon UK",
    short="Cockpits and rigs",
    crumbs=RACE,
    type="article",
    description="Sim racing cockpits, foldable seats, wheel stands, seats and monitor stands on Amazon UK, with makers' dimensions and prices checked 24 Nov 2026.",
    itemlist=[
        ("Grefinity wheel stand", "/racing/cockpits-and-rigs/#grefinity-wheel-stand"),
        ("Playseat Challenge ActiFit", "/racing/cockpits-and-rigs/#playseat-challenge"),
        ("Next Level Racing GTLite Pro", "/racing/cockpits-and-rigs/#nlr-gtlite-pro"),
        ("Next Level Racing F-GT", "/racing/cockpits-and-rigs/#nlr-f-gt"),
        ("Playseat Trophy Logitech G Edition", "/racing/cockpits-and-rigs/#playseat-trophy"),
        ("GT Omega PRIME Lite", "/racing/cockpits-and-rigs/#gt-omega-prime-lite"),
    ],
    related=[
        ("/racing/direct-drive-wheels/", "Wheels and pedals", "Check direct drive torque vs cockpit support."),
        ("/racing/room-and-setup-guide/", "Sim racing room guide", "Dimensions and clearance checks."),
        ("/racing/desk-setup-vs-cockpit/", "Desk setup vs cockpit", "When a stand at a desk may be enough."),
        ("/racing/folding-sim-racing-rigs/", "Folding sim racing rigs", "Official Challenge size and other foldable options."),
        ("/racing/planning-a-sim-racing-setup/", "Planning order", "Platform and wheel before you pick a frame."),
    ],
    body='''<p class="lede">From a folding seat that stores against a wall to an aluminium profile rig, these are the cockpit options listed on Amazon UK when we checked. Official footprints and a desk-versus-frame comparison are on the newer guides linked below; the table here is the dated catalogue.</p>
<h2>Choosing a format</h2>
<p>If you want to keep your own chair, start with a wheel stand or a desk clamp. If the rig has to disappear between sessions, the official Playseat Challenge ActiFit figure we can cite is 136 x 54 x 96 cm and 9 kg; the listed Next Level Racing GTLite Pro is also foldable, but we have not quoted a packed size for it. A fixed cockpit such as the official F-GT is 140 x 60 x 125 cm in GT mode or 170 x 60 x 100 cm in Formula mode, with a 130 kg maximum. Walk through that choice on [[link:/racing/desk-setup-vs-cockpit/|desk setup vs cockpit]] and [[link:/racing/folding-sim-racing-rigs/|folding sim racing rigs]], and measure the floor with the [[link:/racing/sim-racing-room-size/|room size]] guide. Plan the platform first with [[link:/racing/planning-a-sim-racing-setup/|planning a sim racing setup]].</p>
<div class="tbl"><table><thead><tr><th>Product</th><th>Type</th><th>Price checked</th></tr></thead><tbody>
<tr><td>Grefinity wheel stand</td><td>Height-adjustable stand, no seat</td><td>[[price:grefinity-wheel-stand]]</td></tr>
<tr><td>Playseat Challenge ActiFit</td><td>Foldable seat cockpit</td><td>[[price:playseat-challenge]]</td></tr>
<tr><td>Next Level Racing GTLite Pro</td><td>Foldable cockpit</td><td>[[price:nlr-gtlite-pro]]</td></tr>
<tr><td>Next Level Racing F-GT</td><td>Formula and GT cockpit</td><td>[[price:nlr-f-gt]]</td></tr>
<tr><td>GT Omega PRIME Lite</td><td>Cockpit frame, no seat</td><td>[[price:gt-omega-prime-lite]]</td></tr>
<tr><td>Playseat Trophy Logitech G Edition</td><td>Cockpit</td><td>[[price:playseat-trophy]]</td></tr>
</tbody></table></div>
<h2>Stands and foldable options</h2>
[[p:grefinity-wheel-stand]][[p:playseat-challenge]][[p:nlr-gtlite-pro]]
<h2>Full cockpits</h2>
[[p:nlr-f-gt]][[p:playseat-trophy]][[p:gt-omega-prime-lite]]
<h2>Seats</h2>
<p>Frames sold without a seat, such as the GT Omega PRIME Lite listed here, need a separate seat.</p>
[[p:gt-omega-inertia-seat]]
<h2>Monitor stands</h2>
[[p:nlr-f-gt-monitor-stand]][[p:nlr-elite-triple-stand]]
<p>For floor space, see the [[link:/racing/room-and-setup-guide/|room and set-up guide]]. To choose a format, see [[link:/racing/wheel-stands-vs-cockpits/|wheel stands vs cockpits]] and the [[link:/racing/budget-sim-racing-rigs/|budget rig baskets]].</p>'''),

*RACING_GUIDE_PAGES,
*MORE_RACING_PAGES,
*MORE_HUB_PAGES,
*ROUND3_PAGES,
*ROUND4_PAGES,
*ROUND5_PAGES,
*ROUND5_MORE_PAGES,
*ROUND6_PAGES,
*ROUND7_PAGES,
*ROUND7_MORE_PAGES,
*ROUND8_PAGES,
*ROUND8_MORE_PAGES,
*ROUND9_PAGES,
*ROUND10_PAGES,
*ROUND11_PAGES,
*ROUND12_PAGES,
*ROUND12_DEPTH_PAGES,
    *ROUND13_PAGES,
    *ROUND13_QUALITY_PAGES,
    *ROUND16_PAGES,
    *DEC23_PAGES,
    *DEC28_PAGES,
    *EXPANSION_PAGES,
    *OVERNIGHT_PAGES,
    *OVERNIGHT2_PAGES,
    *OVERNIGHT3_PAGES,
    *OVERNIGHT4_PAGES,
    *OVERNIGHT5_PAGES,
    *OVERNIGHT6_PAGES,
    *OVERNIGHT7_PAGES,
    *OVERNIGHT8_PAGES,
    *OVERNIGHT9_PAGES,
    *OVERNIGHT10_PAGES,

# ---------------- ABOUT ----------------
dict(
    path="/about/",
    title="About [[SITE_NAME]]",
    short="About",
    description="Who runs [[SITE_NAME]], how we research products, and how Amazon links on the site work now.",
    faq=[
        ("Have you tested the products?", "No. We use makers' manuals and official pages, and Amazon UK listings. Every figure names its source. We do not give star ratings or scores."),
        ("How are prices shown?", "As checked on a stated date, because they change often. The price on Amazon at the time of purchase applies."),
        ("How are Amazon links marked?", "Amazon UK links go straight to Amazon UK with no affiliate tag and are marked as sponsored in the page code. The UK Associates account was closed on 30 Nov 2026, so those links do not currently earn a commission. The wording we use is on the [[link:/affiliate-disclosure/|affiliate disclosure]]."),
    ],
    body='''<p>[[SITE_NAME]] is a UK website about setting up home simulators, starting with golf and sim racing.</p>
<h2>How we research</h2>
<ul>
<li>We use makers' manuals and set-up pages, and Amazon UK listings. Every figure on the site names its source.</li>
<li>We have not tested, reviewed hands-on or owned the products we list.</li>
<li>We don't give star ratings or scores.</li>
<li>Prices are shown as checked on a stated date, because they change often.</li>
</ul>
<h2>How the site is paid for</h2>
<p>Amazon UK links go straight to Amazon UK with no affiliate tag. The UK Associates account was closed on 30 Nov 2026, so those links do not currently earn a commission. The price you pay is the same. See the [[link:/affiliate-disclosure/|affiliate disclosure]].</p>
<p>Spotted something out of date? See the [[link:/contact/|contact page]]. Every page is listed on the [[link:/sitemap/|HTML sitemap]]. Common questions are on the [[link:/faq/|FAQ]].</p>'''),

# ---------------- DISCLOSURE ----------------
dict(
    path="/affiliate-disclosure/",
    title="Affiliate disclosure",
    short="Affiliate disclosure",
    description="Amazon UK links on [[SITE_NAME]] carry no affiliate tag. The UK account closed on 30 Nov 2026, so they do not currently earn a commission.",
    faq=[
        ("Are Amazon links on this site affiliate links?", "No. They are direct Amazon.co.uk links with no affiliate tag, and they are marked as sponsored in the page code. The UK Associates account was closed on 30 Nov 2026, so those links do not currently earn a commission. The price you pay is the same."),
        ("Do the dates on prices still matter?", "Yes. Prices and availability were checked on the date shown on each page and may have changed. The price on Amazon at the time of purchase applies."),
        ("Does a commission change which products are listed?", "No. A commission does not currently apply. We list products that are relevant to the guide and that we can source from an official page or a dated public listing."),
    ],
    body='''<p>Amazon UK links on [[SITE_NAME]] go straight to Amazon UK with no affiliate tag, and they are marked as sponsored in the page code. The UK Associates account was closed on 30 Nov 2026, so those links do not currently earn a commission. The price you pay is the same.</p>
<ul>
<li>No Amazon Associates tag is used on Amazon UK links. The earlier tag belonged to the UK account that closed on 30 Nov 2026, and it was removed.</li>
<li>Prices and availability were checked on the date shown on each page and may have changed. The price on Amazon at the time of purchase applies.</li>
<li>A commission does not currently apply, and it does not change what we include. We list products that are relevant to the guide and that we can source from an official page or a dated public listing.</li>
<li>Official store prices, when we can date them, are kept separate from Amazon snapshots and stay in the currency the official page published. The method is on [[link:/how-we-research/|how we research]].</li>
</ul>
<h2>UK and US disclosure</h2>
<p><strong>UK:</strong> Product links on this site go straight to the retailer, currently Amazon UK, with no affiliate tag. If we join an affiliate programme later, we may earn a commission if you buy through those links, at no extra cost to you. Any paid link is marked <code>rel="sponsored"</code> in the page code, and this page will name the programmes.</p>
<p><strong>US:</strong> A US edition is not live yet. If one is published, the same rule applies: we will say clearly when a link can earn a commission, and we will follow the US Federal Trade Commission guidance on disclosing affiliate relationships. Until then, no US affiliate links are used.</p>
<p>Every product link is managed from one list, so a link only becomes an affiliate link when a programme is approved and switched on. A commission would not change which products we list or the order we list them in.</p>'''),

# ---------------- PRIVACY ----------------
dict(
    path="/privacy/",
    title="Privacy",
    short="Privacy",
    description="How [[SITE_NAME]] handles privacy: no accounts, no analytics, no on-site forms, and what happens on Amazon or Jobber.",
    faq=[
        ("Does this site use its own analytics or advertising cookies?", "No. This site has no accounts, no comments and no forms of its own, and it does not use analytics or advertising cookies of its own."),
        ("What happens when I click an Amazon link?", "Amazon may set cookies to track the visit. That is covered by Amazon's own privacy notice, which is linked on this page."),
        ("What happens if I use the Jobber request form?", "The contact page links to an existing Jobber request form. Details you type there are handled by Jobber, not stored on this site. Read Jobber's privacy notice on that form."),
        ("Who hosts the site?", "The site is hosted on GitHub Pages. GitHub may log technical information such as your IP address, as described in GitHub's privacy statement linked on this page."),
    ],
    body='''<p>Last updated 28 Dec 2026.</p>
<h2>What this site collects</h2>
<p>This site has no accounts, no comments and no forms of its own, and it doesn't use analytics or advertising cookies of its own. Planning tools run in your browser. Checklist ticks stay on your device.</p>
<h2>Hosting</h2>
<p>The site is hosted on GitHub Pages. GitHub may log technical information such as your IP address when you visit, as described in GitHub's privacy statement: https://docs.github.com/en/site-policy/privacy-policies/github-general-privacy-statement</p>
<h2>Amazon links</h2>
<p>When you click a link to Amazon, Amazon may set cookies to track the visit so that a commission can be paid. That's covered by Amazon's own privacy notice: https://www.amazon.co.uk/gp/help/customer/display.html?nodeId=201909010</p>
<h2>Jobber request form</h2>
<p>The [[link:/contact/|contact page]] links to an existing Jobber request form. If you submit that form, Jobber collects the details you type. That is covered by Jobber's own privacy notice on the form, not by this site.</p>
<h2>Changes</h2>
<p>If we add analytics, or a form that stores details on this site, we'll update this page first.</p>'''),

# ---------------- CONTACT ----------------
dict(
    path="/contact/",
    title="Contact",
    short="Contact",
    description="Contact [[SITE_NAME]] through the existing Jobber request form to report a price, link or product update.",
    faq=[
        ("How do I send a correction or enquiry?", "Use the Jobber request form linked on this page. It is the existing request form, not a form hosted on this site."),
        ("How are prices checked today?", "Prices on product pages are shown as checked on a stated date. If a listing looks wrong, check the date on that page and the live Amazon price before you buy."),
        ("Where is the list of every page?", "On the [[link:/sitemap/|HTML sitemap]]. Common questions are on the [[link:/faq/|FAQ hub]]."),
    ],
    body='''<p>Use the existing Jobber request form to report an out-of-date price, a broken link, a product listing that has changed, or a planning enquiry.</p>
<p><a class="btn" href="https://clienthub.getjobber.com/client_hubs/b164570b-b84b-408e-92ca-be370545104c/public/work_request/new" rel="noopener" target="_blank">Open the Jobber request form</a></p>
<p>The form opens on Jobber. Details you type there are handled by Jobber, not stored on this site. See the [[link:/privacy/|privacy page]].</p>
<p>See also [[link:/about/|About]], [[link:/sitemap/|Sitemap]] and [[link:/affiliate-disclosure/|Affiliate disclosure]].</p>'''),

# ---------------- 404 ----------------
dict(
    path="/404.html",
    title="Page not found",
    short="Not found",
    disclosure=False,
    description="This page could not be found on [[SITE_NAME]]. Browse home golf bays, brand comparisons or sim racing.",
    related=[
        ("/golf/", "Home golf", "Room sizes, launch monitors, nets and planning tools for a UK golf bay."),
        ("/racing/", "Sim racing", "Wheels, pedals, cockpits and floor checks for a UK sim racing rig."),
        ("/flight/", "Flight sim", "Desk space, official control sizes and simulator requirements."),
    ],
    body='''<p>That page couldn't be found. Try the [[link:/|home page]], [[link:/compare/|compare brands]], [[link:/golf/|home golf]], [[link:/racing/|sim racing]], [[link:/flight/|flight sim]], [[link:/tools/|planning tools]] or [[link:/search/|search]].</p>'''),
]


_spec_r9d = importlib.util.spec_from_file_location("round9_deepen", os.path.join(_dir, "round9_deepen.py"))
_mod_r9d = importlib.util.module_from_spec(_spec_r9d)
_spec_r9d.loader.exec_module(_mod_r9d)
_mod_r9d.apply_deepen(PAGES)
_mod_r10.apply_diagrams(PAGES)
_mod_r11.apply_round11(PAGES)
_mod_r12.apply_round12_links(PAGES)
_mod_r12d.apply_round12_depth(PAGES)
_mod_r13.apply_round13_links(PAGES)
_mod_r13q.apply_round13_quality(PAGES)
_mod_r14.apply_round14_depth(PAGES)
_mod_r14f.apply_round14_factcheck(PAGES)
_mod_r16.apply_round16_links(PAGES)
_mod_d23.apply_dec23_links(PAGES)
_mod_d28.apply_dec28(PAGES)
_mod_ovn3.apply_overnight3(PAGES)
_mod_ovn4.apply_overnight4(PAGES)
_mod_ovn5.apply_overnight5(PAGES)
_mod_ovn6.apply_overnight6(PAGES)
_mod_ovn7.apply_overnight7(PAGES)
_mod_ovn8.apply_overnight8(PAGES)
_mod_ovn9.apply_overnight9(PAGES)
_mod_ovn10.apply_overnight10(PAGES)

_TOOL_PATHS = {
    "/tools/",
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
for _pg in PAGES:
    if _pg["path"] in _TOOL_PATHS:
        _pg["tool"] = True
