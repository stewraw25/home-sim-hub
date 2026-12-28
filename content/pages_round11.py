# Round 11: flight-sim vertical starter, putting deepening, changelog.
# Official or already-dated figures only. No blocked superlatives. No invented prices.

GOLF = [("Home golf", "/golf/")]
FLIGHT = [("Flight sim", "/flight/")]

def _page(path, q, a, title, short, crumbs, desc, faq, related, body):
    return dict(
        path=path, direct_answer=(q, a), title=title, short=short, crumbs=crumbs,
        type="article", description=desc, faq=faq, related=related, body=body,
    )

FLIGHT_HUB = _page(
    "/flight/",
    "Where should you start with a UK home flight simulator?",
    "Start by measuring the desk or the floor, then choose a control type (yoke, sidestick or a separate stick and throttle), then decide whether you need dedicated rudder pedals. Official software requirements and store prices for Microsoft Flight Simulator 2024 and X-Plane 12 are collected on the comparison page. We have not tested hardware or software, and we have not added Amazon UK flight-control snapshots in this first flight section.",
    "Home flight simulators (UK)",
    "Flight sim",
    [],
    "UK home flight sim guides: official control sizes, MSFS 2024 and X-Plane 12 requirements, and a dated cockpit footprint.",
    [
        ("Do you sell flight controls on this site?", "No. This section cites official maker and store pages. We have not recorded Amazon UK snapshots for flight yokes, sticks or pedals yet, so those pages do not show a dated Amazon price."),
        ("Which simulator should you buy first?", "That depends on the computer or console you already have. Microsoft Flight Simulator 2024 official requirements are for Windows 10 (with a store page also listing Xbox Series X|S and cloud play). X-Plane 12 official requirements include Windows, macOS and Linux. Compare the official tables, then confirm the live store page."),
        ("Is this section open to search engines?", "Yes. Like the rest of this site, these pages can be indexed by search engines."),
    ],
    [
        ("/flight/start-here/", "Start here", "A reading order for every flight guide on this site."),
        ("/flight/msfs-2024-vs-x-plane-12/", "MSFS 2024 vs X-Plane 12", "Official requirements and dated store prices only."),
        ("/flight/cockpit-rig-footprint/", "Cockpit footprint", "Official Next Level Racing and control sizes."),
    ],
    """<p class="lede">This is a first set of UK home flight simulator guides. Every size, system requirement and store price names the official page we read, and the date we read it. We have not flown the software on a test bench, and we have not added Amazon UK flight-control cards yet.</p>
<div class="callout">Treat official store prices as snapshots for the day we read them. A sale can end quickly. US dollar figures are quoted as published and are not converted to sterling. We do not invent hardware compatibility, and we do not repeat star ratings or review quotes from maker pages.</div>
<div class="cards two">
<a class="card tile" href="[[BP]]/flight/start-here/"><div><h3>Start here</h3><p>A reading order from desk space to software, with every flight guide on this site in the list.</p></div><span class="tile-cta">Start here &rarr;</span></a>
<a class="card tile" href="[[BP]]/flight/room-and-desk-setup/"><div><h3>Room and desk setup</h3><p>Official yoke, throttle, sidestick and rudder sizes to plan a desk, plus computer requirements.</p></div><span class="tile-cta">Plan the desk &rarr;</span></a>
<a class="card tile" href="[[BP]]/flight/yokes-vs-sticks-vs-hotas/"><div><h3>Yokes, sticks and HOTAS</h3><p>How the main control types differ, using official Logitech, Honeycomb and Thrustmaster pages.</p></div><span class="tile-cta">Compare controls &rarr;</span></a>
<a class="card tile" href="[[BP]]/flight/rudder-pedals/"><div><h3>Rudder pedals</h3><p>Official Honeycomb Charlie size and notes, and twist-rudder as an alternative on some sticks.</p></div><span class="tile-cta">Read pedals &rarr;</span></a>
<a class="card tile" href="[[BP]]/flight/msfs-2024-vs-x-plane-12/"><div><h3>MSFS 2024 vs X-Plane 12</h3><p>Official system requirements and the official store prices we recorded on 30 Nov 2026.</p></div><span class="tile-cta">Compare software &rarr;</span></a>
<a class="card tile" href="[[BP]]/flight/cockpit-rig-footprint/"><div><h3>Cockpit-rig footprint</h3><p>Official Next Level Racing Flight Simulator (NLR-S018) floor size, plus a desk-mount alternative.</p></div><span class="tile-cta">Measure the floor &rarr;</span></a>
</div>
<p>For a golf bay or a sim racing rig, use [[link:/golf/start-here/|home golf: start here]] or [[link:/racing/start-here/|sim racing: start here]]. Site updates are listed on [[link:/updated/|what we updated]].</p>
"""
)

FLIGHT_START = _page(
    "/flight/start-here/",
    "In what order should you read the home flight simulator guides on this site?",
    "Measure the desk or the floor first, then choose a yoke, sidestick or a separate stick and throttle, then decide on rudder pedals, then check official Microsoft Flight Simulator 2024 or X-Plane 12 requirements and the dated store prices. The cockpit-footprint guide is the place for a dedicated frame size. This is a reading order, not coaching and not a test report.",
    "Home flight simulator: start here (UK)",
    "Flight: start here",
    FLIGHT,
    "A start-here order for every home flight simulator guide on this site, from desk or cockpit space to official MSFS 2024 and X-Plane 12 requirements.",
    [
        ("Do you need a full cockpit to start?", "No. The official Logitech Flight Yoke System page describes desk clamps for the yoke and throttle. A dedicated frame is optional; the Next Level Racing official support article for part NLR-S018 is the source we use for a published floor size."),
        ("Have you dated Amazon UK prices for flight hardware?", "Not in this first flight section. Where we show a hardware price, it comes from an official maker store page we read on 30 Nov 2026, with the currency as published."),
        ("Which software page should you read first?", "[[link:/flight/msfs-2024-vs-x-plane-12/|MSFS 2024 vs X-Plane 12]], which quotes only official requirements and official store prices."),
    ],
    [
        ("/flight/room-and-desk-setup/", "Room and desk setup", "Official control sizes for a desk plan."),
        ("/golf/start-here/", "Home golf: start here", "The same idea for a golf bay."),
        ("/racing/start-here/", "Sim racing: start here", "The same idea for a racing rig."),
    ],
    """<p class="lede">Use this page as a reading order for the flight guides on this site. Official sizes and store prices are dated 30 Nov 2026 on the pages that quote them. We have not tested the hardware or the simulators.</p>
<div class="callout">This section does not yet include Amazon UK flight-control snapshots. If a page shows a price, it is from an official maker or platform store, in the currency printed on that store, and it may already have changed.</div>
<h2>1. Measure the desk or the floor</h2>
<ul>
<li>[[link:/flight/room-and-desk-setup/|Room and desk setup]] — Official Logitech, Honeycomb and Thrustmaster sizes for a desk plan, plus why the computer matters as much as the furniture.</li>
<li>[[link:/flight/cockpit-rig-footprint/|Cockpit-rig footprint]] — Official Next Level Racing Flight Simulator (NLR-S018) product size 153 x 99 x 122 cm, and a desk-mount alternative.</li>
</ul>
<h2>2. Choose a control type</h2>
<ul>
<li>[[link:/flight/yokes-vs-sticks-vs-hotas/|Yokes, sticks and HOTAS]] — What a yoke, a sidestick and a separate stick-and-throttle set are, using official maker pages only.</li>
<li>[[link:/flight/rudder-pedals/|Rudder pedals]] — Official Honeycomb Charlie dimensions, Xbox notes, and twist-rudder on the official Thrustmaster TCA Sidestick page.</li>
</ul>
<h2>3. Check the simulator you will actually run</h2>
<ul>
<li>[[link:/flight/msfs-2024-vs-x-plane-12/|MSFS 2024 vs X-Plane 12]] — Official system requirements and official store prices recorded on 30 Nov 2026.</li>
<li>[[link:/flight/|Flight sim section]] — The section home, with every tile.</li>
</ul>
<p>If you would rather start with a golf bay or a racing rig, use [[link:/golf/start-here/|home golf: start here]] or [[link:/racing/start-here/|sim racing: start here]].</p>
"""
)

