# Round 13: official-source long-tail golf, racing and flight guides,
# dated Amazon UK flight-control snapshots, and leftover wording fixes.
# Official or already-dated figures only. No blocked superlatives.

GOLF = [("Home golf", "/golf/")]
RACE = [("Sim racing", "/racing/")]
COMPARE = [("Compare", "/compare/")]
FLIGHT = [("Flight sim", "/flight/")]


def _page(path, q, a, title, short, crumbs, desc, faq, related, body):
    return dict(
        path=path, direct_answer=(q, a), title=title, short=short, crumbs=crumbs,
        type="article", description=desc, faq=faq, related=related, body=body,
    )


SWING = _page(
    "/golf/recording-your-golf-swing/",
    "What official swing or impact video features do the launch monitors on this site document?",
    "Official sources, not a test by us, document three different kinds of video. The official Rapsodo MLM2PRO product page, read 30 Nov 2026, describes Impact Vision at 240 frames per second for ball contact and club impact, and Shot Vision down-the-line swing videos with a shot tracer; it also says you can pair a phone or tablet for an extra angle, such as face-on. The official Garmin blog dated 17 October 2025 says the Approach R50's three high-speed cameras provide high-speed impact videos of the moment of contact, and that with the Approach R10 you can record your own swing with video clips that have your real stats overlaid, with Garmin Golf membership needed to store those videos in the cloud. Official Uneekor pages, also read 30 Nov 2026, describe Club Optix impact video on models such as EYE MINI LITE, which the official product page says uses dual high-speed cameras. We have not tested any of these features, and we do not invent a frame rate where the official page does not publish one.",
    "Recording your golf swing at home (official device notes, UK)",
    "Swing and impact video",
    GOLF,
    "Official Rapsodo, Garmin and Uneekor notes on swing and impact video for a UK home bay. Not a review, a test, or a coaching plan.",
    [
        ("Does every launch monitor record a full swing video?", "No. Official wording differs by model. Rapsodo's official MLM2PRO page describes both impact video and down-the-line swing video. Garmin's official 17 October 2025 blog describes high-speed impact videos on the Approach R50, and phone-clip swing recording with stats overlaid on the Approach R10. Official Uneekor pages describe Club Optix impact video. If a maker has not published a swing or impact video feature, we do not invent one."),
        ("Does the Garmin Approach R10 record putting video or putting in a simulator?", "We do not claim putting for the Approach R10. Official Garmin putting wording already used on this site for Home Tee Hero is from the same 17 October 2025 Garmin blog and applies to the Approach R50, not to R10 putting."),
        ("Do you need extra room for swing video?", "Sometimes. The official Rapsodo golf FAQ, already cited on this site and still present when we fetched it on 30 Nov 2026, says taller players may need to place the device further back to capture their entire swing video. Use the official 7.5 ft behind-the-ball figure, and the official indoor total of a little more than 15 ft, as the starting layout, then add what that FAQ asks for if the swing is cut off."),
    ],
    [
        ("/golf/rapsodo-mlm2pro/", "Rapsodo MLM2PRO", "Official placement and the same video features in the brand hub."),
        ("/golf/garmin-approach-r10-vs-r50/", "Garmin R10 vs R50", "Official Garmin blog and manual notes side by side."),
        ("/golf/uneekor/", "Uneekor", "Official Club Optix wording already gathered on the brand hub."),
        ("/golf/launch-monitor-setup-and-alignment/", "Setup and alignment", "Official placement, including the Rapsodo 7.5 ft figure."),
        ("/golf/golf-simulator-lighting-and-glare/", "Lighting and glare", "Official sunlight notes that also affect cameras."),
    ],
    """<p class="lede">This guide gathers official maker wording about swing video and impact video on launch monitors already discussed on this site. It is not a review, we have not recorded a swing on any of these units, and it is not a coaching plan. If an official page does not publish a frame rate, an angle or a storage term, we leave the gap.</p>
<div class="callout">Video features are not a substitute for official placement. A radar unit still needs its official distance behind the ball. A camera unit still needs its official side placement and lighting notes. Confirm the live official manual for the unit you own.</div>
<h2>Rapsodo MLM2PRO (official product page, 30 Nov 2026)</h2>
<p>The official Rapsodo MLM2PRO product page, read 30 Nov 2026, describes two built-in cameras:</p>
<ul>
<li><strong>Impact Vision</strong> — official wording is visual feedback on ball contact and club impact at the exact moment of impact, captured at 240 frames per second. A later passage on the same page describes slow-motion GIFs from a high-speed impact-vision camera that captures impact and initial ball flight at 240 frames per second.</li>
<li><strong>Shot Vision</strong> — official wording is down-the-line swing videos in slow motion, with shot-tracer technology. The same official page says you can pair the device with a phone or tablet to capture an additional video angle, such as face-on.</li>
</ul>
<p>The official Rapsodo golf FAQ, fetched again on 30 Nov 2026 and already used on this site, still says taller players may need to place the device further back to capture their entire swing video. The same official FAQ places the unit 7.5 ft behind the ball, with at least 8 ft of ball flight and a little more than 15 ft in total indoors. We do not invent a taller-player distance beyond that official note.</p>
<p>We did not treat a "2K" Shot Vision figure as official in this batch, because that wording was not on the official product page or FAQ text we saved on 30 Nov 2026. If Rapsodo publishes it clearly on a page we cite later, it can be added then.</p>
<h2>Garmin Approach R10 and Approach R50 (official blog, 17 October 2025)</h2>
<p>The official Garmin blog "3 key differences between Garmin Approach R50 and R10", dated 17 October 2025 and fetched again on 30 Nov 2026, is the source already used on this site for Home Tee Hero putting on the R50. The same official article is the source for the video wording below. We have not added forum comments or unofficial workarounds.</p>
<ul>
<li><strong>Approach R50</strong> — official wording is that the unit uses three high-speed cameras to track more than 15 ball and club metrics, and that those cameras also provide high-speed impact videos so you can review your moment of contact for each shot.</li>
<li><strong>Approach R10</strong> — official wording is that you can record and analyze your own swing with video clips that feature your real stats overlaid on each shot. With a Garmin Golf membership, those videos can be stored in the cloud so you can review them later.</li>
</ul>
<p>Those are two different official descriptions. We do not turn the R50 impact-video wording into a full-body swing-camera claim, and we do not turn the R10 phone-clip wording into a claim that the radar unit itself contains a swing camera. We also do not claim putting for the R10; official Home Tee Hero putting wording from that blog stays on the [[link:/golf/garmin-approach-r10-vs-r50/|R10 vs R50]] and putting guides.</p>
<h2>Uneekor Club Optix (official pages, 30 Nov 2026)</h2>
<p>Official Uneekor pages read on 30 Nov 2026 describe Club Optix as impact video. The official EYE MINI LITE product page says the unit has dual high-speed cameras, 19 precision metrics, Club Optix impact video and Dimple Optix dimple-reading technology. An official Uneekor article on why impact replay matters discusses Club Optix as high-speed video through contact. Those official pages did not publish a Club Optix frame rate in the text we saved, so we do not invent one.</p>
<p>Official dollar prices on Uneekor's own store are quoted as published on other Uneekor pages on this site where we have already dated them. We have not added a new official UK or Amazon UK Uneekor price in this batch.</p>
<h2>What we do not invent</h2>
<ul>
<li>SkyTrak, Square Golf, Shot Scope, Bushnell and Foresight video features are not listed here, because we have not recorded official swing or impact-video specifications for them in this batch.</li>
<li>This is not coaching. Official "review your contact" wording is a maker feature description, not a lesson plan from us.</li>
<li>Lighting still matters for cameras. Official Square Golf sunlight notes, official SkyTrak lens-sunlight notes and general lighting guidance are on [[link:/golf/golf-simulator-lighting-and-glare/|lighting and glare]] and [[link:/golf/golf-simulator-in-a-conservatory/|a conservatory bay]].</li>
</ul>
<h2>Sources</h2>
<ul class="sources">
<li>Rapsodo official MLM2PRO product page, fetched 30 Nov 2026: https://rapsodo.com/pages/mlm2pro-golf-simulator</li>
<li>Rapsodo official golf FAQ, fetched 30 Nov 2026: https://rapsodo.com/pages/frequently-asked-golf-questions-faq</li>
<li>Garmin official blog, 17 October 2025, fetched again 30 Nov 2026: https://www.garmin.com/en-US/blog/outdoor/3-key-differences-between-garmin-approach-r50-and-r10/</li>
<li>Uneekor official EYE MINI LITE product page, fetched 30 Nov 2026: https://uneekor.com/en-us/products/eye-mini-lite-standalone</li>
<li>Uneekor official Club Optix article, fetched 30 Nov 2026: https://uneekor.com/en-us/blog/club-optix-why-impact-replay-matters</li>
</ul>
""",
)


