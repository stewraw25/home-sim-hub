# Round 9: sourced deepen blocks for thin non-utility guides. Applied at load time.
# Do not pad. Official or already-cited figures only.

import re

MARKER = "<!--r9-deepen-->"

BODY = {}
FAQ = {}

def _add(path, body, faq=None):
    BODY[path] = body
    if faq:
        FAQ[path] = faq

MORE = {}

def apply_deepen(pages):
    for pg in pages:
        path = pg.get("path")
        extra = BODY.get(path, "") + MORE.get(path, "")
        if extra and MARKER not in (pg.get("body") or ""):
            block = MARKER + extra
            body = pg["body"]
            m = re.search(r"<h2>Sources</h2>", body)
            pg["body"] = body[: m.start()] + block + body[m.start() :] if m else body + block
        extra_faq = FAQ.get(path)
        if extra_faq:
            have = {q for q, _ in pg.get("faq") or []}
            pg["faq"] = list(pg.get("faq") or []) + [(q, a) for q, a in extra_faq if q not in have]

# ---- 28 thin guides ----

_add("/golf/golf-nets-for-the-garden/", '''
<h2>A practical order before you buy</h2>
<ol>
<li>Measure the unobstructed width, depth and height of the garden area, including fences and windows behind the intended net.</li>
<li>Compare those figures with the listed sizes already recorded on this page (Amazon Basics 2.44 x 2.44 m, FORZA 7 ft x 7 ft, SimSpace Deluxe 2.5 x 2.5 x 3.84 m, Hillman PGM 3 x 3 m), checked on [[checked]] unless a card shows a later date.</li>
<li>Leave the clearance the net maker asks for behind the fabric. We do not invent a standard garden gap. For indoor screens, SimSpace's official care guide (6 August 2024) asks for 12 to 16 inches from any wall; that figure is for its screens, not automatically for a garden net.</li>
<li>Think about neighbours and rebound before you hit at dusk. See [[link:/golf/golf-simulator-safety-and-neighbours/|safety and neighbours]] and [[link:/golf/golf-simulator-noise-and-neighbours/|noise and neighbours]]. We have not measured sound or legal limits.</li>
</ol>
<div class="tbl"><table>
<thead><tr><th>If your priority is</th><th>What the dated listings on this site suggest you compare first</th></tr></thead>
<tbody>
<tr><td>The smallest listed pop-up footprint</td><td>Amazon Basics 2.44 x 2.44 m or FORZA 7 ft x 7 ft, at the prices on the cards above</td></tr>
<tr><td>A deeper listed frame</td><td>SimSpace Deluxe, listed at 3.84 m deep, or the Hillman PGM 3 x 3 m cage</td></tr>
<tr><td>An indoor projected picture later</td><td>A garden net will not replace an impact screen. See [[link:/golf/golf-net-vs-impact-screen/|net vs impact screen]]</td></tr>
</tbody>
</table></div>
<p>A launch monitor used outdoors still has to meet its official placement and weather notes. Square Golf's official Home page is indoor only. Garmin and Rapsodo placement figures are on the [[link:/golf/room-size-guide/|room size guide]].</p>
''', [
    ("Can you leave a garden net out all winter?", "We have not tested any net in frost or standing water. Check the maker's current listing and official care notes. A putting mat indoors is a separate option on the putting-size guide."),
])

_add("/golf/nets-and-mats/", '''
<h2>How the parts fit together</h2>
<p>A net or cage stops the ball. A hitting mat protects the floor or lawn and gives a level tee. A launch monitor is optional until you want shot numbers. Official Garmin Approach R10 wording already cited on the hitting-mat guide is that, if the unit sits on a mat, its bottom edge should sit above the mat surface.</p>
<div class="tbl"><table>
<thead><tr><th>Decision</th><th>Where to go next on this site</th></tr></thead>
<tbody>
<tr><td>Garden or outdoor net sizes, dated [[checked]]</td><td>[[link:/golf/golf-nets-for-the-garden/|Garden nets]]</td></tr>
<tr><td>Strike strip versus stance mat, same dated prices</td><td>[[link:/golf/golf-mats-compared/|Hitting mats compared]]</td></tr>
<tr><td>Whether to start with a net or an impact screen</td><td>[[link:/golf/golf-net-vs-impact-screen/|Net vs impact screen]]</td></tr>
<tr><td>A net-and-monitor basket under £1,000</td><td>[[link:/golf/golf-simulators-under-1000/|Simulators under £1,000]]</td></tr>
</tbody>
</table></div>
''', [
    ("Do you need a screen as well as a net?", "Only if you want a projected picture. A net is enough to stop the ball for a launch monitor session. Official screen gaps and standing distances are on the impact screen care page."),
])

_add("/golf/golf-simulator-lighting-and-glare/", '''
<h2>What makers already cited on this site actually say</h2>
<ul>
<li>Square Golf's official UK Home page asks for little or no sunlight on the unit. That is a camera-unit lighting note, not a lux figure from us.</li>
<li>SkyTrak's official materials list the ST MAX for indoor use, with an infrared LED array as its light source, already cited on [[link:/golf/how-launch-monitors-work/|how launch monitors work]].</li>
<li>A projected picture still needs controlled light. Official throw and placement notes are on [[link:/golf/projector-throw-ratio-and-room-depth/|throw ratio and room depth]] and [[link:/golf/golf-simulator-projector-placement/|projector placement]]. We have not measured contrast in any bay.</li>
</ul>
<h2>A short check before you buy lights</h2>
<ol>
<li>Stand at the planned tee, at the time of day you will practise, and look at the planned screen or net face for bright patches.</li>
<li>If you will use a camera unit, keep strong daylight and spotlights off the ball area, then read that model's official manual.</li>
<li>If you will project a picture, dim lights that fall on the screen face, but keep the mat and your feet visible so you can swing safely.</li>
<li>Do not hang a fitting where a club could hit it. Measure from the mat, as on the [[link:/golf/golf-simulator-ceiling-height/|ceiling height]] guide.</li>
</ol>
<p>New garage or loft lighting is electrical work. Ask a qualified electrician; see [[link:/golf/golf-simulator-power-and-ventilation/|power and ventilation]].</p>
<p>Match windows, a garage door, the monitor type and a projector on the [[link:/golf/room-darkness-planner/|room darkness planner]].</p>
''', [
    ("Have you measured how dark a bay should be?", "No. We do not publish a lux or nits figure. Follow the official manual for your launch monitor and projector."),
])