FLIGHT_DESK = _page(
    "/flight/room-and-desk-setup/",
    "How much desk space does a home flight simulator need?",
    "We do not publish a single minimum desk size, because makers publish the size of each control, not a required desk. The official Logitech UK Flight Yoke System page, read 30 Nov 2026, lists the yoke at 31 cm wide and 46.4 cm long, and the included throttle quadrant at 17.5 x 17.5 cm, with separate desk clamps. The official Honeycomb Alpha page lists the yoke at 273 mm wide and 410 mm deep, not including the mounting plate or metal clamp. Leave extra room for the clamp, a keyboard and, if you use them, rudder pedals such as the official Honeycomb Charlie at 498 mm wide and 457 mm deep. The computer still has to meet the official simulator requirements.",
    "Home flight simulator room and desk setup (UK)",
    "Room and desk setup",
    FLIGHT,
    "Plan a flight sim desk with official Logitech, Honeycomb and Thrustmaster sizes, plus official software requirements.",
    [
        ("What desk depth should you allow for a Logitech yoke?", "The official UK Logitech G page, read 30 Nov 2026, lists the Flight Yoke at 46.4 cm long, plus a yoke clamp at 16.7 cm long. How those two parts overlap on a desk edge depends on how you clamp them; we have not measured a fitted desk depth, so treat 46.4 cm as the published yoke length, not a ready-made desk figure."),
        ("Do rudder pedals sit on the desk?", "No. Official pedal dimensions describe a floor unit under the desk. The official Honeycomb Charlie page, read 30 Nov 2026, lists 498 mm wide, 457 mm deep and 210 mm high. Check that the chair and desk legs leave that floor footprint clear."),
        ("Is a powerful PC enough on its own?", "It has to meet the official tables on [[link:/flight/msfs-2024-vs-x-plane-12/|MSFS 2024 vs X-Plane 12]], but it does not replace a desk or floor plan. A machine that meets the software still needs space for the controls you actually use."),
    ],
    [
        ("/flight/cockpit-rig-footprint/", "Cockpit-rig footprint", "When a dedicated frame replaces the desk."),
        ("/flight/yokes-vs-sticks-vs-hotas/", "Yokes, sticks and HOTAS", "Which control type you are making space for."),
        ("/flight/start-here/", "Flight: start here", "The reading order for this section."),
    ],
    """<p class="lede">A home flight simulator can live on a desk or on a dedicated cockpit frame. This page is about the desk path, using only official control sizes we read on 30 Nov 2026. We have not measured a desk ourselves, and we do not invent a minimum width or depth.</p>
<div class="callout">Figures below are maker or official-store dimensions, not a fitted layout. Add the clamp, cable routing, a keyboard and mouse, and the chair travel yourself. If you would rather use a dedicated frame, see the [[link:/flight/cockpit-rig-footprint/|cockpit-rig footprint]] guide.</div>
[[svg:flight-desk]]
<h2>Official control sizes we have recorded</h2>
<div class="tbl"><table>
<thead><tr><th>Item</th><th>Official size (as printed)</th><th>Source, read 30 Nov 2026</th></tr></thead>
<tbody>
<tr><td>Logitech Flight Yoke</td><td>Height 18.5 cm, width 31 cm, length 46.4 cm, weight 2094 g (1775 g without clamps). Official UK page also lists a yoke clamp at 24.7 x 15.5 x 16.7 cm and a 1.8 m USB cable</td><td>Logitech G UK Flight Yoke System page</td></tr>
<tr><td>Logitech Flight Throttle Quadrant (included with that yoke system)</td><td>Height 9 cm, width 17.5 cm, length 17.5 cm, weight 694 g (501 g without clamps). Official UK page lists a 1.5 m cable (labelled Depth on that page). Package contents also list two desk clamps</td><td>Same official UK Logitech G page</td></tr>
<tr><td>Honeycomb Alpha Flight Controls</td><td>Width 10.75 in / 273 mm, depth 16.14 in / 410 mm, height 8.19 in / 208 mm, not including the mounting plate or metal clamp. Weight 4.769 kg / 10.51 lbs</td><td>Official Honeycomb Alpha product page</td></tr>
<tr><td>Thrustmaster TCA Sidestick Airbus Edition</td><td>Width 7.7 in / 195 mm, depth 7.7 in / 195 mm, height 8.9 in / 225 mm, weight 2.0 lb / 920 g</td><td>Official Thrustmaster product page</td></tr>
<tr><td>Honeycomb Charlie Rudder Pedals</td><td>Width 19.61 in / 498 mm, depth 17.99 in / 457 mm, height 8.25 in / 210 mm, weight 7.3 kg / 16.09 lbs</td><td>Official Honeycomb Charlie product page</td></tr>
</tbody>
</table></div>
<p>The official UK Logitech page also printed the throttle quadrant clamp as 9 cm high, 11 mm wide and 10.8 cm deep. The official US page on the same day printed that clamp as 3.54 in (9 cm) high, 4.33 in (11 cm) wide and 4.25 in (10.8 cm) long. Because the width unit disagrees, we do not use the 11 mm UK figure for planning, and we have not measured the clamp.</p>
<h2>How to use those figures on a real desk</h2>
<ul>
<li>Plan desk depth from the published yoke or sidestick length or depth, then leave extra for the clamp or mounting plate that official pages exclude or list separately.</li>
<li>Plan desk width from the yoke or stick plus any separate throttle (17.5 cm wide on the official Logitech throttle quadrant) plus a keyboard, not from a single invented desk-width number.</li>
<li>Plan floor space under the desk if you use pedals. The official Charlie footprint is 498 mm wide and 457 mm deep. Chair legs, a pedestal base or a storage drawer can block that area even when the desk surface itself is large enough.</li>
<li>Official Logitech UK copy describes clamp mounts that can sit on top of the desk or clamp to the front. Confirm the desk thickness yourself; we have not recorded an official maximum desk thickness for those clamps.</li>
</ul>
<h2>The computer is part of the room plan</h2>
<p>Official Microsoft Flight Simulator 2024 and X-Plane 12 requirements are tabulated on [[link:/flight/msfs-2024-vs-x-plane-12/|MSFS 2024 vs X-Plane 12]]. Those tables set the PC or console you need. They do not set the desk size. A machine can meet the official software list and still leave no room for a 46.4 cm yoke or for pedals under the desk.</p>
<p>Microsoft Flight Simulator 2024 official materials we read are for Windows 10 (and the official Xbox UK store also lists Xbox Series X|S and cloud play). X-Plane 12 official requirements include Windows 10 or 11, macOS 12 or newer, and Linux, with Ubuntu 24.04 listed as the recommended Linux distribution. Choose the simulator for the computer you actually have, then come back to this desk plan.</p>
<p>Control types are compared on [[link:/flight/yokes-vs-sticks-vs-hotas/|yokes, sticks and HOTAS]]. Pedals are covered on [[link:/flight/rudder-pedals/|rudder pedals]].</p>
"""
)

