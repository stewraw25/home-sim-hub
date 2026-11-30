# Round 10: budget builder, seasonal guides, accessory hubs.
# Official or already-dated figures only. No blocked superlatives.

import re

GOLF = [("Home golf", "/golf/")]
RACE = [("Sim racing", "/racing/")]
COMPARE = [("Compare", "/compare/")]

def _page(path, q, a, title, short, crumbs, desc, faq, related, body):
    return dict(path=path, direct_answer=(q, a), title=title, short=short, crumbs=crumbs,
                type="article", description=desc, faq=faq, related=related, body=body)

BUDGET = _page(
    "/golf/budget-builder/",
    "How can you add up a home golf bay from the dated prices on this site?",
    "Use the builder on this page to pick one launch monitor, a net, screen or enclosure, a hitting mat, a projector and a software or credit option. Hardware uses Amazon UK snapshots (site-wide check 24 Nov 2026, unless a card shows a later date). Software uses official prices we have already dated, including GSPro at $250 a year and SkyTrak membership figures read on 30 Nov 2026. US dollar figures are not converted to sterling. The total is a planning snapshot, not a live quote, and it excludes delivery and a computer or tablet.",
    "Home golf simulator budget builder (UK dated prices)",
    "Budget builder", GOLF,
    "Add up a launch monitor, net or screen, hitting mat, projector and official software prices already dated on this site. Snapshots, not live quotes.",
    [
        ("Is this a live Amazon total?", "No. Hardware prices are dated Amazon UK snapshots. Software figures are official prices we have already recorded, with the date and source shown on each line. Check the live listing or official page before you buy."),
        ("Why is some of the total in US dollars?", "Official GSPro and SkyTrak membership pages publish prices in US dollars. We quote those figures as published and do not convert them to sterling."),
        ("Are E6 CONNECT, Awesome Golf or TGC 2019 in the list?", "Not yet. Official Awesome Golf UK prices and E6 Golf store prices were first dated on 30 Nov 2026 and are on their software hubs, but they have not been added to the builder. TGC 2019 has no dated official price on this site."),
    ],
    [
        ("/golf/budget-golf-simulator-builds/", "Budget golf simulator builds", "Worked example baskets from the same dated cards."),
        ("/golf/golf-simulator-running-costs/", "Running costs", "Official membership and credit prices, not electricity."),
        ("/compare/golf-simulator-software-compatibility/", "Software compatibility", "Official GSPro, E6 CONNECT, Awesome Golf and TGC 2019 lists."),
    ],
    """<p class="lede">Pick one item in each row, or skip a row. The builder only uses hardware snapshots and official software prices already recorded on this site. It runs in your browser; nothing is sent off this page.</p>
<div class="callout">Hardware figures are Amazon UK snapshots (checked on [[checked]] unless a later date is shown). Official software prices keep their published currency. We have not converted US dollars to sterling. Delivery, a computer or tablet, and any fee we have not dated are excluded.</div>
<div class="room-tool bay-budget" id="bay-budget">
<h2>Build a dated basket</h2>
<p class="small">Each selected line shows the price, the date we recorded it, and the source. Official GSPro and SkyTrak figures are in US dollars, as published on 30 Nov 2026.</p>
<div class="bay-budget-grid" id="bay-budget-grid"></div>
<div class="budget-total" id="bay-budget-total" role="status" aria-live="polite">Enable JavaScript to add items up, or use the example baskets on the [[link:/golf/budget-golf-simulator-builds/|budget builds]] guide.</div>
<script type="application/json" id="budget-data">[[BUDGET_JSON]]</script>
</div>
<h2>What the categories include</h2>
<ul>
<li>Launch monitors, nets, screens, enclosures, hitting mats and projectors from the Amazon UK cards already on this site.</li>
<li>Software and credits from official pages we have dated: GSPro $250 a year, SkyTrak membership plans, Square Golf course-play credits, and the Shot Scope LM1 app with no subscription for range and net data. Garmin Golf membership is omitted because we could not read a sterling price from the official UK page on 30 Nov 2026. E6 CONNECT, Awesome Golf and TGC 2019 are omitted because we have not recorded a dated official licence price.</li>
</ul>
<p>Worked example baskets, if you prefer a ready-made sum, are on [[link:/golf/budget-golf-simulator-builds/|budget golf simulator builds]]. Official compatibility notes are on [[link:/golf/gspro/|GSPro]] and the [[link:/compare/golf-simulator-software-compatibility/|software matrix]]. Measure the room first with the [[link:/golf/room-measuring-checklist/|measuring checklist]].</p>
"""
)

