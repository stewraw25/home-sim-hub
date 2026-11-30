# Round 7 long-tail UK guides. Official or already-cited figures only.
# No blocked superlatives, invented tests, ratings, reviews, photos, prices or stats.

GOLF = [("Home golf", "/golf/")]
RACE = [("Sim racing", "/racing/")]

BALLS = dict(
    path="/golf/golf-balls-for-a-simulator/",
    direct_answer=(
        "Which golf balls do you need for a home golf simulator?",
        "It depends on the launch monitor. Official SkyTrak ST MAX guidance is a clean, white ball on the red laser dot, with a logo or other marking facing the lens for spin. Official Rapsodo MLM2PRO FAQ wording is that the unit works with any type of golf ball, but a Titleist or Callaway RPT ball is required to show spin numbers, and foam or plastic balls are not captured. Garmin and Titleist describe Titleist RCT balls as validated for indoor use with the Approach R10; the Approach R50 is a camera unit. Square Golf's official FAQ says white or light-coloured commercial balls can be used, with predicted spin, and that a dedicated ball or the supplied club sticker is used for spin data. We have not tested balls, and we list no ball prices.",
    ),
    title="Golf balls for a home golf simulator (UK)",
    short="Golf balls for a simulator",
    crumbs=GOLF,
    type="article",
    description="Official ball notes for SkyTrak ST MAX, Rapsodo MLM2PRO, Garmin Approach R10 and R50, and Square Golf, plus a SimSpace unmarked-ball care note. No ball prices or tests.",
    faq=[
        ("Do you always need a special marked ball indoors?", "No. It depends on the monitor. A camera unit such as the SkyTrak ST MAX official guide asks for a clean, white ball with a logo or marking facing the lens. Rapsodo's official MLM2PRO FAQ says any golf ball works for ball speed, launch and carry, but a Titleist or Callaway RPT ball is required to show spin numbers. Titleist lists the Approach R10 among devices validated with RCT balls indoors."),
        ("Can you use foam or plastic practice balls?", "Rapsodo's official MLM2PRO FAQ says the unit will not capture data with foam or plastic balls. For other brands, check the current official manual. We have not tested practice balls."),
        ("What if your impact screen maker asks for unmarked balls?", "SimSpace's official care guide (6 August 2024) asks for new, unmarked balls on its screens. That can sit awkwardly with a monitor that wants a marked or patterned ball for spin. Follow both current official guides, and do not assume one overrides the other."),
    ],
    related=[
        ("/compare/radar-vs-camera-launch-monitors/", "Radar vs camera", "Why some indoor radar units discuss marked balls for spin."),
        ("/golf/golf-simulator-software/", "Software and subscriptions", "Spin metrics can also depend on a membership, as Rapsodo notes."),
        ("/golf/impact-screen-care/", "Impact screen care", "SimSpace asks for new, unmarked balls on its screens."),
        ("/golf/launch-monitor-glossary/", "Launch monitor glossary", "Spin, smash factor and other terms."),
        ("/golf/garmin-r10-vs-rapsodo-mlm2pro/", "Garmin R10 vs Rapsodo MLM2PRO", "Two behind-the-ball units, now with a clearer RPT note."),
    ],
    body='''<p class="lede">The ball you hit matters as much as the monitor, but the official advice is not the same for every unit. The notes below come from makers' current pages and manuals. We have not tested balls, we list no ball prices, and this is not a ranking.</p>
<h2>By launch monitor, from official pages</h2>
<div class="tbl"><table>
<thead><tr><th>Launch monitor</th><th>Official ball note</th><th>Source</th></tr></thead>
<tbody>
<tr><td>[[buy:skytrak-st-max|SkyTrak ST MAX]]</td><td>Place a clean, white golf ball on the red laser dot (or the base of a tee on the dot). For spin results, the official user guide says to use some kind of marking on the ball, such as its brand logo, facing toward the lens before you hit.</td><td>Official SkyTrak ST MAX user guide (PDF)</td></tr>
<tr><td>[[buy:rapsodo-mlm2pro|Rapsodo MLM2PRO]]</td><td>The official FAQ says the MLM2PRO works with any type of golf ball. A Titleist or Callaway RPT ball is required to show spin numbers, used indoors, with the ball selected in session set-up. The same FAQ says foam or plastic balls are not captured, and that spin metrics also need a membership. Extra RPT balls are sold on Rapsodo.com.</td><td>Official Rapsodo golf FAQ, MLM2PRO section</td></tr>
<tr><td>[[buy:garmin-approach-r10|Garmin Approach R10]]</td><td>Garmin and Titleist describe Titleist RCT (Radar Capture Technology) balls for indoor use with the R10. Titleist's official RCT page lists the Approach R10 among devices validated with RCT indoors, and says the device needs current firmware. A Garmin blog comparing the R10 and R50 says that, indoors, radar units measure total spin if you use Titleist RCT balls, and calculate spin axis from launch direction and club path.</td><td>Titleist RCT page; Garmin Approach R50 vs R10 blog; Garmin newsroom note on R10 and RCT</td></tr>
<tr><td>[[buy:garmin-approach-r50|Garmin Approach R50]]</td><td>The same Garmin blog describes the R50 as a camera unit that can measure total spin and spin axis indoors and outdoors. Titleist's published RCT validated list, when we read it, named the Approach R10 and not the R50. Check Garmin's current manual for any later ball note.</td><td>Garmin Approach R50 vs R10 blog; Titleist RCT page</td></tr>
<tr><td>[[buy:square-golf-indoor|Square Golf HOME / indoor]]</td><td>Official Square Golf FAQ wording: you can use white or light-coloured commercial golf balls, which provide predicted spin rates based on statistics; a dedicated club sticker is used to calculate spin axis. The official Home Edition troubleshooting FAQ says to use a brightly coloured ball and avoid dark grey balls, that reflective shoes or clothing may interfere, that spin rate needs a dedicated golf ball or the supplied club sticker, and that dedicated balls are consumables whose printed markings may wear off.</td><td>Official Square Golf FAQ, "Can I use regular golf balls?"; official FAQ-TS-HE</td></tr>
</tbody>
</table></div>
<p>We did not find a required ball type in the Shot Scope LM1 or Bushnell LPi official materials we have already used on this site. Check those makers' current pages before you buy a special ball for them. FlightScope and other brands on the [[link:/compare/|compare hub]] also have their own indoor spin notes; use the official page for the model you own.</p>
<h2>RPT is not the same as RCT</h2>
<p>RPT (Rapsodo Precision Technology) is the patterned Titleist or Callaway ball named in Rapsodo's official MLM2PRO FAQ. RCT is Titleist's Radar Capture Technology ball, with an internal marker, named on Titleist's official RCT page and in Garmin's R10 materials. They are different products. Do not assume a ball sold for one system will provide spin on the other. We have not tested either.</p>
<h2>Range balls, foam balls and screen care</h2>
<p>Rapsodo's official MLM2PRO FAQ says a range ball will fly shorter, generate less spin and produce less ball speed than a standard golf ball, and that foam or plastic balls are not captured. SkyTrak's official ST MAX guide still starts from a clean, white golf ball on the laser dot.</p>
<p>If you hit into a SimSpace screen, the official care guide dated 6 August 2024 asks for new, unmarked balls and clean clubs. That is a screen-care instruction, not a launch-monitor spin instruction. If your monitor wants a marked or patterned ball, read both official guides rather than guessing. See [[link:/golf/impact-screen-care/|impact screen care]].</p>
<p>Pick the monitor first, with the [[link:/golf/planning-a-home-golf-simulator/|planning order]], then read that maker's current ball page. Software terms that can also affect which numbers you see are on [[link:/golf/golf-simulator-software/|golf simulator software]].</p>
<h2>Sources</h2><ul class="sources">
<li>SkyTrak ST MAX user guide (PDF), ball placement and spin set-up tip: https://resources.skytrakgolf.com/hubfs/ST%20MAX%20USER%20GUIDE.pdf</li>
<li>Rapsodo golf FAQ, MLM2PRO ball and spin questions: https://rapsodo.com/pages/frequently-asked-golf-questions-faq</li>
<li>Titleist, RCT golf balls, validated launch monitors: https://www.titleist.com/rct</li>
<li>Garmin, "3 key differences between Garmin Approach R50 and R10": https://www.garmin.com/en-US/blog/outdoor/3-key-differences-between-garmin-approach-r50-and-r10/</li>
<li>Garmin newsroom, Approach R10 integration with Titleist RCT balls, 8 September 2022: https://www.garmin.com/en-US/newsroom/press-release/sports-fitness/garmin-announces-approach-r10-integration-with-titleist-golf-balls/</li>
<li>Square Golf, "Can I use regular golf balls?": https://squaregolf.zendesk.com/hc/en-gb/articles/5303322594079-Can-I-use-regular-golf-balls</li>
<li>Square Golf, Home Edition troubleshooting FAQ (ball colour, dedicated balls, club sticker): https://squaregolf.com/pages/faq-ts-he</li>
<li>SimSpace official care guide, 6 August 2024, cited on the impact screen care page.</li>
</ul>''',
)