FLIGHT_CONTROLS = _page(
    "/flight/yokes-vs-sticks-vs-hotas/",
    "What is the difference between a flight sim yoke, a sidestick and a HOTAS?",
    "A yoke is a control wheel that moves for pitch and roll, such as the official Logitech Flight Yoke or Honeycomb Alpha. A sidestick or joystick is a short stick, such as the official Thrustmaster TCA Sidestick Airbus Edition, which that maker describes as a 1:1 scale replica inspired by the Airbus sidestick, with a built-in throttle and a lockable twist rudder. HOTAS is a separate stick plus a separate throttle (hands on throttle and stick). The official Next Level Racing support article for the Flight Simulator cockpit (NLR-S018) lists separate yoke, HOTAS and throttle plates, which is a useful way to see how makers group those layouts. We have not ranked the types, and we have not tested them.",
    "Flight sim yokes vs sticks vs HOTAS (UK)",
    "Yokes, sticks and HOTAS",
    FLIGHT,
    "Yokes, sidesticks and HOTAS compared from official Logitech, Honeycomb, Thrustmaster and NLR pages. No ranking.",
    [
        ("Can a sidestick replace rudder pedals?", "Only for some tasks, and only if the stick actually has a rudder axis. The official Thrustmaster TCA Sidestick page describes a lockable twist rudder in the handle. Dedicated pedals are a separate floor unit; see [[link:/flight/rudder-pedals/|rudder pedals]]."),
        ("Is the Logitech Flight Yoke a HOTAS?", "No. The official UK page describes a Flight Yoke System that includes a yoke and a throttle quadrant, which is a yoke-and-throttle layout rather than a fighter-style stick and throttle. We use HOTAS on this site only for a separate stick plus throttle."),
        ("Have you recorded Amazon UK prices for these controls?", "Not yet. Official store figures we did record on 30 Nov 2026 are quoted below, in the currency printed on those stores, and are not converted."),
    ],
    [
        ("/flight/rudder-pedals/", "Rudder pedals", "When a floor unit is listed, and when a twist axis is offered instead."),
        ("/flight/room-and-desk-setup/", "Room and desk setup", "Official sizes for a desk plan."),
        ("/flight/msfs-2024-vs-x-plane-12/", "MSFS 2024 vs X-Plane 12", "Official software requirements."),
    ],
    """<p class="lede">Home flight controls usually come as a yoke, a sidestick or joystick, or a separate stick and throttle (often called HOTAS). This page only uses official maker wording and sizes we read on 30 Nov 2026. It is not a ranking, and we have not tested the hardware.</p>
<div class="callout">Official sterling or dollar prices below are store snapshots for 30 Nov 2026, not live quotes and not Amazon UK cards. We do not convert US dollars to sterling. Maker marketing phrases and star ratings are omitted.</div>
<h2>Yoke</h2>
<p>A yoke is a control wheel. You push or pull for pitch and turn the wheel for roll. Two official examples we recorded:</p>
<ul>
<li>Logitech Flight Yoke System, official UK Logitech G page, read 30 Nov 2026: a yoke and a throttle quadrant as a set, five axes in total, 25 programmable buttons and switch positions, and desk clamps. Official UK dimensions: yoke 18.5 cm high, 31 cm wide, 46.4 cm long, 2094 g (1775 g without clamps). Included throttle quadrant 9 cm high, 17.5 cm wide, 17.5 cm long. The same page showed a sterling price of £99.99, with £119.99 also displayed and “£20.00 off” on that day. Structured data on the page listed those two figures as a low and high price, currency GBP, and InStock. The UK SKU printed in the page data was 945-000004.</li>
<li>Honeycomb Alpha Flight Controls, official Honeycomb page, read 30 Nov 2026: 180-degree yoke rotation, a switch panel, and listed compatibility with PC and Mac, plus X-Plane 11 and 12, Prepar3D and Microsoft Flight Simulator. Official size, not including the mounting plate or metal clamp: 10.75 in / 273 mm wide, 16.14 in / 410 mm deep, 8.19 in / 208 mm high, weight 4.769 kg / 10.51 lbs. The official price printed was $299.99, with a note that UK deliveries may take about 5 to 10 working days and that additional duties may be charged. That figure is US dollars as published, not a sterling Amazon snapshot.</li>
</ul>
<h2>Sidestick or joystick</h2>
<p>A sidestick is a short stick, often offset to one side like an airliner sidestick, rather than a control wheel. The official Thrustmaster TCA Sidestick Airbus Edition page, read 30 Nov 2026, describes it as a 1:1 scale replica inspired by the Airbus sidestick, officially in the Airbus TCA (Thrustmaster Civil Aviation) range, for PC. Official features we can repeat without marketing language: 17 action buttons, a modular head, a built-in throttle in the base with a thrust-reverser function, and a lockable twist rudder in the handle. The same page says you can set the sidestick for captain, co-pilot, or a central solo position. Official size: 7.7 in / 195 mm wide, 7.7 in / 195 mm deep, 8.9 in / 225 mm high, 2.0 lb / 920 g.</p>
<p>The official compatible-games list on that page, as we read it, named DCS, X-Plane 11 and 12, Microsoft Flight Simulator 2020, Star Citizen, Elite Dangerous and War Thunder, all on PC. It did not name Microsoft Flight Simulator 2024 on that list, so we do not add 2024 here. We did not record a dated UK sterling price from an official Thrustmaster UK checkout on 30 Nov 2026, so no sterling figure is shown for this sidestick.</p>
<h2>HOTAS (stick and throttle as separate units)</h2>
<p>HOTAS is a layout with a stick in one hand and a throttle in the other, usually as two units. A yoke-plus-quadrant set and a sidestick with a built-in throttle are related ideas, but they are not the same physical layout. The official Next Level Racing support article for the Flight Simulator cockpit (NLR-S018), read 30 Nov 2026, lists a flight plate, a yoke plate, a HOTAS plate and a rudder plate as separate items, and names example stick and throttle models for those plates. That is the sense in which this site uses HOTAS: a stick and a throttle that mount as separate controls.</p>
<p>We have not yet dated official prices or dimensions for a named HOTAS set on this site (for example a Warthog-style stick and throttle). Until we have those official figures, we do not invent a size or a price. If you already own a stick and a separate throttle, use the maker's own size sheet, then check the desk plan on [[link:/flight/room-and-desk-setup/|room and desk setup]].</p>
<h2>Side-by-side facts we have recorded</h2>
<div class="tbl"><table>
<thead><tr><th>Type</th><th>Official example</th><th>What the official page lists</th><th>Dated official store price, 30 Nov 2026</th></tr></thead>
<tbody>
<tr><td>Yoke and throttle set</td><td>Logitech Flight Yoke System</td><td>Five axes, included throttle quadrant, desk clamps, official UK size as above</td><td>£99.99 (official UK page also showed £119.99 and £20 off)</td></tr>
<tr><td>Yoke and switch panel</td><td>Honeycomb Alpha Flight Controls</td><td>180-degree rotation; PC and Mac; X-Plane 11 and 12, Prepar3D, Microsoft Flight Simulator</td><td>$299.99 as printed (not converted; duties may apply for UK delivery)</td></tr>
<tr><td>Sidestick with built-in throttle</td><td>Thrustmaster TCA Sidestick Airbus Edition</td><td>PC; 17 buttons; lockable twist rudder; official size as above</td><td>No dated official UK sterling price recorded on this site</td></tr>
<tr><td>Separate stick and throttle (HOTAS)</td><td>Named on the official NLR-S018 support article, not measured here</td><td>Official NLR article lists separate HOTAS and throttle plates and example models</td><td>No official price recorded on this site yet</td></tr>
</tbody>
</table></div>
<p>Software requirements for the two simulators we cover are on [[link:/flight/msfs-2024-vs-x-plane-12/|MSFS 2024 vs X-Plane 12]]. Floor pedals are on [[link:/flight/rudder-pedals/|rudder pedals]].</p>
"""
)