CONSERVATORY = _page(
    "/golf/golf-simulator-in-a-conservatory/",
    "Can you put a home golf simulator in a UK conservatory?",
    "Only if official placement, official lighting notes and official keep-dry notes for the exact unit you own all still fit. Conservatories are glass rooms, so official sunlight warnings matter more than they do in a solid-walled spare room. Square Golf's official Home wording, already cited on this site, is indoor only, in a room with little or no sunlight, with the front of the monitor not facing sunlight. The official SkyTrak Launch Monitor Tips for Use Guide, fetched 30 Nov 2026, says the unit performs well in overhead sun, but that direct sun into the optic lens can create problems for consistent shot capture, and that you should hit from a covered area if one is available. We have not treated those SkyTrak Launch Monitor sentences as an official ST MAX specification. Official ST MAX care notes already cited on this site say not to allow the unit to get wet and not to expose it to extreme temperatures, without publishing a temperature number. Measure the room against the same official depth, width and ceiling figures used on the room-size guide. We do not invent a lux, temperature or glass-type figure for conservatories.",
    "Golf simulator in a UK conservatory (official sunlight notes)",
    "Conservatory bay",
    GOLF,
    "Official sunlight, indoor-only and keep-dry notes for a UK conservatory golf bay, plus official room figures already on this site. Not a survey or a test.",
    [
        ("Is a conservatory the same as a garden room?", "No. The [[link:/golf/golf-simulator-garden-room/|garden room]] guide is about an outbuilding and official keep-dry notes. A conservatory is usually a glass room attached to the house, so official sunlight notes for camera units and lenses are the main extra constraint."),
        ("Can you use Square Golf Home in a conservatory?", "Only if the official Home conditions are met. Official FAQ wording is that the HOME Edition is indoor only and is not recommended outdoors, and official UK Home wording asks for little or no sunlight, with the front of the monitor not facing sunlight. A bright glass room may fail that official lighting note. We have not tested a conservatory with this unit."),
        ("Do you have a conservatory temperature or humidity target?", "No. Official ST MAX care notes already cited on this site say not to expose the unit to extreme temperatures, but they do not publish a number. We do not invent one."),
    ],
    [
        ("/golf/golf-simulator-garden-room/", "Garden room", "Official indoor and keep-dry notes for an outbuilding."),
        ("/golf/golf-simulator-lighting-and-glare/", "Lighting and glare", "Official sunlight notes and projector contrast."),
        ("/golf/garage-vs-spare-room-vs-loft/", "Garage vs spare room vs loft", "The same official space figures in three other settings."),
        ("/golf/how-to-measure-a-golf-simulator-room/", "How to measure a room", "Where to put the tape, including ceiling and width at the tee."),
        ("/golf/damp-garage-golf-simulator/", "Damp garages", "Official keep-dry notes, with no invented humidity figure."),
    ],
    """<p class="lede">A UK conservatory can look like spare floor for a net or a short-throw screen, but glass walls and a glass roof change the official lighting picture. This page applies official sunlight, indoor-only and keep-dry notes already used on this site, plus official SkyTrak Launch Monitor wording fetched on 30 Nov 2026. It is not a survey of your conservatory, and we have not set a bay up in one.</p>
<div class="callout">Use the official manual for the exact launch monitor and projector you own. Official Square Golf Home sunlight wording must not be copied onto Square Golf Omni. Official SkyTrak Launch Monitor lens-sunlight wording on this page comes from the Tips for Use Guide and is not treated here as an official ST MAX specification.</div>
<h2>Official sunlight and indoor-only notes</h2>
<ul>
<li><strong>Square Golf Home</strong> — official UK Home and FAQ wording already cited on this site: the HOME Edition is indoor only and is not recommended outdoors; keep it out of direct sunlight, in a room with little or no sunlight, and do not point the front of the monitor at sunlight.</li>
<li><strong>SkyTrak Launch Monitor</strong> — official Tips for Use Guide, fetched 30 Nov 2026: the unit "performs well in overhead sun into the system during use"; "direct sun into the optic lens" can create problems for consistent shot capture; "if available, please hit from a covered area." A conservatory with uncovered glass may not be a covered area in the sense of that official note.</li>
<li><strong>SkyTrak ST MAX</strong> — official notes already cited on this site include indoor use, an infrared LED array as the light source, and care wording not to allow the unit to get wet and not to expose it to extreme temperatures. No official temperature number is published in the notes we cite, so we do not invent one, and we do not copy the Launch Monitor lens-sunlight sentences onto ST MAX.</li>
<li><strong>Projectors and impact screens</strong> — keep sunlight off the screen face, as already discussed on [[link:/golf/golf-simulator-lighting-and-glare/|lighting and glare]]. Official throw distances do not change because the room is glass; they still come from official throw ratios on [[link:/compare/golf-simulator-projectors/|projectors compared]].</li>
</ul>
<h2>Measure with the same official figures</h2>
<p>A conservatory still has to meet official depth, width and ceiling figures. Radar units need official distance behind the tee plus official ball-flight depth. Camera units need official side placement and a level hitting surface at the official height. Those figures are collected on the [[link:/golf/room-size-guide/|room size guide]], [[link:/golf/how-to-measure-a-golf-simulator-room/|how to measure a room]] and [[link:/golf/launch-monitor-setup-and-alignment/|setup and alignment]].</p>
<p>Also measure:</p>
<ul>
<li>Ceiling height at the tee, under any roof bars, blinds or pendant lights, from the top of the hitting mat, against official 9 to 10 ft figures already cited for SkyTrak and the official Garmin and Rapsodo layouts.</li>
<li>The official gap behind a screen or net. For a SimSpace screen, the official care guide already cited on this site is 12 to 16 inches from any wall. Follow the maker of the screen or net you actually use if they publish a different clearance.</li>
<li>Doors, radiators and a walkway out of the hitting area, as on the [[link:/golf/golf-simulator-safety-and-neighbours/|safety]] guide. Conservatory glass and low window sills are fragile targets if a ball misses the net.</li>
</ul>
<h2>What we do not invent</h2>
<ul>
<li>No lux, glare or blackout-blind rating of our own.</li>
<li>No conservatory temperature or humidity target.</li>
<li>No claim that a generic camera unit will or will not work under UK winter sun. Quote the official note for the model you own, then measure.</li>
</ul>
<p>If the space is an insulated outbuilding rather than a glass conservatory, use [[link:/golf/golf-simulator-garden-room/|garden room]] and [[link:/golf/damp-garage-golf-simulator/|damp garage]] instead. If you are choosing a monitor around lighting, see [[link:/golf/how-to-choose-a-golf-launch-monitor/|how to choose a launch monitor]].</p>
<h2>Sources</h2>
<ul class="sources">
<li>Official Square Golf UK Home and FAQ wording already cited on this site, including indoor-only and little-or-no-sunlight notes.</li>
<li>Official SkyTrak Launch Monitor Tips for Use Guide, fetched 30 Nov 2026: https://resources.skytrakgolf.com/tips-for-use-guide</li>
<li>Official SkyTrak ST MAX care and indoor notes already cited on this site.</li>
<li>Official SimSpace care guide (6 August 2024) already cited on this site: 12 to 16 inches from any wall for a SimSpace screen.</li>
<li>Official room and placement figures already cited on the room size, measuring and setup guides on this site.</li>
</ul>
""",
)