MEASURE = dict(
    path="/golf/how-to-measure-a-golf-simulator-room/",
    direct_answer=(
        "How do you measure a UK room for a golf simulator?",
        "Measure in this order: ceiling height from the top of the hitting mat to the lowest obstruction; width at the hitting position; then depth from behind the planned tee to the net or screen, plus the official gap behind that catch. Compare those figures with the makers' published numbers already cited on this site: SkyTrak's official plan-your-space page, re-read 30 Nov 2026, discusses 9 to 10 ft of height and generally suggests 12 ft of width; Rapsodo discusses 9 ft for some golfers around 5 ft 8 in, and more height for taller players, plus its indoor depth for the MLM2PRO. Do a slow driver swing test. We have not invented a standard UK room size.",
    ),
    howto=dict(
        name="How to measure a UK room for a home golf simulator",
        steps=[
            ("Mark the hitting position", "Put the hitting mat where you expect to stand and hit. All later measurements start from this spot, not from an empty floor plan."),
            ("Measure ceiling height from the mat", "Measure from the top of the mat to the lowest obstruction: a garage door track, opener, beam, light or hatch, not only the plasterboard. Mats add thickness; the listed GIRAFFYCO mat is 31 mm."),
            ("Measure width at the tee", "Measure the clear width at standing height, including space for a left-handed or shared bay if you need one. SkyTrak discusses an extra 1 to 2 ft in that case."),
            ("Measure depth in two parts", "Measure from the planned tee to the net or screen, then the gap behind the catch, then any space needed behind a radar unit. Add those parts; do not treat throw distance as the whole room."),
            ("Compare with official figures and do a swing test", "Use the maker figures on the room size and ceiling height guides, then make a slow driver swing from the mat, including the follow-through."),
        ],
    ),
    title="How to measure a golf simulator room (UK)",
    short="How to measure a room",
    crumbs=GOLF,
    type="article",
    description="How to measure golf simulator ceiling height, width and depth from the hitting mat, using official SkyTrak, Rapsodo and Garmin figures.",
    faq=[
        ("Should you measure from the floor or the hitting mat?", "Measure ceiling height from the top of the hitting mat to the lowest obstruction. The mat adds thickness, and garage door tracks often sit lower than the ceiling board."),
        ("Is projector throw distance the same as room depth?", "No. Throw distance is lens to image. You still need a hitting area, the official gap behind a net or screen, and any behind-the-ball radar distance. Those are separate measurements."),
        ("What if the room is a loft or a flat?", "Use the same official height, width and depth figures. A loft also needs a check of the eaves and hatch; a flat also needs a check of the lease or building rules. See the room-type and UK flat guides. We do not publish a standard hatch size or a noise figure."),
    ],
    related=[
        ("/golf/room-size-guide/", "Room size guide", "Official height, width and depth figures, plus the room checker."),
        ("/golf/golf-simulator-ceiling-height/", "Ceiling height", "How to measure to tracks, beams and lights."),
        ("/golf/planning-a-home-golf-simulator/", "Planning order", "Measure first, then choose a monitor type."),
        ("/golf/projector-throw-ratio-and-room-depth/", "Throw ratio and room depth", "Official short-throw distances, which are not a full room depth."),
        ("/golf/garage-vs-spare-room-vs-loft/", "Garage, spare room or loft", "The same official figures in each setting."),
    ],
    body='''<p class="lede">A tape measure and a slow practice swing will tell you more than a product page. This sequence uses only official SkyTrak, Rapsodo and Garmin figures already cited on the [[link:/golf/room-size-guide/|room size guide]] and the [[link:/golf/golf-simulator-ceiling-height/|ceiling height]] guide. It is not a test of any bay, and we do not invent a standard UK garage or spare-room size.</p>
<h2>What to measure, in order</h2>
<ol>
<li><strong>Hitting position.</strong> Place the mat where you will actually stand. Later numbers are useless if they were taken in the middle of an empty room.</li>
<li><strong>Ceiling height.</strong> From the top of the mat to the lowest thing overhead. SkyTrak discusses 10 ft (3.05 m) as typically ample and says many golfers manage with 9 ft (2.74 m). Rapsodo says 9 ft may suit golfers around 5 ft 8 in and under, while taller players may need 10 or 11 ft (3.05 to 3.35 m). Garmin manuals ask for adequate height with nothing in the swing.</li>
<li><strong>Width at the tee.</strong> SkyTrak's official plan-your-space page, re-read 30 Nov 2026, generally suggests 12 ft of width for a more spacious feel, plus 1 to 2 ft if left- and right-handed golfers share the bay. Measure at standing height, not only at skirting-board level, especially under a sloped ceiling.</li>
<li><strong>Depth.</strong> Split it: space behind the tee for a radar unit if you use one, the hitting area, the official gap behind the net or screen, and, if you project a picture, the projector's throw distance as a separate sum. Official behind-the-ball figures already cited on this site include Garmin Approach R10 at 6 to 8 ft (1.8 to 2.4 m) behind the tee and at least 8 ft (2.4 m) from tee to net, and the official Rapsodo golf FAQ fetched 30 Nov 2026, which places the MLM2PRO 7.5 ft behind the ball with at least 8 ft to the net, a little more than 15 ft in total. Taller players may need to place the device further back to capture their entire swing video, on that same official FAQ. Use the current official page for the model you are buying, and do not mix older FAQ wording into one invented average.</li>
</ol>
<h2>Then compare, and swing-test</h2>
<p>Write the three measurements down and compare them with the maker's current page, not with a social-media shortcut. Then stand on the mat and make a slow driver swing, including the follow-through, so a track, light or beam is not waiting at the top of the arc.</p>
<p>If you already know the room type, the [[link:/golf/garage-vs-spare-room-vs-loft/|garage vs spare room vs loft]] guide applies the same official figures to each setting. A [[link:/golf/golf-simulator-in-a-uk-flat/|UK flat]] has the same space checks, plus the building's own rules. Projector distances are on [[link:/golf/projector-throw-ratio-and-room-depth/|throw ratio and room depth]]; they do not replace a depth measurement for the bay itself.</p>
<p>Once the room is measured, go back to the [[link:/golf/planning-a-home-golf-simulator/|planning order]] to choose a monitor type that actually fits, then place it with [[link:/golf/launch-monitor-setup-and-alignment/|setup and alignment]]. Official hitting-mat and level-surface notes are on [[link:/golf/golf-simulator-flooring/|golf simulator flooring]].</p>
<h2>Sources</h2><ul class="sources">
<li>SkyTrak, plan your space: https://www.skytrakgolf.com/pages/plan-your-space</li>
<li>Rapsodo, recommended ceiling height for golf simulators: https://rapsodo.com/blogs/golf/recommended-ceiling-height-for-golf-simulator</li>
<li>Rapsodo golf FAQ (MLM2PRO indoor space): https://rapsodo.com/pages/frequently-asked-golf-questions-faq</li>
<li>Garmin Approach R10 owner's manual, "Preparing for a Shot": https://www8.garmin.com/manuals/webhelp/GUID-E2BBF6BE-4276-436F-B697-59ABEFD61933/EN-US/GUID-88F65277-47D4-403D-8F79-719CAA256D6B.html</li>
<li>Garmin Approach R50 owner's manual (PDF): https://www8.garmin.com/manuals/webhelp/GUID-D31AA1A2-C026-46EB-9699-FA94F1E8AF0B/EN-US/Approach_R50_OM_EN-US.pdf</li>
</ul>''',
)