FLIGHT_PEDALS = _page(
    "/flight/rudder-pedals/",
    "Do you need dedicated rudder pedals for a home flight simulator?",
    "Only if you want a floor rudder and toe-brake unit, or if your chosen aircraft controls need one. Some sticks include a twist rudder instead: the official Thrustmaster TCA Sidestick Airbus Edition page describes a lockable twist rudder in the handle. For a dedicated floor unit, the official Honeycomb Charlie Rudder Pedals page, read 30 Nov 2026, lists 498 mm wide, 457 mm deep and 210 mm high, at $349.99 as printed, for PC and Mac, with Xbox only in addition to an Alpha XPC and Xbox Hub. We have not tested pedals, and we have not recorded an Amazon UK pedal snapshot.",
    "Flight sim rudder pedals for a UK home setup",
    "Rudder pedals",
    FLIGHT,
    "Official Honeycomb Charlie pedal size and platform notes, plus twist-rudder on the official Thrustmaster TCA Sidestick page.",
    [
        ("What software does Honeycomb list for the Charlie pedals?", "The official Charlie page, read 30 Nov 2026, listed X-Plane 11, Prepar3D and Microsoft Flight Simulator. It did not name X-Plane 12 on that page, so we do not add it here."),
        ("Will Charlie pedals work on an Xbox on their own?", "Not according to the official page we read, which said Xbox is supported only in addition to an Alpha XPC and Xbox Hub."),
        ("Can twist rudder on a stick replace pedals?", "It can cover yaw on sticks that include that axis. The official TCA Sidestick page describes a lockable twist rudder. It is not the same as a floor unit with separate toe brakes. We have not compared them in use."),
    ],
    [
        ("/flight/yokes-vs-sticks-vs-hotas/", "Yokes, sticks and HOTAS", "Where a twist rudder sits on a sidestick."),
        ("/flight/room-and-desk-setup/", "Room and desk setup", "Floor space under the desk for a pedal unit."),
        ("/flight/cockpit-rig-footprint/", "Cockpit-rig footprint", "Official NLR rudder-plate notes."),
    ],
    """<p class="lede">Rudder pedals are a floor unit for yaw and, on many models, toe brakes. Some joysticks also offer a twist axis so you can yaw without a floor unit. This page quotes official pages we read on 30 Nov 2026. It is not a test, and it is not advice on how to fly.</p>
<div class="callout">The official Honeycomb Charlie price below is US dollars as printed, not a sterling Amazon snapshot. The same official page said UK deliveries may take about 5 to 10 working days and that additional duties may be charged. We have not converted the figure.</div>
<h2>Dedicated floor pedals (official Honeycomb Charlie)</h2>
<p>The official Honeycomb Charlie Rudder Pedals page, read 30 Nov 2026, listed:</p>
<ul>
<li>Dimensions: width 19.61 in / 498 mm, depth 17.99 in / 457 mm, height 8.25 in / 210 mm.</li>
<li>Weight: 7.3 kg / 16.09 lbs.</li>
<li>System compatibility: PC, Mac, and Xbox only in addition to an Alpha XPC and Xbox Hub.</li>
<li>Software compatibility, as printed: X-Plane 11, Prepar3D and Microsoft Flight Simulator. X-Plane 12 was not named on that page.</li>
<li>Connectivity: USB-C to USB-A, cable included.</li>
<li>Construction notes we can repeat without marketing language: aluminium construction, Hall-effect sensors, adjustable tension, metal pedals with a foot brake and adjustable angle, rubber grip pads for smooth floors, and reversible carpet spikes.</li>
<li>Official price printed: $349.99.</li>
</ul>
<p>Those 498 x 457 mm figures are the official product size, not a cleared floor plan. Chair bases, desk pedestals and storage boxes can still block the unit. The desk guide is [[link:/flight/room-and-desk-setup/|room and desk setup]].</p>
<h2>Twist rudder on a sidestick</h2>
<p>The official Thrustmaster TCA Sidestick Airbus Edition page, read 30 Nov 2026, describes a rudder function used by rotating the handle, with a locking system. Official size for that sidestick is 195 x 195 x 225 mm. That twist axis lives on the stick, so it does not use the 498 x 457 mm floor footprint of the Charlie unit. Whether it is enough for the aircraft you fly is a personal choice; we do not publish a rule.</p>
<h2>Pedals on a dedicated cockpit frame</h2>
<p>The official Next Level Racing support article for the Flight Simulator cockpit (NLR-S018), read 30 Nov 2026, lists a rudder plate and names example pedal models, including Thrustmaster TPR (with TPR adaptors), Thrustmaster T-Flight rudders, MFG Crosswinds, Logitech G Pro rudder pedals and Virtual Fly Ruddo+. That is a compatibility list from the frame maker, not a test by us, and not a price list. We have not recorded official dimensions for those other pedal models on this site yet, so they are named only as they appear on that official article.</p>
<p>The same official article lists the cockpit itself at 153 cm long, 99 cm wide and 122 cm high. See [[link:/flight/cockpit-rig-footprint/|cockpit-rig footprint]].</p>
<p>We have not recorded official dimensions or a dated UK price for Logitech flight rudder pedals: the official UK Logitech G rudder page we fetched on 30 Nov 2026 did not expose a structured size sheet or a clear product price in the page data we parsed, so we do not invent either figure.</p>
"""
)

