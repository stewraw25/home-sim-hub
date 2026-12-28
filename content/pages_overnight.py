# Overnight pass, 28 Dec 2026: distinct planning tools and a beginner checklist.
# Official maker figures and dated Amazon UK snapshots already on this site only.
# No invented products, prices, tests or reviews.

GOLF = [("Home golf", "/golf/")]
RACING = [("Sim racing", "/racing/")]
TOOLS = [("Tools", "/tools/")]

SRC_SPACE = """<h2>Sources</h2><ul class="sources">
<li>SkyTrak, plan your space: https://www.skytrakgolf.com/pages/plan-your-space</li>
<li>Rapsodo golf FAQ: https://rapsodo.com/pages/frequently-asked-golf-questions-faq</li>
<li>Rapsodo, recommended ceiling height: https://rapsodo.com/blogs/golf/recommended-ceiling-height-for-golf-simulator</li>
<li>Garmin Approach R10 owner's manual: https://www8.garmin.com/manuals/webhelp/GUID-E2BBF6BE-4276-436F-B697-59ABEFD61933/EN-US/GUID-88F65277-47D4-403D-8F79-719CAA256D6B.html</li>
<li>Garmin Approach R50 owner's manual (PDF): https://www8.garmin.com/manuals/webhelp/GUID-D31AA1A2-C026-46EB-9699-FA94F1E8AF0B/EN-US/Approach_R50_OM_EN-US.pdf</li>
</ul>"""

SRC_THROW = """<h2>Sources</h2><ul class="sources">
<li>BenQ TH671ST specifications: https://www.benq.com/en-uk/projector/home-cinema/th671st/specifications.html</li>
<li>BenQ AH700ST specifications: https://www.benq.com/en-uk/business-projector/gaming/ah700st/specifications.html</li>
<li>Optoma GT1080HDR specifications: https://www.optoma.co.uk/product-details/gt1080hdr</li>
<li>SimSpace impact screen care guide, already cited on this site: official 12 to 16 inch wall gap</li>
<li>Amazon UK listings for the SimSpace Deluxe 2.4 x 2.5 m screen and the GoSports screen, checked on the dates shown on those product cards</li>
</ul>"""

SRC_RACE = """<h2>Sources</h2><ul class="sources">
<li>Playseat Challenge ActiFit FAQ: https://www.playseat.com/en-us/pages/faq-challenge-actifit</li>
<li>Next Level Racing F-GT support page: https://support.nextlevelracing.com/hc/en-us/articles/13018208861199-Next-Level-Racing-F-GT-Cockpit-NLR-S010</li>
<li>Amazon UK listings for the Grefinity wheel stand and the Next Level Racing F-GT monitor stand, checked 30 Nov 2026</li>
</ul>"""


def _page(path, q, a, title, short, crumbs, desc, faq, related, body, **extra):
    d = dict(
        path=path,
        direct_answer=(q, a),
        title=title,
        short=short,
        crumbs=crumbs,
        type="article",
        description=desc,
        faq=faq,
        related=related,
        body=body,
    )
    d.update(extra)
    return d