RACE_GIFTS = _page(
    "/racing/sim-racing-gifts/",
    "What sim racing gifts can you plan from the dated prices on this site?",
    "From Amazon UK listings already checked on this site, smaller hardware starts at a wheel stand at £49.99 and the Playseat Challenge ActiFit at £141.55 (official size 136 x 54 x 96 cm, 9 kg). A Logitech G923 kit was £199.99 on the 24 Nov 2026 check. Larger direct-drive options include the MOZA R5 bundle at its dated price and the Logitech G PRO Racing Wheel at £728.97, fetched 30 Nov 2026. These are snapshots, not live quotes, and they exclude games, a console or PC, and delivery. Confirm the current listing for your platform before you buy.",
    "Sim racing gift ideas for a UK home rig (Christmas 2026)",
    "Sim racing gifts", RACE,
    "UK Christmas 2026 sim racing gift ideas using only Amazon UK wheels, cockpits and stands already checked on this site, with official footprints where we have them.",
    [
        ("Should you buy a cockpit before you know the platform?", "No. Confirm the wheel supports the console or PC first. Official game and platform notes are on the games and platforms guide."),
        ("Have you recorded a Christmas delivery cut-off?", "No. Check the current Amazon listing for delivery dates."),
    ],
    [
        ("/golf/golf-simulator-gifts/", "Golf simulator gifts", "Dated nets, mats and launch monitors."),
        ("/compare/christmas-gifts-2026/", "Christmas gifts 2026", "Golf and sim racing gifts in one list."),
        ("/racing/planning-a-sim-racing-setup/", "Planning a sim racing setup", "Platform first, then wheel, then mount."),
    ],
    """<p class="lede">If you want to give a sim racing part as a UK Christmas 2026 gift, start with hardware we have already checked on Amazon UK, and treat the prices as snapshots, not live quotes. Confirm the platform and the official footprint before you wrap a box that will not fit the room.</p>
<div class="callout">These are example items, not a ranking and not kits we have tested. Games, a console or PC, delivery and wrapping are not included. Official Playseat and Next Level Racing sizes are cited below; we have not recorded an official packed size.</div>
<h2>Smaller hardware (dated snapshots)</h2>
<div class="tbl"><table>
<thead><tr><th>Item</th><th>What official or listed notes say</th><th>Dated price</th></tr></thead>
<tbody>
<tr><td>[[buy:grefinity-wheel-stand|Grefinity wheel stand]]</td><td>A stand rather than a full cockpit. Compare formats on [[link:/racing/wheel-stands-vs-cockpits/|stands vs cockpits]]</td><td>[[price:grefinity-wheel-stand]]</td></tr>
<tr><td>[[buy:playseat-challenge|Playseat Challenge ActiFit]]</td><td>Official size 136 x 54 x 96 cm, 9 kg. A folding seat; we have not recorded an official packed size</td><td>[[price:playseat-challenge]]</td></tr>
<tr><td>[[buy:logitech-g923|Logitech G923]]</td><td>Geared TrueForce kit; pedals included on the listing we checked. Confirm the current title for PS, Xbox or PC</td><td>[[price:logitech-g923]]</td></tr>
<tr><td>[[buy:thrustmaster-t300-rs-gt|Thrustmaster T300 RS GT]]</td><td>Belt-driven wheel and three pedals on the listing we checked</td><td>[[price:thrustmaster-t300-rs-gt]]</td></tr>
</tbody>
</table></div>
<h2>Larger kits, still dated snapshots</h2>
<div class="tbl"><table>
<thead><tr><th>Item</th><th>Official figure already cited</th><th>Dated price</th></tr></thead>
<tbody>
<tr><td>[[buy:moza-r5-bundle|MOZA R5 bundle]]</td><td>Official 5.5 Nm; pedals bundled on the listing we checked</td><td>[[price:moza-r5-bundle]]</td></tr>
<tr><td>[[buy:fanatec-csl-dd|Fanatec CSL DD]]</td><td>Official 5 Nm, or 8 Nm with optional Boost Kit 180. Base only, PC on the listing we checked</td><td>[[price:fanatec-csl-dd]]</td></tr>
<tr><td>[[buy:logitech-g-pro-wheel|Logitech G PRO Racing Wheel]]</td><td>Official 11 Nm; pedals sold separately. PS5/PC kit fetched 30 Nov 2026</td><td>[[price:logitech-g-pro-wheel]]</td></tr>
<tr><td>[[buy:nlr-f-gt|Next Level Racing F-GT]]</td><td>Official GT 140 x 60 x 125 cm or Formula 170 x 60 x 100 cm; 130 kg maximum</td><td>[[price:nlr-f-gt]]</td></tr>
</tbody>
</table></div>
<p>Tape the official footprint, including space to get in and out, with the [[link:/racing/sim-racing-room-size/|room size]] guide. Official seating notes are on [[link:/racing/sim-racing-seating-position/|seating position]]. Shifters and handbrakes have official compatibility notes but no accessory prices recorded; see [[link:/racing/cockpit-accessories/|cockpit accessories]].</p>
<p>A gift is easier to get right if the recipient already has a measured space and a known platform. Planning order is on [[link:/racing/planning-a-sim-racing-setup/|planning a sim racing setup]]. Golf gifts are on [[link:/golf/golf-simulator-gifts/|golf simulator gifts]].</p>
<h2>Sources</h2><ul class="sources">
<li>Amazon UK listings already on this site, checked on [[checked]] unless a card shows 30 Nov 2026</li>
<li>Playseat Challenge ActiFit FAQ: https://www.playseat.com/en-us/pages/faq-challenge-actifit</li>
<li>Next Level Racing F-GT support page: https://support.nextlevelracing.com/hc/en-us/articles/13018208861199-Next-Level-Racing-F-GT-Cockpit-NLR-S010</li>
</ul>"""
)