FLIGHT_SOFT = _page(
    "/flight/msfs-2024-vs-x-plane-12/",
    "How do official Microsoft Flight Simulator 2024 and X-Plane 12 requirements and prices compare?",
    "They are different products on different official stores. Microsoft Flight Simulator 2024 official FAQ requirements, still shown when we read that page on 30 Nov 2026, start at Windows 10 with DirectX 12, 16 GB RAM, 50 GB storage, and a Radeon RX 5700 or GeForce GTX 970. The official Xbox UK store the same day listed the Standard Edition at £69.99, with a sale price of £48.99 and a £21 saving ending in two days as printed that day, for PC, Xbox Series X|S and Xbox Cloud Gaming. X-Plane 12 official requirements, read the same day, start at 8 GB RAM, 25 GB disk space, a Vulkan 1.3 graphics card with at least 2 GB of memory, and Windows, macOS or Linux. The official Laminar digital download was $59.99, quoted in US dollars as published and not converted. We have not tested either simulator.",
    "MSFS 2024 vs X-Plane 12 official requirements",
    "MSFS 2024 vs X-Plane 12",
    FLIGHT,
    "Official MSFS 2024 and X-Plane 12 system requirements and official store prices recorded on 30 Nov 2026.",
    [
        ("Does Microsoft Flight Simulator 2024 run on a Mac?", "The official FAQ and Xbox UK store pages we read list Windows, Xbox Series X|S and cloud play. They do not list macOS. X-Plane 12 official requirements do include macOS 12 (Monterey) or newer."),
        ("Is the Microsoft Flight Simulator 2024 sale price a lasting figure?", "No. The official Xbox UK store, read 30 Nov 2026, showed £48.99 against a £69.99 figure, with a stated saving of £21 ending in two days as printed that day. Confirm the live store price before you buy."),
        ("Have you converted the X-Plane 12 price to sterling?", "No. The official Laminar Research digital download page printed $59.99. We quote that US dollar figure as published."),
    ],
    [
        ("/flight/start-here/", "Flight: start here", "Where this comparison sits in the reading order."),
        ("/flight/room-and-desk-setup/", "Room and desk setup", "The computer is part of the desk plan."),
        ("/flight/yokes-vs-sticks-vs-hotas/", "Yokes, sticks and HOTAS", "Official control pages, including listed simulator names."),
    ],
    """<p class="lede">This comparison uses only official requirement tables and official store prices we read on 30 Nov 2026. It is not a performance test, and it is not a suggestion to buy one simulator over the other.</p>
<div class="callout">Sale prices can end quickly. US dollar figures are not converted to sterling. Where an official table contains a typo, we quote it as printed. We do not copy star ratings or review quotes.</div>
<h2>Official store prices, read 30 Nov 2026</h2>
<div class="tbl"><table>
<thead><tr><th>Simulator</th><th>Official store and edition</th><th>Price as printed</th><th>Platforms listed on that page</th></tr></thead>
<tbody>
<tr><td>Microsoft Flight Simulator 2024</td><td>Official Xbox UK store, Standard Edition</td><td>£69.99 listed, £48.99 sale, save £21, sale ending in two days as printed that day</td><td>PC, Xbox Series X|S, Xbox Cloud Gaming</td></tr>
<tr><td>X-Plane 12</td><td>Official Laminar Research digital download</td><td>$59.99, US dollars as published, not converted</td><td>Windows, Mac with native ARM support, and Linux, as listed on that product page</td></tr>
</tbody>
</table></div>
<p>The official Xbox UK page also said the title is cloud-playable with named Xbox Game Pass plans shown on that page, and that a game purchase is required to stream with the Essential plan. We do not repeat the other official plan names here. In-game purchases and a PEGI 3 rating were also shown on that store page. The Standard Edition description on the same page said it includes over 65 aircraft and 150 handcrafted airports. We have not counted those ourselves.</p>
<p>The official X-Plane 12 digital download page, read the same day, listed global scenery, 19 included aircraft, access without a time limit, and free internet updates for all 12.xx versions. The same page said the purchase is for use in your own home and pointed readers to X-Plane for professional use for commercial use. We quote only the $59.99 home digital download we actually opened. A free official demo is offered from Laminar Research; we have not timed or scored it.</p>
<p>The official Microsoft Flight Simulator 2024 FAQ (page date 12 June 2023, still shown when we read it on 30 Nov 2026) said 2024 is a standalone simulator, not a paid update to the 2020 release, and that it launched on 19 November 2024 for Windows PC, Xbox Series X|S and Xbox Cloud Gaming.</p>
<h2>Official system requirements, read 30 Nov 2026</h2>
<div class="tbl"><table>
<thead><tr><th>Item</th><th>Microsoft Flight Simulator 2024 official FAQ</th><th>X-Plane 12 official system requirements</th></tr></thead>
<tbody>
<tr><td>Operating system</td><td>Windows 10 with the latest update, all three columns. DirectX 12</td><td>Windows 10 or 11, 64-bit; macOS 12.00 (Monterey) or newer; Linux, with Ubuntu 24.04 listed as the recommended LTS. Official testing is described as Ubuntu Linux LTS only</td></tr>
<tr><td>Minimum CPU</td><td>AMD Ryzen 2600X or Intel Core i7-6800K, as printed</td><td>Intel Core i3, i5, i7 or i9 with four or more cores, or AMD Ryzen 3, 5, 7 or 9. The page says people with other CPUs should try the demo first</td></tr>
<tr><td>Minimum memory</td><td>16 GB RAM; 4 GB GPU memory</td><td>8 GB RAM; a Vulkan 1.3-capable NVIDIA, AMD or Intel graphics card with at least 2 GB of memory</td></tr>
<tr><td>Minimum graphics, as printed</td><td>Radeon RX 5700 or GeForce GTX 970</td><td>Supported lists on the same page include NVIDIA 900-series desktop or newer (with named mobile 900M cards), AMD Radeon RX 500 or newer, Intel Arc only (X-Plane 12.3.0 or newer), and Apple Silicon</td></tr>
<tr><td>Minimum storage</td><td>50 GB, all three official columns</td><td>25 GB disk space</td></tr>
<tr><td>Recommended CPU, as printed</td><td>AMD Ryzen 7 2700X or Intel Core i7-10700K</td><td>Intel Core i5-12600K or Ryzen 5 3500 or better, or Apple Silicon</td></tr>
<tr><td>Recommended memory and graphics, as printed</td><td>32 GB RAM; 8 GB GPU memory; Radeon RX 5700 XT or GeForce RTX 2080</td><td>16-24 GB RAM or more; a DirectX 12-capable NVIDIA or AMD card with at least 8 GB of memory (GeForce RTX 3070 or better, or similar from AMD, or Intel Arc B580)</td></tr>
<tr><td>Official third (highest) FAQ column</td><td>CPU printed as AMD Ryzen 9 7900X or Intel it-14700K (wording as on that page); GPU Radeon RX 7900 XT or GeForce RTX 4080; 12 GB GPU memory; 64 GB RAM; 50 GB storage</td><td>No third column on the official X-Plane 12 requirements page we read</td></tr>
</tbody>
</table></div>
<p>The official Microsoft FAQ also said 2024 uses cloud streaming so that only needed textures, meshes and map data are downloaded, and that this is intended to keep the client smaller. We have not measured download sizes or load times.</p>
<p>X-Plane 12 official notes we also recorded: if a system is borderline, try the official demo first; the full version is described as performing the same as the demo. For Linux, the official page requires the proprietary NVIDIA driver, and Mesa 22.0 or newer for AMD.</p>
<h2>What this comparison does not include</h2>
<ul>
<li>Frame-rate tests, graphics-quality scores or any figure we did not read on an official page.</li>
<li>Converted sterling prices for X-Plane 12.</li>
<li>Official prices for Microsoft editions above Standard. The Xbox UK store also listed further editions; we quote only the Standard Edition prices we recorded.</li>
<li>Add-on scenery or aircraft prices, beyond the official included-content notes above.</li>
</ul>
<p>Desk and floor space are covered on [[link:/flight/room-and-desk-setup/|room and desk setup]] and [[link:/flight/cockpit-rig-footprint/|cockpit-rig footprint]]. Control types are on [[link:/flight/yokes-vs-sticks-vs-hotas/|yokes, sticks and HOTAS]].</p>
"""
)