TOOLS_HUB = _page(
    "/tools/",
    "Which planning tools does this site provide?",
    "This hub lists the interactive planning tools on [[SITE_NAME]]. Golf tools cover room fit, screen and projector throw, viewing distance, room darkness, dated costs, a beginner checklist and official projector fan ratings. Racing tools compare a measured floor with official footprints, and plan seat and pedal positions from official figures. Each tool runs in the browser. Nothing is sent off the page. Figures are official maker numbers or dated snapshots, not tests.",
    "Interactive planning tools (UK)",
    "Planning tools",
    [],
    "UK planning tools for a home golf bay or sim racing rig: room fit, throw, viewing distance, darkness, costs and seating.",
    [
        ("Do these tools send my measurements anywhere?", "No. Each tool runs in your browser. Nothing is sent to this site or to a third party."),
        ("Are the results a product ranking?", "No. The tools compare your numbers with official maker figures or dated prices already on this site. They do not score or rank products."),
        ("Where should a beginner start?", "Measure the room first, then use the beginner set-up checklist. The reading order is on home golf: start here."),
    ],
    [
        ("/golf/golf-bay-calculator/", "Golf bay calculator", "Ceiling, width, depth and launch monitor type."),
        ("/golf/screen-and-throw-calculator/", "Screen and throw calculator", "Listed screen sizes and official throw ratios."),
        ("/golf/beginner-setup-checklist/", "Beginner set-up checklist", "A first-bay order you can tick off."),
        ("/golf/viewing-distance-planner/", "Viewing distance planner", "Official standing distance and leftover spectator depth."),
        ("/golf/room-darkness-planner/", "Room darkness planner", "Official sunlight notes and cited projector lumens."),
        ("/racing/room-fit-checker/", "Sim racing room fit checker", "Official footprints against a measured floor."),
        ("/racing/seating-and-pedal-planner/", "Seating and pedal planner", "Official footprints and pedal-force notes."),
        ("/golf/golf-simulator-acoustics/", "Acoustics and projector noise", "Official projector fan ratings, no invented impact figure."),
    ],
    """<p class="lede">These tools help you plan a UK home golf bay or sim racing rig from figures already cited on this site. They run in your browser. They are planning checks, not measurements of your swing and not product tests.</p>
<h2>Golf bay tools</h2>
<div class="cards two">
<a class="card tile" href="[[BP]]/golf/golf-bay-calculator/"><div><h3>Golf bay calculator</h3><p>Enter ceiling, width and depth. Compare them with official SkyTrak, Rapsodo and Garmin figures, and see which launch monitor type suits the depth.</p></div><span class="tile-cta">Open the calculator &rarr;</span></a>
<a class="card tile" href="[[BP]]/golf/garage-room-fit-checker/"><div><h3>Garage and room fit checker</h3><p>The same official space figures, with handedness and golfer-height notes for a garage, spare room or garden room.</p></div><span class="tile-cta">Open the fit checker &rarr;</span></a>
<a class="card tile" href="[[BP]]/golf/screen-and-throw-calculator/"><div><h3>Screen and throw calculator</h3><p>Listed impact-screen sizes, official SimSpace wall gap, and official BenQ and Optoma throw ratios.</p></div><span class="tile-cta">Open the throw calculator &rarr;</span></a>
<a class="card tile" href="[[BP]]/golf/budget-builder/"><div><h3>Dated budget builder</h3><p>Add up dated Amazon UK hardware and official software prices already recorded on this site.</p></div><span class="tile-cta">Open the builder &rarr;</span></a>
<a class="card tile" href="[[BP]]/golf/first-year-cost-planner/"><div><h3>First-year cost planner</h3><p>Hardware snapshots plus official first-year software, kept in the currency each source published.</p></div><span class="tile-cta">Open the planner &rarr;</span></a>
<a class="card tile" href="[[BP]]/golf/budget-build-configurator/"><div><h3>Budget build configurator</h3><p>Dated golf and sim racing baskets by budget band.</p></div><span class="tile-cta">Open the configurator &rarr;</span></a>
<a class="card tile" href="[[BP]]/golf/beginner-setup-checklist/"><div><h3>Beginner set-up checklist</h3><p>Measure, choose a monitor type, stop the ball, then add a picture only if you want one.</p></div><span class="tile-cta">Open the checklist &rarr;</span></a>
<a class="card tile" href="[[BP]]/golf/viewing-distance-planner/"><div><h3>Viewing distance planner</h3><p>Official standing distance from the screen, and leftover depth for a spectator. Not projector throw.</p></div><span class="tile-cta">Open the planner &rarr;</span></a>
<a class="card tile" href="[[BP]]/golf/room-darkness-planner/"><div><h3>Room darkness planner</h3><p>Official Square Golf sunlight notes and cited projector lumens, with no invented lux figure.</p></div><span class="tile-cta">Open the planner &rarr;</span></a>
<a class="card tile" href="[[BP]]/golf/golf-simulator-acoustics/"><div><h3>Acoustics and projector noise</h3><p>Official BenQ and Optoma fan ratings. Club and mat sounds stay unmeasured.</p></div><span class="tile-cta">Open the acoustics tool &rarr;</span></a>
<a class="card tile" href="[[BP]]/golf/room-measuring-checklist/"><div><h3>Room measuring checklist</h3><p>A printable list against official SkyTrak, Garmin and Rapsodo figures.</p></div><span class="tile-cta">Open the measuring list &rarr;</span></a>
</div>
<h2>Sim racing tools</h2>
<div class="cards two">
<a class="card tile" href="[[BP]]/racing/room-fit-checker/"><div><h3>Sim racing room fit checker</h3><p>Compare a measured floor with official Playseat and Next Level Racing footprints already cited on this site.</p></div><span class="tile-cta">Open the racing checker &rarr;</span></a>
<a class="card tile" href="[[BP]]/racing/seating-and-pedal-planner/"><div><h3>Seating and pedal planner</h3><p>Official footprints and official Logitech and Fanatec pedal-force notes, with no invented seating angle.</p></div><span class="tile-cta">Open the planner &rarr;</span></a>
<a class="card tile" href="[[BP]]/golf/budget-build-configurator/"><div><h3>Budget build configurator</h3><p>Includes dated sim racing baskets as well as golf bands.</p></div><span class="tile-cta">Open the configurator &rarr;</span></a>
</div>
<p>The homepage stays a short starting point. Use this hub when you want a tool rather than a reading list. The golf reading order is on [[link:/golf/start-here/|home golf: start here]].</p>
""",
    itemlist=[
        ("Golf bay calculator", "/golf/golf-bay-calculator/"),
        ("Garage and room fit checker", "/golf/garage-room-fit-checker/"),
        ("Screen and throw calculator", "/golf/screen-and-throw-calculator/"),
        ("Dated budget builder", "/golf/budget-builder/"),
        ("First-year cost planner", "/golf/first-year-cost-planner/"),
        ("Budget build configurator", "/golf/budget-build-configurator/"),
        ("Beginner set-up checklist", "/golf/beginner-setup-checklist/"),
        ("Viewing distance planner", "/golf/viewing-distance-planner/"),
        ("Room darkness planner", "/golf/room-darkness-planner/"),
        ("Acoustics and projector noise", "/golf/golf-simulator-acoustics/"),
        ("Room measuring checklist", "/golf/room-measuring-checklist/"),
        ("Sim racing room fit checker", "/racing/room-fit-checker/"),
        ("Seating and pedal planner", "/racing/seating-and-pedal-planner/"),
    ],
)


