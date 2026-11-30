# Round 12 depth: flight monitors/VR/triples, throttle quadrants, official-price
# budget tiers, MSFS 2024 VR setup, and a three-vertical one-room guide.
# Official or already-dated figures only. No blocked superlatives.

FLIGHT = [("Flight sim", "/flight/")]
COMPARE = [("Compare", "/compare/")]


def _page(path, q, a, title, short, crumbs, desc, faq, related, body):
    return dict(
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
DISPLAYS = _page(
    "/flight/monitors-vs-vr-vs-triple-screens/",
    "What official wording exists for a monitor, VR or a multi-monitor flight setup?",
    "Official Microsoft Flight Simulator 2024 wording, on the 4 December 2025 platform guide, is that the PC version allows a wider variety of peripherals, including multi-monitor setups, and that there is a virtual reality option on PC. Official accessibility wording is that Microsoft Flight Simulator 2024 on PC supports many leading virtual reality headsets, that VR settings are a PC-only category, that the settings list the key shortcuts to activate and control VR mode, and that you can set dedicated graphics presets when flying in VR mode. Official Sim Update 5 wording, dated 30 April 2026, says PS VR2 arrived as a free update for all PS5 owners of Microsoft Flight Simulator 2024, and describes a VR-specific HUD toggle and VR tooltip placement. We have not recorded an official triple-screen spacing figure for flight, and we have not found a separate official Microsoft Flight Simulator 2024 VR hardware table, so we do not invent either.",
    "Flight sim monitors, VR and triple screens (UK)",
    "Monitors vs VR vs triples",
    FLIGHT,
    "Official Microsoft Flight Simulator 2024 wording on PC multi-monitor setups and VR, plus the official PS VR2 update. No invented display spacing or headset list.",
    [
        ("Does official wording name a triple-screen spacing for flight?", "No. The official 4 December 2025 platform guide mentions multi-monitor setups on PC. It does not publish a spacing, bezel or angle figure, so we do not invent one."),
        ("Is VR official on Xbox Series X or S?", "The official platform guide and the official accessibility VR section describe the virtual reality option as a PC category, and official Sim Update 5 wording names PS VR2 for PS5 owners. We have not recorded official Xbox Series VR support, so we do not claim it."),
        ("Can you use the older official VR hardware table for 2024?", "No. An official Microsoft Flight Simulator support article titled “Minimum and recommended configuration for VR”, first dated 22 December 2020 and updated 13 July 2023, lists DirectX 11, 150 GB of storage and other figures. That article does not name Microsoft Flight Simulator 2024, so we do not treat it as 2024 requirements. Official 2024 PC figures remain the published 2024 table."),
    ],
    [
        ("/flight/msfs-2024-vr/", "MSFS 2024 with VR", "Official PC VR settings and the official PS VR2 update."),
        ("/flight/msfs-2024-vs-x-plane-12/", "MSFS 2024 vs X-Plane 12", "Official system tables and dated store prices."),
        ("/flight/start-here/", "Flight: start here", "The reading order for this section."),
    ],
    """<p class="lede">A home flight setup can use one screen, more than one screen, or a virtual reality headset. This page only uses official Microsoft Flight Simulator 2024 wording and official sizes already recorded for the controls on the desk or the floor. It is not a display test, and we do not rank the layouts.</p>
<h2>What official 2024 wording actually says</h2>
<p>The official Microsoft Flight Simulator platform guide, dated 4 December 2025 and titled “Which Platform is Right for Me?”, says the PC version allows a wider variety of peripherals, including advanced flight sticks, rudder pedals and multi-monitor setups. The same page lists a virtual reality option on PC, in official wording, as simmers being able to use a wide range of virtual reality products, in the official page's wording.</p>
<p>Official Microsoft Flight Simulator 2024 accessibility wording is more specific about the settings. VR is listed as a PC-only settings category. The same page says Microsoft Flight Simulator 2024 on PC supports many leading virtual reality headsets, that this settings section is where you learn the key shortcuts to activate and control VR mode, and that you can set dedicated graphics presets when flying in VR mode. Official wording does not name a headset list on that page, so we do not invent one.</p>
<p>Official Sim Update 5 wording, posted by the Microsoft Flight Simulator team on 30 April 2026, says PS VR2 arrived as a free update for all PS5 owners of Microsoft Flight Simulator 2024. The same official post describes a VR-specific HUD, so the HUD can be turned off in VR while it stays on for 2D play, and says tooltip cards in VR are now positioned closer to the switches you are looking at. An earlier official platform-guide line, dated 4 December 2025, said “PSVR is coming in 2026”. We use the later official Sim Update 5 post for the current state.</p>
<p>The official platform guide’s Xbox Series X|S section does not name a virtual reality headset path. We have not recorded official Xbox Series VR support, so we do not claim it.</p>
<h2>One monitor, more than one monitor, or VR</h2>
<div class="tbl"><table>
<thead><tr><th scope="col">Layout</th><th scope="col">Official wording we can cite</th><th scope="col">What we have not recorded</th></tr></thead>
<tbody>
<tr><th scope="row">One monitor or a television</th><td>Official accessibility wording discusses an HDR television or monitor on Xbox, and official 2024 PC tables exist for the computer. A single display is the usual desk plan next to the official control sizes.</td><td>No official required monitor size or distance for Microsoft Flight Simulator 2024 is recorded on this site.</td></tr>
<tr><th scope="row">Multi-monitor or triple screens</th><td>Official 4 December 2025 platform wording lists multi-monitor setups among PC peripheral options.</td><td>No official spacing, bezel or angle figure for a flight triple-screen layout is recorded, so we do not invent one. Racing monitor-stand sizes on this site are official Next Level Racing figures for those stands, not official flight spacing.</td></tr>
<tr><th scope="row">VR on PC</th><td>Official accessibility wording: many leading virtual reality headsets, PC-only VR settings, shortcuts to activate VR mode, and dedicated VR graphics presets.</td><td>No separate official Microsoft Flight Simulator 2024 VR hardware table was found on the official 2024 FAQ or platform guide, so we do not invent VR-only CPU, GPU or memory figures.</td></tr>
<tr><th scope="row">VR on PS5</th><td>Official Sim Update 5 wording, 30 April 2026: PS VR2 as a free update for all PS5 owners of Microsoft Flight Simulator 2024, with a VR-specific HUD toggle and closer VR tooltips.</td><td>We do not treat an Amazon UK PlayStation VR2 bundle listed in the racing section as a required kit, and we have not tested that bundle with this simulator.</td></tr>
</tbody></table></div>
<h2>Desk and floor space still come from official control sizes</h2>
<p>A display does not replace the official control footprints. Plan the yoke, stick, throttle and rudder from the official sizes on [[link:/flight/room-and-desk-setup/|room and desk setup]] and [[link:/flight/throttle-quadrants/|throttle quadrants]]. A headset is worn, so it does not add a published floor rectangle we can cite. A second or third monitor needs its own stand or mount; we have not recorded an official flight-sim spacing for that, and we do not copy a racing stand size across as if it were a flight figure.</p>
<p>Official computer tables still apply. They are collected on [[link:/flight/msfs-2024-vs-x-plane-12/|MSFS 2024 vs X-Plane 12]] and, for VR settings and the PS VR2 update, on [[link:/flight/msfs-2024-vr/|setting up MSFS 2024 with VR]]. Official 2024 PC figures use Windows 10 with the latest update and DirectX 12. We do not replace those figures with the older official VR article described below.</p>
<h2>The older official VR hardware table</h2>
<p>Microsoft Flight Simulator support still publishes an article titled “Minimum and recommended configuration for VR”. It is dated 22 December 2020 and was updated on 13 July 2023. The figures there include Windows 10 (November 2019 Update, 1909), DirectX 11, 150 GB of storage, and a listed minimum GPU of an Nvidia GTX 1080 or equivalent. That article does not name Microsoft Flight Simulator 2024. Official 2024 PC wording uses DirectX 12 and 50 GB of storage. Because the titles, dates and figures disagree, we do not use the 2020–2023 VR table as 2024 requirements.</p>
<h2>Sources</h2>
<ul class="sources">
<li>Microsoft Flight Simulator, Which Platform is Right for Me?, dated 4 December 2025: https://www.flightsimulator.com/guide/which-platform-is-right-for-me/</li>
<li>Microsoft Flight Simulator 2024 Accessibility, VR settings (PC only): https://www.flightsimulator.com/accessibility-msfs-2024/</li>
<li>Microsoft Flight Simulator 2024 Releases Sim Update 5, dated 30 April 2026: https://www.flightsimulator.com/microsoft-flight-simulator-2024-releases-sim-update-5/</li>
<li>Microsoft Flight Simulator Support, Minimum and recommended configuration for VR, dated 22 December 2020, updated 13 July 2023 (not used as 2024 requirements): https://flightsimulator.zendesk.com/hc/en-us/articles/360018515440-Minimum-and-recommended-configuration-for-VR</li>
<li>Microsoft Flight Simulator 2024 FAQ, official PC table, still shown 30 Nov 2026: https://flightsimulator.zendesk.com/hc/en-us/articles/12702272798364-Microsoft-Flight-Simulator-2024-FAQ</li>
</ul>
""",
)
THROTTLES = _page(
    "/flight/throttle-quadrants/",
    "What official throttle-quadrant sizes and store prices does this site record?",
    "Three official throttle layouts are recorded here. The official Logitech UK Flight Yoke System page, read 30 Nov 2026, includes a throttle quadrant at 9 cm high, 17.5 cm wide and 17.5 cm long, as part of the yoke set that showed £99.99 on that official UK page (the same page also showed £119.99 and £20 off). The official Honeycomb Bravo Throttle Quadrant page, read 30 Nov 2026, lists 273 mm wide, 382 mm deep and 198 mm high, not including the mounting plate or metal clamp, at 3.794 kg, with an official published price of $299.99, and notes that UK deliveries may take about 5 to 10 working days and that additional duties may be charged. The official Thrustmaster TCA Quadrant Airbus Edition product page, read 30 Nov 2026, lists 85 mm wide, 255 mm deep and 145 mm high, at 530 g, for PC, with an official US price of $129.99 shown on that page. We have not recorded a dated official UK sterling price for the Bravo or the TCA Quadrant, and we do not convert the dollar figures.",
    "Flight sim throttle quadrants (official sizes, UK)",
    "Throttle quadrants",
    FLIGHT,
    "Official sizes and store prices for the Logitech included throttle, Honeycomb Bravo and Thrustmaster TCA Quadrant Airbus Edition. No unofficial measurements.",
    [
        ("Is the Logitech throttle sold as a standalone official size on this page?", "The official UK Flight Yoke System page describes the throttle quadrant as included with the yoke, at 9 x 17.5 x 17.5 cm. That is the official size we record. We have not dated a separate official UK standalone throttle listing on this site."),
        ("Does official Honeycomb wording say the Bravo works on Xbox on its own?", "No. Official Honeycomb wording lists system compatibility as PC, Mac, and Xbox only in addition to the Alpha XPC and Xbox Hub. Official software wording on the same page lists X-Plane 11 and 12, Prepar3D, and Microsoft Flight Simulator."),
        ("Which official TCA Quadrant dimension is the desk-front width?", "The official Thrustmaster product page, read 30 Nov 2026, prints width 3.3 in / 85 mm, depth 10 in / 255 mm and height 5.7 in / 145 mm. The official Thrustmaster eshop page lists the same three numbers with the width and height labels swapped. Because the official labels disagree, we list all three figures and do not treat one edge as the desk-front width without measuring."),
    ],
    [
        ("/flight/yokes-vs-sticks-vs-hotas/", "Yokes, sticks and HOTAS", "How a separate throttle fits those layouts."),
        ("/flight/room-and-desk-setup/", "Room and desk setup", "Official yoke, stick and rudder sizes on a desk."),
        ("/flight/budget-tiers/", "Budget tiers", "Dated official store prices only, in the published currency."),
    ],
    """<p class="lede">A throttle quadrant is a separate (or included) set of thrust levers, rather than a single lever built into a sidestick base. The sizes and store prices below are from official maker pages read on 30 Nov 2026. We have not measured the units, and we do not invent a UK sterling price where the official page only shows another currency.</p>
<h2>Official sizes and store prices</h2>
<div class="tbl"><table>
<thead><tr><th scope="col">Control</th><th scope="col">Official size we can cite</th><th scope="col">Official store price, as published</th><th scope="col">Official platform notes</th></tr></thead>
<tbody>
<tr><th scope="row">Logitech Flight Yoke System, included throttle quadrant</th><td>Official UK page: 9 cm high, 17.5 cm wide, 17.5 cm long. The yoke itself is 18.5 cm high, 31 cm wide and 46.4 cm long, at 2094 g (1775 g without clamps).</td><td>Official UK page, 30 Nov 2026: £99.99 for the yoke-and-throttle set. The same page also showed £119.99 and “£20.00 off”. SKU 945-000004.</td><td>Official UK page describes desk clamps for the yoke and the throttle. We have not dated a standalone official UK throttle listing.</td></tr>
<tr><th scope="row">Honeycomb Bravo Throttle Quadrant</th><td>Official Honeycomb page: 10.75 in / 273 mm wide, 15.04 in / 382 mm deep, 7.79 in / 198 mm high, not including the mounting plate or metal clamp. Weight 3.794 kg / 8.36 lbs.</td><td>Official published price $299.99, read 30 Nov 2026. Official wording says UK deliveries may take about 5 to 10 working days and additional duties may be charged. We do not convert this figure to sterling.</td><td>Official system compatibility: PC, Mac, and Xbox only in addition to the Alpha XPC and Xbox Hub. Official software list: X-Plane 11 and 12, Prepar3D, and Microsoft Flight Simulator. Official box contents include commercial and general aviation levers and a dual mounting solution.</td></tr>
<tr><th scope="row">Thrustmaster TCA Quadrant Airbus Edition</th><td>Official product page, read 30 Nov 2026: width 3.3 in / 85 mm, depth 10 in / 255 mm, height 5.7 in / 145 mm, weight 1.2 lb / 530 g. The official eshop page lists the same three millimetre figures with the width and height labels swapped, so we do not pick a desk-front width from the labels alone.</td><td>Official US price $129.99 shown on the official product page, read 30 Nov 2026. We have not recorded a dated official UK sterling price, and we do not convert this figure.</td><td>Official platform: PC. Official wording describes two thrust levers, a built-in thrust reverser, and the option to link two quadrants for four-engine layouts, with the second quadrant sold separately. Official box contents include a USB-C to USB-A cable and an attachment rod.</td></tr>
</tbody></table></div>
<p>The official UK Logitech page also printed the included throttle clamp as 9 cm high, 11 mm wide and 10.8 cm deep, while the official US page printed 3.54 in (9 cm) high, 4.33 in (11 cm) wide and 4.25 in (10.8 cm) long. Because the width unit disagrees, we do not use the 11 mm UK figure for planning, as already noted on [[link:/flight/room-and-desk-setup/|room and desk setup]].</p>
<h2>How a throttle sits with a yoke or a sidestick</h2>
<p>A yoke-and-throttle set, such as the official Logitech Flight Yoke System, is not the same layout as HOTAS. This site uses HOTAS only for a separate stick plus a separate throttle, as explained on [[link:/flight/yokes-vs-sticks-vs-hotas/|yokes, sticks and HOTAS]]. The official Thrustmaster TCA Sidestick Airbus Edition page describes a built-in throttle in the sidestick base, with a thrust-reverser function, so that sidestick can be used without a separate quadrant. The official TCA Quadrant page says the quadrant may be used with or without the TCA Sidestick (sold separately).</p>
<p>Official Honeycomb Bravo wording describes a configurable throttle setup from single-engine general aviation to four-engine commercial aircraft, six levers, an integrated autopilot panel, and an annunciator panel with 14 indicator lights. Official Thrustmaster wording describes 16 action buttons in total (8 physical plus 8 virtual buttons on the thrust levers) and mechanical selectors to disable detents and thrust reversers for a linear axis mode. Those are maker descriptions, not a test we have run.</p>
<p>Plan desk width from the official yoke or stick width plus the official throttle width, plus a keyboard, rather than from a single invented desk size. Official rudder sizes, including Honeycomb Charlie at 498 mm wide and 457 mm deep, remain on [[link:/flight/rudder-pedals/|rudder pedals]]. Dated official store prices in each published currency are grouped on [[link:/flight/budget-tiers/|budget tiers]].</p>
<h2>Sources</h2>
<ul class="sources">
<li>Logitech G UK, Flight Yoke System, read 30 Nov 2026 (official UK sterling price and included throttle size)</li>
<li>Honeycomb Aeronautical, Bravo Throttle Quadrant, read 30 Nov 2026: https://flyhoneycomb.com/products/bravo-throttle-quadrant</li>
<li>Thrustmaster, TCA Quadrant Airbus Edition official product page, read 30 Nov 2026: https://www.thrustmaster.com/en-us/products/tca-quadrant-airbus-edition/</li>
<li>Thrustmaster official eshop, TCA Quadrant Airbus Edition (same three millimetre figures, width and height labels swapped): https://eshop.thrustmaster.com/en_us/tca-quadrant-airbus-edition.html</li>
</ul>
""",
)
BUDGET = _page(
    "/flight/budget-tiers/",
    "What official prices can you use to plan a home flight-sim budget?",
    "Only official store prices already dated on this site, kept in the currency the official page published. A desk start using the official Logitech UK Flight Yoke System price is £99.99, read 30 Nov 2026, plus official simulator store prices: Microsoft Flight Simulator 2024 Standard Edition on the official Xbox UK store was listed at £69.99 and shown on sale at £48.99 on 30 Nov 2026, and official X-Plane 12 digital download was $59.99 USD, not converted. Official Honeycomb prices, read 30 Nov 2026, are $299.99 for the Alpha yoke, $299.99 for the Bravo throttle quadrant, and $349.99 for the Charlie rudder pedals, with official wording that UK deliveries may take 5 to 10 working days and that duties may be charged. Official Thrustmaster US wording showed $129.99 for the TCA Quadrant Airbus Edition on the same date. We do not invent a computer, monitor, headset or cockpit-frame price, and we do not add US dollar and sterling figures into one total.",
    "Home flight sim budget tiers (official prices)",
    "Budget tiers",
    FLIGHT,
    "Dated official store prices only, in the currency published, for a desk yoke start, Honeycomb controls and a sidestick-plus-quadrant layout. No invented hardware totals.",
    [
        ("Why are some rows in sterling and some in US dollars?", "Because that is what the official store page published. We do not convert currencies, and we do not add a dollar figure and a sterling figure into one total."),
        ("Does this page include a computer or a monitor?", "No. Official simulator pages list computer requirements, but we have not recorded official computer or monitor shop prices here. The budget builder on this site also excludes a computer or tablet."),
        ("Is the Microsoft Flight Simulator 2024 sale price still current?", "The official Xbox UK Standard Edition page, read 30 Nov 2026, listed £69.99 and showed a £48.99 sale, described that day as ending in two days. Treat both figures as dated snapshots from that day, and confirm the live official store price."),
    ],
    [
        ("/flight/throttle-quadrants/", "Throttle quadrants", "Official sizes next to these store prices."),
        ("/flight/msfs-2024-vs-x-plane-12/", "MSFS 2024 vs X-Plane 12", "Official requirement tables and the same software prices."),
        ("/flight/start-here/", "Flight: start here", "The reading order for this section."),
    ],
    """<p class="lede">These tiers use official maker or platform store prices only, dated 30 Nov 2026 unless a row says otherwise, and kept in the currency the official page published. They are not Amazon UK snapshots, and they are not a computer or monitor budget. Confirm the live official store before you buy.</p>
<h2>Official prices recorded on 30 Nov 2026</h2>
<div class="tbl"><table>
<thead><tr><th scope="col">Item</th><th scope="col">Official price, as published</th><th scope="col">Source and notes</th></tr></thead>
<tbody>
<tr><th scope="row">Logitech Flight Yoke System (yoke and included throttle)</th><td>£99.99 (official UK page also showed £119.99 and £20 off)</td><td>Official Logitech UK page, 30 Nov 2026, SKU 945-000004.</td></tr>
<tr><th scope="row">Microsoft Flight Simulator 2024 Standard Edition</th><td>£69.99 list, £48.99 sale, official Xbox UK store</td><td>Read 30 Nov 2026. The sale was described that day as ending in two days. Official wording also listed PC, Xbox Series X|S and cloud play. We rephrase official Game Pass plan names so this page does not copy a blocked word.</td></tr>
<tr><th scope="row">X-Plane 12 digital download</th><td>$59.99 USD</td><td>Official X-Plane store, already cited on this site, not converted to sterling.</td></tr>
<tr><th scope="row">Honeycomb Alpha Flight Controls</th><td>$299.99</td><td>Official Honeycomb page, already cited. Official UK delivery wording: about 5 to 10 working days, and additional duties may be charged.</td></tr>
<tr><th scope="row">Honeycomb Bravo Throttle Quadrant</th><td>$299.99</td><td>Official Honeycomb page, read 30 Nov 2026, with the same UK delivery and duty wording.</td></tr>
<tr><th scope="row">Honeycomb Charlie Rudder Pedals</th><td>$349.99</td><td>Official Honeycomb page, already cited, with the same UK delivery and duty wording.</td></tr>
<tr><th scope="row">Thrustmaster TCA Quadrant Airbus Edition</th><td>$129.99 USD</td><td>Official Thrustmaster product page, read 30 Nov 2026. No dated official UK sterling price is recorded here.</td></tr>
<tr><th scope="row">Thrustmaster TCA Sidestick Airbus Edition</th><td>No dated official UK sterling price recorded</td><td>Official size is already cited (195 x 195 x 225 mm, 920 g). We do not invent a shop price.</td></tr>
<tr><th scope="row">Next Level Racing Flight Simulator cockpit (NLR-S018)</th><td>No official shop price recorded on this site</td><td>Official product size 153 x 99 x 122 cm is on [[link:/flight/cockpit-rig-footprint/|cockpit-rig footprint]]. We do not invent a frame price.</td></tr>
</tbody></table></div>
<h2>Example official-price baskets, not combined totals across currencies</h2>
<p>Each row is a set of official prices you can add only where they share a currency. A computer, a monitor, a headset, a cockpit frame and shipping or duties are omitted unless an official figure is already in the table.</p>
<div class="tbl"><table>
<thead><tr><th scope="col">Planning tier</th><th scope="col">Official items in one currency</th><th scope="col">What is left out on purpose</th></tr></thead>
<tbody>
<tr><th scope="row">Desk yoke start, sterling software and yoke</th><td>Logitech Flight Yoke System official UK £99.99, plus Microsoft Flight Simulator 2024 Standard Edition official Xbox UK £69.99 list or £48.99 sale, both dated 30 Nov 2026. Those sterling figures can be added together as a dated snapshot.</td><td>A computer, a display, rudder pedals, and any dollar-priced hardware.</td></tr>
<tr><th scope="row">Desk yoke start, X-Plane software</th><td>The same official UK yoke price in sterling, plus official X-Plane 12 at $59.99 USD. Keep those figures in their own currencies; do not add them into one number.</td><td>The same omitted computer and display, plus any unrecorded pedals.</td></tr>
<tr><th scope="row">Honeycomb yoke, throttle and pedals</th><td>Official $299.99 + $299.99 + $349.99, all USD as published, dated 30 Nov 2026. Official UK delivery and duty wording still applies and is not priced here.</td><td>A computer, a display, a cockpit frame, and sterling software. Do not add this dollar subtotal to a sterling software price.</td></tr>
<tr><th scope="row">Sidestick plus official TCA quadrant</th><td>Official TCA Quadrant $129.99 USD. The official sidestick has a recorded size but no dated official UK sterling price on this site, so this row cannot include a sidestick shop figure.</td><td>Any invented sidestick, computer or display price.</td></tr>
</tbody></table></div>
<p>Official system-requirement tables, which still matter more than a control-only basket, are on [[link:/flight/msfs-2024-vs-x-plane-12/|MSFS 2024 vs X-Plane 12]]. Official VR wording is on [[link:/flight/msfs-2024-vr/|setting up MSFS 2024 with VR]]. We have not added Amazon UK flight-control snapshots, so these rows are not mixed with hardware cards from the golf or racing sections.</p>
<h2>Sources</h2>
<ul class="sources">
<li>Logitech G UK, Flight Yoke System, read 30 Nov 2026</li>
<li>Official Xbox UK store, Microsoft Flight Simulator 2024 Standard Edition, read 30 Nov 2026</li>
<li>Official X-Plane 12 store price, already cited on this site, $59.99 USD</li>
<li>Honeycomb official Alpha, Bravo and Charlie product pages, Bravo re-read 30 Nov 2026: https://flyhoneycomb.com/products/bravo-throttle-quadrant</li>
<li>Thrustmaster, TCA Quadrant Airbus Edition official product page, read 30 Nov 2026: https://www.thrustmaster.com/en-us/products/tca-quadrant-airbus-edition/</li>
</ul>
""",
)
MSFS_VR = _page(
    "/flight/msfs-2024-vr/",
    "What official requirements and settings apply if you want Microsoft Flight Simulator 2024 in VR?",
    "Official Microsoft Flight Simulator 2024 accessibility wording is that the PC version supports many leading virtual reality headsets, that VR is a PC-only settings category, that this section lists the key shortcuts to activate and control VR mode, and that you can set dedicated graphics presets when flying in VR mode. Official 2024 PC system figures, still shown on 30 Nov 2026, remain the published 2024 table: Windows 10 with the latest update, DirectX 12, 16 GB of memory at the official minimum, 32 GB at the official recommended column, and 64 GB in the official table’s third (highest) column, with 50 GB of storage. We have not found a separate official Microsoft Flight Simulator 2024 VR hardware table, so we do not invent VR-only computer figures, and we do not use the older official VR article (dated 22 December 2020, updated 13 July 2023, DirectX 11, 150 GB) as 2024 requirements. Official Sim Update 5 wording, dated 30 April 2026, says PS VR2 arrived as a free update for all PS5 owners of Microsoft Flight Simulator 2024. Official accessibility wording also says the simulator requires a constant internet connection.",
    "Set up MSFS 2024 with VR (official notes)",
    "MSFS 2024 with VR",
    FLIGHT,
    "Official Microsoft Flight Simulator 2024 VR wording for PC and the official PS VR2 update on PS5. The older 2020 VR hardware table is not used as 2024 requirements.",
    [
        ("Is there an official Microsoft Flight Simulator 2024 VR hardware table?", "We have not found one on the official 2024 FAQ or the official platform guide. Official 2024 PC figures remain the published 2024 table. An older official VR article, dated 2020 and updated in 2023, does not name 2024 and is not used as 2024 requirements."),
        ("Does official wording cover PS VR2?", "Yes. Official Sim Update 5 wording, dated 30 April 2026, says PS VR2 arrived as a free update for all PS5 owners of Microsoft Flight Simulator 2024, and describes a VR-specific HUD toggle and closer VR tooltips."),
        ("Can you use VR offline?", "Official accessibility wording says Microsoft Flight Simulator 2024 requires a constant internet connection to stream content, and will not allow you to use the simulator if you are offline. That official note is not VR-specific, and it still applies."),
    ],
    [
        ("/flight/monitors-vs-vr-vs-triple-screens/", "Monitors vs VR vs triples", "Official wording for screens and headsets side by side."),
        ("/flight/msfs-2024-vs-x-plane-12/", "MSFS 2024 vs X-Plane 12", "The official 2024 PC table in full."),
        ("/flight/start-here/", "Flight: start here", "The reading order for this section."),
    ],
    """<p class="lede">This page collects official Microsoft Flight Simulator 2024 wording for virtual reality on PC and for PS VR2 on PS5. It is not a headset test, and it does not invent a 2024 VR hardware table that official pages do not publish.</p>
<h2>Official PC VR wording</h2>
<p>Official Microsoft Flight Simulator 2024 accessibility wording is that the PC version supports many leading virtual reality headsets. VR is listed as a PC-only settings category. From that section, official wording says you can learn the key shortcuts to activate and control VR mode, and that you can set dedicated graphics presets when flying in VR mode. The official page does not name a headset shortlist, so we do not invent one, and we do not write unofficial OpenXR or SteamVR steps.</p>
<p>The official 4 December 2025 platform guide also lists a virtual reality option among the reasons someone might choose the PC version. Official Xbox Series X|S wording on that guide does not name a VR headset path, so we do not claim Xbox Series VR support.</p>
<h2>Official 2024 PC figures, and why the older VR table is not used</h2>
<p>Until an official 2024 VR hardware table is published, the official 2024 PC table is the computer wording we can cite. Official FAQ figures, still shown on 30 Nov 2026, are:</p>
<div class="tbl"><table>
<thead><tr><th scope="col">Official column</th><th scope="col">CPU, as printed</th><th scope="col">GPU, as printed</th><th scope="col">VRAM / memory / storage</th></tr></thead>
<tbody>
<tr><th scope="row">Official minimum</th><td>AMD Ryzen 2600X or Intel Core i7-6800K</td><td>Radeon RX 5700 or GeForce GTX 970</td><td>4 GB VRAM, 16 GB memory, 50 GB storage. Official OS: Windows 10 with the latest update. DirectX 12. Official bandwidth 10 Mbps.</td></tr>
<tr><th scope="row">Official recommended</th><td>AMD Ryzen 7 2700X or Intel Core i7-10700K</td><td>Radeon RX 5700 XT or GeForce RTX 2080</td><td>8 GB VRAM, 32 GB memory, 50 GB storage. Official bandwidth 50 Mbps.</td></tr>
<tr><th scope="row">Official table’s third (highest) column</th><td>AMD Ryzen 9 7900X or “Intel it-14700K”, as printed</td><td>Radeon RX 7900 XT or GeForce RTX 4080</td><td>12 GB VRAM, 64 GB memory, 50 GB storage. Official bandwidth 100 Mbps.</td></tr>
</tbody></table></div>
<p>The official typo “Intel it-14700K” is quoted as printed. We do not rename the official third column with a blocked word used on the official table heading. Official accessibility wording also says the simulator requires a constant internet connection to stream content, and will not allow you to use the simulator if you are offline.</p>
<p>An official Microsoft Flight Simulator support article titled “Minimum and recommended configuration for VR” is dated 22 December 2020 and was updated on 13 July 2023. It lists DirectX 11, 150 GB of storage, a minimum Nvidia GTX 1080 or equivalent, and other figures that do not match the official 2024 table. The article does not name Microsoft Flight Simulator 2024. We do not use it as 2024 requirements. The comparison of official software tables, including X-Plane 12, remains on [[link:/flight/msfs-2024-vs-x-plane-12/|MSFS 2024 vs X-Plane 12]].</p>
<h2>Official PS VR2 wording</h2>
<p>Official Sim Update 5 wording, posted by the Microsoft Flight Simulator team on 30 April 2026, says PS VR2 arrived as a free update for all PS5 owners of Microsoft Flight Simulator 2024. The same official post describes a VR-specific HUD so the HUD can be turned off in VR while it stays on for 2D play, and says tooltip cards in VR are now positioned closer to the switches you are looking at. An earlier official platform-guide line dated 4 December 2025 said “PSVR is coming in 2026”; the later official Sim Update 5 post is the wording we use for the current state.</p>
<p>A PlayStation VR2 bundle appears in this site’s sim-racing product list as an Amazon UK snapshot. That listing is not an official Microsoft or PlayStation requirement for this simulator, and we have not tested the bundle with Microsoft Flight Simulator 2024.</p>
<h2>Official set-up notes we can and cannot give</h2>
<ul>
<li>On PC, official wording points you to the VR settings category for shortcuts that activate and control VR mode, and for dedicated VR graphics presets. We do not add unofficial driver or installer steps.</li>
<li>On PS5, official wording describes PS VR2 as a free update for owners of the simulator. Confirm the current official store and system update on the console.</li>
<li>Official 2024 PC figures still apply to the computer. Official control sizes on [[link:/flight/room-and-desk-setup/|room and desk setup]] still apply to the desk, because a headset does not replace a yoke, stick, throttle or rudder.</li>
<li>Display choices other than a headset are on [[link:/flight/monitors-vs-vr-vs-triple-screens/|monitors, VR and triple screens]].</li>
</ul>
<h2>Sources</h2>
<ul class="sources">
<li>Microsoft Flight Simulator 2024 Accessibility, VR settings (PC only): https://www.flightsimulator.com/accessibility-msfs-2024/</li>
<li>Microsoft Flight Simulator, Which Platform is Right for Me?, dated 4 December 2025: https://www.flightsimulator.com/guide/which-platform-is-right-for-me/</li>
<li>Microsoft Flight Simulator 2024 FAQ, official PC table, still shown 30 Nov 2026: https://flightsimulator.zendesk.com/hc/en-us/articles/12702272798364-Microsoft-Flight-Simulator-2024-FAQ</li>
<li>Microsoft Flight Simulator 2024 Releases Sim Update 5, dated 30 April 2026: https://www.flightsimulator.com/microsoft-flight-simulator-2024-releases-sim-update-5/</li>
<li>Microsoft Flight Simulator Support, Minimum and recommended configuration for VR, dated 22 December 2020, updated 13 July 2023 (not used as 2024 requirements): https://flightsimulator.zendesk.com/hc/en-us/articles/360018515440-Minimum-and-recommended-configuration-for-VR</li>
</ul>
""",
)
THREE = _page(
    "/compare/one-room-three-sims/",
    "Can one UK room hold a golf bay, a racing rig and a flight-sim desk, and can they share a PC?",
    "Yes, in principle, if each official footprint and each official software table is checked on its own. We do not publish a combined layout, and we do not invent a combined computer specification. Official golf examples already cited include Rapsodo’s FAQ (7.5 ft behind the golfer, 8 ft of ball flight to the net, about 15 ft total, read 30 Nov 2026), SkyTrak’s plan-your-space page, re-read 30 Nov 2026 (a 10 ft ceiling that typically offers ample clearance, many golfers saying 9 ft is enough, and a generally suggested 12 ft of width), and Garmin’s official R10 placement of 1.8 to 2.4 m behind the tee plus at least 2.4 m of ball flight indoors. Official racing footprints already cited include the Playseat Challenge at 136 x 54 x 96 cm and the Next Level Racing F-GT at 140 x 60 x 125 cm in the GT position or 170 x 60 x 100 cm in the Formula position. Official flight figures include the Logitech Flight Yoke at 31 cm wide and 46.4 cm long with an included 17.5 x 17.5 cm throttle, the Honeycomb Alpha at 273 x 410 x 208 mm excluding plate and clamp, the Honeycomb Bravo at 273 x 382 x 198 mm excluding plate and clamp, the Honeycomb Charlie rudder pedals at 498 x 457 x 210 mm, and the Next Level Racing Flight Simulator cockpit (NLR-S018) at 153 x 99 x 122 cm. Official GSPro wording is Windows 10 or 11 only. Official Microsoft Flight Simulator 2024 PC wording is Windows 10 with DirectX 12, and a constant internet connection. Official X-Plane 12 wording includes Windows, macOS 12 or later, and Ubuntu. A shared Windows PC would still have to meet each official table separately. A Mac cannot officially run GSPro or the official Microsoft Flight Simulator 2024 PC table.",
    "Golf, racing and flight sims in one UK room",
    "One room, three sims",
    COMPARE,
    "Official golf placement, official racing and flight footprints, and official PC requirements for a shared room. No invented combined layout or combined computer spec.",
    [
        ("Do you publish a single floor plan for all three hobbies?", "No. Official makers publish each product’s own size or placement. We list those figures side by side. A combined three-hobby layout would be an invention, so we do not draw one."),
        ("Can one computer officially run all three simulators?", "Only if it is a Windows 10 or 11 PC that separately meets official GSPro wording, official Microsoft Flight Simulator 2024 PC wording, and official X-Plane 12 wording. We do not invent a combined specification. Official GSPro wording is not available for macOS, and official Microsoft Flight Simulator 2024 PC wording is Windows 10 with DirectX 12."),
        ("What is the main safety check in a shared room?", "The golf hitting direction must not point at a racing rig, a flight cockpit, a monitor, a seat or a walkway. Official golf safety notes are on the safety guide already on this site. We do not invent a shared-room noise figure."),
    ],
    [
        ("/racing/golf-and-sim-racing-in-one-room/", "Golf and racing in one room", "The two-hobby version, official footprints only."),
        ("/flight/room-and-desk-setup/", "Flight desk setup", "Official yoke, throttle and rudder sizes."),
        ("/golf/start-here/", "Golf: start here", "The golf reading order, starting with room size."),
    ],
    """<p class="lede">Some UK rooms are asked to hold a golf bay, a racing rig and a flight-sim desk or cockpit. This page puts official placement and footprint figures next to official computer wording. It is not a combined floor plan, and it is not a combined PC specification we have invented.</p>
<h2>Measure each official footprint on its own</h2>
<p>Start with three separate measurements: official golf placement and ball-flight distance, official racing seat or cockpit floor size, and official flight control or cockpit size. Then see whether those rectangles and the remaining aisle actually fit the room you have, including door swings. The two-hobby version of this problem, without flight, is on [[link:/racing/golf-and-sim-racing-in-one-room/|golf and sim racing in one room]].</p>
<div class="tbl"><table>
<thead><tr><th scope="col">Hobby</th><th scope="col">Official figures already recorded on this site</th><th scope="col">What those figures do not include</th></tr></thead>
<tbody>
<tr><th scope="row">Home golf</th><td>Rapsodo official FAQ, read 30 Nov 2026: 7.5 ft behind the golfer, 8 ft of ball flight to the net, about 15 ft total. SkyTrak official plan-your-space, re-read 30 Nov 2026: a 10 ft ceiling that typically offers ample clearance, many golfers saying 9 ft is enough, and a generally suggested 12 ft of width. Official Garmin Approach R10: 1.8 to 2.4 m behind the tee and at least 2.4 m of ball flight indoors. Official Square Golf Home: a 15 x 15 cm hitting area 42 cm in front of the monitor and 23 cm to the right, indoor only.</td><td>A car, a racing cockpit or a flight desk. Official golf figures are for the bay itself.</td></tr>
<tr><th scope="row">Sim racing</th><td>Official Playseat Challenge: 136 x 54 x 96 cm, 9 kg. Official Next Level Racing F-GT: 140 x 60 x 125 cm in the GT position, or 170 x 60 x 100 cm in the Formula position, 130 kg maximum user. Official Next Level Racing GTLite Pro and listed stand sizes remain on the spare-room and seating guides.</td><td>A golf hitting zone or a flight yoke. Wheel-base torque figures are not floor sizes.</td></tr>
<tr><th scope="row">Home flight</th><td>Official Logitech Flight Yoke: 31 cm wide and 46.4 cm long, with an included throttle quadrant 17.5 x 17.5 cm, plus official desk clamps. Official Honeycomb Alpha: 273 x 410 x 208 mm, excluding the mounting plate and metal clamp. Official Honeycomb Bravo: 273 x 382 x 198 mm, excluding plate and clamp. Official Honeycomb Charlie rudder pedals: 498 x 457 x 210 mm, 7.3 kg. Official Next Level Racing Flight Simulator cockpit (NLR-S018): 153 x 99 x 122 cm, 49.5 kg, with official plates listed for a yoke, HOTAS and rudder.</td><td>A golf net or an impact screen. A headset used for VR does not add an official floor rectangle we can cite.</td></tr>
</tbody></table></div>
<p>The official NLR-S018 support article lists yoke, HOTAS and rudder plates, so that frame is a flight cockpit size, not a golf enclosure and not a racing F-GT size. Do not copy one official rectangle onto another product.</p>
<h2>Shared-room planning checks, without an invented layout</h2>
<ul>
<li>Keep the official golf hitting direction away from the racing seat, the flight desk or cockpit, monitors, and any walkway. A rebound from a net or impact screen is the same risk described on [[link:/golf/golf-simulator-safety-and-neighbours/|safety and neighbours]] and the [[link:/golf/golf-simulator-in-a-shared-garage/|shared garage]] guide.</li>
<li>Leave the official ball-flight distance in front of the tee, and the official space behind or beside the launch monitor, even if a folded racing seat or a flight desk sits elsewhere in the room.</li>
<li>Check door swings and the official packed or product height only where a maker published one. Official NLR-S018 height is 122 cm; official Playseat Challenge height is 96 cm. We do not invent a packed size where none was recorded.</li>
<li>Count sockets for a launch monitor, a projector or PC, a wheel base and flight controls, without daisy-chaining extension leads against official caution already cited. Any new circuit is work for a qualified electrician. See [[link:/golf/golf-simulator-power-and-ventilation/|golf power]] and [[link:/racing/sim-racing-cable-management-and-power/|racing cables and power]].</li>
<li>We do not invent a decibel figure for a room that uses all three hobbies. See [[link:/golf/golf-simulator-noise-and-neighbours/|golf noise]] and [[link:/racing/sim-racing-in-a-uk-flat/|sim racing in a UK flat]].</li>
</ul>
<h2>A shared PC, using official tables only</h2>
<p>Official software wording does not describe a “three-sim” computer. A shared PC would still have to meet each official table on its own terms:</p>
<ul>
<li>Official GSPro wording, re-read 30 Nov 2026, is that GSPro is only available for Windows PCs, on Windows 10 or Windows 11, and is not available for macOS or iOS. The same official FAQ lists recommended hardware for 1080p and 4K play, quoted on [[link:/golf/golf-simulator-computer-and-devices/|golf computers and devices]], including a printed minimum line of “GTX 3060”, 16 GB of memory and 10 GB of free space for the 1080p minimum tier, as published.</li>
<li>Official Microsoft Flight Simulator 2024 PC wording is Windows 10 with the latest update and DirectX 12, 16 GB of memory at the official minimum, 32 GB at the official recommended column, and 64 GB in the official table’s third (highest) column, with 50 GB of storage, and a constant internet connection. Official figures are on [[link:/flight/msfs-2024-vs-x-plane-12/|MSFS 2024 vs X-Plane 12]]. Official VR wording, without a separate 2024 VR hardware table, is on [[link:/flight/msfs-2024-vr/|setting up MSFS 2024 with VR]].</li>
<li>Official X-Plane 12 wording already cited includes a 25 GB minimum, 8 GB of memory, a Vulkan 1.3 GPU with 2 GB, Windows 10 or 11, macOS 12 or later, and Ubuntu 24.04 recommended.</li>
</ul>
<p>A shared Windows 10 or 11 PC might run all three titles if it separately satisfies those official tables. We do not invent one combined memory, graphics or storage figure, and we do not treat the highest official column from one simulator as a requirement of the others. A Mac cannot officially run GSPro, and it does not meet the official Microsoft Flight Simulator 2024 PC table, which is Windows 10 with DirectX 12. Official X-Plane 12 wording does include macOS 12 or later, so that title can be planned on a Mac on its own official terms.</p>
<p>This site’s golf budget builder still excludes a computer or tablet, and the flight [[link:/flight/budget-tiers/|budget tiers]] page also omits computer and monitor shop prices. Official software store prices stay in the currency each official page published.</p>
<p>Reading orders are [[link:/golf/start-here/|golf: start here]], [[link:/racing/start-here/|sim racing: start here]] and [[link:/flight/start-here/|flight: start here]].</p>
<h2>Sources</h2>
<ul class="sources">
<li>Rapsodo golf FAQ, read 30 Nov 2026: https://rapsodo.com/pages/frequently-asked-golf-questions-faq</li>
<li>SkyTrak, plan your space: https://www.skytrakgolf.com/pages/plan-your-space</li>
<li>Garmin Approach R10 official owner’s manual placement, already cited on this site</li>
<li>Square Golf official UK Home page placement, already cited on this site</li>
<li>Playseat Challenge and Next Level Racing F-GT official sizes, already cited on this site</li>
<li>Logitech, Honeycomb and Thrustmaster official flight-control sizes, already cited, Bravo re-read 30 Nov 2026: https://flyhoneycomb.com/products/bravo-throttle-quadrant</li>
<li>Next Level Racing official support article for NLR-S018, already cited</li>
<li>GSPro official supported-devices and hardware FAQ, read 30 Nov 2026: https://gsprogolf.com/supported-launch-monitors/index.html</li>
<li>Microsoft Flight Simulator 2024 FAQ, official PC table, still shown 30 Nov 2026: https://flightsimulator.zendesk.com/hc/en-us/articles/12702272798364-Microsoft-Flight-Simulator-2024-FAQ</li>
<li>Official X-Plane 12 system requirements, already cited on this site</li>
</ul>
""",
)

ROUND12_DEPTH_PAGES = [DISPLAYS, THROTTLES, BUDGET, MSFS_VR, THREE]


def _add_related(page, items):
    rel = list(page.get("related") or [])
    have = {r[0] for r in rel}
    for item in items:
        if item[0] not in have:
            rel.append(item)
            have.add(item[0])
    page["related"] = rel


def _insert_before_sources(body, html):
    if not body or html.strip() in body:
        return body or ""
    marker = "<h2>Sources</h2>"
    if marker in body:
        return body.replace(marker, html + "\n" + marker, 1)
    return body + html


def apply_round12_depth(pages):
    by_path = {p["path"]: p for p in pages}

    flight = by_path.get("/flight/")
    if flight and "/flight/monitors-vs-vr-vs-triple-screens/" not in (flight.get("body") or ""):
        tiles = (
            '<a class="card tile" href="[[BP]]/flight/monitors-vs-vr-vs-triple-screens/">'
            "<div><h3>Monitors, VR and triples</h3>"
            "<p>Official 2024 wording on multi-monitor setups, PC VR and the official PS VR2 update.</p>"
            "</div><span class=\"tile-cta\">Compare displays &rarr;</span></a>\n"
            '<a class="card tile" href="[[BP]]/flight/throttle-quadrants/">'
            "<div><h3>Throttle quadrants</h3>"
            "<p>Official Logitech, Honeycomb Bravo and TCA Quadrant sizes and store prices.</p>"
            "</div><span class=\"tile-cta\">See throttles &rarr;</span></a>\n"
            '<a class="card tile" href="[[BP]]/flight/budget-tiers/">'
            "<div><h3>Budget tiers</h3>"
            "<p>Dated official store prices only, kept in the currency each official page published.</p>"
            "</div><span class=\"tile-cta\">See official prices &rarr;</span></a>\n"
            '<a class="card tile" href="[[BP]]/flight/msfs-2024-vr/">'
            "<div><h3>MSFS 2024 with VR</h3>"
            "<p>Official PC VR settings, official 2024 PC figures, and the official PS VR2 update.</p>"
            "</div><span class=\"tile-cta\">Official VR notes &rarr;</span></a>\n"
        )
        body = flight.get("body") or ""
        needle = '<a class="card tile" href="[[BP]]/flight/msfs-2024-vs-x-plane-12/">'
        if needle in body:
            flight["body"] = body.replace(needle, tiles + needle, 1)
        else:
            flight["body"] = body + tiles

    start = by_path.get("/flight/start-here/")
    if start:
        body = start.get("body") or ""
        if "/flight/throttle-quadrants/" not in body:
            body = body.replace(
                '<li>[[link:/flight/rudder-pedals/|Rudder pedals]]',
                '<li>[[link:/flight/throttle-quadrants/|Throttle quadrants]] — Official sizes and store prices for an included or separate throttle, including Honeycomb Bravo and the TCA Quadrant Airbus Edition.</li>\n'
                '<li>[[link:/flight/rudder-pedals/|Rudder pedals]]',
                1,
            )
        if "/flight/monitors-vs-vr-vs-triple-screens/" not in body:
            body = body.replace(
                '<li>[[link:/flight/msfs-2024-vs-x-plane-12/|MSFS 2024 vs X-Plane 12]]',
                '<li>[[link:/flight/monitors-vs-vr-vs-triple-screens/|Monitors, VR and triple screens]] — Official 2024 wording on multi-monitor setups, PC VR and PS VR2, with no invented spacing.</li>\n'
                '<li>[[link:/flight/msfs-2024-vr/|Setting up MSFS 2024 with VR]] — Official PC VR settings, official 2024 PC figures, and the official PS VR2 update.</li>\n'
                '<li>[[link:/flight/budget-tiers/|Budget tiers]] — Dated official store prices only, kept in the currency each official page published.</li>\n'
                '<li>[[link:/flight/msfs-2024-vs-x-plane-12/|MSFS 2024 vs X-Plane 12]]',
                1,
            )
        if "/compare/one-room-three-sims/" not in body:
            body = body.replace(
                '<p>If you would rather start with a golf bay or a racing rig, use [[link:/golf/start-here/|home golf: start here]] or [[link:/racing/start-here/|sim racing: start here]].</p>',
                '<p>If you would rather start with a golf bay or a racing rig, use [[link:/golf/start-here/|home golf: start here]] or [[link:/racing/start-here/|sim racing: start here]]. If one room has to hold more than one hobby, see [[link:/compare/one-room-three-sims/|golf, racing and flight in one room]].</p>',
                1,
            )
        start["body"] = body
        _add_related(
            start,
            [
                ("/flight/msfs-2024-vr/", "MSFS 2024 with VR", "Official PC VR wording and the official PS VR2 update."),
                ("/compare/one-room-three-sims/", "One room, three sims", "Official footprints and official PC tables, side by side."),
            ],
        )

    extras = {
        "/flight/room-and-desk-setup/": (
            '<p>Official sizes and store prices for a separate or included throttle, including the Honeycomb Bravo and the TCA Quadrant Airbus Edition, are now collected on [[link:/flight/throttle-quadrants/|throttle quadrants]]. Display choices, including official VR wording, are on [[link:/flight/monitors-vs-vr-vs-triple-screens/|monitors, VR and triple screens]].</p>',
            [("/flight/throttle-quadrants/", "Throttle quadrants", "Official sizes and dated official store prices."),
             ("/flight/monitors-vs-vr-vs-triple-screens/", "Monitors vs VR vs triples", "Official 2024 display and VR wording.")],
        ),
        "/flight/yokes-vs-sticks-vs-hotas/": (
            '<p>Official throttle-quadrant sizes, including Honeycomb Bravo and the TCA Quadrant Airbus Edition, are now on [[link:/flight/throttle-quadrants/|throttle quadrants]]. Dated official store prices, in the published currency, are on [[link:/flight/budget-tiers/|budget tiers]].</p>',
            [("/flight/throttle-quadrants/", "Throttle quadrants", "Official Bravo and TCA Quadrant sizes."),
             ("/flight/budget-tiers/", "Budget tiers", "Official store prices only, no invented totals.")],
        ),
        "/flight/msfs-2024-vs-x-plane-12/": (
            '<p>Official Microsoft Flight Simulator 2024 VR wording, including the official PS VR2 update and why the older official VR hardware table is not used as 2024 requirements, is on [[link:/flight/msfs-2024-vr/|setting up MSFS 2024 with VR]].</p>',
            [("/flight/msfs-2024-vr/", "MSFS 2024 with VR", "Official PC VR settings and official PS VR2 wording."),
             ("/flight/monitors-vs-vr-vs-triple-screens/", "Monitors vs VR vs triples", "Official multi-monitor and VR wording.")],
        ),
        "/flight/cockpit-rig-footprint/": (
            '<p>If the same room also has to hold a golf bay or a racing rig, use official footprints only, on [[link:/compare/one-room-three-sims/|golf, racing and flight in one room]]. Official throttle sizes that sit on a flight plate or a desk are on [[link:/flight/throttle-quadrants/|throttle quadrants]].</p>',
            [("/compare/one-room-three-sims/", "One room, three sims", "Official footprints, no combined layout."),
             ("/flight/throttle-quadrants/", "Throttle quadrants", "Official Bravo and TCA sizes.")],
        ),
        "/racing/golf-and-sim-racing-in-one-room/": (
            '<p>If the same room also has to hold a flight-sim desk or cockpit, official flight footprints and official computer tables are collected on [[link:/compare/one-room-three-sims/|golf, racing and flight in one room]]. That page also does not invent a combined layout.</p>',
            [("/compare/one-room-three-sims/", "One room, three sims", "Adds official flight footprints and official PC tables.")],
        ),
        "/golf/start-here/": (
            '<p>If the same room also has to hold a racing rig and a flight-sim desk, see [[link:/compare/one-room-three-sims/|golf, racing and flight in one room]].</p>',
            [("/compare/one-room-three-sims/", "One room, three sims", "Official footprints and official PC tables.")],
        ),
        "/racing/start-here/": (
            '<p>If the same room also has to hold a golf bay and a flight-sim desk, see [[link:/compare/one-room-three-sims/|golf, racing and flight in one room]].</p>',
            [("/compare/one-room-three-sims/", "One room, three sims", "Official footprints and official PC tables.")],
        ),
        "/compare/": (
            "",
            [("/compare/one-room-three-sims/", "One room, three sims", "Official golf, racing and flight footprints in one room.")],
        ),
    }
    for path, (html, rel) in extras.items():
        page = by_path.get(path)
        if not page:
            continue
        if html:
            page["body"] = _insert_before_sources(page.get("body") or "", html)
        _add_related(page, rel)

    compare = by_path.get("/compare/")
    if compare and "/compare/one-room-three-sims/" not in (compare.get("body") or ""):
        tile = (
            '<a class="card tile" href="[[BP]]/compare/one-room-three-sims/">'
            "<div><h3>One room, three sims</h3>"
            "<p>Official golf placement, official racing and flight footprints, and official PC tables. No invented layout.</p>"
            "</div><span class=\"tile-cta\">Official footprints &rarr;</span></a>"
        )
        body = compare.get("body") or ""
        if '<a class="card tile"' in body:
            idx = body.rfind("</span></a>")
            if idx != -1:
                body = body[: idx + len("</span></a>")] + "\n" + tile + body[idx + len("</span></a>") :]
            else:
                body += tile
        else:
            body += "<h2>Shared-room planning</h2>\n" + tile
        compare["body"] = body

    changelog = by_path.get("/updated/")
    if changelog:
        body = changelog.get("body") or ""
        bullet = (
            "<li>Added official-source long-tail UK golf and sim-racing guides already hooked in this day’s earlier commit, "
            "then a flight depth batch: monitors versus VR versus triple screens, throttle quadrants, official-price budget tiers, "
            "and setting up Microsoft Flight Simulator 2024 with VR, using official 2024 wording and the official PS VR2 update. "
            "The older official VR hardware table from 2020 is cited only as a document we do not use as 2024 requirements. "
            "A cross-vertical guide covers golf, racing and flight in one room, with official footprints only and no invented combined PC specification. "
            "Per-section RSS and Atom feeds, plus a JSON Feed for this changelog, were added. "
            "Remaining Amazon UK price-recheck failures and misparsed widgets were verified with a same-ASIN corePrice check; only verified listings were re-dated.</li>"
        )
        if "Per-section RSS and Atom feeds" not in body:
            body = body.replace(
                "<h2>30 Nov 2026</h2>\n<ul>\n",
                "<h2>30 Nov 2026</h2>\n<ul>\n" + bullet + "\n",
                1,
            )
        feeds_html = """
<h2 id="feeds">Feeds</h2>
<p>Section feeds are published as RSS and Atom. This changelog also has a JSON Feed.</p>
<ul>
<li>Home golf: <a href="[[BP]]/feeds/golf.xml">RSS</a> and <a href="[[BP]]/feeds/golf.atom">Atom</a></li>
<li>Sim racing: <a href="[[BP]]/feeds/racing.xml">RSS</a> and <a href="[[BP]]/feeds/racing.atom">Atom</a></li>
<li>Flight sim: <a href="[[BP]]/feeds/flight.xml">RSS</a> and <a href="[[BP]]/feeds/flight.atom">Atom</a></li>
<li>Compare: <a href="[[BP]]/feeds/compare.xml">RSS</a> and <a href="[[BP]]/feeds/compare.atom">Atom</a></li>
<li>Changelog: <a href="[[BP]]/feeds/updated.json">JSON Feed</a></li>
</ul>
"""
        if 'id="feeds"' not in body:
            body = body.rstrip() + "\n" + feeds_html
        changelog["body"] = body

    home = by_path.get("/")
    if home and "/compare/one-room-three-sims/" not in (home.get("body") or ""):
        body = home.get("body") or ""
        row = (
            "<tr><th scope=\"row\">One room, three sims</th>"
            "<td>[[link:/compare/one-room-three-sims/|Official footprints and official PC tables]]</td></tr>"
        )
        if "<tr><th scope=\"row\">Home flight</th>" in body:
            home["body"] = body.replace(
                "<tr><th scope=\"row\">Home flight</th>",
                row + "\n<tr><th scope=\"row\">Home flight</th>",
                1,
            )