PROJ = _page(
    "/compare/golf-simulator-projectors/",
    "How do the official specs of the three golf-bay projectors on this site compare?",
    "Official specification pages read on 30 Nov 2026 list the same 1080p (1920x1080) native resolution on all three models we already list. Official throw is 0.69 to 0.83 for the BenQ TH671ST and the BenQ AH700ST, and a fixed 0.49:1 for the Optoma GT1080HDR. Official brightness is 3,000 ANSI lumens for the TH671ST, 4,000 ANSI lumens for the AH700ST, and 3,800 lumens for the GT1080HDR, with Optoma stating that brightness is measured in accordance with ISO 21118. Official light sources are a lamp on the TH671ST and the GT1080HDR, and a laser with a published 20,000-hour light-source life on the AH700ST. Official lamp-life figures for the two lamp models are listed on their specification tables and are not the same as a laser life figure. Dated Amazon UK prices for the same three listings are on the product cards and in the table below. This is not a ranking, and we have not tested any of the projectors.",
    "Golf simulator projectors compared (official specs, UK)",
    "Projectors compared",
    COMPARE,
    "Official BenQ and Optoma specs, worked throw distances already on this site, and dated Amazon UK prices for the three short-throw models. Not a review or a test.",
    [
        ("Which official throw is shortest?", "The official Optoma GT1080HDR specification lists a fixed throw ratio of 0.49:1. Official BenQ specifications for both the TH671ST and the AH700ST list 0.69 to 0.83. Worked 16:9 distances already published on this site are about 1.18 m from a 2.4 m image for the Optoma, and about 1.66 to 1.99 m for the two BenQ models."),
        ("Can you rank the official contrast figures?", "No. Official pages publish contrast as 10,000:1 FOFO for the TH671ST, 3,000,000:1 FOFO for the AH700ST, and 50,000:1 for the GT1080HDR. Those are the makers' published figures. They may not be the same test, so we quote them and do not rank them."),
        ("Are the dated prices a recommendation?", "No. They are Amazon UK snapshots for listings we already track, last checked on 30 Nov 2026 unless a card shows a later date. Confirm the live listing."),
    ],
    [
        ("/golf/golf-simulator-projectors/", "Projector hub", "The three short-throw models, with links to each official-spec page."),
        ("/golf/projector-throw-ratio-and-room-depth/", "Throw ratio and room depth", "How the worked distances are calculated."),
        ("/golf/benq-th671st/", "BenQ TH671ST", "Official 0.69 to 0.83 throw and a dated price."),
        ("/golf/benq-ah700st/", "BenQ AH700ST", "Official laser short-throw model with the same throw range."),
        ("/golf/optoma-gt1080hdr/", "Optoma GT1080HDR", "Official 0.49:1 throw and a dated price."),
    ],
    """<p class="lede">This is a side-by-side of official specifications for the three short-throw projectors already listed on this site, with official pages fetched again on 30 Nov 2026. Worked throw distances are the planning figures already published on [[link:/golf/projector-throw-ratio-and-room-depth/|throw ratio and room depth]]. Dated Amazon UK prices use the existing product cards. We have not tested the projectors, and this is not a ranking.</p>
<div class="callout">Official brightness and contrast figures are quoted as published. Optoma states that its 3,800 lumens figure is measured in accordance with ISO 21118. BenQ publishes ANSI lumens and FOFO contrast. We do not convert one maker's contrast figure into another, and we do not invent a screen-gain or room-lux measurement of our own.</div>
<h2>Official specifications, fetched 30 Nov 2026</h2>
<div class="tbl"><table>
<thead><tr><th scope="col">Model</th><th scope="col">Official resolution</th><th scope="col">Official throw</th><th scope="col">Official brightness</th><th scope="col">Official light source and life</th><th scope="col">Official contrast as published</th><th scope="col">Dated Amazon UK price</th></tr></thead>
<tbody>
<tr><th scope="row">[[buy:benq-th671st|BenQ TH671ST]]</th><td>1080P (1920x1080), native 16:9</td><td>0.69 to 0.83; official zoom ratio 1.2x</td><td>3,000 ANSI lumens</td><td>Lamp. Official life: Normal 4,000 hours, ECO 10,000 hours, SmartEco 10,000 hours, LampSave 15,000 hours</td><td>10,000:1 FOFO</td><td>[[price:benq-th671st]]</td></tr>
<tr><th scope="row">[[buy:benq-ah700st|BenQ AH700ST]]</th><td>1080P (1920x1080), native 16:9</td><td>0.69 to 0.83; official zoom ratio 1.2x</td><td>4,000 ANSI lumens</td><td>Laser. Official light-source life 20,000 hours</td><td>3,000,000:1 FOFO</td><td>[[price:benq-ah700st]]</td></tr>
<tr><th scope="row">[[buy:optoma-gt1080hdr|Optoma GT1080HDR]]</th><td>Full HD 1080p</td><td>Official specification table: 0.49:1 fixed. The same official page also uses "short throw 0.5:1" in marketing copy; the worked distances on this site use the official 0.49:1 table figure</td><td>3,800 lumens (official page: measured in accordance with ISO 21118)</td><td>Lamp. Official life up to 4,000 hours (Bright), 12,000 (Dynamic), 10,000 (Eco), 15,000 (Eco+)</td><td>50,000:1</td><td>[[price:optoma-gt1080hdr]]</td></tr>
</tbody>
</table></div>
<h2>Worked 16:9 distances already on this site</h2>
<p>These are planning figures from official throw ratios, not a survey of your room.</p>
<div class="tbl"><table>
<thead><tr><th scope="col">Image width</th><th scope="col">BenQ 0.69 to 0.83 (TH671ST and AH700ST)</th><th scope="col">Optoma 0.49:1 (GT1080HDR)</th></tr></thead>
<tbody>
<tr><th scope="row">2.0 m</th><td>About 1.38 to 1.66 m</td><td>About 0.98 m</td></tr>
<tr><th scope="row">2.4 m</th><td>About 1.66 to 1.99 m</td><td>About 1.18 m</td></tr>
<tr><th scope="row">2.9 m</th><td>About 2.00 to 2.41 m</td><td>About 1.42 m</td></tr>
</tbody>
</table></div>
<p>The official Optoma specification table also lists a net weight of 6.61 lb and dimensions of 12.44 x 9.61 x 4.25 in. Those official imperial figures already appear on the [[link:/golf/optoma-gt1080hdr/|GT1080HDR]] page. Placement, glare and the official SimSpace 10 to 12 ft standing distance plus 12 to 16 inch wall gap are on [[link:/golf/golf-simulator-projector-placement/|projector placement]], [[link:/golf/golf-simulator-lighting-and-glare/|lighting]] and [[link:/golf/impact-screen-care/|impact screen care]].</p>
[[buy:benq-th671st]]
[[buy:benq-ah700st]]
[[buy:optoma-gt1080hdr]]
<h2>Sources</h2>
<ul class="sources">
<li>Official BenQ TH671ST specifications, fetched 30 Nov 2026: https://www.benq.com/en-us/projector/home-projectors/th671st/spec.html</li>
<li>Official BenQ AH700ST specifications, fetched 30 Nov 2026: https://www.benq.com/en-us/projector/golf/ah700st/spec.html</li>
<li>Official Optoma GT1080HDR product page, fetched 30 Nov 2026: https://www.optomausa.com/product/gt1080hdr</li>
<li>Worked throw distances already published on this site from those official ratios, on the throw-ratio guide and the three model pages.</li>
<li>Amazon UK prices from the existing product cards, last checked 30 Nov 2026 unless a card shows a later date.</li>
</ul>
""",
)