SCREEN_CALC = _page(
    "/golf/screen-and-throw-calculator/",
    "Which listed impact screen and short-throw projector distance fit my room?",
    "Enter room width, ceiling height from the hitting mat, and the depth you can leave in front of the screen wall. The calculator compares those figures with the two impact screens listed on this site: SimSpace Deluxe 2.4 x 2.5 m and GoSports listed at 2.9 x 2.29 m. Official SimSpace care guidance is to install a SimSpace screen 12 to 16 inches from the wall. Throw distance is image width times the official throw ratio: BenQ TH671ST and AH700ST 0.69 to 0.83, Optoma GT1080HDR 0.49:1. This is a planning check, not a mount survey.",
    "Screen size and projector throw calculator (UK)",
    "Screen and throw calculator",
    GOLF,
    "Check listed golf impact-screen sizes against your room, then work official short-throw distances for BenQ and Optoma projectors.",
    [
        ("Which screen sizes does this calculator use?", "Only the two impact screens already listed on this site: SimSpace Deluxe at 2.4 x 2.5 m, and the GoSports listing facts of 2.9 m wide by 2.29 m high. Confirm the size on the current listing, because some titles mention more than one option."),
        ("How is throw distance worked out?", "Multiply the image width by the maker's official throw ratio. For a 2.4 m wide 16:9 image, BenQ TH671ST and AH700ST sit about 1.66 to 1.99 m away, and Optoma GT1080HDR sits about 1.18 m away. Those worked figures are already on the throw-ratio guide."),
        ("Does a 2.5 m high screen fit under a 2.74 m ceiling?", "Not by height alone. The SimSpace Deluxe listing is 2.5 m high. You still need the maker's wall gap, a hitting mat under the golfer, and a slow swing test. Measure the finished internal height, not the advertised ceiling."),
        ("Is the SimSpace wall gap required for every screen?", "No. Official SimSpace care guidance, already cited on this site, is 12 to 16 inches from any wall for a SimSpace screen. Follow the maker of the screen you actually buy if they publish a different clearance."),
    ],
    [
        ("/golf/golf-simulator-impact-screens/", "Impact screens", "Listed sizes and official SimSpace wall gap."),
        ("/golf/projector-throw-ratio-and-room-depth/", "Throw ratio and room depth", "Worked distances for 2.0 m, 2.4 m and 2.9 m images."),
        ("/golf/golf-simulator-projectors/", "Golf simulator projectors", "The three short-throw models listed on this site."),
        ("/golf/viewing-distance-planner/", "Viewing distance planner", "Standing distance from the screen, not projector throw."),
        ("/golf/golf-bay-calculator/", "Golf bay calculator", "Ceiling, width and depth against official maker figures."),
    ],
    """<p class="lede">A projected bay needs a screen that fits the room and a projector that can fill that screen from the depth you have. This calculator uses only listed screen sizes and official throw ratios already on this site.</p>
<div class="callout">Nothing is sent off this page. Conversions use 1 m = 3.28084 ft and 1 inch = 0.0254 m. They are ours, not the maker's. Always confirm the current listing size and the maker's mount notes before you drill.</div>
<div class="room-tool" id="screen-throw-calc">
<h2>Enter the room and the screen</h2>
<p class="small">Width is wall to wall at standing height. Ceiling height is from the top of the hitting mat to the lowest track, beam or light. Depth in front of the screen wall is the clear floor from that wall back into the room.</p>
<fieldset class="room-units">
  <legend>Units</legend>
  <label><input type="radio" name="stc-units" value="m" checked> Metres</label>
  <label><input type="radio" name="stc-units" value="ft"> Feet and inches</label>
</fieldset>
<div class="room-inputs" data-stc-panel="m">
  <div class="room-field"><label for="stc-w">Room width (m)</label><input id="stc-w" type="number" step="0.05" min="1.5" max="12" value="3.66" inputmode="decimal"></div>
  <div class="room-field"><label for="stc-h">Ceiling height from the mat (m)</label><input id="stc-h" type="number" step="0.05" min="1.5" max="6" value="2.80" inputmode="decimal"></div>
  <div class="room-field"><label for="stc-d">Depth from the screen wall (m)</label><input id="stc-d" type="number" step="0.05" min="1.5" max="15" value="5.00" inputmode="decimal"></div>
</div>
<div class="room-inputs" data-stc-panel="ft" hidden>
  <div class="room-field"><span>Room width</span>
    <div class="room-ft-pair">
      <label for="stc-w-ft">ft</label><input id="stc-w-ft" type="number" min="0" max="40" value="12" inputmode="numeric">
      <label for="stc-w-in">in</label><input id="stc-w-in" type="number" min="0" max="11" value="0" inputmode="numeric">
    </div>
  </div>
  <div class="room-field"><span>Ceiling height from the mat</span>
    <div class="room-ft-pair">
      <label for="stc-h-ft">ft</label><input id="stc-h-ft" type="number" min="0" max="20" value="9" inputmode="numeric">
      <label for="stc-h-in">in</label><input id="stc-h-in" type="number" min="0" max="11" value="2" inputmode="numeric">
    </div>
  </div>
  <div class="room-field"><span>Depth from the screen wall</span>
    <div class="room-ft-pair">
      <label for="stc-d-ft">ft</label><input id="stc-d-ft" type="number" min="0" max="50" value="16" inputmode="numeric">
      <label for="stc-d-in">in</label><input id="stc-d-in" type="number" min="0" max="11" value="5" inputmode="numeric">
    </div>
  </div>
</div>
<fieldset class="room-choices">
  <legend>Listed screen</legend>
  <label><input type="radio" name="stc-screen" value="simspace" checked> SimSpace Deluxe, listed 2.4 x 2.5 m</label>
  <label><input type="radio" name="stc-screen" value="gosports"> GoSports, listing facts 2.9 x 2.29 m</label>
</fieldset>
<div id="stc-results" class="room-results" role="status" aria-live="polite">
<p class="small">Enable JavaScript to compare the listed screen with your room and to work official throw distances.</p>
</div>
</div>
<h2>Listed screens used here</h2>
<div class="tbl"><table>
<thead><tr><th scope="col">Screen</th><th scope="col">Listed size</th><th scope="col">Dated Amazon UK price</th></tr></thead>
<tbody>
<tr><td>[[buy:simspace-impact-screen|SimSpace Deluxe impact screen]]</td><td>2.4 x 2.5 m</td><td>[[price:simspace-impact-screen]]</td></tr>
<tr><td>[[buy:gosports-impact-screen|GoSports golf simulator impact screen]]</td><td>Listing facts: 2.9 m wide x 2.29 m high</td><td>[[price:gosports-impact-screen]]</td></tr>
</tbody>
</table></div>
<p class="small">Sizes are from the Amazon UK listings already recorded on the impact screens guide. Confirm the size you are ordering on the current page.</p>
<h2>Official throw ratios used here</h2>
<div class="tbl"><table>
<thead><tr><th scope="col">Projector</th><th scope="col">Official throw</th><th scope="col">Light source already cited</th><th scope="col">Dated Amazon UK price</th></tr></thead>
<tbody>
<tr><td>[[buy:benq-th671st|BenQ TH671ST]]</td><td>0.69 to 0.83</td><td>Lamp; 3,000 lm already cited on this site</td><td>[[price:benq-th671st]]</td></tr>
<tr><td>[[buy:benq-ah700st|BenQ AH700ST]]</td><td>0.69 to 0.83</td><td>Laser; 4,000 lm already cited on this site</td><td>[[price:benq-ah700st]]</td></tr>
<tr><td>[[buy:optoma-gt1080hdr|Optoma GT1080HDR]]</td><td>0.49:1 fixed</td><td>Lamp; 3,800 lm already cited on this site</td><td>[[price:optoma-gt1080hdr]]</td></tr>
</tbody>
</table></div>
<p>Throw distance is lens to image. It does not replace the hitting depth, the official gap behind the screen, or a slow swing test. Official SimSpace standing-distance notes are on [[link:/golf/impact-screen-distance-and-bounce-back/|impact screen distance and bounce-back]]. Plan golfer and spectator depth on the [[link:/golf/viewing-distance-planner/|viewing distance planner]].</p>
""" + SRC_THROW,
    tool=True,
)