_add("/compare/launch-monitors-and-wheels/", '''
<h2>How to use these tables</h2>
<p>The sortable tables below use the same dated Amazon UK prices and official placement notes already cited on the brand hubs. Filter by type, then open the hub or comparison for the official manual figures.</p>
<div class="tbl"><table>
<thead><tr><th>If you want to compare</th><th>Start here</th></tr></thead>
<tbody>
<tr><td>Behind-the-ball radar units under £500 on our checks</td><td>[[link:/golf/garmin-approach-r10/|Garmin R10]], [[link:/golf/rapsodo-mlm2pro/|Rapsodo MLM2PRO]] and the [[link:/golf/launch-monitors-under-1000/|under-£1,000 monitors]] list</td></tr>
<tr><td>Beside-the-ball camera units</td><td>[[link:/golf/skytrak-st-max/|SkyTrak ST MAX]], [[link:/golf/garmin-approach-r50/|Garmin R50]], [[link:/golf/garmin-r50-vs-skytrak-st-max/|R50 vs ST MAX]]</td></tr>
<tr><td>Direct drive versus a geared kit</td><td>[[link:/racing/moza-r5-vs-logitech-g923/|MOZA R5 vs Logitech G923]] and [[link:/racing/fanatec/|Fanatec]]</td></tr>
</tbody>
</table></div>
''')

_add("/racing/direct-drive-wheels/", '''
<h2>Official peak torque already cited on this site</h2>
<p>These are maker figures, not measurements from us, and they are not always quoted on the same basis. Prices are Amazon UK checks on [[checked]] unless a card shows 30 Nov 2026.</p>
<div class="tbl"><table>
<thead><tr><th>Listing</th><th>Official peak torque already cited</th><th>Drive type</th><th>Dated price</th></tr></thead>
<tbody>
<tr><td>[[buy:fanatec-csl-dd|Fanatec CSL DD]]</td><td>5 Nm, or 8 Nm with optional Boost Kit 180 (Fanatec)</td><td>Direct drive, base only, PC on the listing we checked</td><td>[[price:fanatec-csl-dd]]</td></tr>
<tr><td>[[buy:moza-r5-bundle|MOZA R5 bundle]]</td><td>5.5 Nm (MOZA)</td><td>Direct drive bundle</td><td>[[price:moza-r5-bundle]]</td></tr>
<tr><td>[[buy:logitech-rs50|Logitech G RS50]]</td><td>Up to 8 Nm (Logitech)</td><td>Direct drive, base and wheel; PS5/PC on the listing we checked</td><td>[[price:logitech-rs50]]</td></tr>
<tr><td>[[buy:logitech-g-pro-wheel|Logitech G PRO Racing Wheel]]</td><td>11 Nm (Logitech); pedals sold separately</td><td>Direct drive; PS5/PC kit fetched 30 Nov 2026</td><td>[[price:logitech-g-pro-wheel]]</td></tr>
<tr><td>[[buy:logitech-g923|Logitech G923]]</td><td>We have not recorded an official Nm figure</td><td>Geared TrueForce kit</td><td>[[price:logitech-g923]]</td></tr>
<tr><td>[[buy:thrustmaster-t300-rs-gt|Thrustmaster T300 RS GT]]</td><td>We have not recorded an official Nm figure</td><td>Belt-driven wheel and three pedals</td><td>[[price:thrustmaster-t300-rs-gt]]</td></tr>
</tbody>
</table></div>
<p>Side-by-sides: [[link:/racing/fanatec-csl-dd-vs-moza-r5-vs-logitech-g-pro/|CSL DD vs R5 vs G PRO]] and [[link:/racing/moza-r5-vs-logitech-g923/|R5 vs G923]]. Drive-type wording is on [[link:/racing/direct-drive-vs-belt/|direct drive vs belt]].</p>
''')

_add("/racing/cockpits-and-rigs/", '''
<h2>Official footprints already cited</h2>
<div class="tbl"><table>
<thead><tr><th>Product</th><th>Official or listed size already cited</th><th>What that means for planning</th></tr></thead>
<tbody>
<tr><td>[[buy:playseat-challenge|Playseat Challenge ActiFit]]</td><td>Official 136 x 54 x 96 cm, 9 kg</td><td>A folding seat you can put away. See [[link:/racing/folding-sim-racing-rigs/|folding rigs]]</td></tr>
<tr><td>[[buy:nlr-f-gt|Next Level Racing F-GT]]</td><td>Official GT 140 x 60 x 125 cm; Formula 170 x 60 x 100 cm; 130 kg max</td><td>Measure both layouts if you will switch between them</td></tr>
<tr><td>Desk clamp only</td><td>No extra cockpit footprint, but official Logitech G PRO pedal notes say 30 kg is likely the maximum unless the pedals are secured</td><td>[[link:/racing/desk-setup-vs-cockpit/|Desk vs cockpit]]</td></tr>
</tbody>
</table></div>
<p>Tape the footprint, including space to get in and out, with the [[link:/racing/sim-racing-room-size/|racing room size]] guide before you order. Wheel bases are on [[link:/racing/direct-drive-wheels/|wheels and pedals]].</p>
''')

_add("/golf/simulators/", '''
<h2>Build order, before you look at enclosures</h2>
<ol>
<li>Measure the room against official SkyTrak, Garmin and Rapsodo figures on the [[link:/golf/room-size-guide/|room size guide]] and the [[link:/golf/room-measuring-checklist/|printable checklist]].</li>
<li>Choose a launch monitor type. Radar units need official behind-the-tee depth; camera units sit beside the ball. See [[link:/compare/radar-vs-camera-launch-monitors/|radar vs camera]].</li>
<li>Decide whether a net is enough, or whether you want an impact screen and a short-throw projector. See [[link:/golf/golf-net-vs-impact-screen/|net vs screen]] and the [[link:/golf/projector-throw-ratio-and-room-depth/|throw-ratio]] distances.</li>
<li>Add official software terms, not an electricity guess, from [[link:/golf/golf-simulator-running-costs/|running costs]].</li>
</ol>
<p>Dated hardware baskets under £1,000 and under £2,500 are on those two guides. Enclosure versus an open bay is on [[link:/golf/enclosure-vs-open-bay/|enclosure vs open bay]].</p>
''')