LOFT = _page(
    "/racing/sim-racing-in-a-loft/",
    "What official figures help you plan a sim racing rig in a UK loft or attic?",
    "Use official cockpit sizes, not an invented loft layout. Official Next Level Racing F-GT figures already cited on this site are 140 x 60 x 125 cm in GT mode and 170 x 60 x 100 cm in Formula mode, with a 130 kg maximum; the Formula position is 25 cm lower on those official heights. Official Playseat Challenge ActiFit figures, confirmed again on the official UK page fetched 30 Nov 2026, are 136 x 54 x 96 cm, 9 kg, foldable, with a recommended driver length of 120 cm to 220 cm. That official UK page also says the seat can be set up or stored away in just 10 seconds, even with the steering wheel and pedals attached, and mentions storing it in closets or under beds. The official page we read did not publish a packed-down measurement, so we do not invent a hatch or stair figure. Official Logitech G wording already cited on this site gives a wheelbase ambient range of 10°C to 40°C and describes overheat behaviour; we do not invent a loft temperature. Measure the hatch, stairs and ceiling against the official assembled sizes, and follow any lease or building rule that applies to your home.",
    "Sim racing in a UK loft or attic (official sizes)",
    "Loft or attic racing",
    RACE,
    "Official F-GT and Playseat Challenge sizes, official Logitech 10°C to 40°C range, and gaps where hatch figures are unpublished. Not a survey.",
    [
        ("Is a Formula sitting position lower?", "Yes, on the official F-GT figures already cited on this site: 100 cm high in Formula mode and 125 cm high in GT mode, so 25 cm lower in Formula. You still have to measure your actual ceiling under the collar ties or rafters. The official Formula footprint is also 30 cm longer (170 cm versus 140 cm)."),
        ("What official packed size should you use for a loft hatch?", "The official Playseat UK page we read on 30 Nov 2026 lists the Challenge ActiFit as foldable and 9 kg, and gives the assembled size 136 x 54 x 96 cm, but it did not publish a packed-down measurement in the text we saved. We do not invent a hatch figure. Measure the folded seat you actually have against the hatch and stairs."),
        ("Do lofts need a special temperature figure?", "No unofficial target from us. Official Logitech wording already cited on this site gives a 10°C to 40°C ambient range for the wheelbase, and describes overheat behaviour. A loft can sit outside that range in winter or summer; check the official range for the wheel you own, and do not invent a loft climate figure."),
    ],
    [
        ("/racing/folding-sim-racing-rigs/", "Folding rigs", "Official Challenge size and other fold-away options."),
        ("/racing/sim-racing-in-a-spare-room/", "Spare room", "Official footprints and door-swing checks in a box room."),
        ("/racing/gt-vs-formula-seating/", "GT vs Formula seating", "Official F-GT lengths and heights unpacked."),
        ("/racing/sim-racing-in-a-garage/", "Garage racing", "Official Logitech 10°C to 40°C range already cited."),
        ("/racing/sim-racing-in-a-uk-flat/", "UK flat", "Official footprints plus lease and neighbour notes."),
    ],
    """<p class="lede">A UK loft or attic can look like free floor for a rig, but the useful figures are still the official assembled sizes, official seat height and official temperature range already used on this site. This is not a structural survey. We have not measured joists, hatches or headroom in a loft, and we do not invent those numbers.</p>
<div class="callout">If a building rule, lease or insurer restricts use of a loft, that sits outside this guide. Official hardware figures do not replace those rules. The official Playseat packed size is unpublished on the page we read, so measure the folded seat and the hatch yourself.</div>
<h2>Official footprints and heights</h2>
<div class="tbl"><table>
<thead><tr><th scope="col">Cockpit</th><th scope="col">Official size we cite</th><th scope="col">Why it matters in a loft</th></tr></thead>
<tbody>
<tr><th scope="row">[[buy:playseat-challenge|Playseat Challenge ActiFit]]</th><td>Official UK page, fetched 30 Nov 2026: 136 x 54 x 96 cm, 9 kg, foldable. Official recommended driver length 120 cm to 220 cm (47 to 87 in). Official wording also says it can be set up or stored away in just 10 seconds, even with the steering wheel and pedals attached, and mentions storing it in closets or under beds.</td><td>A lighter, foldable official option if the loft is also used for storage. The official page we read did not publish a packed-down size, so do not use a guessed hatch measurement.</td></tr>
<tr><th scope="row">[[buy:nlr-f-gt|Next Level Racing F-GT]]</th><td>Official figures already cited on this site: 140 x 60 x 125 cm in GT mode, 170 x 60 x 100 cm in Formula mode, 130 kg maximum.</td><td>The official Formula height is 25 cm lower, which may help under a low collar tie, but the official Formula length is 30 cm longer. Measure both layouts. This is a fixed cockpit, not a fold-away seat.</td></tr>
</tbody>
</table></div>
<p>Tape the official length and width on the loft floor, including space to get in and out, and measure height at the sitting position, not only at the hatch. Official GT versus Formula seating notes are on [[link:/racing/gt-vs-formula-seating/|GT vs Formula seating]]. Doorway and stair checks in other tight UK rooms are on [[link:/racing/sim-racing-in-a-uk-flat/|a UK flat]] and [[link:/racing/sim-racing-in-a-spare-room/|a spare room]].</p>
<h2>Official temperature range, not a loft climate target</h2>
<p>Official Logitech wording already cited on [[link:/racing/sim-racing-in-a-garage/|sim racing in a garage]] gives a wheelbase ambient range of 10°C to 40°C and describes overheat behaviour. We repeat that official range here because lofts can get hot in summer and cold in winter, but we do not invent a loft temperature, a ventilation rate or a humidity figure. Check the official range for the wheelbase you actually own.</p>
<h2>What we do not invent</h2>
<ul>
<li>No joist load, floor-board rating or building-regulation figure.</li>
<li>No official packed size for the Challenge ActiFit, because the official UK page we read on 30 Nov 2026 did not publish one.</li>
<li>No noise figure for a loft that sits over a bedroom. See [[link:/golf/golf-simulator-noise-and-neighbours/|golf noise]] for the same approach: planning checks, no invented decibel number.</li>
<li>No combined golf-and-racing loft layout. If both hobbies share a floor, measure each official layout separately on [[link:/racing/golf-and-sim-racing-in-one-room/|golf and sim racing in one room]].</li>
</ul>
[[buy:playseat-challenge]]
[[buy:nlr-f-gt]]
<h2>Sources</h2>
<ul class="sources">
<li>Official Playseat Challenge ActiFit UK product page, fetched 30 Nov 2026: https://www.playseat.com/en-gb/products/playseat-challenge-actifit</li>
<li>Official Next Level Racing F-GT sizes already cited on this site from the official support page: 140 x 60 x 125 cm (GT), 170 x 60 x 100 cm (Formula), 130 kg maximum.</li>
<li>Official Logitech G wheelbase ambient range 10°C to 40°C, already cited on the garage racing guide on this site.</li>
</ul>
""",
)