COST_PLANNER = _page(
    "/golf/first-year-cost-planner/",
    "How can I plan a first-year home golf simulator cost from dated figures?",
    "Pick dated Amazon UK hardware already on this site, then add an official software or credit line if you want course play. Hardware stays in pounds. Official GSPro and SkyTrak figures stay in US dollars, as published. The planner does not convert currencies, estimate electricity, or invent a computer price. Delivery and any fee we have not dated are left out. Check the live listing or official page before you buy.",
    "First-year golf simulator cost planner (UK)",
    "First-year cost planner",
    GOLF,
    "Plan a first-year UK golf simulator cost from dated hardware snapshots and official software prices, without converting currencies.",
    [
        ("Is this the same as the budget builder?", "The budget builder adds one basket of dated parts. This planner keeps hardware in pounds and official software in the currency each maker published, then lists what is still excluded from a first-year total."),
        ("Why is some of the software in US dollars?", "Official GSPro and SkyTrak membership pages publish prices in US dollars. We quote those figures as published and do not convert them to sterling."),
        ("Does the planner include a computer?", "No. Official GSPro notes say Windows 10 or 11. We have not dated a computer price on this site, so the planner leaves that line out."),
        ("Are Awesome Golf, E6 CONNECT or TGC 2019 included?", "Awesome Golf official UK prices are on its software hub. They are not in this planner yet. E6 CONNECT store prices are in US dollars on its hub. TGC 2019 has no dated official price on this site."),
    ],
    [
        ("/golf/budget-builder/", "Dated budget builder", "Add up one hardware and software basket."),
        ("/golf/golf-simulator-running-costs/", "Running and upkeep costs", "Official software and credit prices, not electricity."),
        ("/golf/budget-golf-simulator-builds/", "Budget builds", "Worked dated baskets by price band."),
        ("/golf/beginner-setup-checklist/", "Beginner set-up checklist", "The order of work before you add up a total."),
    ],
    """<p class="lede">A first-year total is hardware plus any official software you actually need. This planner uses only dated snapshots and official prices already recorded on this site. It keeps pounds and US dollars apart.</p>
<div class="callout">Hardware figures are Amazon UK snapshots. Official GSPro and SkyTrak figures are in US dollars, as published on 30 Nov 2026. We have not converted those dollars to sterling. Delivery, a computer or tablet, electrical work, and any fee we have not dated are excluded.</div>
<div class="room-tool" id="year-cost-planner">
<h2>Pick dated hardware and official software</h2>
<p class="small">Each line shows the price, the date we recorded it, and the source. Skip a row if you already own that part or do not need it yet.</p>
<div class="bay-budget-grid" id="ycp-grid"></div>
<div id="ycp-results" class="room-results" role="status" aria-live="polite">
<p class="small">Enable JavaScript to add the dated lines. You can also use the [[link:/golf/budget-builder/|budget builder]] or the worked baskets on [[link:/golf/budget-golf-simulator-builds/|budget builds]].</p>
</div>
<script type="application/json" id="ycp-data">[[BUDGET_JSON]]</script>
</div>
<h2>What a first-year plan still leaves out</h2>
<ul>
<li>A computer or tablet. Official GSPro wording is Windows 10 or 11. Phone and tablet notes for other units are on [[link:/golf/golf-simulator-computer-and-devices/|computers and devices]].</li>
<li>Electricity. We do not estimate consumption. See [[link:/golf/golf-simulator-running-costs/|running costs]].</li>
<li>Garmin Golf membership. We opened the official UK membership page on 30 Nov 2026 and could not read a sterling price, so we do not quote one.</li>
<li>Rapsodo membership cash figures, unless you check Rapsodo's current official pricing yourself.</li>
<li>Delivery, installation, and any new circuit. New sockets or a garage supply should be installed by a registered electrician.</li>
</ul>
<p>Measure the room before you treat any total as a shopping list. Use the [[link:/golf/golf-bay-calculator/|golf bay calculator]] and the [[link:/golf/beginner-setup-checklist/|beginner set-up checklist]].</p>
<h2>Sources</h2><ul class="sources">
<li>Amazon UK listings already on this site, with the date on each product card</li>
<li>Official GSPro page, $250 a year, read 30 Nov 2026: https://gsprogolf.com/</li>
<li>Official SkyTrak membership plans, read 30 Nov 2026: https://www.skytrakgolf.com/pages/membership</li>
<li>Official Square Golf UK pricing, read 30 Nov 2026: https://squaregolf.co.uk/pages/pricing</li>
<li>Official Shot Scope LM1 UK page: https://shotscope.com/uk/shop/products/golf-launch-monitors/lm1-launch-monitor/</li>
</ul>
""",
    tool=True,
)