_add("/golf/launch-monitors-under-1000/", '''
<h2>Official placement for the three units under £1,000 on our checks</h2>
<p>Amazon UK prices below were checked on [[checked]]. Placement figures are official, not our measurements.</p>
<div class="tbl"><table>
<thead><tr><th>Unit</th><th>Official placement already cited</th><th>Dated Amazon UK price</th></tr></thead>
<tbody>
<tr><td>[[buy:shot-scope-lm1|Shot Scope LM1]]</td><td>About 1.4 to 1.5 m (55 in) behind the ball, on official Shot Scope materials already cited</td><td>[[price:shot-scope-lm1]]</td></tr>
<tr><td>[[buy:garmin-approach-r10|Garmin Approach R10]]</td><td>1.8 to 2.4 m behind the tee and at least 2.4 m of ball flight (official manual)</td><td>[[price:garmin-approach-r10]]</td></tr>
<tr><td>[[buy:rapsodo-mlm2pro|Rapsodo MLM2PRO]]</td><td>7.5 ft behind the ball; at least 8 ft to the net; a little more than 15 ft total (official FAQ, 30 Nov 2026)</td><td>[[price:rapsodo-mlm2pro]]</td></tr>
</tbody>
</table></div>
<p>The Square Golf indoor unit was [[price:square-golf-indoor]] on the same check, which is under £1,000 as a monitor, but it sits beside the ball and is indoor only on official Square pages. Full baskets that also include a net are on [[link:/golf/golf-simulators-under-1000/|simulators under £1,000]]. Head-to-heads: [[link:/golf/shot-scope-lm1-vs-garmin-r10/|LM1 vs R10]] and [[link:/golf/garmin-r10-vs-rapsodo-mlm2pro/|R10 vs MLM2PRO]].</p>
''')

_add("/racing/sim-racing-cable-management-and-power/", '''
<h2>A cautious order, not a wiring design</h2>
<ol>
<li>Count the devices (wheel base, pedals, a screen or three, perhaps a USB hub) and look at the sockets you already have. We have not measured current draws.</li>
<li>Route cables so they cannot be hit by the wheel, a pedal or a chair, and leave slack if the rig folds. Official Playseat Challenge and NLR F-GT footprints are on [[link:/racing/folding-sim-racing-rigs/|folding rigs]] and [[link:/racing/cockpits-and-rigs/|cockpits]].</li>
<li>Electrical Safety First publishes guidance on extension leads, cable reels and block adaptors. A trailing lead is not a substitute for a properly installed socket.</li>
<li>If you need a new socket or a garage supply, use a qualified, registered electrician. See the same official sources already cited on [[link:/golf/golf-simulator-power-and-ventilation/|golf bay power and ventilation]].</li>
</ol>
''', [
    ("Have you measured how much power a rig uses?", "No. We do not publish a wattage or a running-cost figure for a wheel base or a screen."),
])

_add("/racing/sim-racing-seating-position/", '''
<h2>A checklist you can work through</h2>
<ol>
<li>Set the seat or folding frame first, using the official size already cited for your model (Playseat Challenge ActiFit 136 x 54 x 96 cm; Next Level Racing F-GT GT 140 x 60 x 125 cm or Formula 170 x 60 x 100 cm).</li>
<li>Place the pedals so your knees stay slightly bent at full throttle, then set the wheel so your elbows stay slightly bent. These are planning checks, not medical advice.</li>
<li>If the pedals sit on the floor, official Logitech G PRO guidance is that 30 kg is likely the maximum unless the pedals are secured. Official Fanatec CSL Elite V2 wording is up to 90 kg at the plate. Those are maker input ranges, not a target for your legs.</li>
<li>Set the screen after the seat and wheel, so you are not leaning to see it. VESA and triple-stand notes are on [[link:/racing/monitors-triple-screens-vr/|monitors, triples and VR]].</li>
</ol>
<p>Change one setting at a time. Stop if you feel pain or numbness, and seek professional advice if it persists.</p>
<p>Match the mount, pedal location and listed pedal set on the [[link:/racing/seating-and-pedal-planner/|seating and pedal planner]].</p>
''')

_add("/racing/pedals/", '''
<h2>Official force figures for the two standalone sets we list</h2>
<div class="tbl"><table>
<thead><tr><th>Pedal set</th><th>Official figure already cited</th><th>Amazon UK price ([[checked]])</th></tr></thead>
<tbody>
<tr><td>[[buy:fanatec-csl-elite-pedals-v2|Fanatec CSL Elite Pedals V2]]</td><td>Load-cell brake, up to 90 kg measured foot force at the plate; sensor rated above 200 kg</td><td>[[price:fanatec-csl-elite-pedals-v2]]</td></tr>
<tr><td>[[buy:logitech-g-pro-pedals|Logitech G PRO Racing Pedals]]</td><td>Up to 100 kg; G HUB default 30 kg; official floor-mount note: 30 kg is likely the maximum unless secured</td><td>[[price:logitech-g-pro-pedals]]</td></tr>
</tbody>
</table></div>
<p>Bundled pedals with the [[buy:logitech-g923|G923]], [[buy:thrustmaster-t300-rs-gt|T300 RS GT]] or [[buy:moza-r5-bundle|MOZA R5 bundle]] are part of those kits. We do not invent a sensor type for a bundled set when the official page does not state one. See [[link:/racing/load-cell-vs-potentiometer-pedals/|load-cell vs potentiometer]].</p>
''')