XMAS = _page(
    "/compare/christmas-gifts-2026/",
    "Where are the dated Christmas 2026 gift ideas for home golf and sim racing?",
    "Use the two gift guides already built from Amazon UK snapshots on this site. Golf hardware checked on 24 Nov 2026 includes a practice net from £46.74, a strike mat at £26.80, and the Shot Scope LM1 at £172.00, which added up to £245.54 that day. Putting mats were re-checked on 30 Nov 2026 at official 9 ft, 11 ft and 4 m lengths. Sim racing gifts start at a wheel stand at £49.99 and the Playseat Challenge ActiFit at £141.55, with official 136 x 54 x 96 cm size. These are dated prices, not live quotes, and they exclude software, games, delivery and a computer or console.",
    "Christmas 2026 home golf and sim racing gifts (UK)",
    "Christmas gifts 2026", COMPARE,
    "A Christmas 2026 index of dated UK gift ideas for home golf practice and sim racing, pointing to the full gift guides and official room checks.",
    [
        ("Are these live prices?", "No. They are Amazon UK snapshots already recorded on this site, dated on each card. Check the current listing for price and delivery."),
        ("What should you check before buying a larger gift?", "Measure the room against official figures first. Golf placement is on the room size guide; racing footprints are on the room size and seating pages."),
    ],
    [
        ("/golf/golf-simulator-gifts/", "Golf simulator gifts", "Dated nets, mats and launch monitors."),
        ("/racing/sim-racing-gifts/", "Sim racing gifts", "Dated wheels, stands and cockpits."),
        ("/golf/budget-builder/", "Budget builder", "Add up dated hardware and official software prices."),
    ],
    """<p class="lede">Two gift guides on this site use only Amazon UK items we have already checked. This page points you to both, and to the official room figures to check before you order a larger item.</p>
<h2>Home golf practice</h2>
<p>The [[link:/golf/golf-simulator-gifts/|golf simulator gifts]] guide lists dated nets, hitting mats and launch monitors from the 24 Nov 2026 Amazon UK check, including a net, strike mat and Shot Scope LM1 combination that added up to £245.54 that day. Official putting lengths, re-checked 30 Nov 2026, are 9 ft (SKLZ), 11 ft (Me and My Golf) and 4 m (Wellputt), on [[link:/golf/putting-green-sizes/|putting green sizes]].</p>
<p>A launch monitor still has to meet official placement. Radar units need official depth behind the tee; camera units need official side width and lighting. See the [[link:/golf/room-size-guide/|room size guide]] and the [[link:/golf/budget-builder/|budget builder]] if you want to add a dated total yourself.</p>
<h2>Sim racing</h2>
<p>The [[link:/racing/sim-racing-gifts/|sim racing gifts]] guide lists dated stands, folding seats and wheel kits, including official Playseat Challenge ActiFit size 136 x 54 x 96 cm and 9 kg, and official Next Level Racing F-GT footprints. Confirm the wheel supports the recipient's console or PC. Official platform notes are on [[link:/racing/sim-racing-games-and-platforms/|games and platforms]].</p>
<h2>What we do not claim</h2>
<ul>
<li>We have not recorded a Christmas delivery cut-off.</li>
<li>We do not rank a single gift, and we have not tested these products as presents.</li>
<li>Software, games, delivery and a computer, tablet or console are not included unless a dated official fee is shown on the child page.</li>
</ul>
"""
)