DCS = _page(
    "/flight/dcs-world-system-requirements/",
    "What official DCS World system requirements did this site record, and when?",
    "On 30 Nov 2026 we read the official DCS World 2.9 download page. Official minimum requirements (LOW graphics settings) are: 64-bit Windows 10; DirectX 11; CPU Intel Core i3 at 2.8 GHz or AMD FX; 16 GB RAM; 250 GB free hard disk space; a discrete NVIDIA or AMD video card with 6 GB; internet activation required. Official recommended requirements (HIGH graphics settings) are: 64-bit Windows 10/11; DirectX 11; CPU Core i5+ at 3+ GHz or AMD FX / Ryzen; 32 GB RAM; 500 GB free space on an SSD, plus extra space for paid content; a discrete NVIDIA or AMD video card with 8 GB VRAM or more; a joystick; internet activation required. Official recommended VR requirements list 64-bit Windows 10; DirectX 11; CPU Core i5+ at 3+ GHz or AMD FX / Ryzen; from 32 GB RAM; 500 GB free space on an SSD; a discrete NVIDIA or AMD video card from 8 GB VRAM; a joystick; internet activation required. The same official page describes DCS World 2.9 as a free-to-play digital battlefield game. Other official DCS pages may show different requirement tables; this page quotes only the official 2.9 download page we fetched on that date. We have not run the software on a test bench.",
    "DCS World official system requirements (UK home flight sim)",
    "DCS World requirements",
    FLIGHT,
    "Official DCS World 2.9 minimum, recommended and VR system requirements, quoted from the official download page fetched on 30 Nov 2026. Not a benchmark or a review.",
    [
        ("Is DCS World the same kind of simulator as Microsoft Flight Simulator 2024?", "No. The official DCS World 2.9 download page, read 30 Nov 2026, describes it as a free-to-play digital battlefield game and a military simulation. Official Microsoft Flight Simulator 2024 and X-Plane 12 requirements stay on their own comparison page. Read both official tables against the computer you actually have."),
        ("Does official DCS wording require a joystick?", "The official recommended (HIGH) table and the official recommended VR table on the 2.9 download page both list a joystick. The official minimum (LOW) table on that same page does not list a joystick. We quote those tables as published and do not add a hardware rule of our own."),
        ("Do you have an official DCS store price?", "The official page we read describes DCS World 2.9 as free-to-play and notes extra space for paid content in the official HIGH table. We have not added a dated catalogue of paid modules, and we do not invent module prices."),
    ],
    [
        ("/flight/msfs-2024-vs-x-plane-12/", "MSFS 2024 vs X-Plane 12", "Official requirements and official store prices for those two simulators."),
        ("/flight/start-here/", "Flight: start here", "The reading order for every flight guide."),
        ("/flight/yokes-vs-sticks-vs-hotas/", "Yokes, sticks and HOTAS", "Official control types, plus dated Amazon UK snapshots added in this batch."),
        ("/flight/room-and-desk-setup/", "Room and desk setup", "Official control sizes and why the computer is part of the plan."),
    ],
    """<p class="lede">This page quotes official DCS World 2.9 system requirements from the official download page we fetched on 30 Nov 2026. It is not a benchmark, and we have not run DCS on a test bench. Other official DCS pages, including some support articles, may list different requirement tables; we do not mix those figures in here.</p>
<div class="callout">Treat official requirements as a snapshot for the day we read the page. Confirm the live official download page before you buy or upgrade a computer. Official hardware-maker compatibility lists are not a substitute for this table, and this table is not a substitute for those lists.</div>
<h2>Official DCS World 2.9 requirements (download page, 30 Nov 2026)</h2>
<div class="tbl"><table>
<thead><tr><th scope="col">Official table</th><th scope="col">Official wording we recorded</th></tr></thead>
<tbody>
<tr><th scope="row">Minimum (LOW graphics settings)</th><td>OS 64-bit Windows 10; DirectX 11; CPU: Intel Core i3 at 2.8 GHz or AMD FX; RAM: 16 GB; free hard disk space: 250 GB; discrete video card NVIDIA/AMD 6 GB; requires internet activation.</td></tr>
<tr><th scope="row">Recommended (HIGH graphics settings)</th><td>OS 64-bit Windows 10/11; DirectX 11; CPU: Core i5+ at 3+ GHz or AMD FX / Ryzen; RAM: 32 GB; free hard disk space: 500 GB on an SSD + extra space for paid content; discrete video card NVIDIA/AMD with 8 GB VRAM+; joystick; requires internet activation.</td></tr>
<tr><th scope="row">Recommended VR (VR graphics settings)</th><td>OS 64-bit Windows 10; DirectX 11; CPU: Core i5+ at 3+ GHz or AMD FX / Ryzen; RAM: from 32 GB; free hard disk space: 500 GB on an SSD; discrete video card NVIDIA/AMD from 8 GB VRAM; joystick; requires internet activation.</td></tr>
</tbody>
</table></div>
<p>The same official page describes Digital Combat Simulator World (DCS World) 2.9 as a free-to-play digital battlefield game. The official HIGH table's "extra space for paid content" is quoted as published; we have not added a module price list.</p>
<h2>How this sits next to official civil-sim requirements</h2>
<p>Official Microsoft Flight Simulator 2024 and official X-Plane 12 requirements, and the official store prices we recorded on 30 Nov 2026, stay on [[link:/flight/msfs-2024-vs-x-plane-12/|MSFS 2024 vs X-Plane 12]]. Compare the official tables yourself. We do not merge them into one "flight sim PC" specification.</p>
<h2>Official control notes that mention DCS World</h2>
<p>The official Turtle Beach UK VelocityOne Flight page, read 30 Nov 2026, lists DCS World among its PC software compatibility names, together with Microsoft Flight Simulator 2024 and 2020 and X-Plane 11 and 12. That is official hardware-page wording, not a test and not an official DCS hardware certification. Dated Amazon UK snapshots for that yoke, and for other flight controls we successfully fetched on 30 Nov 2026, are on [[link:/flight/yokes-vs-sticks-vs-hotas/|yokes, sticks and HOTAS]] and [[link:/flight/rudder-pedals/|rudder pedals]].</p>
<p>The official DCS recommended tables list a joystick. Official control sizes for a desk or a frame are on [[link:/flight/room-and-desk-setup/|room and desk setup]] and [[link:/flight/cockpit-rig-footprint/|cockpit-rig footprint]].</p>
<h2>Sources</h2>
<ul class="sources">
<li>Official DCS World 2.9 download page, fetched 30 Nov 2026: https://www.digitalcombatsimulator.com/en/downloads/world/stable/</li>
<li>Official Turtle Beach UK VelocityOne Flight page, fetched 30 Nov 2026: https://uk.turtlebeach.com/products/velocity-one-flight</li>
<li>Official Microsoft Flight Simulator 2024 and official X-Plane 12 requirements already dated on this site, 30 Nov 2026.</li>
</ul>
""",
)

ROUND13_PAGES = [SWING, CONSERVATORY, PROJ, LOFT, DCS]



def _insert_before_sources(body, html):
    marker = "<h2>Sources</h2>"
    if marker in body and html not in body:
        return body.replace(marker, html + "\n" + marker, 1)
    if html not in body:
        return body + html
    return body


def _add_related(page, rows):
    related = list(page.get("related") or [])
    have = {r[0] for r in related}
    for row in rows:
        if row[0] not in have and row[0] != page.get("path"):
            related.append(row)
            have.add(row[0])
    page["related"] = related


def _replace_once(page, old, new):
    if not page:
        return
    body = page.get("body") or ""
    if old in body and new not in body:
        page["body"] = body.replace(old, new, 1)
    faq = []
    for q, a in page.get("faq") or []:
        faq.append((q, a.replace(old, new) if old in a else a))
    if faq:
        page["faq"] = faq
    da = page.get("direct_answer")
    if da and old in da[1]:
        page["direct_answer"] = (da[0], da[1].replace(old, new))
    for key in ("description", "title"):
        val = page.get(key) or ""
        if old in val:
            page[key] = val.replace(old, new)