_add("/golf/golf-net-vs-impact-screen/", '''
<h2>A decision table, using official figures already on this site</h2>
<div class="tbl"><table>
<thead><tr><th>Question</th><th>Net</th><th>Impact screen</th></tr></thead>
<tbody>
<tr><td>Does it stop the ball?</td><td>Yes, if the listed size covers your swing and the maker's clearance is left</td><td>Yes, when installed as the maker asks</td></tr>
<tr><td>Can you project a course picture?</td><td>No. A net is not a projection surface</td><td>Yes, with a short-throw projector. Official throw distances are on the throw-ratio page</td></tr>
<tr><td>Official wall gap we can cite</td><td>Use the net maker's own clearance. We do not invent one</td><td>SimSpace official care guide (6 August 2024): 12 to 16 inches from any wall, and 10 to 12 ft standing distance</td></tr>
<tr><td>Typical starting basket on this site</td><td>[[link:/golf/golf-simulators-under-1000/|Under £1,000]] nets plus a monitor</td><td>Add a screen and a short-throw projector from the [[link:/golf/golf-simulator-projectors/|projectors]] list</td></tr>
</tbody>
</table></div>
<p>If you already have a garden net, you can add a screen later in a garage or spare room. Official SkyTrak comfortable room depth is 17 ft, from SkyTrak's experience, re-read 30 Nov 2026, already cited on the room-size guide.</p>
''')

_add("/golf/garmin-r50-vs-skytrak-st-max/", '''
<h2>Official placement and software, side by side</h2>
<div class="tbl"><table>
<thead><tr><th>Topic</th><th>Garmin Approach R50</th><th>SkyTrak ST MAX</th></tr></thead>
<tbody>
<tr><td>Where the unit sits</td><td>Official Garmin guidance: about 0.5 m beside the tee, with a 10-inch touchscreen</td><td>Official SkyTrak ST MAX user guide: a clean white ball on the red laser dot, with a logo or marking facing the lens for spin</td></tr>
<tr><td>Room notes already cited</td><td>Official side placement, plus a tracking sticker for face-to-path</td><td>Official 9 or 10 ft ceiling wording, 12 ft of width generally suggested, plus 1 to 2 ft of width if left- and right-handed golfers share the bay, and a 17 ft comfortable room depth, re-read 30 Nov 2026</td></tr>
<tr><td>Software we can cite</td><td>Amazon UK listings say virtual rounds need an active Garmin Golf membership. We opened Garmin's official UK membership page on 30 Nov 2026 and could not read a sterling price</td><td>Official SkyTrak membership page, read 30 Nov 2026: Essential $99.99, Core Foresight $299.99, Core Trackman $349.99, Elite $599.99 a year in US dollars as published. The ST MAX Amazon listing included one year of software when checked on 24 Nov 2026</td></tr>
<tr><td>Dated Amazon UK price</td><td>[[price:garmin-approach-r50]]</td><td>[[price:skytrak-st-max]]</td></tr>
</tbody>
</table></div>
<p>Neither unit appears in the same way on official third-party software lists. Official GSPro, E6 CONNECT and related notes are collected on the [[link:/golf/gspro/|GSPro]] and [[link:/golf/golf-simulator-software/|software]] guides.</p>
''')

_add("/golf/putting-green-sizes/", '''
<h2>Official lengths already cited, and how to choose</h2>
<p>Prices on the cards were re-checked on 30 Nov 2026. Lengths are official or listed, not our measurements.</p>
<div class="tbl"><table>
<thead><tr><th>If your indoor run is about</th><th>Compare first</th><th>Official or listed length</th></tr></thead>
<tbody>
<tr><td>A short hallway or office strip</td><td>[[buy:sklz-accelerator-pro|SKLZ Accelerator Pro]]</td><td>Official 9 ft long by 16.25 in wide</td></tr>
<tr><td>A longer landing, if 11 ft will fit</td><td>[[buy:me-and-my-golf-breaking-ball|Me and My Golf Breaking Ball putting mat]]</td><td>Official 11 ft long by 2.2 ft wide</td></tr>
<tr><td>A 4 m run, if you have the length</td><td>[[buy:wellputt-4m|Wellputt 4 m / 13 ft putting mat]]</td><td>Official 400 x 50 cm</td></tr>
</tbody>
</table></div>
<ol>
<li>Measure the clear floor, including the putter head at address, then compare that length with the official figure above.</li>
<li>Check width as well as length. The SKLZ strip is 16.25 in; the Me and My Golf mat is 2.2 ft.</li>
<li>If you also want full-swing practice, a putting mat is not a substitute for a hitting mat. See [[link:/golf/golf-mats-compared/|hitting mats compared]].</li>
</ol>
''')

_add("/golf/garage-golf-simulator/", '''
<h2>Garage checks that use official figures already on this site</h2>
<ol>
<li>Measure ceiling height under door tracks, lights and any boiler flue, from the planned mat, not from an empty floor. Official SkyTrak figures already cited, re-read 30 Nov 2026, are a 9 or 10 ft ceiling and a generally suggested 12 ft of width.</li>
<li>For a camera unit, leave official side width (plus 1 to 2 ft if left- and right-handed golfers share the bay, on official SkyTrak wording). For a radar unit, leave official depth: Garmin R10 1.8 to 2.4 m behind the tee plus 2.4 m of ball flight; Rapsodo 7.5 ft behind, at least 8 ft to the net, a little more than 15 ft total (official FAQ, 30 Nov 2026).</li>
<li>Keep electronics dry. Official ST MAX care notes say not to allow the unit to get wet and not to expose it to extreme temperatures. Damp walls are covered on [[link:/golf/damp-garage-golf-simulator/|damp UK garages]].</li>
<li>New sockets, lighting or an extractor are electrical work for a qualified electrician. See [[link:/golf/garage-electrics-for-a-golf-simulator/|garage electrics]].</li>
</ol>
<p>An official SkyTrak comfortable room depth is 17 ft, from SkyTrak's experience, re-read 30 Nov 2026. If the garage is shorter, start with a net rather than a full screen bay. See [[link:/golf/enclosure-vs-open-bay/|enclosure vs open bay]].</p>
''')