CHECKLIST = _page(
    "/golf/beginner-setup-checklist/",
    "What should a beginner check before buying a UK home golf simulator?",
    "Measure the room first, then choose a launch monitor type that fits the depth, then a hitting mat and a net or screen. A projected picture is optional. Tick the steps on this page in your browser. The list uses official maker figures and dated prices already on this site. It is a planning order, not a coaching plan and not a product ranking.",
    "Beginner golf simulator set-up checklist (UK)",
    "Beginner set-up checklist",
    GOLF,
    "A UK beginner checklist for a home golf simulator: measure the room, pick a monitor type, stop the ball, then add a picture only if you want one.",
    [
        ("Do I need a projector on day one?", "No. A launch monitor, hitting mat and net are enough to see shot numbers on a phone, tablet or the unit's own screen. Add an impact screen and short-throw projector only if you want a projected picture."),
        ("What should I measure first?", "Ceiling height from the top of the hitting mat to the lowest obstruction, then width and depth. Official SkyTrak, Rapsodo and Garmin figures are on the room size guide."),
        ("Does ticking a box save to this site?", "No. Ticks stay in this browser only, so you can print the page or come back on the same device. Nothing is sent to us."),
        ("Where is the longer beginners guide?", "The narrative path is on golf simulator for beginners. This page is the tick-list version of that same order."),
    ],
    [
        ("/golf/golf-simulator-for-beginners/", "Golf simulator for beginners", "The same order written as a short guide."),
        ("/golf/planning-a-home-golf-simulator/", "Planning order", "Measure, then monitor type, then net or enclosure."),
        ("/golf/golf-bay-calculator/", "Golf bay calculator", "Check ceiling, width and depth."),
        ("/tools/", "Planning tools", "Every interactive tool on this site."),
    ],
    """<p class="lede">Use this as a first-bay tick list. Print it, or tick the boxes in this browser. The order matches the beginners guide: measure, then monitor type, then something to stand on and something to stop the ball.</p>
<p><button type="button" class="btn" id="print-beginner-checklist">Print this checklist</button>
<button type="button" class="btn btn-outline" id="reset-beginner-checklist">Clear ticks on this device</button></p>
<div class="room-tool printable-checklist" id="beginner-setup-checklist">
<h2>First-bay checklist</h2>
<ol class="tick-list">
<li><label><input type="checkbox" data-bsc="measure"> <span><strong>Measure the room.</strong> Ceiling from the top of the hitting mat, then width and depth. Use the [[link:/golf/room-measuring-checklist/|room measuring checklist]] and the [[link:/golf/golf-bay-calculator/|golf bay calculator]].</span></label></li>
<li><label><input type="checkbox" data-bsc="swing"> <span><strong>Do a slow driver swing</strong> from the hitting position. If the club cannot clear the lowest obstruction, a full indoor driver bay may not be safe. Official ceiling notes are on [[link:/golf/golf-simulator-ceiling-height/|ceiling height]].</span></label></li>
<li><label><input type="checkbox" data-bsc="monitor"> <span><strong>Choose radar or camera from the depth.</strong> Behind-the-ball radar needs official depth behind the tee. Beside-the-ball camera units do not. See [[link:/compare/radar-vs-camera-launch-monitors/|radar vs camera]].</span></label></li>
<li><label><input type="checkbox" data-bsc="mat"> <span><strong>Add a hitting mat.</strong> Listed sizes and dated prices are on [[link:/golf/golf-hitting-mats/|hitting mats]]. A hitting mat is not a putting green.</span></label></li>
<li><label><input type="checkbox" data-bsc="catch"> <span><strong>Stop the ball</strong> with a net or an impact screen. A net is enough for shot numbers. See [[link:/golf/golf-net-vs-impact-screen/|net vs impact screen]].</span></label></li>
<li><label><input type="checkbox" data-bsc="picture"> <span><strong>Add a picture only if you want one.</strong> That means an impact screen, a short-throw projector and software. Check listed screen size and official throw on the [[link:/golf/screen-and-throw-calculator/|screen and throw calculator]], then standing distance on the [[link:/golf/viewing-distance-planner/|viewing distance planner]].</span></label></li>
<li><label><input type="checkbox" data-bsc="software"> <span><strong>Read the software terms</strong> for the unit you chose. Some apps are free for range data. Course play may need a membership or credits. See [[link:/golf/golf-simulator-software/|software]] and [[link:/golf/first-year-cost-planner/|first-year cost planner]].</span></label></li>
<li><label><input type="checkbox" data-bsc="safety"> <span><strong>Check safety, neighbours, light and power.</strong> Leave the maker's gap behind the catch, pad frames, and use a registered electrician for any new circuit. See [[link:/golf/golf-simulator-safety-and-neighbours/|safety]], [[link:/golf/room-darkness-planner/|room darkness]] and [[link:/golf/garage-electrics-for-a-golf-simulator/|garage electrics]].</span></label></li>
</ol>
<p id="bsc-progress" class="room-measure-note" role="status" aria-live="polite">0 of 8 steps ticked on this device.</p>
</div>
<h2>What you can leave until later</h2>
<p>A putting mat, a second hitting surface, or a move from a garden net to a framed enclosure can wait until you know you will use the first set-up. The order still starts with the room.</p>
<p>If you want someone to look at a garage electrical supply, use the [[link:/contact/|contact page]]. That page links to the existing Jobber request form.</p>
""" + SRC_SPACE,
    howto=dict(
        name="Beginner golf simulator set-up checklist for a UK home bay",
        steps=[
            ("Measure the room", "Record ceiling height from the top of the hitting mat, then width and depth, and compare them with official SkyTrak, Rapsodo and Garmin figures."),
            ("Swing-test the ceiling", "Make a slow driver swing from the hitting position and check that the club clears the lowest obstruction."),
            ("Choose a launch monitor type", "Use behind-the-ball radar only if official depth behind the tee fits. Otherwise consider a beside-the-ball camera unit."),
            ("Add a hitting mat and a catch", "Stand on a hitting mat and stop the ball with a net or an impact screen."),
            ("Add a picture only if you want one", "An impact screen and short-throw projector are optional. Check listed screen size and official throw distance first."),
            ("Read software, safety and power notes", "Check membership or credit terms, leave the maker's gap behind the catch, and use a registered electrician for any new circuit."),
        ],
    ),
    tool=True,
)