FLIGHT_FOOT = _page(
    "/flight/cockpit-rig-footprint/",
    "How much floor space does a home flight cockpit use?",
    "For a dedicated frame, the official Next Level Racing support article for the Flight Simulator cockpit, part NLR-S018, read 30 Nov 2026, lists product dimensions of 153 cm long, 99 cm wide and 122 cm high (60.2 x 39 x 48 in), a product weight of 49.5 kg, a supported user height of 120 to 210 cm (4 ft to 6 ft 9 in) and a supported maximum weight of 150 kg. That figure is the published product size, not a room plan, and it does not include a separate monitor stand. A desk layout instead uses the official control sizes on the room and desk setup page. We have not measured a cockpit ourselves.",
    "Home flight cockpit rig footprint (official sizes)",
    "Cockpit-rig footprint",
    FLIGHT,
    "Official NLR-S018 cockpit floor size and limits, plus a desk layout using official control dimensions.",
    [
        ("Does the 153 x 99 cm figure include a monitor stand?", "Not as published. The official NLR-S018 article lists the cockpit product dimensions separately, and names freestanding monitor stands as other items in the same ecosystem. We have not added a stand size to the footprint."),
        ("Can the same official cockpit take a yoke or a HOTAS?", "The official support article describes more than one layout and lists a yoke plate, a flight plate, a HOTAS plate and a rudder plate, with named example controls. That is the maker's list, not a test by us."),
        ("What if you do not want a dedicated frame?", "Use a desk and the official control sizes on [[link:/flight/room-and-desk-setup/|room and desk setup]]. The Logitech official UK page describes desk clamps for its yoke and throttle quadrant."),
    ],
    [
        ("/flight/room-and-desk-setup/", "Room and desk setup", "Official control sizes for a desk instead of a frame."),
        ("/flight/rudder-pedals/", "Rudder pedals", "Official Charlie floor size and NLR plate notes."),
        ("/flight/start-here/", "Flight: start here", "The reading order for this section."),
    ],
    """<p class="lede">A dedicated flight cockpit has a published floor size. A desk setup does not, beyond the official size of each control. This page uses the official Next Level Racing support article for part NLR-S018, read 30 Nov 2026, and the official control sizes already cited in this section. The diagram is illustrative and not to scale.</p>
[[svg:flight-desk]]
<div class="callout">Official product dimensions are the size of the cockpit as published, not a complete room plan. Leave extra space to walk around the frame, to recline the seat, and for any monitor stand you add. We have not recorded official packed dimensions as a useable floor plan, only as the box size printed on the same article.</div>
<h2>Official Next Level Racing Flight Simulator (NLR-S018)</h2>
<p>The official support article, read 30 Nov 2026, listed these figures for the standard Flight Simulator cockpit, part NLR-S018:</p>
<div class="tbl"><table>
<thead><tr><th>Item</th><th>Official figure, as printed</th></tr></thead>
<tbody>
<tr><td>Product dimensions</td><td>153 cm long x 99 cm wide x 122 cm high, also printed as 60.2 x 39 x 48 in</td></tr>
<tr><td>Product weight</td><td>49.5 kg / 109.1 lbs</td></tr>
<tr><td>Box dimensions (packed)</td><td>100 cm long x 54 cm wide x 48 cm high (39.4 x 21.3 x 18.9 in)</td></tr>
<tr><td>Boxed weight</td><td>56.3 kg / 124.1 lbs</td></tr>
<tr><td>Supported user height</td><td>120 to 210 cm, also printed as 4 ft to 6 ft 9 in</td></tr>
<tr><td>Supported maximum weight</td><td>150 kg / 330 lbs</td></tr>
</tbody>
</table></div>
<p>The same official article said Boeing-branded military and commercial editions exist as separate variants. We have not opened those variant pages for a different size, so we do not quote a second footprint. A later Microsoft Flight Simulator-branded edition is also sold under a different part number; we have not used that edition's figures for the NLR-S018 row above.</p>
<h2>What the official article says about controls</h2>
<p>The official NLR-S018 article describes height and distance adjustments for the cockpit. We have not added millimetre adjustment figures from other editions, because we did not record those numbers on the NLR-S018 article itself. It lists a yoke plate, a flight plate, a HOTAS plate and a rudder plate, and names example hardware from Thrustmaster, Moza, Logitech, Honeycomb, Virtual Fly and others. We treat that as a maker compatibility list, not as a test, and not as a price list.</p>
<p>Named rudder examples on that official article include Thrustmaster TPR (with TPR adaptors), Thrustmaster T-Flight rudders, MFG Crosswinds, Logitech G Pro rudder pedals and Virtual Fly Ruddo+. Named yoke-plate examples include Virtual Fly Yoko, Honeycomb Alpha, Logitech G Pro, and Turtle Beach Velocity One with an adaptor. If a control you own is not on that list, check with the frame maker; we do not add unofficial pairings.</p>
<h2>Desk-mount alternative</h2>
<p>If you clamp controls to a desk, the official published sizes to plan from are on [[link:/flight/room-and-desk-setup/|room and desk setup]]. In short, from official pages read on 30 Nov 2026:</p>
<ul>
<li>Logitech Flight Yoke 31 cm wide and 46.4 cm long, plus a separate official clamp size, and an included throttle quadrant 17.5 cm wide.</li>
<li>Honeycomb Alpha 273 mm wide and 410 mm deep, not including the mounting plate or metal clamp.</li>
<li>Thrustmaster TCA Sidestick 195 x 195 mm on the desk, 225 mm high.</li>
<li>Honeycomb Charlie pedals 498 mm wide and 457 mm deep on the floor under the desk.</li>
</ul>
<p>Those figures still do not include a monitor, keyboard or chair travel. Software requirements remain the official tables on [[link:/flight/msfs-2024-vs-x-plane-12/|MSFS 2024 vs X-Plane 12]].</p>
"""
)

PUTTING_COMPARED = _page(
    "/golf/putting-mats-compared/",
    "How do the UK putting mats already listed on this site compare?",
    "On 30 Nov 2026 we recorded three Amazon UK putting mats: the SKLZ Accelerator Pro at £44.99, official size 9 ft by 16.25 in with alignment guides at 3, 5 and 7 ft and a ball return; the Me and My Golf Breaking Ball mat at £49.99, listed at 11 ft; and the Wellputt mat at £104.30, listed at 4 m / 13 ft and 400 x 50 cm. Those are dated snapshots, not a ranking, and we have not tested roll or bounce. Official sizes are also collected on the putting green sizes page; this page puts the dated prices and listing notes side by side.",
    "Putting mats compared (UK dated prices)",
    "Putting mats compared",
    GOLF,
    "Three UK putting mats compared: official SKLZ 9 ft, listed 11 ft and 4 m sizes, with Amazon UK prices dated 30 Nov 2026.",
    [
        ("Which mat is the longest?", "The Wellputt listing we recorded is 4 m / 13 ft, which is longer than the official SKLZ 9 ft and the listed Me and My Golf 11 ft. Length is not a quality score. We have not tested the surfaces."),
        ("Why do you use the official SKLZ size instead of the Amazon size fields?", "The official SKLZ product page for the Accelerator Pro (model ACP2-001) lists 9 feet by 16.25 inches. Amazon size fields on the same listing conflicted, so we quote the official page for dimensions."),
        ("Have the prices changed since 30 Nov 2026?", "They may have. Each price is a snapshot from that date unless a later check is shown on the card or in the table caption. Confirm the live Amazon UK listing before you buy."),
    ],
    [
        ("/golf/putting-green-sizes/", "Putting green sizes", "Official 9 ft, 11 ft and 4 m lengths in more detail."),
        ("/golf/putting-at-home/", "Putting at home", "How simulators handle putting, plus the same three mats."),
        ("/golf/putting-practice-drills/", "Putting practice drills", "Generic home practice ideas, not coaching."),
    ],
    """<p class="lede">This is a side-by-side of the three putting mats we have already checked on Amazon UK. Official or listed sizes are unchanged from the [[link:/golf/putting-green-sizes/|putting green sizes]] guide. This page adds a dated comparison table and the listing notes that sit around those sizes. It is not a ranking, and we have not rolled a ball on any of the mats.</p>
<div class="callout">Prices and availability below were recorded on 30 Nov 2026 unless a later date is shown on the product card. They are snapshots, not live quotes. We do not invent a stimpmeter reading of our own. Where a listing mentions a roll figure, that is the maker's or seller's wording, not a measurement by us.</div>
<h2>Dated comparison, Amazon UK</h2>
<div class="tbl"><table>
<thead><tr><th>Mat</th><th>Size we quote</th><th>What the official page or listing said</th><th>Availability when checked</th><th>Dated price</th></tr></thead>
<tbody>
<tr><td>[[buy:sklz-accelerator-pro|SKLZ Accelerator Pro]]</td><td>Official SKLZ page: 9 ft x 16.25 in, model ACP2-001</td><td>Official alignment guides at 3, 5 and 7 ft, and a ball return. The Amazon UK listing notes this is an international product sold from abroad, which may differ from a local version, including labelling or instructions. Amazon size fields on the listing conflicted, so the dimensions we quote are from the official page</td><td>In stock, 30 Nov 2026</td><td>[[price:sklz-accelerator-pro]]</td></tr>
<tr><td>[[buy:me-and-my-golf-breaking-ball|Me and My Golf Breaking Ball]]</td><td>Listed as around 11 ft x 2.2 ft on the sources already cited on this site</td><td>The listing describes the roll as around 11 on a stimpmeter, and says hard surfaces roll faster than soft surfaces such as carpet. That is the listing text, not a figure we measured</td><td>Only 2 left in stock, 30 Nov 2026</td><td>[[price:me-and-my-golf-breaking-ball]]</td></tr>
<tr><td>[[buy:wellputt-4m|Wellputt 4 m / 13 ft]]</td><td>Amazon UK listing: 4 m / 13 ft, 400 cm x 50 cm</td><td>A longer, narrower listed size than the other two mats in this table. We have not recorded an official Wellputt stimpmeter figure on this site</td><td>In stock, 30 Nov 2026</td><td>[[price:wellputt-4m]]</td></tr>
</tbody>
</table></div>
[[p:sklz-accelerator-pro]]
[[p:me-and-my-golf-breaking-ball]]
[[p:wellputt-4m]]
<h2>How this page relates to the other putting guides</h2>
<ul>
<li>[[link:/golf/putting-green-sizes/|Putting green sizes]] is the place for the official and listed lengths in more detail, including how we chose the official SKLZ figures over conflicting Amazon size fields.</li>
<li>[[link:/golf/putting-at-home/|Putting at home]] covers how some launch monitors and software handle putting, including official Square and SkyTrak notes, and then points to these mats.</li>
<li>[[link:/golf/putting-practice-drills/|Putting practice drills]] suggests generic ways to use the printed lines and official SKLZ 3, 5 and 7 ft marks, without coaching claims.</li>
</ul>
<p>We have not tested putting accuracy on any launch monitor or mat. If you also need a hitting mat for full swings, use [[link:/golf/golf-mats-compared/|hitting mats compared]], which is a different product type.</p>
"""
)