_add("/golf/golf-simulator-projectors/", '''
<h2>Official throw already cited, used as a decision table</h2>
<p>Throw distances below are the worked figures already published on the [[link:/golf/projector-throw-ratio-and-room-depth/|throw-ratio]] page, from official ratios. They are planning figures, not a survey of your room. Amazon UK prices were checked on 24 Nov 2026.</p>
<div class="tbl"><table>
<thead><tr><th>Model</th><th>Official throw</th><th>Worked distance for a 2.4 m image</th><th>Dated Amazon UK price</th></tr></thead>
<tbody>
<tr><td>[[buy:benq-th671st|BenQ TH671ST]]</td><td>Official 0.69 to 0.83</td><td>About 1.66 to 1.99 m</td><td>[[price:benq-th671st]]</td></tr>
<tr><td>[[buy:benq-ah700st|BenQ AH700ST]]</td><td>Official 0.69 to 0.83</td><td>About 1.66 to 1.99 m</td><td>[[price:benq-ah700st]]</td></tr>
<tr><td>[[buy:optoma-gt1080hdr|Optoma GT1080HDR]]</td><td>Official 0.49:1 fixed</td><td>About 1.18 m</td><td>[[price:optoma-gt1080hdr]]</td></tr>
</tbody>
</table></div>
<p>Model hubs: [[link:/golf/benq-th671st/|TH671ST]], [[link:/golf/benq-ah700st/|AH700ST]] and [[link:/golf/optoma-gt1080hdr/|GT1080HDR]]. Mounting and glare are on [[link:/golf/golf-simulator-projector-placement/|placement]] and [[link:/golf/golf-simulator-lighting-and-glare/|lighting]].</p>
''')

_add("/racing/folding-sim-racing-rigs/", '''
<h2>Official Challenge size, and a packing check</h2>
<p>The [[buy:playseat-challenge|Playseat Challenge ActiFit]] official size already cited is 136 x 54 x 96 cm, and 9 kg. We have not recorded an official packed size, so measure the folded frame against your cupboard or under-stair space rather than assuming those figures shrink by a set amount.</p>
<ol>
<li>Tape 136 x 54 cm on the floor, plus space to get in and out.</li>
<li>Leave cable slack so the wheel, pedals and any screen can move when the frame folds. See [[link:/racing/sim-racing-cable-management-and-power/|cables and power]].</li>
<li>If you later want a fixed cockpit, official Next Level Racing F-GT sizes are GT 140 x 60 x 125 cm or Formula 170 x 60 x 100 cm, with a 130 kg maximum. That is a larger, heavier item than the Challenge.</li>
</ol>
''')

_add("/golf/room-measuring-checklist/", '''
<h2>Official figures to write down as you measure</h2>
<div class="tbl"><table>
<thead><tr><th>What to record</th><th>Official figure already cited, for comparison</th></tr></thead>
<tbody>
<tr><td>Ceiling height at the planned tee, under lights and door tracks</td><td>SkyTrak official: 9 or 10 ft</td></tr>
<tr><td>Width at the tee, including left- and right-handed golfers if needed</td><td>SkyTrak official, re-read 30 Nov 2026: 12 ft of width generally suggested, plus 1 to 2 ft of width if left- and right-handed golfers share the bay</td></tr>
<tr><td>Depth behind a radar unit</td><td>Garmin R10 official: 1.8 to 2.4 m behind the tee, plus 2.4 m of ball flight. Rapsodo official FAQ, 30 Nov 2026: 7.5 ft behind, at least 8 ft to the net, a little more than 15 ft total</td></tr>
<tr><td>Standing distance to a screen</td><td>SimSpace official care guide (6 August 2024): 10 to 12 ft, and 12 to 16 inches from the screen to any wall</td></tr>
<tr><td>Comfortable enclosure depth</td><td>SkyTrak official, re-read 30 Nov 2026: 17 ft comfortable room depth from SkyTrak's experience</td></tr>
</tbody>
</table></div>
<p>Write the figures in metres and in feet. The conversion we use on this site is 1 m = 3.28084 ft, labelled as ours, not a maker figure.</p>
''')

_add("/racing/room-and-setup-guide/", '''
<h2>Official sizes to tape out</h2>
<div class="tbl"><table>
<thead><tr><th>Setup</th><th>Official size already cited</th><th>Also leave</th></tr></thead>
<tbody>
<tr><td>Playseat Challenge ActiFit</td><td>136 x 54 x 96 cm, 9 kg</td><td>Space to fold and to reach the door</td></tr>
<tr><td>Next Level Racing F-GT, GT layout</td><td>140 x 60 x 125 cm</td><td>Space to get in and out; official 130 kg max</td></tr>
<tr><td>Next Level Racing F-GT, Formula layout</td><td>170 x 60 x 100 cm</td><td>The same 130 kg maximum</td></tr>
<tr><td>Desk clamp</td><td>The desk itself, plus official floor-pedal notes (Logitech G PRO: 30 kg is likely the maximum unless secured)</td><td>Cable slack and a clear walkway</td></tr>
</tbody>
</table></div>
<p>Set the seating position after the footprint, with the [[link:/racing/sim-racing-seating-position/|seating checklist]]. Planning order is on [[link:/racing/planning-a-sim-racing-setup/|planning a sim racing setup]].</p>
''')

_add("/golf/golf-mats-compared/", '''
<h2>How to choose between the dated mats</h2>
<p>Amazon UK prices were checked on [[checked]] unless a card shows a later date.</p>
<div class="tbl"><table>
<thead><tr><th>If you need</th><th>Compare first</th><th>Why, from listed sizes only</th></tr></thead>
<tbody>
<tr><td>A compact strike strip</td><td>The shorter listed fibre or turf strips already on this page</td><td>They take less floor area. Confirm the listed length against your stance</td></tr>
<tr><td>Room for both feet and the ball</td><td>A wider stance mat from the same list</td><td>Official Garmin R10 wording already cited is that, if the unit sits on a mat, its bottom edge should sit above the mat surface</td></tr>
<tr><td>A putting surface, not a full swing</td><td>[[link:/golf/putting-green-sizes/|Putting green sizes]]</td><td>Official 9 ft, 11 ft and 4 m putting lengths, re-checked 30 Nov 2026</td></tr>
</tbody>
</table></div>
<p>A mat is not a net. Combine it with the stopping method on [[link:/golf/nets-and-mats/|nets and mats]].</p>
''')

_add("/golf/golf-simulator-garden-room/", '''
<h2>Official limits that still apply in a garden room</h2>
<ul>
<li>Square Golf's official Home page is indoor only, and asks for little or no sunlight on the unit.</li>
<li>Official ST MAX care notes say not to allow the unit to get wet and not to expose it to extreme temperatures.</li>
<li>Official SkyTrak room figures, re-read 30 Nov 2026 (9 or 10 ft ceiling wording, 12 ft of width generally suggested, 17 ft comfortable room depth), are the same as in a garage. Measure under beams, not at the door.</li>
<li>New supply to an outbuilding is electrical work. Official Electrical Safety First and Building Regulations notes already cited on the electrics and power pages still apply. Use a qualified electrician.</li>
</ul>
<p>Lighting and glare matter more in a room with glass. See [[link:/golf/golf-simulator-lighting-and-glare/|lighting and glare]]. Moisture is covered on [[link:/golf/damp-garage-golf-simulator/|damp garages]].</p>
''')