RACE_FIT = _page(
    "/racing/room-fit-checker/",
    "Will a sim racing rig fit the floor I have measured?",
    "Enter the length and width of the floor you can give the rig. The checker compares those figures with footprints already cited on this site: Grefinity wheel stand listed at 57.4 x 48 cm, Playseat Challenge ActiFit official 136 x 54 cm, and Next Level Racing F-GT official 140 x 60 cm in GT mode or 170 x 60 cm in Formula mode. You still need space to get in and out, and depth for a screen. We do not publish a standard UK doorway width.",
    "Sim racing room fit checker (UK)",
    "Racing room fit checker",
    RACING,
    "Compare a measured UK floor with official Playseat and Next Level Racing footprints, plus the listed Grefinity stand size.",
    [
        ("Does a footprint include space to get in and out?", "No. The official or listed figures are the rig itself. Add space to sit down and stand up, and the depth of your screen or monitor stand."),
        ("Is there an official ceiling height for these cockpits?", "The Playseat and Next Level Racing pages cited here publish floor footprints. They do not, in those sources, give a ceiling height. Leave room to stand up from the seat."),
        ("Can I check a doorway with this tool?", "Only if you enter the packed size the maker lists. We have not recorded an official packed size for every rig, and we do not publish a standard UK door width."),
        ("Where are the same footprints written out?", "On the sim racing room size guide and the room and set-up guide, with product cards."),
    ],
    [
        ("/racing/sim-racing-room-size/", "Sim racing room size", "Official footprints, doorway checks and triples."),
        ("/racing/room-and-setup-guide/", "Room and set-up guide", "The same sizes with product cards."),
        ("/racing/wheel-stands-vs-cockpits/", "Wheel stands vs cockpits", "Which format suits a smaller floor."),
        ("/tools/", "Planning tools", "Golf and racing tools in one hub."),
    ],
    """<p class="lede">A sim racing rig is smaller than a golf bay, but the official footprint is only the start. Enter the floor you can actually use. The checker compares that floor with footprints already cited on this site.</p>
<div class="callout">Nothing is sent off this page. The tool does not invent extra clearance, a doorway width, or a ceiling height. Walk the official size in tape before you order.</div>
<div class="room-tool" id="race-fit-checker">
<h2>Enter the floor you can use</h2>
<p class="small">Length is the direction the seat faces. Width is side to side. Measure the clear floor, not the whole room, if furniture stays in place.</p>
<fieldset class="room-units">
  <legend>Units</legend>
  <label><input type="radio" name="rfc-units" value="m" checked> Metres</label>
  <label><input type="radio" name="rfc-units" value="ft"> Feet and inches</label>
</fieldset>
<div class="room-inputs" data-rfc-panel="m">
  <div class="room-field"><label for="rfc-l">Clear length (m)</label><input id="rfc-l" type="number" step="0.05" min="0.4" max="8" value="1.80" inputmode="decimal"></div>
  <div class="room-field"><label for="rfc-w">Clear width (m)</label><input id="rfc-w" type="number" step="0.05" min="0.4" max="8" value="1.20" inputmode="decimal"></div>
</div>
<div class="room-inputs" data-rfc-panel="ft" hidden>
  <div class="room-field"><span>Clear length</span>
    <div class="room-ft-pair">
      <label for="rfc-l-ft">ft</label><input id="rfc-l-ft" type="number" min="0" max="26" value="5" inputmode="numeric">
      <label for="rfc-l-in">in</label><input id="rfc-l-in" type="number" min="0" max="11" value="11" inputmode="numeric">
    </div>
  </div>
  <div class="room-field"><span>Clear width</span>
    <div class="room-ft-pair">
      <label for="rfc-w-ft">ft</label><input id="rfc-w-ft" type="number" min="0" max="26" value="3" inputmode="numeric">
      <label for="rfc-w-in">in</label><input id="rfc-w-in" type="number" min="0" max="11" value="11" inputmode="numeric">
    </div>
  </div>
</div>
<div id="rfc-results" class="room-results" role="status" aria-live="polite">
<p class="small">Enable JavaScript to compare your floor with the official and listed footprints.</p>
</div>
</div>
<h2>Footprints used here</h2>
<div class="tbl"><table>
<thead><tr><th scope="col">Set-up</th><th scope="col">Footprint already cited</th><th scope="col">Source</th></tr></thead>
<tbody>
<tr><td>[[buy:grefinity-wheel-stand|Grefinity wheel stand]]</td><td>57.4 x 48 cm. You still need your own chair.</td><td>Amazon UK listing, 30 Nov 2026</td></tr>
<tr><td>[[buy:playseat-challenge|Playseat Challenge ActiFit]]</td><td>136 x 54 cm unfolded</td><td>Official Playseat FAQ</td></tr>
<tr><td>[[buy:nlr-f-gt|Next Level Racing F-GT]], GT mode</td><td>140 x 60 cm</td><td>Official Next Level Racing support page</td></tr>
<tr><td>[[buy:nlr-f-gt|Next Level Racing F-GT]], Formula mode</td><td>170 x 60 cm</td><td>Official Next Level Racing support page</td></tr>
<tr><td>[[buy:nlr-f-gt-monitor-stand|F-GT monitor stand]]</td><td>20.32 x 60.96 cm listed</td><td>Amazon UK listing, 30 Nov 2026</td></tr>
</tbody>
</table></div>
<p>The Next Level Racing GTLite Pro is described as foldable. We have not quoted an official footprint for it beyond the listing, so it is not in this checker. Triple-screen stands need the current official footprint plus viewing distance; see [[link:/racing/monitors-triple-screens-vr/|monitors, triples and VR]]. After the floor fits, plan the seat and pedals on the [[link:/racing/seating-and-pedal-planner/|seating and pedal planner]].</p>
""" + SRC_RACE,
    tool=True,
)


OVERNIGHT_PAGES = [TOOLS_HUB, SCREEN_CALC, COST_PLANNER, CHECKLIST, RACE_FIT]