FLAT = dict(
    path="/golf/golf-simulator-in-a-uk-flat/",
    direct_answer=(
        "Can you put a golf simulator in a UK flat?",
        "Only if the official space figures fit, and only if your lease, tenancy or building rules allow it. The height, width and depth checks are the same as in a house: makers discuss 2.74 m to 3.05 m+ of ceiling height, and a beside-the-ball camera unit avoids the 1.8 to 2.7 m a radar unit wants behind the tee. We have not measured noise or vibration, and we do not invent a standard UK flat ceiling. Check the building's rules and speak to neighbours before you hit full shots indoors.",
    ),
    title="Golf simulator in a UK flat or apartment",
    short="Golf simulator in a UK flat",
    crumbs=GOLF,
    type="article",
    description="Planning a golf simulator in a UK flat, using official space figures plus lease and neighbour notes. No invented noise or ceiling stats.",
    faq=[
        ("Is a UK flat usually high enough for a driver?", "Many are lower than the 2.74 m (9 ft) figure that SkyTrak and Rapsodo discuss, once you measure from the mat to a light fitting. That is a measurement you have to take, not a standard we can invent. If a slow driver swing cannot clear the ceiling, a full indoor driver bay may not be safe."),
        ("Does a camera launch monitor help in a short room?", "It can help with depth. A beside-the-ball camera unit does not need the 1.8 to 2.7 m a radar unit wants behind the tee. Ceiling height still applies, because the swing does not get shorter."),
        ("Have you measured how loud a bay is in a flat?", "No. We have not measured noise or vibration. Talk to neighbours and check your lease or building rules before you hit balls."),
    ],
    related=[
        ("/golf/golf-simulator-small-rooms/", "Small rooms", "When a spare-room ceiling is too low for a driver."),
        ("/golf/how-to-measure-a-golf-simulator-room/", "How to measure a room", "Ceiling, width and depth from the hitting mat."),
        ("/golf/golf-simulator-safety-and-neighbours/", "Safety and neighbours", "Rebound, lighting and courtesy, with no noise figures."),
        ("/golf/putting-at-home/", "Putting at home", "A quieter practice option, with official putting modes and dated mats."),
        ("/compare/radar-vs-camera-launch-monitors/", "Radar vs camera", "Which layout saves floor depth."),
    ],
    body='''<p class="lede">A flat can host a practice set-up, but the limits are the same official space figures used in a house, plus whatever your lease, tenancy or building rules already say. This is planning advice, not legal advice, and we have not measured noise, vibration or a standard UK flat ceiling.</p>
<h2>Start with the same space checks</h2>
<p>Measure from the top of the hitting mat, as on [[link:/golf/how-to-measure-a-golf-simulator-room/|how to measure a room]]. SkyTrak's official plan-your-space page, re-read 30 Nov 2026, discusses 9 to 10 ft (2.74 to 3.05 m) of height and generally suggests 12 ft of width. Rapsodo ties 9 ft to golfers around 5 ft 8 in and under, with more height for taller players. A light fitting or a concrete soffit is still an obstruction.</p>
<p>Depth is often the next limit in a flat. A radar unit such as the Garmin Approach R10 officially sits 6 to 8 ft (1.8 to 2.4 m) behind the tee, with at least 8 ft (2.4 m) from tee to net. A beside-the-ball camera unit avoids that rear strip, which is why the [[link:/golf/golf-simulator-small-rooms/|small rooms]] guide starts there. Ceiling height does not change with the monitor type.</p>
<h2>Building rules and neighbours</h2>
<p>Before you hit full shots, read your lease, tenancy or building handbook, and get written confirmation if the rules are unclear. Some buildings restrict sports equipment, fixings into walls or ceilings, or use of a balcony or terrace as a hitting area. We cannot interpret a lease for you.</p>
<p>We have not measured how much sound or vibration travels through a party floor or wall. The [[link:/golf/golf-simulator-safety-and-neighbours/|safety and neighbours]] guide covers rebound, padded frames and courtesy, still without a noise figure. Agree hours with neighbours rather than assuming a mat and net make the room quiet.</p>
<p>Do not hit off a balcony, into a hallway, or toward windows, cars or a shared garden unless you have a proper net or enclosure and a clear, agreed space. Official SkyTrak ST MAX guidance is to use a safety net and a hitting mat designed for golf whenever the hitting area or ball flight is restricted, including indoors.</p>
<h2>What often fits more easily</h2>
<p>A net, mat and portable launch monitor that can be packed away may be easier to agree than a framed enclosure and a ceiling-mounted projector. Projected bays also need a darker room and a place to mount the projector, which many flats do not have; see [[link:/golf/golf-net-vs-impact-screen/|net vs impact screen]] and [[link:/golf/enclosure-vs-open-bay/|enclosure vs open bay]].</p>
<p>Putting is a separate, often quieter, path: official SkyTrak and Square Golf putting notes, and the three putting mats we fetched on 30 Nov 2026, are on [[link:/golf/putting-at-home/|putting at home]] and [[link:/golf/putting-green-sizes/|putting green sizes]]. That is not a substitute for a full-swing bay, and we have not tested noise on those mats either.</p>
<p>If the flat simply will not take a driver, say so early and look at a garden net (where you have outdoor space and permission) or a different room, using the [[link:/golf/planning-a-home-golf-simulator/|planning order]].</p>
<h2>Sources</h2><ul class="sources">
<li>SkyTrak, plan your space: https://www.skytrakgolf.com/pages/plan-your-space</li>
<li>SkyTrak ST MAX user guide (PDF), safety net and hitting mat in a restricted area: https://resources.skytrakgolf.com/hubfs/ST%20MAX%20USER%20GUIDE.pdf</li>
<li>Rapsodo, recommended ceiling height for golf simulators: https://rapsodo.com/blogs/golf/recommended-ceiling-height-for-golf-simulator</li>
<li>Garmin Approach R10 owner's manual, "Preparing for a Shot": https://www8.garmin.com/manuals/webhelp/GUID-E2BBF6BE-4276-436F-B697-59ABEFD61933/EN-US/GUID-88F65277-47D4-403D-8F79-719CAA256D6B.html</li>
</ul>''',
)