_add("/golf/golf-simulators-under-1000/", '''
<h2>What the under-£1,000 baskets include, and what they do not</h2>
<p>The baskets on this page use Amazon UK prices checked on [[checked]]. They are hardware totals, not a yearly running cost.</p>
<div class="tbl"><table>
<thead><tr><th>Usually in an under-£1,000 basket on this site</th><th>Not included at this total on our checks</th></tr></thead>
<tbody>
<tr><td>A launch monitor under £1,000 (Shot Scope LM1, Garmin R10 or Rapsodo MLM2PRO at the dated prices) plus a garden or practice net and a hitting mat</td><td>An impact screen, a short-throw projector, or a full enclosure. Those belong in a later step, or on [[link:/golf/golf-simulators-under-2500/|under £2,500]] if the dated total still fits</td></tr>
<tr><td>Shot Scope's official note that the LM1 app is free with no subscription for range and net data</td><td>Virtual course licences. Official SkyTrak, Square credit, Bushnell GSPro and Garmin membership notes are on [[link:/golf/golf-simulator-running-costs/|running costs]]</td></tr>
</tbody>
</table></div>
<p>Measure official monitor depth before you assume a small garage will work. Garmin R10 official: 1.8 to 2.4 m behind the tee plus 2.4 m of ball flight. Rapsodo official FAQ, 30 Nov 2026: a little more than 15 ft total.</p>
''')

_add("/golf/golf-simulator-noise-and-neighbours/", '''
<h2>A practical check, without invented decibels</h2>
<p>We have not measured sound from a mat, a net or a club, and we do not publish a dB figure. The steps below are planning only.</p>
<ol>
<li>Note whether you share a wall, floor or garden fence, and what time you will practise. Evening sessions in a mid-terrace garage are a different question from a detached garden room.</li>
<li>A hitting mat and a net reduce damage; they do not automatically make a shot quiet. Official projector fan ratings are on [[link:/golf/golf-simulator-acoustics/|acoustics and projector noise]]. Club, mat and ball sounds still have no measured figure on this site.</li>
<li>If you rent, check the tenancy and any building rules before you install a bay. We are not giving legal advice.</li>
<li>For rebound and broken glass, use [[link:/golf/golf-simulator-safety-and-neighbours/|safety and neighbours]]. For doors and floors in a flat, see [[link:/golf/golf-simulator-in-a-uk-flat/|UK flats]].</li>
</ol>
''', [
    ("Is a garage quieter than a spare room?", "We have not measured either. A garage may be further from bedrooms, but a shared party wall still matters. Check your own layout."),
])

_add("/golf/enclosure-vs-open-bay/", '''
<h2>When a net is enough, and when official depth points to an enclosure</h2>
<div class="tbl"><table>
<thead><tr><th>Bay type</th><th>Use this if</th><th>Official or dated figures to check</th></tr></thead>
<tbody>
<tr><td>Open bay with a net</td><td>You want shot numbers first, and you do not yet need a projected picture</td><td>Dated net and monitor baskets on [[link:/golf/golf-simulators-under-1000/|under £1,000]]</td></tr>
<tr><td>Impact screen, no full enclosure</td><td>You want a picture, and you can leave the official SimSpace 12 to 16 inch wall gap and 10 to 12 ft standing distance</td><td>SimSpace official care guide, 6 August 2024</td></tr>
<tr><td>Full enclosure</td><td>You want the ball contained and a picture, and the room is deep enough</td><td>Official SkyTrak comfortable room depth: 17 ft, from SkyTrak's experience, re-read 30 Nov 2026. Dated enclosure prices are on the enclosure guide</td></tr>
</tbody>
</table></div>
''')

_add("/golf/winter-golf-practice-at-home/", '''
<h2>A winter order that stays within official notes</h2>
<ol>
<li>If outdoor light is poor, move practice indoors. Camera units and projectors both struggle with glare; see [[link:/golf/golf-simulator-lighting-and-glare/|lighting]]. Square Golf official wording asks for little or no sunlight.</li>
<li>Keep units dry and away from extreme temperatures, as official ST MAX care notes already say. Do not improvise a heater near a screen or a net. We have not tested any heater.</li>
<li>A putting mat is a compact indoor option. Official lengths, re-checked 30 Nov 2026, are 9 ft (SKLZ), 11 ft (Me and My Golf) and 4 m (Wellputt). See [[link:/golf/putting-green-sizes/|putting sizes]].</li>
<li>If you share a wall and practise more in the evenings, read [[link:/golf/golf-simulator-noise-and-neighbours/|noise and neighbours]] first.</li>
</ol>
<p>A longer January plan is on [[link:/golf/january-golf-simulator-setup/|January setup]].</p>
''')

_add("/compare/radar-vs-camera-launch-monitors/", '''
<h2>Official depth versus official side placement</h2>
<div class="tbl"><table>
<thead><tr><th>Type, with examples on this site</th><th>Official placement already cited</th><th>What to measure first</th></tr></thead>
<tbody>
<tr><td>Radar behind the ball: Garmin R10, Rapsodo MLM2PRO, Shot Scope LM1</td><td>R10: 1.8 to 2.4 m behind plus 2.4 m of flight. MLM2PRO: 7.5 ft behind, at least 8 ft to the net, a little more than 15 ft total (official FAQ, 30 Nov 2026). LM1: about 1.4 to 1.5 m (55 in) behind</td><td>Depth from a wall or door behind the tee, and a clear ball flight</td></tr>
<tr><td>Camera beside the ball: SkyTrak ST MAX, Garmin R50, Square Golf Home</td><td>ST MAX official, re-read 30 Nov 2026: 12 ft of width generally suggested, plus 1 to 2 ft of width if left- and right-handed golfers share the bay. R50 official: about 0.5 m beside the tee. Square official: indoor, little or no sunlight</td><td>Width at the tee, and lighting on the ball</td></tr>
</tbody>
</table></div>
<p>Software and membership notes differ by model and are collected on [[link:/golf/golf-simulator-running-costs/|running costs]] and the [[link:/golf/golf-simulator-software/|software]] guide. We do not rank accuracy.</p>
''')