NY_PLAN = _page(
    "/golf/new-year-practice-plan/",
    "How can you plan January home golf practice without inventing a training programme?",
    "Use January first to confirm official placement, lighting and a dry, level mat, then practise in short sessions your neighbours can live with. A putting mat at an official 9 ft, 11 ft or 4 m length is a compact indoor option, with prices re-checked on 30 Nov 2026. Full-swing practice still needs official monitor depth or width, and official Square wording asks for little or no sunlight on a camera unit. This is a planning order, not a coaching plan, and we have not tested a practice routine.",
    "New year home golf practice plan (UK, January)",
    "New year practice plan", GOLF,
    "A January practice plan for a UK home golf bay: confirm official placement and lighting, then use dated putting mats or a net session. Not a coaching programme.",
    [
        ("Is this the same as the January set-up plan?", "No. The January set-up plan is about measuring and ordering hardware. This page is about practising in January once you have, or are setting up, a space, using official notes already on this site."),
        ("Do you publish a practice schedule with shot counts?", "No. We have not tested a training routine and we do not invent one. Follow a coach if you want a programme."),
    ],
    [
        ("/golf/january-golf-simulator-setup/", "January set-up plan", "Measure, then choose a monitor type, then order."),
        ("/golf/winter-golf-practice-at-home/", "Winter practice at home", "Official keep-dry and lighting notes."),
        ("/golf/putting-green-sizes/", "Putting green sizes", "Official 9 ft, 11 ft and 4 m lengths."),
    ],
    """<p class="lede">January is a good month to practise indoors, but only after the official placement and lighting notes already on this site are met. This is a planning order, not a coaching plan, and we have not tested a routine or counted shots for you.</p>
<h2>Week 1 — confirm the space</h2>
<ol>
<li>Re-measure ceiling height from the hitting mat, under lights and door tracks, against official SkyTrak figures of 9 or 10 ft.</li>
<li>If you use a radar unit, confirm official depth: Garmin R10 1.8 to 2.4 m behind the tee plus at least 2.4 m of ball flight; Rapsodo official FAQ, read 30 Nov 2026, 7.5 ft behind, at least 8 ft to the net, a little more than 15 ft total.</li>
<li>If you use a camera unit, confirm official side placement (Garmin R50 about 0.5 m beside the tee) and lighting. Square Golf official wording asks for little or no sunlight. See [[link:/golf/golf-simulator-lighting-and-glare/|lighting and glare]].</li>
<li>Keep units dry. Official ST MAX care notes say not to allow the unit to get wet and not to expose it to extreme temperatures.</li>
</ol>
[[svg:ceiling-swing]]
<h2>Week 2 — a compact indoor option</h2>
<p>If a full-swing bay is not ready, a putting mat still needs a measured length. Official or listed lengths, re-checked 30 Nov 2026, are 9 ft by 16.25 in (SKLZ Accelerator Pro, official page), 11 ft by 2.2 ft (Me and My Golf Breaking Ball listing), and 400 x 50 cm (Wellputt). See [[link:/golf/putting-green-sizes/|putting green sizes]].</p>
<h2>Week 3 — net or screen sessions</h2>
<p>A net session still needs the maker's clearance behind the net, and official monitor placement. Official SimSpace screen wording (care guide, 6 August 2024) is 12 to 16 inches from any wall and 10 to 12 ft standing distance. An illustrative top-down layout is on the [[link:/golf/room-size-guide/|room size guide]]. If you share a wall and practise in the evenings, read [[link:/golf/golf-simulator-noise-and-neighbours/|noise and neighbours]] first. We have not measured sound.</p>
<h2>Week 4 — software terms, not a score</h2>
<p>If you add virtual courses, use official terms already dated on [[link:/golf/golf-simulator-running-costs/|running costs]] and the [[link:/golf/budget-builder/|budget builder]]. We do not invent a handicap or a practice score. The hardware set-up order, if you are still buying, is on [[link:/golf/january-golf-simulator-setup/|January set-up]].</p>
"""
)