DAMP = dict(
    path="/golf/damp-garage-golf-simulator/",
    direct_answer=(
        "How do you plan a golf simulator in a damp UK garage?",
        "Treat moisture as a layout problem, not a number we can invent. Official SkyTrak ST MAX care notes say not to let the unit get wet and not to expose it to extreme temperatures. SimSpace's official screen-care guide says not to air-dry a wet screen, and to leave a 12 to 16 inch gap from any wall. Keep monitors, projectors and screens off cold, wet walls and floors, give the room a chance to dry, and do not invent a target humidity figure. We have not tested garages or equipment in damp conditions.",
    ),
    title="Damp UK garages and golf simulators",
    short="Damp garage golf simulators",
    crumbs=GOLF,
    type="article",
    description="Planning a golf simulator in a damp UK garage, using official SkyTrak keep-dry notes and SimSpace screen-care guidance. No invented humidity figures or tests.",
    faq=[
        ("Do you publish a humidity target for a garage bay?", "No. We have no official maker figure to cite and we have not measured garages. Keep equipment dry, follow the official care pages, and treat remaining damp as a building issue."),
        ("What official care notes do you have?", "The official SkyTrak ST MAX user guide says not to allow the unit to get wet and not to expose it to extreme temperatures, and to clean the lens with a clean, damp cotton cloth and no chemicals. SimSpace's official care guide says to leave 12 to 16 inches from any wall and to dry a cleaned screen with a fan or a hairdryer on low heat, not by air-drying."),
        ("Is a garden room automatically drier than a garage?", "Not automatically. A garden room or shed still needs to be dry and used within any indoor-only monitor limits. See the garden room guide."),
    ],
    related=[
        ("/golf/garage-golf-simulator/", "Garage golf simulator", "Layout, door tracks and clearance in a UK garage."),
        ("/golf/impact-screen-care/", "Impact screen care", "Official SimSpace unpacking, wall gap, cleaning and drying notes."),
        ("/golf/golf-simulator-garden-room/", "Garden rooms and sheds", "When the bay is in a separate building."),
        ("/golf/garage-electrics-for-a-golf-simulator/", "UK garage electrics", "Sockets and new circuits; not a damp-proofing guide."),
        ("/golf/golf-simulator-safety-and-neighbours/", "Safety and neighbours", "Rebound and lighting around the bay."),
    ],
    body='''<p class="lede">UK garages are often colder and damper than the house, especially in winter, when condensation forms on walls, floors and metal doors. That matters for launch monitors, projectors, screens and mats, but we do not have an official humidity target to publish, and we have not tested equipment in a damp garage.</p>
<h2>What official care notes already say</h2>
<p>The official SkyTrak ST MAX user guide says not to allow the unit to get wet, not to expose it to extreme temperatures, and to clean the lens with a clean, damp cotton cloth in a single wipe, without chemicals. Treat any other launch monitor the same way: follow its official care page, and do not leave it on a wet floor or against a sweating wall.</p>
<p>SimSpace's official care guide, dated 6 August 2024 and already quoted on [[link:/golf/impact-screen-care/|impact screen care]], says to leave a 12 to 16 inch gap from any wall, and not to air-dry a wet screen because that can leave water stains. A damp external wall is a reason to keep that gap, not to close it.</p>
<h2>Practical checks, without invented figures</h2>
<ul>
<li>Look at the garage on a cold morning: condensation on the door, puddles at the threshold, a wet concrete floor or a musty mat are signs the room is not ready for electronics or a screen.</li>
<li>Keep monitors, projectors, power supplies and a laptop off the floor and away from the door gap. After a session, take portable electronics back into the house if the garage is clearly wet or freezing.</li>
<li>Let mats and nets dry. A mat left face-down on cold concrete can stay wet; stand it up so air can get to both sides. We do not publish a drying time.</li>
<li>Ventilate when you can, and deal with leaks or standing water as a building job before you hang a screen. A dehumidifier can help some garages, but we will not invent a target reading.</li>
<li>Fixed wiring, new sockets and heaters are electrical work. See [[link:/golf/garage-electrics-for-a-golf-simulator/|UK garage electrics]] and use a registered electrician. Do not run heaters or electronics in standing water.</li>
</ul>
<p>If the garage cannot be kept dry, a [[link:/golf/golf-simulator-garden-room/|garden room]] is only a better home for a bay if that building is itself dry and suitable for any indoor-only monitor. The space figures do not change; only the moisture does. Layout of the garage itself is on the [[link:/golf/garage-golf-simulator/|garage golf simulator]] guide.</p>
<h2>Sources</h2><ul class="sources">
<li>SkyTrak ST MAX user guide (PDF), helpful tips and care instructions: https://resources.skytrakgolf.com/hubfs/ST%20MAX%20USER%20GUIDE.pdf</li>
<li>SimSpace official care guide, 6 August 2024, cited on the impact screen care page.</li>
</ul>''',
)