_add("/golf/golf-simulator-impact-screens/", '''
<h2>Official SimSpace gaps, and when a screen is worth adding</h2>
<p>SimSpace's official care guide (6 August 2024) already cited on this site asks for 12 to 16 inches from the screen to any wall, 10 to 12 ft standing distance, and unmarked balls. Those are maker figures, not our measurements.</p>
<ol>
<li>Confirm you have that depth after the hitting mat, not only wall-to-wall.</li>
<li>Choose a short-throw projector from official throw ratios on [[link:/golf/golf-simulator-projectors/|projectors]] once the image width is known.</li>
<li>If the room is shorter than SkyTrak's official 17 ft comfortable room depth, re-read 30 Nov 2026, you may still use a screen with the SimSpace standing distance, or start with a net. See [[link:/golf/enclosure-vs-open-bay/|enclosure vs open bay]].</li>
</ol>
<p>Care, cleaning and when to replace a screen are on [[link:/golf/impact-screen-care/|impact screen care]]. Dated enclosure prices are on [[link:/golf/golf-simulator-enclosures/|enclosures]].</p>
''')

_add("/golf/golf-simulator-gifts/", '''
<h2>Match the gift to a measured room, not a surprise box</h2>
<div class="tbl"><table>
<thead><tr><th>If they already have</th><th>A dated option on this site</th><th>What to check first</th></tr></thead>
<tbody>
<tr><td>No practice space yet</td><td>A putting mat at official 9 ft, 11 ft or 4 m, prices re-checked 30 Nov 2026</td><td>Hallway length on [[link:/golf/putting-green-sizes/|putting sizes]]</td></tr>
<tr><td>A net, but no numbers</td><td>A launch monitor under £1,000 at the 24 Nov 2026 checks</td><td>Official placement depth or width for that model</td></tr>
<tr><td>A room ready for a picture</td><td>A short-throw projector at the 24 Nov 2026 prices</td><td>Official throw versus remaining depth</td></tr>
</tbody>
</table></div>
<p>We do not recommend a single gift. Measure first, with the [[link:/golf/room-measuring-checklist/|room checklist]], and add official software terms from [[link:/golf/golf-simulator-running-costs/|running costs]] if the gift is a launch monitor.</p>
''')