PUTTING_DRILLS = _page(
    "/golf/putting-practice-drills/",
    "What putting practice can you do on a home putting mat without coaching claims?",
    "You can use the markings the maker already printed. The official SKLZ Accelerator Pro page lists alignment guides at 3, 5 and 7 ft, which you can treat as distance markers. On a longer listed mat, such as the Me and My Golf 11 ft mat or the Wellputt 4 m mat, you can roll putts from the far end toward the hole or a marked point. A straight roll along a printed line, and a narrow gap made with two tees or coins, are common home layouts. This is not coaching, not a lesson plan, and not a claim that practice on a mat will change your score. We have not tested these layouts.",
    "Putting practice drills for a UK home mat (no coaching claims)",
    "Putting practice drills",
    GOLF,
    "Generic home putting-mat practice ideas that use official SKLZ 3, 5 and 7 ft marks and listed 11 ft or 4 m lengths. Not coaching, not a handicap claim, and not a test.",
    [
        ("Are these official SKLZ drills?", "No. The official SKLZ page lists alignment guides at 3, 5 and 7 ft and a ball return. The practice ideas on this page use those printed marks as they are; they are not an official lesson plan, and they are not coaching from us."),
        ("Will these drills improve your putting?", "We do not say that. We have not tested the mats or these layouts, and we do not predict scores or handicap change."),
        ("Can you use these ideas on a golf simulator?", "Only as far as the simulator actually reads a putt. Official Square and SkyTrak putting notes are on the putting at home page. If the software finishes the hole for you, a floor mat is a separate practice surface."),
    ],
    [
        ("/golf/putting-mats-compared/", "Putting mats compared", "Dated prices and official or listed sizes for the three mats."),
        ("/golf/putting-green-sizes/", "Putting green sizes", "Official 9 ft, 11 ft and 4 m lengths."),
        ("/golf/putting-at-home/", "Putting at home", "How some simulators handle putting."),
    ],
    """<p class="lede">These are simple ways to use a putting mat you already have at home. They use official or listed marks on the mats we have already recorded. They are not coaching, not a lesson plan, and not a claim that time on a mat will change how you putt on a course.</p>
<div class="callout">We have not tested these layouts, and we do not predict improvement, feel or score. If a maker prints a line or a distance mark, we treat that mark as a labelled position, not as a target we designed. Stop if anything feels uncomfortable, and do not treat this page as medical or coaching advice.</div>
<h2>Use the marks the maker already printed</h2>
<p>The official SKLZ Accelerator Pro page (model ACP2-001) lists alignment guides at 3, 5 and 7 ft on a 9 ft by 16.25 in mat, plus a ball return. One straightforward home use is to roll a putt from each printed mark toward the hole, then to do the same in the other direction if the mat allows it. That uses the official distances as labelled positions. It is not an official SKLZ drill sheet, and it is not a method we have tested.</p>
<p>On a longer listed mat, you can do the same idea from the far end. The Me and My Golf Breaking Ball listing we recorded is around 11 ft. The Wellputt listing we recorded is 4 m / 13 ft (400 x 50 cm). A longer listed surface simply gives you more labelled length to roll along. Dated prices and listing notes are on [[link:/golf/putting-mats-compared/|putting mats compared]].</p>
<h2>Generic layouts people use at home</h2>
<ul>
<li>Straight roll along a printed line. If the mat has a centre line, roll the ball along that line and watch whether it stays on the print. This is an observation layout, not a verdict on your stroke.</li>
<li>Distance to a mark. From a chosen official or listed mark, try to stop the ball at the hole, or at a coin placed short of the hole. The point is to use a fixed length, not to chase a score we invented.</li>
<li>A narrow gap. Two tees, coins or alignment sticks can form a short gate just wider than the ball, in front of the hole or a mark. This is a common home layout. We do not claim it will change your stroke.</li>
<li>Ball return as a convenience, not as a drill. The official SKLZ page lists a ball return. That saves you walking up the mat. It is not a training feature we have scored.</li>
</ul>
<h2>What we do not add</h2>
<ul>
<li>We do not publish a grip, stance or stroke model.</li>
<li>We do not publish a “correct” number of repetitions.</li>
<li>We do not treat a listing’s stimpmeter wording as a figure we measured. The Me and My Golf listing described a roll of around 11 on a stimpmeter, and said hard surfaces roll faster than soft surfaces such as carpet. That remains listing text only.</li>
<li>We do not say that mat practice matches a real green, a particular course, or a simulator reading.</li>
</ul>
<p>If your launch monitor or software also reads putts, official Square and SkyTrak notes are on [[link:/golf/putting-at-home/|putting at home]]. For the official and listed lengths themselves, use [[link:/golf/putting-green-sizes/|putting green sizes]].</p>
"""
)

CHANGELOG = _page(
    "/updated/",
    "Where does this site record what was updated, and when prices were last checked?",
    "This changelog lists dated site updates. Hardware prices are Amazon UK snapshots. The site-wide hardware check is 24 Nov 2026, unless a product card or table caption shows a later date such as 30 Nov 2026. Official software and maker-store prices keep the date we read the official page. Tables that contain a dated sterling price now also show a last-checked caption. This page is a record of what we changed, not a live price feed.",
    "What we updated on this site",
    "Updates",
    [("About", "/about/")],
    "A dated changelog for this UK home simulator site, including when Amazon UK prices and official software figures were last checked, and what was added in each build.",
    [
        ("Is the date on this page the same as every product price?", "No. The site-wide hardware check is 24 Nov 2026. Some cards and tables were checked again later, including 30 Nov 2026. Each product card and each priced table caption shows the date that applies to those figures."),
        ("Does an update mean you re-tested the product?", "No. We do not test products hands-on. An update may add a guide, correct a cited official figure, or refresh a snapshot after a public Amazon UK page was fetched."),
        ("Does this page record when the site was opened to search engines?", "Yes. The site was renamed Home Sim Pro and prepared for launch on homesimpro.co.uk on 28 Dec 2026, and that change is recorded below."),
    ],
    [
        ("/about/", "About", "How we research and how dates on prices work."),
        ("/affiliate-disclosure/", "Affiliate disclosure", "How Amazon links are marked."),
        ("/sitemap/", "Sitemap", "Every page, grouped by section."),
    ],
    """<p class="lede">This page is the dated record of what changed on [[SITE_NAME]]. Prices on product cards and in tables are still snapshots. Confirm the live listing or official store before you buy.</p>
<div class="callout">The site-wide Amazon UK hardware check is [[checked]]. Where a later snapshot exists, the product card and the table caption show that later date. Official software prices, such as GSPro or Microsoft Flight Simulator 2024, keep the date we read the official page. We do not invent tests, scores or undated prices.</div>
<h2>How to read dates on this site</h2>
<ul>
<li>Product cards show the Amazon UK price and the date we checked that listing.</li>
<li>Tables that include a dated sterling price have a visible last-checked caption, and some comparison tables also have a date column.</li>
<li>Official maker or platform store prices (for example X-Plane 12 in US dollars, or Microsoft Flight Simulator 2024 on the Xbox UK store) are labelled with the official source and the day we read it.</li>
<li>The footer and this changelog also show the site updated date from the site configuration.</li>
</ul>
<h2>28 Dec 2026</h2>
<ul>
<li>Renamed the site from Home Sim Hub to Home Sim Pro and moved it to homesimpro.co.uk, keeping the Precision Dial logo. The site is now open to search engines and AI search crawlers. Research wording is unchanged: we still do not claim hands-on testing, and Amazon UK links still carry no affiliate tag.</li>
<li>Added a golf bay calculator and a budget build configurator, and grouped llms.txt by section for AI search.</li>
</ul>
<h2>30 Nov 2026</h2>
<ul>
<li>Added a first home flight simulator section: start here, room and desk setup, yokes versus sticks versus HOTAS, rudder pedals, official Microsoft Flight Simulator 2024 versus X-Plane 12 requirements and store prices, and a cockpit-rig footprint guide. Flight pages stay noindex with the rest of the preview. No Amazon UK flight-control snapshots were added in this batch.</li>
<li>Added a putting mats compared page and a putting practice drills page, next to the existing putting at home and putting green sizes guides. Drill wording is generic and is not coaching.</li>
<li>Added this changelog, and a last-checked caption on tables that contain a dated sterling price.</li>
<li>Re-checked public Amazon UK product pages with the site's price script. Successful, verified fetches were applied; failed fetches and unreliable widget prices were left unchanged. A detailed price log is kept with the project archive.</li>
<li>Earlier on the same day, overnight builds added software and projector hubs, start-here pillars for golf and racing, illustrative bay diagrams, a dated budget builder, seasonal guides, accessory hubs, and earlier comparison and brand pages. The preview remains hidden from search engines, and no domain was bought.</li>
</ul>
<h2>24 Nov 2026</h2>
<ul>
<li>Site-wide Amazon UK hardware check used as the default date on cards that have not had a later successful fetch.</li>
<li>Published date for the preview site, still hosted as a noindex GitHub Pages build.</li>
</ul>
<p>Every current page is listed on the [[link:/sitemap/|HTML sitemap]]. The reading orders are [[link:/golf/start-here/|home golf: start here]], [[link:/racing/start-here/|sim racing: start here]] and [[link:/flight/start-here/|home flight sim: start here]].</p>
"""
)