USED = dict(
    path="/golf/used-golf-launch-monitors/",
    direct_answer=(
        "What should you check when buying a used golf launch monitor in the UK?",
        "Confirm the exact model, that it still signs in and takes firmware updates on the official app, and that any software, credits or subscription can be used by a new owner. Check indoor or outdoor limits, the official ball notes for that model, and that the box still has any required tripod, stickers or cables. We list no used prices, and we have not inspected any second-hand units.",
    ),
    title="Buying a used golf launch monitor (UK)",
    short="Used launch monitors",
    crumbs=GOLF,
    type="article",
    description="A UK checklist for buying a used golf launch monitor: exact model, accounts, firmware, software terms and accessories. No used prices, tests or reviews.",
    faq=[
        ("Do you list used prices?", "No. The Amazon UK prices on this site are dated new-listing snapshots. A used price is a private sale, and we do not invent one."),
        ("Can software or credits be transferred?", "It depends on the maker. Some accounts, subscriptions or course credits stay with the original owner. Read the official terms, and do not rely on a seller's summary."),
        ("Does a used unit still need the official ball?", "Yes, if the official page for that model still says so. Rapsodo's FAQ, for example, still requires an RPT ball to show spin numbers on the MLM2PRO. A used monitor does not change that."),
    ],
    related=[
        ("/golf/golf-balls-for-a-simulator/", "Golf balls for a simulator", "Official ball notes for the models we cover."),
        ("/golf/golf-simulator-software/", "Software and subscriptions", "Which features may sit behind an account or membership."),
        ("/golf/launch-monitors/", "Launch monitors", "The new Amazon UK listings we have checked."),
        ("/golf/planning-a-home-golf-simulator/", "Planning order", "Measure the room before you buy any unit, used or new."),
        ("/compare/launch-monitor-subscriptions/", "Subscriptions compared", "Official software terms, which also apply to a used unit."),
    ],
    body='''<p class="lede">A used launch monitor can be a sensible way to get a unit that already fits your room, but the checks are about identity, accounts and official terms, not about a price we can invent. We have not inspected second-hand units, and the dated Amazon UK prices elsewhere on this site are for the new listings we fetched, not for used sales.</p>
<h2>Confirm the exact model</h2>
<ul>
<li>Match the name, edition and indoor or outdoor rating to the official page. A Bushnell LPi is not the outdoor Launch Pro. Square Golf HOME and Omni are different products, and official placement notes are not interchangeable. Garmin Approach R10 and R50 use different tracking methods.</li>
<li>Ask for the serial number and, where the maker provides one, a photo of the device in the official app, signed in, with the firmware version visible.</li>
<li>Compare the advertised room needs with a tape measure, using [[link:/golf/how-to-measure-a-golf-simulator-room/|how to measure a room]]. A used unit does not get a shorter official placement distance.</li>
</ul>
<h2>Accounts, firmware and software</h2>
<p>Many features live in an app, a membership or a credit balance, not in the hardware alone. Before you pay, read the maker's current terms for:</p>
<ul>
<li>Whether the device can be removed from the seller's account and registered to yours.</li>
<li>Whether firmware and app updates are still offered for that model.</li>
<li>Whether course play, spin metrics or third-party software such as GSPro need a subscription, and whether that can be started by a new owner. Official software notes are on [[link:/golf/golf-simulator-software/|golf simulator software]] and [[link:/compare/launch-monitor-subscriptions/|subscriptions compared]].</li>
</ul>
<p>If the seller cannot show a working sign-in, or the official terms say a licence is not transferable, treat that as part of what you are buying, not as a detail to tidy up later.</p>
<h2>Condition, accessories and balls</h2>
<ul>
<li>Camera windows and radar faces need to be clean and unscratched. The official SkyTrak ST MAX guide warns that scratches, dust or a wet unit can interfere with the optics, and says not to drop the unit or hit it with a club or ball.</li>
<li>Confirm that required accessories are included: a tripod or mount, power cable, any club stickers, and an aiming stick if that model uses one.</li>
<li>Official ball notes still apply. They are collected on [[link:/golf/golf-balls-for-a-simulator/|golf balls for a simulator]]. Patterned or dedicated balls also wear out; they are consumables, as Square Golf's official FAQ says of its dedicated balls.</li>
</ul>
<p>Buy from a route that lets you check the unit works, and be wary of a device whose ownership history is unclear. This site cannot check IMEI-style blacklists for launch monitors, and we do not authenticate listings.</p>
<p>If a used unit fails these checks, the new Amazon UK options we have already dated are on [[link:/golf/launch-monitors/|launch monitors]], with planning still starting from the [[link:/golf/planning-a-home-golf-simulator/|planning order]].</p>
<h2>Sources</h2><ul class="sources">
<li>Makers' current official support, account and software terms for the specific model.</li>
<li>SkyTrak ST MAX user guide (PDF), lens care and keep-dry notes: https://resources.skytrakgolf.com/hubfs/ST%20MAX%20USER%20GUIDE.pdf</li>
<li>Rapsodo golf FAQ, MLM2PRO spin and membership notes: https://rapsodo.com/pages/frequently-asked-golf-questions-faq</li>
<li>Square Golf, Home Edition troubleshooting FAQ, dedicated balls as consumables: https://squaregolf.com/pages/faq-ts-he</li>
</ul>''',
)