ALIGN = _page(
    "/golf/alignment-sticks/",
    "What official or listed alignment-stick notes can you cite for a home bay?",
    "We have not recorded a standalone alignment-stick Amazon UK snapshot, so we do not invent a price. Official SKLZ wording for the Accelerator Pro putting mat, already cited on this site, includes alignment guides at 3, 5 and 7 ft. The COSTWAY hitting-mat listing we checked describes alignment sticks in the pack; confirm what the current option includes. Launch-monitor alignment is a different task: follow that model's official placement on the setup and alignment guide. We have not tested a stick drill.",
    "Alignment sticks and guides for a UK home golf bay",
    "Alignment sticks", GOLF,
    "Official SKLZ putting-mat alignment guides and listed COSTWAY pack sticks for a UK home bay. No invented standalone price, and no tested drill.",
    [
        ("Do you list a priced pair of alignment sticks?", "No. We have not recorded a standalone Amazon UK snapshot, so we do not invent a price."),
        ("Are putting-mat guides the same as launch-monitor alignment?", "No. SKLZ official 3, 5 and 7 ft guides are printed on that putting mat. A launch monitor has to sit where its official manual says. See the setup and alignment guide."),
    ],
    [
        ("/golf/launch-monitor-setup-and-alignment/", "Launch monitor setup and alignment", "Official placement notes for the units we cover."),
        ("/golf/putting-green-sizes/", "Putting green sizes", "Official SKLZ 9 ft mat, including the 3, 5 and 7 ft guides."),
        ("/golf/golf-mats-compared/", "Hitting mats compared", "The COSTWAY listing describes sticks in the pack."),
    ],
    """<p class="lede">Alignment sticks can mark a line on a mat or a putting surface. This page only repeats official or listed notes already on this site. We have not tested a drill, and we have not recorded a standalone stick price.</p>
<h2>What we can cite</h2>
<div class="tbl"><table>
<thead><tr><th>Source already on this site</th><th>What it says</th><th>Dated price, if any</th></tr></thead>
<tbody>
<tr><td>[[buy:sklz-accelerator-pro|SKLZ Accelerator Pro]] official page</td><td>Official size 9 ft by 16.25 in, with alignment guides at 3, 5 and 7 ft. Amazon size fields on the listing conflicted, so we use the official page</td><td>[[price:sklz-accelerator-pro]], re-checked 30 Nov 2026</td></tr>
<tr><td>[[buy:costway-hitting-mat|COSTWAY hitting mat]] listing</td><td>The listing we checked describes rubber tees and alignment sticks in the pack. Confirm the current size option and what is included</td><td>[[price:costway-hitting-mat]]</td></tr>
</tbody>
</table></div>
<p>A standalone pair of sticks is a different product. Until we record a dated official or Amazon UK figure for one, we do not quote a price.</p>
<h2>Not the same as aiming the launch monitor</h2>
<p>Official placement and alignment for Garmin, Rapsodo, Square Golf Home, SkyTrak ST MAX and Shot Scope LM1 are collected on [[link:/golf/launch-monitor-setup-and-alignment/|setup and alignment]]. We do not invent a SkyTrak side-distance. Official Garmin R10 wording already cited is that, if the unit sits on a mat, its bottom edge should sit above the mat surface.</p>
<p>Use sticks only where they cannot be hit by a club, and keep them out of official camera or radar paths described in that model's manual.</p>
<h2>Sources</h2><ul class="sources">
<li>Official SKLZ Accelerator Pro figures already cited on the putting-size guide</li>
<li>COSTWAY hitting-mat Amazon UK listing already cited on the mats-compared guide</li>
<li>Launch monitor official placement notes on the setup and alignment guide</li>
</ul>"""
)