MORE = {
"/golf/nets-and-mats/": """
<h2>Dated net sizes already on this site</h2>
<p>These are listed sizes from the Amazon UK cards on this page and on the garden-nets guide, checked on [[checked]] unless a card shows a later date. They are not measurements by us.</p>
<div class="tbl"><table>
<thead><tr><th>Listed net or cage</th><th>Listed size already cited</th></tr></thead>
<tbody>
<tr><td>Amazon Basics golf net</td><td>2.44 x 2.44 m</td></tr>
<tr><td>FORZA practice net</td><td>7 ft x 7 ft</td></tr>
<tr><td>SimSpace Deluxe net</td><td>2.5 x 2.5 x 3.84 m</td></tr>
<tr><td>Hillman PGM cage</td><td>3 x 3 m</td></tr>
</tbody>
</table></div>
<p>Leave the clearance the net maker asks for. We do not invent a garden gap. Official SimSpace screen figures (12 to 16 inches from a wall, 10 to 12 ft standing distance, care guide 6 August 2024) apply to its screens, not automatically to a garden net. If you later want a projected picture, see [[link:/golf/golf-net-vs-impact-screen/|net vs impact screen]].</p>
<p>Measure the listed width and height against a slow driver swing, including the follow-through, before you assume a 7 ft net is enough. A hitting mat is not a putting surface; official putting lengths are on [[link:/golf/putting-green-sizes/|putting green sizes]].</p>
""",
"/compare/launch-monitors-and-wheels/": """
<h2>What the official columns actually tell you</h2>
<p>The sortable tables are built from the same dated Amazon UK prices and official maker figures already cited on the brand hubs. They are not tests, and they are not a ranking.</p>
<ul>
<li>Launch-monitor placement columns use official Garmin, Rapsodo, SkyTrak and Shot Scope figures. Radar units need official depth behind the tee; camera units need official side width and lighting notes.</li>
<li>Software columns only repeat official membership or credit terms we have dated, or a note that we could not read a sterling figure, as on [[link:/golf/golf-simulator-running-costs/|running costs]].</li>
<li>Wheel columns use official peak-torque figures where a maker has published one (Fanatec 5 Nm, or 8 Nm with Boost Kit 180; MOZA 5.5 Nm; Logitech RS50 up to 8 Nm; Logitech G PRO 11 Nm). We have not recorded official Nm figures for the G923 or the T300 RS GT.</li>
<li>Platform support is taken from the Amazon listing title we checked, not from a console certification we have run. Confirm the current listing for your console or PC.</li>
</ul>
<p>Brand write-ups: [[link:/golf/garmin-approach-r10/|R10]], [[link:/golf/skytrak-st-max/|ST MAX]], [[link:/racing/fanatec/|Fanatec]], [[link:/racing/moza-r5/|MOZA R5]] and [[link:/racing/logitech-g/|Logitech G]].</p>
""",
"/golf/simulators/": """
<h2>Official depth that separates a net bay from a picture bay</h2>
<p>Official SkyTrak wording already cited, re-read 30 Nov 2026, is a 17 ft comfortable room depth from SkyTrak's experience. Official SimSpace screen wording (care guide, 6 August 2024) is 10 to 12 ft standing distance and 12 to 16 inches from the screen to any wall. If your garage is shorter than that enclosure figure, a net and a launch monitor may still fit official placement for a behind-the-ball or beside-the-ball unit. See [[link:/golf/enclosure-vs-open-bay/|enclosure vs open bay]].</p>
<p>A projected picture also needs official throw depth in front of the screen. Worked distances for a 2.4 m 16:9 image are about 1.66 to 1.99 m for official BenQ 0.69 to 0.83 throw, and about 1.18 m for official Optoma 0.49:1 throw. Those figures are on [[link:/golf/golf-simulator-projectors/|projectors]] and the model hubs.</p>
""",
"/golf/launch-monitors-under-1000/": """
<h2>Software terms that still apply under &pound;1,000</h2>
<p>Hardware under &pound;1,000 does not mean software is free.</p>
<ul>
<li>Shot Scope official UK wording already cited: the LM1 mobile app is free with no subscription for range and net data, not virtual course play.</li>
<li>Amazon UK listings for the Garmin Approach R10 say virtual rounds need an active Garmin Golf membership. We opened Garmin official UK membership page on 30 Nov 2026 and could not read a sterling price, so we do not quote one.</li>
<li>Rapsodo membership is required for full simulation and spin tiers on the terms we recorded with the 24 Nov 2026 hardware check. We have not recorded a dated official Rapsodo cash figure.</li>
<li>The Square Golf indoor unit was [[price:square-golf-indoor]] on the 24 Nov 2026 check. Official Square UK pricing, read 30 Nov 2026, has no monthly subscription; course play uses credits from &pound;2.99 for 100 to &pound;19.99 for 1,000, after 1,000 welcome credits. Official Square Home wording is indoor only.</li>
</ul>
<p>Official GSPro support for some of these units is on [[link:/golf/gspro/|GSPro]] and the [[link:/compare/golf-simulator-software-compatibility/|compatibility matrix]].</p>
""",
"/racing/cockpits-and-rigs/": """
<h2>Doorways, weight and a desk alternative</h2>
<p>Tape the official footprint and the path from the door. Official Next Level Racing F-GT Formula length is 170 cm, which is longer than the GT layout at 140 cm, so a tight UK doorway can decide the layout before you order. Official maximum for that cockpit is 130 kg.</p>
<p>The official Playseat Challenge ActiFit weight already cited is 9 kg, which is the lighter of the two frames we list, and it folds. We have not recorded an official packed size, so measure the folded frame against the cupboard you plan to use.</p>
<p>If you stay at a desk, there is no extra cockpit footprint, but official Logitech G PRO pedal guidance is that 30 kg is likely the maximum unless the pedals are secured. Compare formats on [[link:/racing/desk-setup-vs-cockpit/|desk vs cockpit]] and [[link:/racing/wheel-stands-vs-cockpits/|stands vs cockpits]].</p>
""",
"/racing/direct-drive-wheels/": """
<h2>What is in the box, and which platform the listing names</h2>
<p>Official torque is not the same as a complete rig. On the listings we checked:</p>
<div class="tbl"><table>
<thead><tr><th>Listing</th><th>Pedals in the box, on the listing we checked</th><th>Platform named on that listing</th></tr></thead>
<tbody>
<tr><td>Fanatec CSL DD</td><td>No, base only</td><td>PC</td></tr>
<tr><td>MOZA R5 bundle</td><td>Yes, bundled</td><td>Check the current listing title</td></tr>
<tr><td>Logitech G RS50</td><td>Base and wheel on the listing we checked</td><td>PS5/PC</td></tr>
<tr><td>Logitech G PRO Racing Wheel</td><td>No. Official Logitech pages say pedals are sold separately. We fetched a PS5/PC kit on 30 Nov 2026</td><td>PS5/PC</td></tr>
<tr><td>Logitech G923</td><td>Yes, a three-pedal set on the listing we checked</td><td>Check the current listing title for PS, Xbox or PC</td></tr>
<tr><td>Thrustmaster T300 RS GT</td><td>Yes, three pedals</td><td>Check the current listing title</td></tr>
</tbody>
</table></div>
<p>Confirm the current Amazon title for your console before you buy. Platform notes are collected on [[link:/racing/sim-racing-wheels-ps5-xbox-pc/|wheels for PS5, Xbox and PC]] and [[link:/racing/sim-racing-games-and-platforms/|games and platforms]].</p>
""",
"/golf/golf-simulator-projectors/": """
<h2>Official brightness, lamp and listing weight</h2>
<p>Official Optoma GT1080HDR figures already cited on this site are 3,800 lumens and lamp life up to 15,000 hours in Eco+ mode. We have not measured either figure. Official BenQ throw for both the TH671ST and the AH700ST remains 0.69 to 0.83; choose between those two on dated price and on the official spec pages, not on a brightness figure we have not recorded for the BenQ models.</p>
<p>Amazon UK listing weights, checked 24 Nov 2026, were 2.7 kg (TH671ST), 4.4 kg (AH700ST) and 6.61 pounds (GT1080HDR). Those are listing facts, useful when you plan a mount, not measurements by us. Mounting is on [[link:/golf/golf-simulator-projector-placement/|projector placement]].</p>
""",
"/racing/pedals/": """
<h2>Bundled pedals versus the two standalone sets</h2>
<p>Buy standalone pedals when the official force figure matters to you, or when the wheel you want ships without them. Official Logitech pages say the G PRO Racing Wheel is sold with pedals separately. The Fanatec CSL DD listing we checked is a PC base only. The Logitech G923, Thrustmaster T300 RS GT, MOZA R5 bundle and Fanatec Gran Turismo DD Pro listings we checked include pedals.</p>
<p>We do not invent a sensor type for a bundled set when the official page does not state one. Official floor-mount caution for the G PRO pedals (30 kg is likely the maximum unless secured) still applies if you use that set without a cockpit. See [[link:/racing/desk-setup-vs-cockpit/|desk vs cockpit]] and [[link:/racing/load-cell-vs-potentiometer-pedals/|load-cell vs potentiometer]].</p>
""",
"/golf/golf-nets-for-the-garden/": """
<p>Square Golf official Home wording is indoor only, so a garden net does not make that unit an outdoor monitor. Official ST MAX care notes already cited say not to allow the unit to get wet and not to expose it to extreme temperatures. If you only need a winter putting surface indoors, official lengths are on [[link:/golf/putting-green-sizes/|putting green sizes]].</p>
""",
"/racing/sim-racing-cable-management-and-power/": """
<p>Do not daisy-chain extension leads. Electrical Safety First publishes guidance on leads, reels and block adaptors; follow that guidance rather than a figure from us. Official Playseat Challenge ActiFit weight is 9 kg, so the folded frame can be moved, but the cables still need slack so they are not pulled tight. New garage sockets remain a job for a qualified, registered electrician.</p>
""",
}