PLAN_RACE = dict(
    path="/racing/planning-a-sim-racing-setup/",
    direct_answer=(
        "In what order should you plan a UK sim racing set-up?",
        "Confirm the platform first (PC, PS5 or Xbox) from the official page and the exact SKU, then choose a wheel that officially supports it, then decide whether pedals are bundled or separate, then choose a mount (desk, wheel stand, folding seat or fixed cockpit), then a display, then measure the floor and the doorway and plan power. Dated hardware baskets are on the budget pages; they are not a substitute for this order.",
    ),
    howto=dict(
        name="How to plan a UK sim racing set-up",
        steps=[
            ("Confirm the platform", "Decide whether you will drive on a PC, a PS5 or an Xbox, and treat the official maker page plus the exact SKU as the source, not a forum shortcut."),
            ("Choose a wheel that officially supports that platform", "Use the wheel platform guide. Some bases cannot be upgraded later; Fanatec official wording is that the CSL DD cannot be upgraded for PlayStation."),
            ("Decide how you will get pedals", "Some kits include pedals; some direct drive bases and the official Logitech G PRO wheel do not. If you want a load-cell brake, read the official pedal pages."),
            ("Choose a mount", "A desk and clamp, a wheel stand, a folding seat or a fixed cockpit. Official footprints are on the room-size and stands-vs-cockpits guides."),
            ("Choose a display, then measure and plan power", "One screen, three screens or a headset, then tape out the floor and doorway and plan sockets and cable slack before you order."),
        ],
    ),
    title="How to plan a sim racing setup (UK)",
    short="Planning a sim racing setup",
    crumbs=RACE,
    type="article",
    description="A UK planning order for a sim racing rig: platform, wheel, pedals, mount, display, then floor space and power. Dated baskets, no ranking.",
    faq=[
        ("Should you buy the cockpit first?", "Usually not. The wheel's platform and the maker's mounting guidance should come before a frame. A folding seat or a desk clamp may also have different torque limits from a fixed cockpit."),
        ("Do the dated baskets replace this order?", "No. The budget-tier and budget-rig pages add up hardware we have already listed, on a stated date. They assume you already know the platform and the mount."),
        ("What if you only have a desk?", "A wheel stand or a desk-clamped kit can be a starting mount. Official load-cell pedal notes still ask you to stop the pedals sliding on the floor. See the desk versus cockpit guide."),
    ],
    related=[
        ("/racing/sim-racing-for-beginners/", "Sim racing for beginners", "A shorter first-buy path in the same order."),
        ("/racing/sim-racing-wheels-ps5-xbox-pc/", "Wheels by platform", "Official and listing-title notes for PS5, Xbox and PC."),
        ("/racing/desk-setup-vs-cockpit/", "Desk setup vs cockpit", "When a stand at a desk is enough, and when a frame helps."),
        ("/racing/sim-racing-budget-tiers/", "Budget tiers", "Dated hardware baskets, used after this order."),
        ("/racing/sim-racing-room-size/", "Sim racing room size", "Official footprints and doorway checks."),
        ("/racing/sim-racing-games-and-platforms/", "Games and platforms", "Official publisher notes before you pick a wheel."),
        ("/racing/shifters-and-handbrakes/", "Shifters and handbrakes", "Official add-on compatibility after the wheel is chosen."),
    ],
    body='''<p class="lede">Buying a rig is easier if you settle the platform and the room before you fall for a bundle. This order matches the advice already on [[link:/racing/sim-racing-for-beginners/|sim racing for beginners]], with more detail on each step. It is not a product ranking, and the dated baskets elsewhere on this site are examples, not a shopping list you have to follow.</p>
<h2>1. Platform</h2>
<p>PC, PS5 and Xbox are not interchangeable. Official maker notes and the listing titles we recorded are on [[link:/racing/sim-racing-wheels-ps5-xbox-pc/|wheels for PS5, Xbox and PC]]. Two facts already cited there are worth repeating: Fanatec's official EU page says the CSL DD cannot be upgraded for PlayStation, and MOZA's official FAQ says most of its bases are for Windows PCs and that it does not support PS4 or PS5. Confirm the exact SKU, not just the product family.</p>
<h2>2. Wheel, then pedals</h2>
<p>Once the platform is fixed, choose a wheel or base that officially supports it. Drive type (gear or belt kit, or direct drive) is explained on [[link:/racing/direct-drive-vs-belt/|direct drive vs belt]], with dated prices on [[link:/racing/wheels-by-budget/|wheels by budget]].</p>
<p>Then check whether pedals are in the box. The Logitech G923, Thrustmaster T300 RS GT, MOZA R5 bundle and Fanatec Gran Turismo DD Pro listings we checked include pedals. Official Logitech pages say the G PRO Racing Wheel is sold with pedals separately, and the Fanatec CSL DD listing is a PC base. Official load-cell figures for the two standalone sets we list are on [[link:/racing/load-cell-vs-potentiometer-pedals/|load-cell pedals explained]] and [[link:/racing/pedals/|pedals]].</p>
<h2>3. Mount, display, then the room</h2>
<p>A desk clamp, a wheel stand, a folding seat or a fixed cockpit will change both comfort and floor space. Official footprints already cited include the Playseat Challenge ActiFit at 136 x 54 x 96 cm and 9 kg, and the Next Level Racing F-GT at 140 x 60 x 125 cm in GT mode or 170 x 60 x 100 cm in Formula mode, with a 130 kg maximum. Compare formats on [[link:/racing/desk-setup-vs-cockpit/|desk setup vs cockpit]], [[link:/racing/folding-sim-racing-rigs/|folding rigs]] and [[link:/racing/wheel-stands-vs-cockpits/|wheel stands vs cockpits]].</p>
<p>Choose a display after the mount, because a triple stand or a VR headset changes the footprint again: see [[link:/racing/monitors-triple-screens-vr/|monitors, triples and VR]]. Then tape out the floor and the doorway with the [[link:/racing/sim-racing-room-size/|room size]] guide, and plan sockets and cable slack with [[link:/racing/sim-racing-cable-management-and-power/|cables and power]] before you order. Official game and publisher notes are on [[link:/racing/sim-racing-games-and-platforms/|games and platforms]]; add-ons are on [[link:/racing/shifters-and-handbrakes/|shifters and handbrakes]]. If the room is a flat or a garage, see [[link:/racing/sim-racing-in-a-uk-flat/|sim racing in a UK flat]] or [[link:/racing/sim-racing-in-a-garage/|sim racing in a garage]].</p>
<p>Dated example totals, if you want a sense of hardware cost after those decisions, are on [[link:/racing/sim-racing-budget-tiers/|budget tiers]] and [[link:/racing/budget-sim-racing-rigs/|budget rigs]]. They exclude a PC or console, games, delivery and, unless stated, a screen.</p>
<h2>Sources</h2><ul class="sources">
<li>Playseat Challenge ActiFit FAQ: https://www.playseat.com/en-us/pages/faq-challenge-actifit</li>
<li>Next Level Racing F-GT support page: https://support.nextlevelracing.com/hc/en-us/articles/13018208861199-Next-Level-Racing-F-GT-Cockpit-NLR-S010</li>
<li>Official platform and pedal pages already cited on the wheel-platform, Fanatec/MOZA/Logitech comparison, and pedals guides.</li>
</ul>''',
)

DESK = dict(
    path="/racing/desk-setup-vs-cockpit/",
    direct_answer=(
        "Should you start sim racing at a desk or in a cockpit?",
        "A desk plus a clamp or a wheel stand keeps the smallest floor footprint; the Grefinity stand we listed was £49.99 on 24 Nov 2026. A folding seat such as the official Playseat Challenge ActiFit is 136 x 54 x 96 cm and 9 kg. A fixed cockpit such as the official Next Level Racing F-GT is 140 x 60 x 125 cm in GT mode or 170 x 60 x 100 cm in Formula mode, with a 130 kg maximum. Official Logitech guidance for its PRO load-cell pedals is that, on the floor, about 30 kg is likely the maximum unless the pedals are secured. We have not tested any of these mounts.",
    ),
    title="Sim racing desk setup vs cockpit (UK)",
    short="Desk setup vs cockpit",
    crumbs=RACE,
    type="article",
    description="Desk, wheel-stand and cockpit mounts compared with official Playseat and Next Level Racing footprints, plus Logitech floor-mount pedal notes.",
    faq=[
        ("Can load-cell pedals sit loose on the floor under a desk?", "Official Logitech G PRO Racing Pedals set-up guidance says that, for floor-mounted use, 30 kg is likely the maximum unless the pedals are secured, for example pushed against a wall under a desk, and that lower values may be needed to stop them sliding. That is maker guidance, not a test of your floor."),
        ("What is the smallest official folding footprint you can cite?", "Playseat's official Challenge ActiFit FAQ lists 136 x 54 x 96 cm and 9 kg, and says the seat folds away. The Next Level Racing GTLite Pro is also described as foldable; we have not quoted a packed size for it because we do not have an official figure to cite."),
        ("Does a stronger wheel base require a cockpit?", "Not automatically, but you must use the cockpit, stand or desk-clamp maker's current mounting and torque guidance. A folding frame can have different limits from a fixed cockpit."),
    ],
    related=[
        ("/racing/wheel-stands-vs-cockpits/", "Wheel stands vs cockpits", "The same choice, with dated baskets and official footprints."),
        ("/racing/folding-sim-racing-rigs/", "Folding sim racing rigs", "Official Challenge size and other foldable options we have listed."),
        ("/racing/planning-a-sim-racing-setup/", "Planning order", "Platform and wheel before the mount."),
        ("/racing/sim-racing-seating-position/", "Seating position", "A checklist once the mount is decided."),
        ("/racing/load-cell-vs-potentiometer-pedals/", "Load-cell pedals", "Official force figures, and why a secure mount matters."),
    ],
    body='''<p class="lede">The right mount is the one that fits the room, the chair you already have, and the way the pedal maker says the pedals should be used. The figures below are official dimensions or dated Amazon UK prices, not a ranking, and we have not sat in or load-tested any of these set-ups.</p>
<h2>Three ways to sit</h2>
<div class="tbl"><table>
<thead><tr><th>Mount</th><th>What it is</th><th>Official or listed note</th><th>Price snapshot</th></tr></thead>
<tbody>
<tr><td>Desk and clamp, or a wheel stand</td><td>You keep your existing chair. The wheel fixes to the desk or to a stand such as the [[buy:grefinity-wheel-stand|Grefinity stand]].</td><td>The stand is sold without a seat. Confirm the current official or listing footprint before you order; our room-size guide already uses a listed stand area of roughly 57 x 48 cm.</td><td>[[price:grefinity-wheel-stand]] on 24 Nov 2026</td></tr>
<tr><td>Folding seat cockpit</td><td>A combined seat and frame that can be packed away.</td><td>Official Playseat Challenge ActiFit FAQ: 136 x 54 x 96 cm, 9 kg, folds away. The [[buy:nlr-gtlite-pro|Next Level Racing GTLite Pro]] is also described as foldable; check the current official packed size, which we have not quoted.</td><td>[[price:playseat-challenge]] and [[price:nlr-gtlite-pro]] on 24 Nov 2026</td></tr>
<tr><td>Fixed or profile cockpit</td><td>A dedicated frame, sometimes sold without a seat.</td><td>Official Next Level Racing F-GT support: 140 x 60 x 125 cm in GT mode or 170 x 60 x 100 cm in Formula mode, 130 kg maximum. Frames such as the [[buy:gt-omega-prime-lite|GT Omega PRIME Lite]] need a separate seat.</td><td>[[price:nlr-f-gt]] and [[price:gt-omega-prime-lite]] on 24 Nov 2026</td></tr>
</tbody>
</table></div>
<h2>When the desk path needs extra thought</h2>
<p>A desk set-up is compact, and it re-uses a chair and often a monitor you already own. The weak points are usually the pedals and the desk edge, not the wheel clamp. Official Logitech guidance for the PRO Racing Pedals is that the default Brake Force setting of 30 equals 30 kg to reach full brake input, that the scale can be raised to 100 kg, and that for floor-mounted use 30 kg is likely the maximum unless the pedals are secured, with lower values likely if they start to slide. A cockpit bolted to the pedals changes that problem, which is why a load-cell upgrade often arrives at the same time as a firmer mount. See [[link:/racing/load-cell-vs-potentiometer-pedals/|load-cell pedals explained]].</p>
<p>Also check that the desk can take the clamp and the force of the wheel, using the wheel maker's current mounting guidance, especially on a direct drive base. If the desk is also a shared work surface, a folding seat or a stand that rolls aside may be easier than a fixed cockpit; see [[link:/racing/folding-sim-racing-rigs/|folding sim racing rigs]].</p>
<p>Tape out the footprint, including space to get in and out, with the [[link:/racing/sim-racing-room-size/|room size]] guide, and set a comfortable position with the [[link:/racing/sim-racing-seating-position/|seating position]] checklist. Planning order is on [[link:/racing/planning-a-sim-racing-setup/|planning a sim racing setup]].</p>
<h2>Sources</h2><ul class="sources">
<li>Playseat Challenge ActiFit FAQ: https://www.playseat.com/en-us/pages/faq-challenge-actifit</li>
<li>Next Level Racing F-GT support page: https://support.nextlevelracing.com/hc/en-us/articles/13018208861199-Next-Level-Racing-F-GT-Cockpit-NLR-S010</li>
<li>Logitech, PRO Racing Pedals set-up guide (PDF), G HUB Brake Force and floor-mounted note: https://www.logitech.com/assets/66192/pro-racing-pedals-web-qsg.pdf</li>
<li>Amazon UK listings checked on 24 Nov 2026.</li>
</ul>''',
)