SIDE = _page(
    "/golf/side-netting-and-enclosure-padding/",
    "What official or listed notes cover side netting and enclosure padding?",
    "Side netting is there to catch mishits that miss the screen. The SimSpace Deluxe net listing already on this site describes side netting with fillable bags, at the Amazon UK price checked on 24 Nov 2026. A framed enclosure such as the SimSpace enclosure, at its dated price, is the usual way to hold an impact screen and side netting together. Official Garmin launch-monitor manuals already cited on this site ask for padding on enclosure frames to reduce ricochet if a mishit strikes the tube. Official SimSpace care guide wording (6 August 2024) is 12 to 16 inches from the screen to any wall, and 10 to 12 ft standing distance. We have not recorded a standalone side-panel price, and we have not tested a net.",
    "Golf simulator side netting and enclosure padding (UK)",
    "Side netting and padding", GOLF,
    "Official Garmin padding notes and dated SimSpace net and enclosure listings for side netting in a UK home golf bay. No invented standalone panel price.",
    [
        ("Do you list a priced side-netting panel on its own?", "No. We have not recorded a standalone Amazon UK snapshot for a side panel, so we do not invent a price. Side netting is described on the SimSpace Deluxe net listing and comes with a framed enclosure on the enclosure guide."),
        ("Why pad the frame?", "Official Garmin launch-monitor manuals already cited on this site ask for padding on enclosure frames so a mishit that hits the tube is less likely to ricochet."),
    ],
    [
        ("/golf/golf-simulator-enclosures/", "Enclosures", "Dated enclosure listings and official gaps."),
        ("/golf/golf-simulator-safety-and-neighbours/", "Safety and neighbours", "Rebound and shared spaces."),
        ("/golf/enclosure-vs-open-bay/", "Enclosure vs open bay", "When a net is enough, and when official depth points to an enclosure."),
    ],
    """<p class="lede">Side netting and frame padding are safety parts of a projected bay, not decorations. The notes below are official or listed figures already on this site. We have not tested a net or a pad.</p>
[[svg:bay-layout-top]]
<h2>Dated items that include side netting</h2>
<div class="tbl"><table>
<thead><tr><th>Item already on this site</th><th>What the listing or official note says</th><th>Dated Amazon UK price</th></tr></thead>
<tbody>
<tr><td>[[buy:simspace-deluxe-net|SimSpace Deluxe net]]</td><td>Listed size 2.5 x 2.5 x 3.84 m. The listing describes side netting with fillable bags to catch mishits</td><td>[[price:simspace-deluxe-net]]</td></tr>
<tr><td>[[buy:simspace-enclosure|SimSpace enclosure]]</td><td>A framed bay for an impact screen, with side netting as part of the enclosure listing already cited on the enclosure guide</td><td>[[price:simspace-enclosure]]</td></tr>
</tbody>
</table></div>
<p>Official SimSpace care guide wording (6 August 2024) is 12 to 16 inches from the screen to any wall, and 10 to 12 ft standing distance, with unmarked balls. Those figures apply to its screens. Leave the net maker's own clearance for a garden net.</p>
<h2>Frame padding</h2>
<p>Official Garmin launch-monitor manuals already cited on the safety and enclosure pages ask for padding on enclosure frames to reduce ricochet if a mishit strikes the tube rather than the screen or side netting. We do not invent a pad thickness or a dated pad price we have not recorded.</p>
<p>A pop-up garden net is not a substitute for an enclosure if you want a projected picture. See [[link:/golf/golf-net-vs-impact-screen/|net vs impact screen]] and [[link:/golf/enclosure-vs-open-bay/|enclosure vs open bay]]. Official SkyTrak comfortable room depth is 17 ft, from SkyTrak's experience, re-read 30 Nov 2026.</p>
<h2>Sources</h2><ul class="sources">
<li>SimSpace Deluxe net and enclosure Amazon UK listings already on this site, checked on [[checked]]</li>
<li>SimSpace official care guide, 6 August 2024, already cited on the impact screen care page</li>
<li>Official Garmin launch-monitor manuals, already cited on the safety and enclosure pages, for frame padding</li>
</ul>"""
)