def apply_round13_links(pages):
    """Add inbound links, hub tiles, start-here items and flight snapshot wording."""
    by = {p["path"]: p for p in pages}

    golf = by.get("/golf/")
    if golf and "/golf/recording-your-golf-swing/" not in (golf.get("body") or ""):
        needle = (
            '<a class="card tile" href="[[BP]]/golf/golf-simulator-computer-and-devices/">'
            "<div><h3>Computers and devices</h3><p>Official GSPro Windows 10 or 11 wording, plus phone, tablet and built-in screens.</p></div>"
            '<span class="tile-cta">Read device notes &rarr;</span></a>'
        )
        extra = needle + """
<a class="card tile" href="[[BP]]/golf/recording-your-golf-swing/"><div><h3>Swing and impact video</h3><p>Official Rapsodo, Garmin and Uneekor video notes, not a test or a coaching plan.</p></div><span class="tile-cta">Read official video notes &rarr;</span></a>
<a class="card tile" href="[[BP]]/golf/golf-simulator-in-a-conservatory/"><div><h3>Conservatory bay</h3><p>Official sunlight and indoor-only notes for a glass room, plus the same official space figures.</p></div><span class="tile-cta">Read conservatory notes &rarr;</span></a>
"""
        if needle in golf["body"]:
            golf["body"] = golf["body"].replace(needle, extra, 1)

    race = by.get("/racing/")
    if race and "/racing/sim-racing-in-a-loft/" not in (race.get("body") or ""):
        needle = (
            '<a class="card tile" href="[[BP]]/racing/golf-and-sim-racing-in-one-room/"><div><h3>Golf and racing in one room</h3>'
            "<p>Official golf placement and official racing footprints, measured separately.</p></div>"
            '<span class="tile-cta">Read the shared-room notes &rarr;</span></a>'
        )
        extra = needle + """
<a class="card tile" href="[[BP]]/racing/sim-racing-in-a-loft/"><div><h3>Loft or attic racing</h3><p>Official F-GT heights, official Challenge size and weight, and official Logitech temperature range.</p></div><span class="tile-cta">Read the loft notes &rarr;</span></a>
"""
        if needle in race["body"]:
            race["body"] = race["body"].replace(needle, extra, 1)

    compare = by.get("/compare/")
    if compare and "/compare/golf-simulator-projectors/" not in (compare.get("body") or ""):
        needle = (
            '<a class="card tile" href="[[BP]]/racing/wheelbase-torque/"><div><span class="card-tag slate">Official figures</span>'
            "<h3>Wheelbase torque</h3><p>Official newton-metre figures, with gaps called out where none was recorded.</p></div>"
            '<span class="tile-cta">See official Nm &rarr;</span></a>'
        )
        extra = needle + """
  <a class="card tile" href="[[BP]]/compare/golf-simulator-projectors/"><div><span class="card-tag">Official specs</span><h3>Golf projectors compared</h3><p>Official throw, brightness and light-source figures for the three short-throw models we list.</p></div><span class="tile-cta">Compare projectors &rarr;</span></a>
"""
        if needle in compare["body"]:
            compare["body"] = compare["body"].replace(needle, extra, 1)

    flight = by.get("/flight/")
    if flight:
        _replace_once(
            flight,
            "We have not tested hardware or software, and we have not added Amazon UK flight-control snapshots in this first flight section.",
            "We have not tested hardware or software. Dated Amazon UK flight-control snapshots were added on 30 Nov 2026 for listings we could actually fetch.",
        )
        _replace_once(
            flight,
            "We have not recorded Amazon UK snapshots for flight yokes, sticks or pedals yet, so those pages do not show a dated Amazon price.",
            "Dated Amazon UK snapshots for selected yokes, sticks and pedals were recorded on 30 Nov 2026, only where a public listing returned a featured price.",
        )
        _replace_once(
            flight,
            "We have not flown the software on a test bench, and we have not added Amazon UK flight-control cards yet.",
            "We have not flown the software on a test bench. Dated Amazon UK flight-control cards were added on 30 Nov 2026 for the listings we could fetch.",
        )
        if "/flight/dcs-world-system-requirements/" not in (flight.get("body") or ""):
            cockpit = (
                '<a class="card tile" href="[[BP]]/flight/cockpit-rig-footprint/"><div><h3>Cockpit-rig footprint</h3>'
                "<p>Official Next Level Racing Flight Simulator (NLR-S018) floor size, plus a desk-mount alternative.</p></div>"
            )
            body = flight["body"]
            start = body.find(cockpit)
            if start != -1:
                end = body.find("</a>", start)
                if end != -1:
                    tile = body[start:end + 4]
                    extra = tile + """
<a class="card tile" href="[[BP]]/flight/dcs-world-system-requirements/"><div><h3>DCS World requirements</h3><p>Official DCS World 2.9 minimum, recommended and VR tables, fetched 30 Nov 2026.</p></div><span class="tile-cta">Read official DCS tables &rarr;</span></a>
"""
                    flight["body"] = body.replace(tile, extra, 1)
        _add_related(
            flight,
            [
                ("/flight/dcs-world-system-requirements/", "DCS World requirements", "Official 2.9 tables from the download page, 30 Nov 2026."),
                ("/flight/yokes-vs-sticks-vs-hotas/", "Yokes, sticks and HOTAS", "Official control types plus dated Amazon UK snapshots."),
            ],
        )

    start = by.get("/flight/start-here/")
    if start:
        faq = []
        for q, a in start.get("faq") or []:
            if "Have you dated Amazon UK prices" in q or "dated Amazon UK prices for flight hardware" in q:
                a = (
                    "Yes. Public Amazon UK listings we could fetch on 30 Nov 2026 now have dated snapshots "
                    "on the control guides. Official maker or platform store prices keep the date we read those official pages."
                )
            if "Which software page should you read first?" in q and "/flight/dcs-world-system-requirements/" not in a:
                a = (
                    "[[link:/flight/msfs-2024-vs-x-plane-12/|MSFS 2024 vs X-Plane 12]] quotes official requirements and official store prices for those two simulators. "
                    "Official DCS World 2.9 tables, fetched the same day, are on [[link:/flight/dcs-world-system-requirements/|DCS World requirements]]."
                )
            faq.append((q, a))
        if faq:
            start["faq"] = faq
        _replace_once(
            start,
            "This section does not yet include Amazon UK flight-control snapshots. If a page shows a price, it is from an official maker or platform store, in the currency printed on that store, and it may already have changed.",
            "Dated Amazon UK flight-control snapshots were added on 30 Nov 2026 for listings that returned a featured price. Official maker or platform store prices stay in the currency printed on that store, and any snapshot may already have changed.",
        )
        if "/flight/dcs-world-system-requirements/" not in (start.get("body") or ""):
            needle = (
                "<li>[[link:/flight/msfs-2024-vs-x-plane-12/|MSFS 2024 vs X-Plane 12]] — Official system requirements and official store prices recorded on 30 Nov 2026.</li>"
            )
            extra = needle + "\n<li>[[link:/flight/dcs-world-system-requirements/|DCS World requirements]] — Official DCS World 2.9 minimum, recommended and VR tables, fetched 30 Nov 2026.</li>"
            if needle in start["body"]:
                start["body"] = start["body"].replace(needle, extra, 1)
        if "thrustmaster-tca-sidestick" not in (start.get("body") or ""):
            block = """
<h2>4. Dated Amazon UK flight-control snapshots (30 Nov 2026)</h2>
<p>These are public Amazon UK featured prices from the day we fetched the listings. They are snapshots, not live quotes, and they do not claim commission. Official sizes already cited on this site remain the planning figures.</p>
<div class="tbl"><table>
<thead><tr><th scope="col">Control</th><th scope="col">Dated Amazon UK snapshot</th><th scope="col">Official size already cited, or listing note</th></tr></thead>
<tbody>
<tr><th scope="row">[[buy:logitech-flight-yoke|Logitech G Saitek PRO Flight Yoke System]]</th><td>[[price:logitech-flight-yoke]]</td><td>Official yoke 31 cm wide and 46.4 cm long, official throttle 17.5 cm wide</td></tr>
<tr><th scope="row">[[buy:honeycomb-alpha|Honeycomb Alpha Flight Controls]]</th><td>[[price:honeycomb-alpha]]</td><td>Official 273 mm wide and 410 mm deep, not including the mounting plate or clamp</td></tr>
<tr><th scope="row">[[buy:thrustmaster-tca-sidestick|Thrustmaster TCA Sidestick Airbus Edition]]</th><td>[[price:thrustmaster-tca-sidestick]]</td><td>Official 195 x 195 mm on the desk, 225 mm high</td></tr>
<tr><th scope="row">[[buy:turtle-beach-velocityone-flight|Turtle Beach VelocityOne Flight]]</th><td>[[price:turtle-beach-velocityone-flight]]</td><td>Official Xbox Series X|S, Xbox One and Windows 10/11 notes; official wording is not compatible with Xbox Cloud Streaming</td></tr>
<tr><th scope="row">[[buy:turtle-beach-velocityone-flightstick|Turtle Beach VelocityOne Flightstick]]</th><td>[[price:turtle-beach-velocityone-flightstick]]</td><td>Listing figures only in this batch; not the same product as the VelocityOne Flight yoke</td></tr>
<tr><th scope="row">[[buy:honeycomb-charlie|Honeycomb Charlie Rudder Pedals]]</th><td>[[price:honeycomb-charlie]]</td><td>Official 498 mm wide and 457 mm deep on the floor</td></tr>
</tbody>
</table></div>
"""
            closes = [
                "<p>If you would rather start with a golf bay or a racing rig, use [[link:/golf/start-here/|home golf: start here]] or [[link:/racing/start-here/|sim racing: start here]]. If one room has to hold more than one hobby, see [[link:/compare/one-room-three-sims/|golf, racing and flight in one room]].</p>",
                "<p>If you would rather start with a golf bay or a racing rig, use [[link:/golf/start-here/|home golf: start here]] or [[link:/racing/start-here/|sim racing: start here]].</p>",
            ]
            inserted = False
            for close in closes:
                if close in start["body"]:
                    start["body"] = start["body"].replace(close, block + close, 1)
                    inserted = True
                    break
            if not inserted:
                start["body"] += block
        _add_related(
            start,
            [
                ("/flight/dcs-world-system-requirements/", "DCS World requirements", "Official 2.9 tables, fetched 30 Nov 2026."),
                ("/flight/yokes-vs-sticks-vs-hotas/", "Yokes, sticks and HOTAS", "Dated Amazon UK snapshots sit on this guide."),
            ],
        )

    controls = by.get("/flight/yokes-vs-sticks-vs-hotas/")
    if controls and "thrustmaster-tca-sidestick" not in (controls.get("body") or ""):
        html = """
<h2>Dated Amazon UK snapshots (30 Nov 2026)</h2>
<p>These cards are public Amazon UK featured prices from the day we fetched the listings. Official desk sizes already cited on this site remain the planning figures. The VelocityOne Flight official Xbox and Windows notes are quoted on the product card; the Flightstick is a different product and is listing-only in this batch.</p>
[[buy:logitech-flight-yoke]]
[[buy:honeycomb-alpha]]
[[buy:thrustmaster-tca-sidestick]]
[[buy:turtle-beach-velocityone-flight]]
[[buy:turtle-beach-velocityone-flightstick]]
"""
        controls["body"] = _insert_before_sources(controls["body"], html)
        _add_related(
            controls,
            [
                ("/flight/dcs-world-system-requirements/", "DCS World requirements", "Official 2.9 tables, including the official joystick note on the recommended lists."),
                ("/flight/start-here/", "Flight: start here", "A table of the same dated snapshots."),
            ],
        )

    pedals = by.get("/flight/rudder-pedals/")
    if pedals and "honeycomb-charlie" not in (pedals.get("body") or ""):
        html = """
<h2>Dated Amazon UK snapshot (30 Nov 2026)</h2>
<p>The official Honeycomb Charlie floor size already cited on this site is 498 mm wide and 457 mm deep. The card below is the public Amazon UK featured price from the day we fetched the listing.</p>
[[buy:honeycomb-charlie]]
"""
        pedals["body"] = _insert_before_sources(pedals["body"], html)

    desk = by.get("/flight/room-and-desk-setup/")
    if desk and "/flight/yokes-vs-sticks-vs-hotas/" in (desk.get("body") or "") and "Dated Amazon UK snapshots for several" not in (desk.get("body") or ""):
        html = """
<p>Dated Amazon UK snapshots for several of the same controls, fetched 30 Nov 2026, are now on [[link:/flight/yokes-vs-sticks-vs-hotas/|yokes, sticks and HOTAS]] and [[link:/flight/rudder-pedals/|rudder pedals]]. Official sizes above remain the planning figures.</p>
"""
        desk["body"] = _insert_before_sources(desk["body"], html)
        _add_related(
            desk,
            [("/flight/dcs-world-system-requirements/", "DCS World requirements", "Official computer tables, fetched 30 Nov 2026.")],
        )

    soft = by.get("/flight/msfs-2024-vs-x-plane-12/")
    if soft:
        html = """
<p>Official DCS World 2.9 requirements, quoted from the official download page fetched on the same day, are on [[link:/flight/dcs-world-system-requirements/|DCS World requirements]]. We keep that table separate because official DCS wording describes a military simulation, not a substitute for the official MSFS 2024 or X-Plane 12 tables.</p>
"""
        soft["body"] = _insert_before_sources(soft.get("body") or "", html)
        _add_related(
            soft,
            [("/flight/dcs-world-system-requirements/", "DCS World requirements", "Official 2.9 minimum, recommended and VR tables.")],
        )


    golf_start = by.get("/golf/start-here/")
    if golf_start:
        if "/golf/golf-simulator-in-a-conservatory/" not in golf_start["body"]:
            needle = (
                '<li>[[link:/golf/golf-simulator-garden-room/|Garden room]] — Official indoor and keep-dry notes in an outbuilding.</li>'
            )
            extra = needle + "\n<li>[[link:/golf/golf-simulator-in-a-conservatory/|Conservatory]] — Official sunlight and indoor-only notes for a glass room, plus the same official space figures.</li>"
            if needle in golf_start["body"]:
                golf_start["body"] = golf_start["body"].replace(needle, extra, 1)
        if "/golf/recording-your-golf-swing/" not in golf_start["body"]:
            needle = (
                '<li>[[link:/golf/launch-monitor-setup-and-alignment/|Setup and alignment]] — Official placement and alignment notes.</li>'
            )
            extra = needle + "\n<li>[[link:/golf/recording-your-golf-swing/|Swing and impact video]] — Official Rapsodo, Garmin and Uneekor video notes, not coaching.</li>"
            if needle in golf_start["body"]:
                golf_start["body"] = golf_start["body"].replace(needle, extra, 1)
        if "/compare/golf-simulator-projectors/" not in golf_start["body"]:
            import re
            needle = (
                '<li>[[link:/golf/golf-simulator-projectors/|Golf simulator projectors]] — The three short-throw models we list.</li>'
            )
            if needle not in golf_start["body"]:
                m = re.search(r"<li>\[\[link:/golf/golf-simulator-projectors/\|[^\]]+\]\][^<]*</li>", golf_start["body"])
                if m:
                    needle = m.group(0)
            extra = needle + "\n<li>[[link:/compare/golf-simulator-projectors/|Projectors compared]] — Official throw, brightness and light-source figures, plus dated prices.</li>"
            if needle in golf_start["body"]:
                golf_start["body"] = golf_start["body"].replace(needle, extra, 1)

    race_start = by.get("/racing/start-here/")
    if race_start and "/racing/sim-racing-in-a-loft/" not in race_start["body"]:
        import re
        needle = (
            '<li>[[link:/racing/sim-racing-in-a-spare-room/|Spare room]] — Official footprints and door-swing checks for a UK box room.</li>'
        )
        if needle not in race_start["body"]:
            m = re.search(r"<li>\[\[link:/racing/sim-racing-in-a-spare-room/\|[^\]]+\]\][^<]*</li>", race_start["body"])
            if m:
                needle = m.group(0)
        extra = needle + "\n<li>[[link:/racing/sim-racing-in-a-loft/|Loft or attic]] — Official F-GT heights, official Challenge size, and official Logitech temperature range.</li>"
        if needle in race_start["body"]:
            race_start["body"] = race_start["body"].replace(needle, extra, 1)

    changelog = by.get("/updated/")
    if changelog and "Round 13" not in (changelog.get("body") or ""):
        needle = "<h2>30 Nov 2026</h2>\n<ul>"
        extra = needle + """
<li>Round 13 later the same day: added official-source guides for swing and impact video, a conservatory bay, a side-by-side official projector comparison, sim racing in a loft or attic, and official DCS World 2.9 system requirements. Added dated Amazon UK flight-control snapshots for six listings that returned a featured price. Replaced leftover unsourced "at least 30 cm" screen-buffer wording with the official SimSpace 12 to 16 inch wall gap already cited on this site.</li>
"""
        if needle in changelog["body"]:
            changelog["body"] = changelog["body"].replace(needle, extra, 1)
        _replace_once(
            changelog,
            "No Amazon UK flight-control snapshots were added in this batch.",
            "Amazon UK flight-control snapshots were added later the same day, in a later batch, for listings that returned a featured price.",
        )

    extras = {
        "/golf/golf-simulator-lighting-and-glare/": (
            "<p>Official sunlight notes for a glass room, including official Square Golf Home wording and official SkyTrak Launch Monitor lens-sunlight wording fetched on 30 Nov 2026, are collected on [[link:/golf/golf-simulator-in-a-conservatory/|a conservatory bay]].</p>",
            [("/golf/golf-simulator-in-a-conservatory/", "Conservatory bay", "Official sunlight and indoor-only notes in a glass room.")],
        ),
        "/golf/golf-simulator-garden-room/": (
            "<p>If the space is a glass conservatory rather than an outbuilding, official sunlight notes are on [[link:/golf/golf-simulator-in-a-conservatory/|a conservatory bay]].</p>",
            [("/golf/golf-simulator-in-a-conservatory/", "Conservatory bay", "Official sunlight notes for a glass room.")],
        ),
        "/golf/garage-vs-spare-room-vs-loft/": (
            "<p>A glass conservatory is a fourth setting with official sunlight notes of its own, on [[link:/golf/golf-simulator-in-a-conservatory/|a conservatory bay]].</p>",
            [("/golf/golf-simulator-in-a-conservatory/", "Conservatory bay", "Official sunlight and indoor-only notes.")],
        ),
        "/golf/rapsodo-mlm2pro/": (
            "<p>Official Impact Vision, Shot Vision and phone-or-tablet angle wording, fetched again on 30 Nov 2026, is gathered on [[link:/golf/recording-your-golf-swing/|recording your golf swing]].</p>",
            [("/golf/recording-your-golf-swing/", "Swing and impact video", "Official Rapsodo, Garmin and Uneekor video notes.")],
        ),
        "/golf/garmin-approach-r10/": (
            "<p>Official 17 October 2025 Garmin blog wording about recording your own swing with stats overlaid, and Garmin Golf membership for cloud storage, is on [[link:/golf/recording-your-golf-swing/|recording your golf swing]].</p>",
            [("/golf/recording-your-golf-swing/", "Swing and impact video", "Official Garmin R10 phone-clip wording from the 17 Oct 2025 blog.")],
        ),
        "/golf/garmin-approach-r50/": (
            "<p>Official 17 October 2025 Garmin blog wording about high-speed impact videos on the R50 is on [[link:/golf/recording-your-golf-swing/|recording your golf swing]]. Official Home Tee Hero putting wording from the same blog stays on the putting guides; we do not claim putting for the R10.</p>",
            [("/golf/recording-your-golf-swing/", "Swing and impact video", "Official R50 impact-video wording from the 17 Oct 2025 blog.")],
        ),
        "/golf/garmin-approach-r10-vs-r50/": (
            "<p>The same official blog's swing-clip and impact-video wording is collected on [[link:/golf/recording-your-golf-swing/|recording your golf swing]].</p>",
            [("/golf/recording-your-golf-swing/", "Swing and impact video", "Official Garmin video wording, kept separate from putting claims.")],
        ),
        "/golf/uneekor/": (
            "<p>Official Club Optix impact-video wording, including the official EYE MINI LITE dual high-speed camera note fetched on 30 Nov 2026, is on [[link:/golf/recording-your-golf-swing/|recording your golf swing]]. Official pages we read did not publish a Club Optix frame rate, so none is invented there.</p>",
            [("/golf/recording-your-golf-swing/", "Swing and impact video", "Official Uneekor Club Optix wording, with no invented frame rate.")],
        ),
        "/golf/golf-simulator-projectors/": (
            "<p>A side-by-side of official specifications fetched on 30 Nov 2026, including official brightness, light source and contrast as published, is on [[link:/compare/golf-simulator-projectors/|golf simulator projectors compared]].</p>",
            [("/compare/golf-simulator-projectors/", "Projectors compared", "Official throw, brightness and light-source figures.")],
        ),
        "/golf/benq-th671st/": (
            "<p>Official specifications for this model sit next to the AH700ST and the GT1080HDR on [[link:/compare/golf-simulator-projectors/|projectors compared]].</p>",
            [("/compare/golf-simulator-projectors/", "Projectors compared", "Official specs and dated prices for all three models.")],
        ),
        "/golf/benq-ah700st/": (
            "<p>Official specifications for this model sit next to the TH671ST and the GT1080HDR on [[link:/compare/golf-simulator-projectors/|projectors compared]].</p>",
            [("/compare/golf-simulator-projectors/", "Projectors compared", "Official specs and dated prices for all three models.")],
        ),
        "/golf/optoma-gt1080hdr/": (
            "<p>Official specifications for this model sit next to the two BenQ short-throw units on [[link:/compare/golf-simulator-projectors/|projectors compared]].</p>",
            [("/compare/golf-simulator-projectors/", "Projectors compared", "Official specs and dated prices for all three models.")],
        ),
        "/golf/projector-throw-ratio-and-room-depth/": (
            "<p>The same official ratios and worked distances are tabulated with official brightness and light-source figures on [[link:/compare/golf-simulator-projectors/|projectors compared]].</p>",
            [("/compare/golf-simulator-projectors/", "Projectors compared", "Official throw next to official brightness and light source.")],
        ),
        "/racing/sim-racing-in-a-spare-room/": (
            "<p>If the room is a loft or attic, official F-GT heights, official Challenge size and official Logitech temperature range are on [[link:/racing/sim-racing-in-a-loft/|sim racing in a loft or attic]].</p>",
            [("/racing/sim-racing-in-a-loft/", "Loft or attic", "Official sizes and the gaps where hatch figures are unpublished.")],
        ),
        "/racing/folding-sim-racing-rigs/": (
            "<p>Official Playseat UK wording fetched again on 30 Nov 2026, including the 9 kg weight, 10-second set-up wording and the unpublished packed size, is also used on [[link:/racing/sim-racing-in-a-loft/|sim racing in a loft or attic]].</p>",
            [("/racing/sim-racing-in-a-loft/", "Loft or attic", "Official Challenge figures in a loft context.")],
        ),
        "/racing/gt-vs-formula-seating/": (
            "<p>The official 25 cm lower Formula height is one of the official figures used on [[link:/racing/sim-racing-in-a-loft/|sim racing in a loft or attic]].</p>",
            [("/racing/sim-racing-in-a-loft/", "Loft or attic", "Official F-GT heights under a low ceiling, without invented headroom.")],
        ),
        "/racing/sim-racing-in-a-garage/": (
            "<p>The same official Logitech 10°C to 40°C wheelbase range is also cited on [[link:/racing/sim-racing-in-a-loft/|sim racing in a loft or attic]], again without an invented room-temperature target.</p>",
            [("/racing/sim-racing-in-a-loft/", "Loft or attic", "Official temperature range, official sizes, no invented loft climate.")],
        ),
        "/golf/impact-screen-care/": (
            "<p>The official SimSpace 12 to 16 inch wall gap is also the clearance we now use in place of earlier unsourced screen-buffer wording on planning pages. That official figure is for SimSpace screens; follow the maker of the screen or net you actually use if they publish a different clearance.</p>",
            [("/compare/golf-simulator-projectors/", "Projectors compared", "Official throw and brightness next to screen-distance planning.")],
        ),
        "/compare/one-room-three-sims/": (
            "<p>Official DCS World 2.9 computer tables, fetched 30 Nov 2026, are on [[link:/flight/dcs-world-system-requirements/|DCS World requirements]]. Dated Amazon UK flight-control snapshots from the same day are on [[link:/flight/start-here/|flight: start here]].</p>",
            [("/flight/dcs-world-system-requirements/", "DCS World requirements", "Official 2.9 tables, kept separate from official MSFS and X-Plane figures."),
             ("/racing/sim-racing-in-a-loft/", "Loft or attic racing", "Official cockpit heights and official Logitech temperature range.")],
        ),
        "/flight/budget-tiers/": (
            "<p>Dated Amazon UK flight-control snapshots, which are separate from the official store prices on this page, are on [[link:/flight/start-here/|flight: start here]] and [[link:/flight/yokes-vs-sticks-vs-hotas/|yokes, sticks and HOTAS]]. Official DCS World 2.9 tables are on [[link:/flight/dcs-world-system-requirements/|DCS World requirements]].</p>",
            [("/flight/dcs-world-system-requirements/", "DCS World requirements", "Official 2.9 computer tables, fetched 30 Nov 2026."),
             ("/flight/start-here/", "Flight: start here", "Dated Amazon UK snapshots, kept separate from official store prices.")],
        ),
        "/flight/throttle-quadrants/": (
            "<p>Dated Amazon UK snapshots for the Logitech Flight Yoke System, which includes the official 17.5 cm throttle already cited here, and for other yokes and sticks, are on [[link:/flight/yokes-vs-sticks-vs-hotas/|yokes, sticks and HOTAS]].</p>",
            [("/flight/yokes-vs-sticks-vs-hotas/", "Yokes, sticks and HOTAS", "Dated Amazon UK snapshots added 30 Nov 2026.")],
        ),
        "/flight/msfs-2024-vr/": (
            "<p>Official DCS World 2.9 recommended VR tables, quoted from the official download page fetched on 30 Nov 2026, are on [[link:/flight/dcs-world-system-requirements/|DCS World requirements]]. Those official DCS figures are not Microsoft Flight Simulator 2024 requirements.</p>",
            [("/flight/dcs-world-system-requirements/", "DCS World requirements", "Official DCS VR table, kept separate from official MSFS 2024 VR wording.")],
        ),
    }
    for path, (html, rel) in extras.items():
        page = by.get(path)
        if not page:
            continue
        if html:
            page["body"] = _insert_before_sources(page.get("body") or "", html)
        _add_related(page, rel)