FOLD = dict(
    path="/racing/folding-sim-racing-rigs/",
    direct_answer=(
        "Which folding sim racing rigs have official sizes you can cite?",
        "Playseat's official Challenge ActiFit FAQ lists 136 x 54 x 96 cm and 9 kg, and says the seat folds away (Amazon UK £141.55 on 24 Nov 2026). The Next Level Racing GTLite Pro is described as foldable and was £279.00 on the same date; we have not quoted a packed size for it because we do not have an official figure to cite. Check the cockpit maker's mounting guidance before you put a strong wheel base on a folding frame. We have not folded or load-tested either product.",
    ),
    title="Folding sim racing rigs for UK rooms",
    short="Folding sim racing rigs",
    crumbs=RACE,
    type="article",
    description="Folding sim racing seats and cockpits for UK rooms, with the official Playseat Challenge ActiFit size and dated Amazon UK prices. No invented packed dimensions or tests.",
    faq=[
        ("What official packed size can you cite?", "Playseat's official Challenge ActiFit FAQ lists 136 x 54 x 96 cm and 9 kg, and says the seat folds away. That is the official figure we have. We have not quoted a GTLite Pro packed size."),
        ("Can any direct drive base go on a folding seat?", "Not automatically. Use the seat or cockpit maker's current mounting template and torque guidance. A folding frame can have different limits from a fixed cockpit."),
        ("Do you still need to measure the doorway?", "Yes. A folding rig is only useful if it can come into the room and be stored where you plan to store it. We do not invent a standard UK door width; measure yours."),
    ],
    related=[
        ("/racing/next-level-racing-vs-playseat/", "Next Level Racing vs Playseat", "Official footprints for folding and fixed models we have listed."),
        ("/racing/desk-setup-vs-cockpit/", "Desk setup vs cockpit", "When a desk and stand may be enough."),
        ("/racing/sim-racing-room-size/", "Sim racing room size", "Doorway and floor checks, without an invented door width."),
        ("/racing/wheel-stands-vs-cockpits/", "Wheel stands vs cockpits", "Other mounts if you do not need a seat."),
        ("/racing/sim-racing-cable-management-and-power/", "Cables and power", "Leave slack if the rig folds away."),
    ],
    body='''<p class="lede">A folding seat is a way to get a dedicated driving position without giving the room up permanently. The only official packed-away size we can cite on this page is Playseat's Challenge ActiFit figure. Other foldable models are listed, but we will not invent a packed size for them.</p>
<h2>Listed folding options</h2>
<div class="tbl"><table>
<thead><tr><th>Product</th><th>Official or listed note</th><th>Price snapshot (24 Nov 2026)</th></tr></thead>
<tbody>
<tr><td>[[buy:playseat-challenge|Playseat Challenge ActiFit]]</td><td>Official FAQ: 136 x 54 x 96 cm; 9 kg; folds away.</td><td>[[price:playseat-challenge]]</td></tr>
<tr><td>[[buy:nlr-gtlite-pro|Next Level Racing GTLite Pro]]</td><td>Described as foldable. Confirm the current official dimensions and packed size before you rely on a storage plan; we have not quoted a packed figure.</td><td>[[price:nlr-gtlite-pro]]</td></tr>
</tbody>
</table></div>
[[p:playseat-challenge]][[p:nlr-gtlite-pro]]
<h2>What to check before you rely on folding</h2>
<ul>
<li>Measure the doorway and the storage slot, then the unfolded driving footprint, including space to get in and out. We do not publish a standard UK door width. The method is on [[link:/racing/sim-racing-room-size/|sim racing room size]].</li>
<li>Leave cable slack so the wheel, pedals and any monitor stand can move when the frame folds. See [[link:/racing/sim-racing-cable-management-and-power/|cables and power]].</li>
<li>Read the cockpit maker's mounting and torque guidance before you fit a direct drive base. A folding frame is not automatically approved for every wheel we list. Official drive-type notes are on [[link:/racing/direct-drive-vs-belt/|direct drive vs belt]].</li>
<li>If you only need the wheel off a shared desk, a stand can be smaller than a folding seat: the listed Grefinity stand was [[price:grefinity-wheel-stand]] on 24 Nov 2026. Compare that path on [[link:/racing/desk-setup-vs-cockpit/|desk setup vs cockpit]].</li>
</ul>
<p>Fixed cockpits, including the official F-GT footprints, are compared with these folding seats on [[link:/racing/next-level-racing-vs-playseat/|Next Level Racing vs Playseat]]. Dated hardware totals that pair a folding seat with a wheel are on [[link:/racing/budget-sim-racing-rigs/|budget rigs]].</p>
<h2>Sources</h2><ul class="sources">
<li>Playseat Challenge ActiFit FAQ: https://www.playseat.com/en-us/pages/faq-challenge-actifit</li>
<li>Next Level Racing product and support pages for the GTLite Pro; packed size not cited here in the absence of an official figure we could quote.</li>
<li>Amazon UK listings checked on 24 Nov 2026.</li>
</ul>''',
)