STRIPS = _page(
    "/golf/hitting-strip-replacements/",
    "What dated hitting-strip options can you cite when a mat wears?",
    "The compact strike surface already listed on this site is the Spurk strike mat, at £26.80 on the Amazon UK check of 24 Nov 2026. Wider stance mats on the same check include the COSTWAY and GIRAFFYCO listings. Official Garmin R10 wording already cited is that, if the unit sits on a mat, its bottom edge should sit above the mat surface. We have not tested wear, and we do not invent how many shots a mat will last. Official SimSpace care notes already cited for screens say wear depends on use; treat a hitting surface the same way: inspect it, and replace it when the listed face is worn through, following the maker's current care notes.",
    "Hitting strip and mat replacements for a UK golf bay",
    "Hitting strip replacements", GOLF,
    "Dated Amazon UK strike-mat and stance-mat options for replacing a worn hitting surface, plus official Garmin mat-height wording. No invented wear rating.",
    [
        ("How long will a hitting strip last?", "We have not tested wear and we do not invent a shot count or a lifespan. Inspect the face, and follow the maker's current care notes."),
        ("Is a putting mat a hitting-strip replacement?", "No. Official putting lengths on this site are for putting only. A putting mat is not a substitute for a hitting mat."),
    ],
    [
        ("/golf/golf-mats-compared/", "Hitting mats compared", "Strike strip versus stance mat, with dated prices."),
        ("/golf/golf-hitting-mats/", "Hitting mats", "The mats hub."),
        ("/golf/golf-simulator-flooring/", "Flooring and mats", "Official level-surface notes."),
    ],
    """<p class="lede">When a hitting face wears, replace it with a mat whose listed size still fits the stance and the official monitor height note. Prices below are Amazon UK snapshots. We have not tested how quickly a mat wears.</p>
<div class="tbl"><table>
<thead><tr><th>Replacement type already on this site</th><th>Listed notes</th><th>Dated Amazon UK price</th></tr></thead>
<tbody>
<tr><td>[[buy:spurk-winter-strike-mat|Spurk strike mat]]</td><td>A compact strike strip on the listings we already use as a smaller hitting surface</td><td>[[price:spurk-winter-strike-mat]]</td></tr>
<tr><td>[[buy:costway-hitting-mat|COSTWAY hitting mat]]</td><td>Title lists 5 x 3 ft / 5 x 4 ft options; one listed size is 152 x 92 cm. The listing describes rubber tees and alignment sticks in the pack</td><td>[[price:costway-hitting-mat]]</td></tr>
<tr><td>[[buy:giraffyco-hitting-mat|GIRAFFYCO hitting mat]]</td><td>A wider stance mat from the same dated list. Confirm the current listed size</td><td>[[price:giraffyco-hitting-mat]]</td></tr>
</tbody>
</table></div>
<p>Official Garmin Approach R10 wording already cited is that, if the unit sits on a mat, its bottom edge should sit above the mat surface. Recheck that height when you fit a thicker or thinner replacement.</p>
<p>A putting mat is not a replacement for a hitting strip. Official putting lengths, re-checked 30 Nov 2026, are on [[link:/golf/putting-green-sizes/|putting green sizes]]. Care and wear for impact screens, where official SimSpace wording says wear depends on use, are on [[link:/golf/impact-screen-care/|impact screen care]].</p>
<h2>Sources</h2><ul class="sources">
<li>Amazon UK mat listings already on this site, checked on [[checked]]</li>
<li>Official Garmin Approach R10 mat-height wording already cited on the hitting-mat and flooring guides</li>
<li>SimSpace official care guide, 6 August 2024, already cited for wear depending on use (screens)</li>
</ul>"""
)