ROUND11_PAGES = [
    FLIGHT_HUB, FLIGHT_START, FLIGHT_DESK, FLIGHT_CONTROLS, FLIGHT_PEDALS,
    FLIGHT_SOFT, FLIGHT_FOOT, PUTTING_COMPARED, PUTTING_DRILLS, CHANGELOG,
]


def apply_round11(pages):
    """Add cross-links on existing hubs without creating duplicate pages."""
    by = {p["path"]: p for p in pages}

    home = by.get("/")
    if home:
        needle = (
            '<a class="card tile" href="[[BP]]/racing/start-here/"><div><h3>Sim racing: start here</h3>'
            "<p>A reading order from platform and room size to wheels, pedals and dated budgets.</p>"
            '</div><span class="tile-cta">Start with racing &rarr;</span></a>'
        )
        insert = needle + (
            '\n<a class="card tile" href="[[BP]]/flight/start-here/"><div><h3>Home flight sim: start here</h3>'
            "<p>A reading order from desk or cockpit space to yokes, pedals and official simulator requirements.</p>"
            '</div><span class="tile-cta">Start with flight &rarr;</span></a>'
        )
        if needle in home["body"] and "/flight/start-here/" not in home["body"]:
            home["body"] = home["body"].replace(needle, insert, 1)
        race_row = (
            "<tr><td><strong>Home sim racing rig</strong></td><td>~136 x 54 cm (folding) to 170 x 60 cm (cockpit)</td>"
            "<td>Logitech, Thrustmaster, Fanatec or MOZA + Playseat / NLR</td>"
            "<td>[[link:/racing/start-here/|Racing: start here]] &middot; [[link:/compare/sim-racing-brands/|Compare racing brands]]</td></tr>"
        )
        flight_row = (
            "<tr><td><strong>Home flight simulator</strong></td>"
            "<td>Desk clamps, or official NLR-S018 frame 153 x 99 cm</td>"
            "<td>Yoke, sidestick or HOTAS, plus official MSFS 2024 or X-Plane 12 requirements</td>"
            "<td>[[link:/flight/start-here/|Flight: start here]] &middot; [[link:/flight/msfs-2024-vs-x-plane-12/|MSFS 2024 vs X-Plane 12]]</td></tr>"
        )
        if race_row in home["body"] and "Home flight simulator" not in home["body"]:
            home["body"] = home["body"].replace(race_row, race_row + "\n" + flight_row, 1)
        q = "Start with [[link:/golf/start-here/|home golf: start here]] or [[link:/racing/start-here/|sim racing: start here]]."
        q2 = (
            "Start with [[link:/golf/start-here/|home golf: start here]], "
            "[[link:/racing/start-here/|sim racing: start here]] or "
            "[[link:/flight/start-here/|home flight sim: start here]]."
        )
        if "faq" in home:
            home["faq"] = [(fq, fa.replace(q, q2) if q in fa else fa) for fq, fa in home["faq"]]
        home["body"] = home["body"].replace(q, q2)

    golf_start = by.get("/golf/start-here/")
    if golf_start:
        needle = (
            "<li>[[link:/golf/putting-green-sizes/|Putting green sizes]] — Official 9 ft, 11 ft and 4 m lengths.</li>"
        )
        extra = needle + (
            "\n<li>[[link:/golf/putting-mats-compared/|Putting mats compared]] — Dated Amazon UK prices for the same three mats.</li>"
            "\n<li>[[link:/golf/putting-practice-drills/|Putting practice drills]] — Generic home layouts, not coaching.</li>"
        )
        if needle in golf_start["body"] and "/golf/putting-mats-compared/" not in golf_start["body"]:
            golf_start["body"] = golf_start["body"].replace(needle, extra, 1)
        close = "<p>If you would rather start with a racing rig, use [[link:/racing/start-here/|sim racing: start here]].</p>"
        close2 = (
            "<p>If you would rather start with a racing rig or a flight deck, use "
            "[[link:/racing/start-here/|sim racing: start here]] or "
            "[[link:/flight/start-here/|home flight sim: start here]].</p>"
        )
        if close in golf_start["body"]:
            golf_start["body"] = golf_start["body"].replace(close, close2, 1)

    race_start = by.get("/racing/start-here/")
    if race_start:
        close = "<p>If you would rather start with a golf bay, use [[link:/golf/start-here/|home golf: start here]].</p>"
        close2 = (
            "<p>If you would rather start with a golf bay or a flight deck, use "
            "[[link:/golf/start-here/|home golf: start here]] or "
            "[[link:/flight/start-here/|home flight sim: start here]].</p>"
        )
        if close in race_start["body"]:
            race_start["body"] = race_start["body"].replace(close, close2, 1)

    about = by.get("/about/")
    if about:
        about["body"] = about["body"].replace(
            "starting with golf and sim racing.",
            "starting with golf, sim racing and a first set of home flight simulator guides. Dated changes are listed on the [[link:/updated/|updates]] page.",
            1,
        )

    nf = by.get("/404.html")
    if nf:
        nf["body"] = nf["body"].replace(
            "[[link:/golf/|home golf]] or [[link:/racing/|sim racing]].",
            "[[link:/golf/|home golf]], [[link:/racing/|sim racing]] or [[link:/flight/|flight sim]].",
            1,
        )

    put_home = by.get("/golf/putting-at-home/")
    if put_home and "/golf/putting-mats-compared/" not in put_home["body"]:
        put_home["body"] += (
            "<p>For a side-by-side of the same three mats, see [[link:/golf/putting-mats-compared/|putting mats compared]]. "
            "Generic home practice ideas, without coaching claims, are on [[link:/golf/putting-practice-drills/|putting practice drills]].</p>"
        )

    put_sizes = by.get("/golf/putting-green-sizes/")
    if put_sizes and "/golf/putting-mats-compared/" not in put_sizes["body"]:
        put_sizes["body"] += (
            "<p>Dated prices and listing notes for the same mats are now on [[link:/golf/putting-mats-compared/|putting mats compared]]. "
            "Generic practice layouts are on [[link:/golf/putting-practice-drills/|putting practice drills]].</p>"
        )


apply_round11_links = apply_round11