LOADCELL = dict(
    path="/racing/load-cell-vs-potentiometer-pedals/",
    direct_answer=(
        "What is a load-cell brake on sim racing pedals?",
        "A load cell measures how hard you press the pedal, not only how far it travels. Official Fanatec wording for the CSL Elite Pedals V2 is a load-cell brake with up to 90 kg measured foot force on the pedal plate, a sensor rated at more than 200 kg, and Hall-effect sensors on the throttle and clutch (Amazon UK £214.99 on 24 Nov 2026). Official Logitech wording for the G PRO Racing Pedals is a load-cell brake with force recognition up to 100 kg, a G HUB default of 30 kg to reach full brake input, and Hall-effect sensors (£269.99 on the same date). We have not tested either set, and we do not state a sensor type for bundled kits where we lack an official page to cite.",
    ),
    title="Load-cell sim racing pedals explained (UK)",
    short="Load-cell pedals explained",
    crumbs=RACE,
    type="article",
    description="Official Fanatec and Logitech load-cell brake figures for the two standalone pedal sets listed here. Dated prices, no tests or ranking.",
    faq=[
        ("What does a load cell measure?", "Force, or how hard you press, rather than only how far the pedal travels. Fanatec's official CSL Elite Pedals V2 page describes a load-cell brake used with Hall-effect sensors on the throttle and clutch. Logitech's official PRO Racing Pedals pages describe a load-cell brake with Hall-effect sensors on the other pedals."),
        ("What official force figures can you cite?", "Fanatec states up to 90 kg measured foot force on the pedal plate, with the load-cell sensor rated at more than 200 kg, and says the amount of force needed can be adjusted in its tuning menu or Control Panel. Logitech states force recognition up to 100 kg, and its official set-up guide says the G HUB Brake Force default of 30 equals 30 kg to reach full brake input, with a maximum of 100 kg."),
        ("Do the bundled wheel kits you list use a load cell?", "We have official load-cell wording for the two standalone sets on this page. For bundled pedals sold with a wheel, check the maker's current official page for that exact kit. We will not invent a sensor type."),
    ],
    related=[
        ("/racing/pedals/", "Pedals on Amazon UK", "Standalone sets and bundles, with dated prices."),
        ("/racing/desk-setup-vs-cockpit/", "Desk setup vs cockpit", "Official Logitech note on floor-mounted load-cell use."),
        ("/racing/sim-racing-seating-position/", "Seating position", "Reach and knee bend before you add brake force."),
        ("/racing/sim-racing-glossary/", "Sim racing glossary", "Load cell and related terms."),
        ("/racing/budget-sim-racing-rigs/", "Budget rigs", "Dated baskets that include a standalone Fanatec pedal set."),
    ],
    body='''<p class="lede">Pedal listings often talk about a load-cell brake. The useful distinction is between a sensor that measures force and a sensor that measures how far the pedal moves. The figures below are official maker numbers for the two standalone sets we have listed. We have not tested them, and this is not a ranking.</p>
<h2>Force versus travel</h2>
<p>A load cell measures pressure. The brake output can rise as you press harder even if the pedal plate does not move much further. A position sensor, including a Hall-effect sensor, measures travel: how far the arm moves. Official pages for both listed standalone sets use a load cell on the brake and Hall-effect sensors on other pedals, so one set can use both ideas. We do not invent a sensor type for other kits on this site.</p>
<h2>Official figures for the two listed sets</h2>
<div class="tbl"><table>
<thead><tr><th>Set</th><th>Official sensor notes</th><th>Official force notes</th><th>Price snapshot</th></tr></thead>
<tbody>
<tr><td>[[buy:fanatec-csl-elite-pedals-v2|Fanatec CSL Elite Pedals V2]]</td><td>Official product page: load-cell brake; Hall-effect sensors on throttle and clutch. Can connect to a compatible Fanatec wheel base by RJ12, or to a PC by USB.</td><td>Up to 90 kg measured foot force on the pedal plate; load-cell sensor rated at more than 200 kg. Brake force needed for full input is adjustable in the Fanatec Tuning Menu or Control Panel.</td><td>[[price:fanatec-csl-elite-pedals-v2]] on 24 Nov 2026</td></tr>
<tr><td>[[buy:logitech-g-pro-pedals|Logitech G PRO Racing Pedals]]</td><td>Official Logitech G pages: load-cell brake; Hall-effect sensors. Official pages also say the G PRO Racing Wheel is sold with pedals separately.</td><td>Force recognition up to 100 kg. Official set-up guide: G HUB Brake Force default of 30 equals 30 kg to reach full brake input; the maximum setting of 100 equals 100 kg. For floor-mounted use, 30 kg is likely the maximum unless the pedals are secured, and lower values may be needed to stop them sliding.</td><td>[[price:logitech-g-pro-pedals]] on 24 Nov 2026</td></tr>
</tbody>
</table></div>
[[p:fanatec-csl-elite-pedals-v2]][[p:logitech-g-pro-pedals]]
<h2>What that means for a UK home set-up</h2>
<p>If the pedals sit loose on a floor under a desk, official Logitech guidance is the passage to follow for that set: secure them, or keep the force setting in a range that does not push them away. A bolted cockpit changes the same problem, which is why mount and pedals should be planned together on [[link:/racing/desk-setup-vs-cockpit/|desk setup vs cockpit]] and [[link:/racing/planning-a-sim-racing-setup/|planning a sim racing setup]].</p>
<p>Set a seating position you can hold, with the [[link:/racing/sim-racing-seating-position/|seating position]] checklist, before you raise a brake-force setting. These official kilogram figures are input ranges, not a recommendation for your legs, and they are not a performance claim.</p>
<p>Bundled pedals that come with a wheel kit are listed on [[link:/racing/pedals/|pedals]]. For those kits, use the official page for the exact bundle if you need the sensor type; we will not guess.</p>
<h2>Sources</h2><ul class="sources">
<li>Fanatec, CSL Elite Pedals V2 product page: https://www.fanatec.com/us/en/p/pedals/csl_ep_v2/csl-elite-pedals-v2</li>
<li>Logitech G, PRO Racing Pedals product page: https://www.logitechg.com/en-us/shop/p/pro-racing-pedals</li>
<li>Logitech, PRO Racing Pedals set-up guide (PDF), G HUB Brake Force and floor-mounted note: https://www.logitech.com/assets/66192/pro-racing-pedals-web-qsg.pdf</li>
<li>Amazon UK listings checked on 24 Nov 2026.</li>
</ul>''',
)

ROUND7_PAGES = [BALLS, MEASURE, FLAT, DAMP, USED, PLAN_RACE, DESK, FOLD, LOADCELL]