COCKPIT = _page(
    "/racing/cockpit-accessories/",
    "What official cockpit accessory notes can you cite, and do you have dated prices?",
    "Shifters, handbrakes and wheel quick-release systems have official compatibility notes already collected on this site, including official Fanatec wording that QR2 is not compatible with QR1 unless both sides match, and official Logitech RS QR notes. We have not recorded Amazon UK snapshots for shifters or handbrakes, so we do not invent those prices. Dated hardware we do list includes official Logitech G PRO pedals and Fanatec CSL Elite Pedals V2 force figures, plus official Playseat and Next Level Racing footprints. Choose add-ons after the wheel and platform are known.",
    "Sim racing cockpit accessories (UK official notes)",
    "Cockpit accessories", RACE,
    "Official shifter, handbrake and quick-release notes for a UK sim racing cockpit, with dated pedal and frame prices where we have them. No invented accessory prices.",
    [
        ("Do you list a priced shifter or handbrake?", "No. We have not recorded an Amazon UK snapshot for those add-ons, so we do not invent a price. Official compatibility notes are on the shifters and handbrakes guide."),
        ("Can a Fanatec QR2 wheel go on a QR1 base?", "Not without converting the matching side. Official Fanatec wording is that QR2 is not compatible with QR1, and both sides must be QR2 to use QR2. See the wheel quick-release guide."),
    ],
    [
        ("/racing/shifters-and-handbrakes/", "Shifters and handbrakes", "Official Fanatec, Logitech, MOZA and Thrustmaster notes."),
        ("/racing/wheel-quick-release/", "Wheel quick release", "Official Fanatec QR2 and Logitech RS QR notes."),
        ("/racing/pedals/", "Pedals", "Official force figures for the two standalone sets we list."),
    ],
    """<p class="lede">Cockpit add-ons have to match the wheel base and the platform. This hub points to official notes already on this site. Where we have no dated accessory price, we say so.</p>
[[svg:racing-ergo]]
<h2>Official notes, by accessory type</h2>
<div class="tbl"><table>
<thead><tr><th>Accessory</th><th>What we can cite</th><th>Dated price on this site</th></tr></thead>
<tbody>
<tr><td>Shifters and handbrakes</td><td>Official Fanatec, Logitech, MOZA and Thrustmaster notes, collected on [[link:/racing/shifters-and-handbrakes/|shifters and handbrakes]]</td><td>No Amazon UK snapshot recorded</td></tr>
<tr><td>Wheel quick release</td><td>Official Fanatec wording: QR2 is not compatible with QR1; both sides must match. Official Logitech RS QR notes. See [[link:/racing/wheel-quick-release/|wheel quick release]]</td><td>No Amazon UK snapshot recorded</td></tr>
<tr><td>Standalone pedals</td><td>Official Fanatec CSL Elite Pedals V2: up to 90 kg at the plate. Official Logitech G PRO pedals: up to 100 kg, G HUB default 30 kg; official floor-mount note: 30 kg is likely the maximum unless secured</td><td>[[price:fanatec-csl-elite-pedals-v2]] and [[price:logitech-g-pro-pedals]]</td></tr>
<tr><td>Frames already listed</td><td>Official Playseat Challenge ActiFit 136 x 54 x 96 cm, 9 kg. Official Next Level Racing F-GT GT 140 x 60 x 125 cm or Formula 170 x 60 x 100 cm, 130 kg maximum</td><td>[[price:playseat-challenge]] and [[price:nlr-f-gt]]</td></tr>
</tbody>
</table></div>
<p>Pick the platform and the wheel first, then the mount, then add-ons. Planning order is on [[link:/racing/planning-a-sim-racing-setup/|planning a sim racing setup]]. Official game notes are on [[link:/racing/sim-racing-games-and-platforms/|games and platforms]]. Dated gift ideas are on [[link:/racing/sim-racing-gifts/|sim racing gifts]].</p>
<h2>Sources</h2><ul class="sources">
<li>Official shifter, handbrake and quick-release notes already cited on those guides</li>
<li>Official pedal force figures and Playseat / Next Level Racing footprints already cited on the pedals, seating and cockpit pages</li>
<li>Amazon UK snapshots already on this site, checked on [[checked]] unless a card shows a later date</li>
</ul>"""
)

ROUND10_PAGES = [BUDGET, RACE_GIFTS, XMAS, NY_PLAN, ALIGN, SIDE, STRIPS, COCKPIT]

# Insert illustrative diagrams on key existing guides.
DIAGRAMS = {
    "/golf/room-size-guide/": "bay-layout-top",
    "/golf/planning-a-home-golf-simulator/": "bay-layout-top",
    "/golf/projector-throw-ratio-and-room-depth/": "projector-throw",
    "/golf/golf-simulator-projectors/": "projector-throw",
    "/golf/golf-simulator-ceiling-height/": "ceiling-swing",
    "/racing/sim-racing-seating-position/": "racing-ergo",
}
DIAGRAM_MARK = "<!--r10-diagram-->"

def apply_diagrams(pages):
    for pg in pages:
        key = DIAGRAMS.get(pg.get("path"))
        if not key:
            continue
        body = pg.get("body") or ""
        if DIAGRAM_MARK in body or ("[[svg:" + key + "]]") in body:
            continue
        block = DIAGRAM_MARK + "\n[[svg:" + key + "]]\n"
        m = re.search(r'<p class="lede">.*?</p>', body, flags=re.S)
        pg["body"] = body[: m.end()] + "\n" + block + body[m.end():] if m else block + body
