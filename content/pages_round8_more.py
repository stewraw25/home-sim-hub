# Round 8 long-tail UK guides. Official or already-cited figures only.
# No invented tests, ratings, reviews, photos, prices, dB, legal limits,
# humidity targets or unofficial measurements. No Review schema.

GOLF = [("Home golf", "/golf/")]
RACE = [("Sim racing", "/racing/")]

ALIGN = dict(
    path="/golf/launch-monitor-setup-and-alignment/",
    direct_answer=(
        "How do you set up and align a home golf launch monitor?",
        "Follow that model's official placement, not a generic diagram. Garmin's official R10 manual places the unit 1.8 to 2.4 m behind the tee, aligned on the red line to the tee and target, with the ball at least 2.4 m from the net indoors. Official R50 wording is approximately 1.5 ft (0.5 m) to the side of the tee, facing the tee. The official Rapsodo golf FAQ we fetched on 30 Nov 2026 places the MLM2PRO 7.5 ft behind the ball, level, aligned to the target line, with at least 8 ft of ball flight to the net (a little more than 15 ft in total). Square Golf's official UK Home page puts the 15 x 15 cm hitting-area centre 42 cm in front and 23 cm to the right of the monitor, on flat ground at the same height as the ball. SkyTrak's official ST MAX guide says to sit the unit level with the hitting surface and parallel to the intended line of play, with the ball on the red laser dot; it does not publish a side-distance. Shot Scope's official UK LM1 page publishes both 55 inches / 1.4 m and 1.5 m behind the ball. We have not tested alignment.",
    ),
    howto=dict(
        name="How to set up and align a UK home golf launch monitor",
        steps=[
            ("Mark the tee and the target line", "Put the hitting mat where you will stand, then mark the tee and a straight target line toward the net or screen. Official Garmin R10 wording is that ball and club angles are measured parallel to the target line."),
            ("Place the monitor at the official distance and height for that model", "Use the current official manual or product page for the exact unit. A beside-the-ball camera unit and a behind-the-ball radar unit are not interchangeable, and official Square Golf Home figures are not a substitute for an unpublished SkyTrak side-distance."),
            ("Align the unit to the target line", "Use the method the maker describes: the R10 red alignment line, the Rapsodo alignment screen and level indicator, or SkyTrak's instruction to sit the unit parallel to the intended line of play. Garmin's R10 tip is to lay a club between the alignment line and the tee."),
            ("Place the ball in the official hitting area", "SkyTrak asks for a clean, white ball on the red laser dot, with a logo or marking facing the lens for spin. Square Golf asks for the ball in the 15 x 15 cm zone. Rapsodo asks for the ball in the orange hitting area for club data."),
            ("Recheck ball-to-net distance and safety", "Indoor ball-flight figures are still the official ones for that model. Garmin and other indoor guides also ask for a padded frame and a net or screen high enough for high-lofted or errant shots."),
        ],
    ),
    title="Launch monitor setup and alignment (UK)",
    short="Launch monitor alignment",
    crumbs=GOLF,
    type="article",
    description="Official setup and alignment notes for Garmin R10 and R50, Rapsodo MLM2PRO, Square Golf Home, SkyTrak ST MAX and Shot Scope LM1. No tests.",
    faq=[
        ("Can you use one alignment diagram for every launch monitor?", "No. Behind-the-ball radar units and beside-the-ball camera units have different official placements. Use the current official page for the exact model."),
        ("Does SkyTrak publish how far beside the ball the ST MAX should sit?", "Not on the official ST MAX user guide or the official plan-your-space page we cite. Those pages say the unit sits beside the ball, level with the hitting surface and parallel to the intended line of play, with the ball on the red laser dot. We do not invent a side-distance."),
        ("Has the official Rapsodo indoor depth figure changed?", "The official Rapsodo golf FAQ we fetched on 30 Nov 2026 says 7.5 ft behind the ball plus at least 8 ft to the net, a little more than 15 ft in total. Earlier wording on this site cited a previous official FAQ figure of 6.5 to 8.5 ft behind the ball and a little more than 14 ft total. Use the current official FAQ."),
    ],
    related=[
        ("/golf/how-to-measure-a-golf-simulator-room/", "How to measure a room", "Measure from the hitting mat before you place a monitor."),
        ("/golf/room-size-guide/", "Room size guide", "Official depth, width and ceiling figures."),
        ("/golf/left-handed-golf-simulator-setup/", "Left-handed set-up", "Some camera units have to be moved when handedness changes."),
        ("/golf/golf-balls-for-a-simulator/", "Golf balls for a simulator", "Official ball-marking notes that affect alignment."),
        ("/golf/how-launch-monitors-work/", "How launch monitors work", "Why radar and camera units sit in different places."),
    ],
    body='''<p class="lede">Alignment is model-specific. The notes below come from official manuals and product pages. We have not tested these units, and this is not a ranking. If a figure is not published, we omit it.</p>
<h2>Official placement, by model</h2>
<div class="tbl"><table>
<thead><tr><th scope="col">Launch monitor</th><th scope="col">Where it sits (official)</th><th scope="col">Alignment and hitting area (official)</th></tr></thead>
<tbody>
<tr><th scope="row">[[buy:garmin-approach-r10|Garmin Approach R10]]</th><td>On the ground, 6 to 8 ft (1.8 to 2.4 m) behind the tee. Indoors, the tee must be at least 8 ft (2.4 m) from the net. If you use a golf mat, the official manual says the bottom edge of the launch monitor should sit above the mat.</td><td>Align the red alignment line with the tee and the target. Garmin's tip is to lay a club on the ground between the alignment line and the tee. You may move the tee up to 1 ft (0.3 m) either side of the target line, within a 2 x 2 ft (0.6 x 0.6 m) hitting area that begins 6 ft (1.8 m) from the launch monitor. Ball and club angles are measured parallel to the target line.</td></tr>
<tr><th scope="row">[[buy:garmin-approach-r50|Garmin Approach R50]]</th><td>Approximately 1.5 ft (0.5 m) to the side of the tee, facing the tee. Official wording is to place it at approximately the same height as the tee.</td><td>Leveling is not required: the official manual says the unit compensates for uneven surfaces. Place the ball so it appears in the hitting area on the display; the shape of that area varies depending on whether club data is enabled. The target line is parallel to the front of the device by default, and you can adjust target alignment in the unit.</td></tr>
<tr><th scope="row">[[buy:rapsodo-mlm2pro|Rapsodo MLM2PRO]]</th><td>The official Rapsodo golf FAQ we fetched on 30 Nov 2026 says: place it 7.5 ft (2 to 3 paces) behind the ball on a flat surface, plus at least 8 ft from the ball to the net, a little more than 15 ft in total. Taller players may need to place the device further back to capture the whole swing video. The same FAQ says this set-up distance is the same for the MLM2XPRO, which we have not listed.</td><td>Align it with the target line. Use the level indicator on the alignment screen; Continue unlocks when the device is level. Put the ball inside the orange hitting area to get club data. For a left-handed player, official wording is to place the device the same way, 7.5 ft behind the ball, and set Handedness to Left Handed under Player Settings.</td></tr>
<tr><th scope="row">[[buy:square-golf-indoor|Square Golf Home]]</th><td>On flat ground at the same height as the golf ball. Official UK Home page: indoor use only, in a room with little or no sunlight, and the front of the monitor should not face sunlight.</td><td>The centre of the hitting area should be 42 cm in front of the monitor when looking face-on, and 23 cm to the right. The hitting area is 15 cm by 15 cm. Official FAQ wording is that both right- and left-handed golfers are supported; select handedness in the app, and the device may need to be repositioned when you switch. These figures are from the official UK Home page; do not assume they apply to Square Golf Omni.</td></tr>
<tr><th scope="row">[[buy:skytrak-st-max|SkyTrak ST MAX]]</th><td>Beside the ball. The official user guide's unobstructed area is 10 ft (3.35 m) length and 10 ft (3.35 m) width, with ceiling height depending on your height and club length. The official plan-your-space page notes that a SkyTrak unit sits next to the ball, unlike monitors that need up to 8 ft behind the hitting area. The official user guide and plan-your-space page do not publish a side-distance, so we do not invent one.</td><td>Raise the unit level with the hitting surface and place it parallel to your intended line of play, which may not be the centre of the net. Once connected, a red laser dot is projected onto the hitting surface. Place a clean, white ball on the red dot, or the base of a tee on the dot. For spin, official wording is to use a marking such as the brand logo facing the lens. Alignment sticks or clubs can be used to check that the target line is parallel to the unit. Being too far above or below the hitting surface can affect consistent capture, according to the same guide.</td></tr>
<tr><th scope="row">[[buy:shot-scope-lm1|Shot Scope LM1]]</th><td>The official UK product page publishes more than one behind-the-ball figure: "place 5ft behind the ball", "Setup – place 55inches / 1.4m behind the ball", and a technical specification of "Positioning: 1.5 meters behind the ball". It also says you can place it a driver's length behind the line of your ball. We list those official figures as published, and we do not average them.</td><td>Official FAQ wording is that you select the session type, place the unit, and start hitting, with no calibration, setting adjustment or pairing required to read the on-unit data. Indoor and outdoor use is listed. The official page does not publish a separate alignment-line procedure, so we do not invent one.</td></tr>
</tbody>
</table></div>
<p>Indoor safety notes in Garmin's official R10 and R50 manuals also apply when you set the unit up: adequate ceiling height, free space behind the net or screen, a net or screen high enough and extended enough for high-lofted or errant shots, and a padded enclosure frame to reduce ricochet. Measure the room first with [[link:/golf/how-to-measure-a-golf-simulator-room/|how to measure a room]] and compare it with the [[link:/golf/room-size-guide/|room size guide]].</p>
<p>Ball choice can matter as much as placement. Official ball notes are collected on [[link:/golf/golf-balls-for-a-simulator/|golf balls for a simulator]]. Height relative to the mat is covered on [[link:/golf/golf-simulator-flooring/|golf simulator flooring]].</p>
<h2>Sources</h2><ul class="sources">
<li>Garmin Approach R10 owner's manual, "Preparing for a Shot": https://www8.garmin.com/manuals/webhelp/GUID-E2BBF6BE-4276-436F-B697-59ABEFD61933/EN-US/GUID-88F65277-47D4-403D-8F79-719CAA256D6B.html</li>
<li>Garmin Approach R50 owner's manual, "Launch Monitor Placement Considerations": https://www8.garmin.com/manuals/webhelp/GUID-D31AA1A2-C026-46EB-9699-FA94F1E8AF0B/EN-US/GUID-0F0AA80D-2DFC-4B26-A0CF-2DC394E4015B.html</li>
<li>Garmin Approach R50 owner's manual, "Preparing for a Shot": https://www8.garmin.com/manuals/webhelp/GUID-D31AA1A2-C026-46EB-9699-FA94F1E8AF0B/EN-US/GUID-F53D5F8B-88EC-4FB7-83B3-93361738BA1B.html</li>
<li>Rapsodo golf FAQ, MLM2PRO set-up and indoor space, fetched 30 Nov 2026: https://rapsodo.com/pages/frequently-asked-golf-questions-faq</li>
<li>Square Golf official UK Home product page: https://squaregolf.co.uk/products/square-golf-home-launch-monitor</li>
<li>Square Golf official FAQ, handedness: https://squaregolf.com/pages/faq-gq</li>
<li>SkyTrak ST MAX user guide (PDF), space, ball placement and care: https://resources.skytrakgolf.com/hubfs/ST%20MAX%20USER%20GUIDE.pdf</li>
<li>SkyTrak, plan your space: https://www.skytrakgolf.com/pages/plan-your-space</li>
<li>Shot Scope LM1 official UK product page: https://shotscope.com/uk/shop/products/golf-launch-monitors/lm1-launch-monitor/</li>
</ul>''',
)

FLOOR = dict(
    path="/golf/golf-simulator-flooring/",
    direct_answer=(
        "What flooring or floor protection does a UK home golf simulator need?",
        "Official maker notes are about a level hitting surface and a golf hitting mat, not about a published floor specification. SkyTrak's official ST MAX user guide recommends a hitting mat for indoor and outdoor use, and says always to use a safety net and a hitting mat specifically designed for golf when the hitting area or ball flight is restricted, including indoors. The official SkyTrak plan-your-space page says a quality mat helps save your hands, clubs and floor from fat shots. Official Garmin R10 wording is that, if you use a golf mat, the bottom edge of the launch monitor should sit above the mat. Official Square Golf Home wording is to place the monitor on flat ground at the same height as the ball. Official SkyTrak ST MAX wording is to sit the unit level with the hitting surface, because being too far above or below can affect capture. We have not tested mats, and we do not invent thickness, shock-absorption or noise figures.",
    ),
    title="Golf simulator flooring and floor protection (UK)",
    short="Golf simulator flooring",
    crumbs=GOLF,
    type="article",
    description="Official hitting-mat and level-surface notes for a UK golf simulator, plus dated mat sizes. No invented thickness, shock or noise figures.",
    faq=[
        ("Do you need a special floor under a hitting mat?", "Makers whose official pages we cite talk about a hitting mat and a level surface, not about a published floor type or thickness. We do not invent a underlayment specification."),
        ("Where should the launch monitor sit relative to the mat?", "It depends on the unit. Official Garmin R10 wording is that the bottom edge should sit above the mat. Official Square Golf Home and SkyTrak ST MAX wording is that the unit should be at the same height as, or level with, the hitting surface."),
        ("Is a small strike strip enough?", "A strike strip protects a small patch at the ball; a stance mat is large enough to stand and hit on the same surface. Dated sizes are on the hitting-mats page. Which you need depends on whether you already have a level, stable stance area."),
    ],
    related=[
        ("/golf/golf-hitting-mats/", "Hitting mats", "Dated Amazon UK mat sizes, including a stance mat and a strike strip."),
        ("/golf/golf-mats-compared/", "Mats compared", "The same dated listings side by side."),
        ("/golf/launch-monitor-setup-and-alignment/", "Setup and alignment", "Official height and placement relative to the hitting surface."),
        ("/golf/damp-garage-golf-simulator/", "Damp garages", "Official keep-dry notes, with no invented humidity target."),
        ("/golf/putting-at-home/", "Putting at home", "Putting mats are a different surface from a hitting mat."),
    ],
    body='''<p class="lede">A home golf bay needs a level place to stand and a surface that can take a swing. Official pages talk about hitting mats and monitor height, not about a floor specification we can invent. We have not tested mats or floors, and we list no shock, thickness or noise figures that a maker has not published.</p>
<h2>What official pages actually say</h2>
<ul>
<li>SkyTrak's official ST MAX user guide recommends a hitting mat for both indoor and outdoor use. The same guide says always to use a safety net and a hitting mat specifically designed for golf if the hitting area or the ball flight area is restricted, such as indoors or in the back garden of a residence.</li>
<li>SkyTrak's official plan-your-space page, under hitting mats and putting turfs, says a quality mat will make a big impact on how long you can play, "saving your hands, clubs, and floor from fat shots."</li>
<li>Garmin's official R10 manual says that if you are using a golf mat, the bottom edge of the launch monitor should sit above the mat.</li>
<li>Square Golf's official UK Home page says to place the monitor on flat ground at the same height as the golf ball.</li>
<li>SkyTrak's official ST MAX guide says to raise the unit level with the hitting surface, and that being too far above or below that surface can affect consistent shot capture and ball-flight data.</li>
</ul>
<p>Those notes are about a mat and a level hitting surface. They are not a published floor-type, underlayment, load or sound figure, so we do not add one.</p>
<h2>Mats we have already listed</h2>
<p>The hitting mats we fetched on Amazon UK on [[checked]] are described on [[link:/golf/golf-hitting-mats/|golf hitting mats]] and [[link:/golf/golf-mats-compared/|mats compared]]. In short:</p>
<ul>
<li>The listed [[buy:giraffyco-hitting-mat|GIRAFFYCO]] stance mat is 1.5 x 1.2 m.</li>
<li>The listed [[buy:costway-hitting-mat|COSTWAY]] mat is offered as 5 x 3 ft or 5 x 4 ft.</li>
<li>The listed [[buy:spurk-winter-strike-mat|Spurk Winter Strike]] mat is a 300 x 110 mm strike strip, which protects a small patch at the ball rather than a full stance area.</li>
</ul>
<p>A putting mat is a different surface. Official putting notes and the three putting mats we fetched on 30 Nov 2026 are on [[link:/golf/putting-at-home/|putting at home]] and [[link:/golf/putting-green-sizes/|putting green sizes]].</p>
<p>If the room is a damp garage, official keep-dry notes for the ST MAX and SimSpace drying notes are on [[link:/golf/damp-garage-golf-simulator/|damp UK garages]]. We have not found a published humidity target for a hitting mat, so we do not publish one.</p>
<p>Place the monitor after the mat is down, using [[link:/golf/launch-monitor-setup-and-alignment/|setup and alignment]], and measure ceiling height from the top of the mat with [[link:/golf/how-to-measure-a-golf-simulator-room/|how to measure a room]].</p>
<h2>Sources</h2><ul class="sources">
<li>SkyTrak ST MAX user guide (PDF), hitting-mat recommendation, restricted-space note and level-with-surface placement: https://resources.skytrakgolf.com/hubfs/ST%20MAX%20USER%20GUIDE.pdf</li>
<li>SkyTrak, plan your space, hitting mats and putting turfs: https://www.skytrakgolf.com/pages/plan-your-space</li>
<li>Garmin Approach R10 owner's manual, "Preparing for a Shot", mat-height note: https://www8.garmin.com/manuals/webhelp/GUID-E2BBF6BE-4276-436F-B697-59ABEFD61933/EN-US/GUID-88F65277-47D4-403D-8F79-719CAA256D6B.html</li>
<li>Square Golf official UK Home product page, flat-ground and same-height note: https://squaregolf.co.uk/products/square-golf-home-launch-monitor</li>
<li>Amazon UK hitting-mat listings linked from this site, checked [[checked]].</li>
</ul>''',
)

SHORT = dict(
    path="/golf/short-game-and-chipping-into-a-net/",
    direct_answer=(
        "Can you practise short game and chipping into a net in a smaller UK room?",
        "Only if that model's official indoor figures still fit. We have not found an official shorter ball-to-net distance for chips or pitches, so we do not invent one. Official Garmin R10 wording is at least 8 ft (2.4 m) from tee to net indoors, for the set-up, and the official R10 and R50 manuals also ask for a net or screen high enough and extended enough for high-lofted or errant shots. The official Rapsodo FAQ we fetched on 30 Nov 2026 asks for at least 8 ft from ball to net. Square Golf's official UK Home page lists wedges and a putter on the same platform as a driver. SkyTrak's official ST MAX software guide includes a Chip &amp; Putt tee option and a Wedge Matrix practice mode, plus separate putting modes. Putting on a floor mat is covered on the putting pages; it is not a substitute for official full-swing clearance if you still intend to hit a driver.",
    ),
    title="Short game and chipping into a golf net (UK)",
    short="Short game into a net",
    crumbs=GOLF,
    type="article",
    description="Official short-game and high-loft notes for chipping into a net. No invented shorter room sizes, tests or chip distances.",
    faq=[
        ("Can you use a shorter ball-to-net gap for chips only?", "Not unless that model's current official page publishes a shorter figure. The indoor distances we cite for Garmin R10 and Rapsodo MLM2PRO are the official indoor figures, and we have not found a separate official chip distance, so we do not invent one."),
        ("Do high-lofted shots change the net you need?", "Official Garmin R10 and R50 manuals ask for a net or impact screen that is high enough and extended enough to account for high-lofted shots or any errant shots, with adequate free space behind it and a padded frame."),
        ("Is putting the same as chipping into a net?", "No. Software putting modes and a floor putting mat are a different activity. Official SkyTrak and Square Golf putting notes, and the mats we fetched, are on the putting-at-home page."),
    ],
    related=[
        ("/golf/putting-at-home/", "Putting at home", "Official putting modes and dated putting mats."),
        ("/golf/golf-nets-for-the-garden/", "Garden nets", "Dated net listings for outdoor practice."),
        ("/golf/golf-net-vs-impact-screen/", "Net vs impact screen", "When a net is enough, and when a screen is for projection."),
        ("/golf/launch-monitor-setup-and-alignment/", "Setup and alignment", "Official placement still applies for wedges."),
        ("/golf/room-size-guide/", "Room size guide", "Official indoor depth and height figures."),
    ],
    body='''<p class="lede">Short-game practice at home is real, but it does not come with a smaller official room unless a maker publishes one. We have not found an official shorter ball-to-net distance for chips or pitches, so we do not invent a compact-chip layout. The notes below are from official pages. We have not tested chipping into a net.</p>
<h2>Official space notes still apply</h2>
<p>If you hit wedges or chips into a net with a launch monitor, use that model's official indoor placement and ball-flight figures, collected on [[link:/golf/launch-monitor-setup-and-alignment/|setup and alignment]] and the [[link:/golf/room-size-guide/|room size guide]]:</p>
<ul>
<li>Garmin's official R10 manual requires the tee to be at least 8 ft (2.4 m) from the net indoors, with the unit 6 to 8 ft (1.8 to 2.4 m) behind the tee.</li>
<li>The official Rapsodo golf FAQ we fetched on 30 Nov 2026 asks for at least 8 ft from the ball to the net, plus 7.5 ft behind the ball.</li>
<li>SkyTrak's official ST MAX unobstructed area is 10 ft (3.35 m) length and 10 ft (3.35 m) width, with ceiling height depending on your height and club. It does not publish a reduced short-game footprint.</li>
</ul>
<p>Official Garmin R10 and R50 indoor safety wording also asks you to make sure any net or impact screen is high enough and extended enough to account for high-lofted shots or any errant shots, with adequate free space behind the net or screen and a padded enclosure frame to help reduce ricochet. That matters for chips and pitches as much as for a mid-iron. Ceiling height is still measured from the hitting mat; see [[link:/golf/golf-simulator-ceiling-height/|ceiling height]].</p>
<h2>What official software pages say about short game</h2>
<ul>
<li>Square Golf's official UK Home page says you can practise with your driver, fairway woods, hybrids, irons, wedges and putter on one platform. That is a software and use claim, not a shorter official room size.</li>
<li>SkyTrak's official ST MAX user guide lists a Chip &amp; Putt tee-box option (described there as Orange-Chip &amp; Putt) and a Wedge Matrix practice mode, described as a clock-drill to understand your wedges. The same guide has separate putting modes (Auto Putt, Putt It Out, Manual Input, Auto Fixed and Auto Two Putt, with gimme distances of 0, 3, 5 or 10 ft in Putt It Out). Those putting modes are covered on [[link:/golf/putting-at-home/|putting at home]]; they are not a chip-into-a-net distance.</li>
</ul>
<p>A net in the garden can be a short-game option where you have outdoor space and permission; dated net listings are on [[link:/golf/golf-nets-for-the-garden/|golf nets for the garden]]. For a projected bay versus a net, see [[link:/golf/golf-net-vs-impact-screen/|net vs impact screen]].</p>
<p>If the room cannot take a driver, say so early and do not assume wedges make the official ceiling or depth figures go away. The planning path is still [[link:/golf/planning-a-home-golf-simulator/|planning a home golf simulator]].</p>
<h2>Sources</h2><ul class="sources">
<li>Garmin Approach R10 owner's manual, indoor tee-to-net distance and high-lofted-shot net notes: https://www8.garmin.com/manuals/webhelp/GUID-E2BBF6BE-4276-436F-B697-59ABEFD61933/EN-US/GUID-88F65277-47D4-403D-8F79-719CAA256D6B.html</li>
<li>Garmin Approach R50 owner's manual, "Preparing for a Shot", high-lofted-shot net notes: https://www8.garmin.com/manuals/webhelp/GUID-D31AA1A2-C026-46EB-9699-FA94F1E8AF0B/EN-US/GUID-F53D5F8B-88EC-4FB7-83B3-93361738BA1B.html</li>
<li>Rapsodo golf FAQ, indoor space, fetched 30 Nov 2026: https://rapsodo.com/pages/frequently-asked-golf-questions-faq</li>
<li>Square Golf official UK Home product page, full swing and putting including wedges: https://squaregolf.co.uk/products/square-golf-home-launch-monitor</li>
<li>SkyTrak ST MAX user guide (PDF), unobstructed area, Chip &amp; Putt tee option, Wedge Matrix and putting modes: https://resources.skytrakgolf.com/hubfs/ST%20MAX%20USER%20GUIDE.pdf</li>
</ul>''',
)

USED_RACE = dict(
    path="/racing/used-sim-racing-kit/",
    direct_answer=(
        "What should you check when buying used sim racing kit in the UK?",
        "Confirm the exact model and platform SKU, the quick-release standard on both the wheel and the base, that official firmware and software still support that unit, and that the sale includes the power supply, any required quick-release, pedals, clamps and cables. Official notes already on this site include Fanatec's wording that QR2 is not compatible with QR1 unless both sides are converted, and that the CSL DD cannot be upgraded for PlayStation. MOZA's official FAQ says most of its bases are for Windows PCs and that it does not support PS4 or PS5. We list no used prices, and we have not inspected second-hand kit.",
    ),
    title="Buying used sim racing kit (UK)",
    short="Used sim racing kit",
    crumbs=RACE,
    type="article",
    description="A UK checklist for used wheels, pedals and cockpits: exact model, platform, quick release, firmware and accessories. No used prices.",
    faq=[
        ("Do you list used prices?", "No. The Amazon UK prices on this site are dated new-listing snapshots. A used price is a private sale, and we do not invent one."),
        ("Why does the quick release matter on a used Fanatec wheel?", "Official Fanatec wording is that QR2 is a different mechanical shape from QR1 and is not compatible with it. Both the steering wheel and the wheel base need QR2 components to use QR2. A used wheel and a used base can be different standards."),
        ("Can a used PC-only base be upgraded for a console later?", "Not if the official page says it cannot. Fanatec's official EU page says the CSL DD cannot be upgraded for PlayStation. Confirm the exact SKU, not just the product family."),
    ],
    related=[
        ("/racing/wheel-quick-release/", "Wheel quick release", "Official Fanatec QR2 and Logitech RS QR notes."),
        ("/racing/sim-racing-wheels-ps5-xbox-pc/", "Wheels by platform", "Official and listing-title notes for PS5, Xbox and PC."),
        ("/racing/planning-a-sim-racing-setup/", "Planning order", "Platform and wheel before you buy any unit, used or new."),
        ("/racing/shifters-and-handbrakes/", "Shifters and handbrakes", "Official add-on compatibility, which also applies to used accessories."),
        ("/golf/used-golf-launch-monitors/", "Used launch monitors", "The same style of checklist for golf hardware."),
    ],
    body='''<p class="lede">Used sim racing kit can be a way to get a wheel or cockpit that already fits your room, but the checks are about identity, platform and official compatibility, not about a price we can invent. We have not inspected second-hand units. The dated Amazon UK prices elsewhere on this site are for the new listings we fetched, not for used sales.</p>
<h2>Confirm the exact model and platform</h2>
<ul>
<li>Match the name, edition and platform to the official page and the exact SKU. A Fanatec CSL DD is not a Gran Turismo DD Pro. A Logitech G923 is not an RS50 or a G PRO. Official and listing-title platform notes are on [[link:/racing/sim-racing-wheels-ps5-xbox-pc/|wheels for PS5, Xbox and PC]].</li>
<li>Official facts already cited there are worth repeating on a used sale: Fanatec's official EU page says the CSL DD cannot be upgraded for PlayStation, and MOZA's official FAQ says most of its bases are for Windows PCs and that it does not support PS4 or PS5.</li>
<li>Ask for clear photos of the model label, connectors, and the unit in the official app or driver, with the firmware version visible where the maker shows one.</li>
</ul>
<h2>Quick release, firmware and software</h2>
<p>On Fanatec hardware, official support wording is that QR2 is an all-new mechanical design and is not compatible with QR1, although many QR1 products can be upgraded. Both the steering wheel and the wheel base must be equipped with QR2 components to use QR2. A used wheel and a used base can therefore be a mismatch even when both say "Fanatec". Details are on [[link:/racing/wheel-quick-release/|wheel quick release]].</p>
<p>Before you pay, check the maker's current driver or app still lists that model, and whether a firmware update is offered. Official Fanatec guidance for the ClubSport Handbrake V2 is to update wheel-base firmware for maximum compatibility. A seller who cannot show a working connection on the platform you own is selling an incomplete set-up, not a bargain to tidy up later.</p>
<h2>Accessories, mounts and condition</h2>
<ul>
<li>Confirm that required parts are included: power supply, wheel rim or QR, pedals if the sale is described as a kit, desk clamp or cockpit bolts, and any shifter or handbrake cables. Official add-on notes are on [[link:/racing/shifters-and-handbrakes/|shifters and handbrakes]].</li>
<li>For a cockpit, check the official footprint and any published driver-weight limit against your room and doorway, using [[link:/racing/sim-racing-room-size/|sim racing room size]]. Official Playseat Challenge ActiFit figures we already cite are 136 x 54 x 96 cm and 9 kg. Official Next Level Racing F-GT figures are 140 x 60 x 125 cm in GT mode or 170 x 60 x 100 cm in Formula mode, with a 130 kg maximum.</li>
<li>Look at cable ends, pedal plates, wheel-base shafts and seat fixings for damage. We have not tested used kit and we do not grade condition.</li>
</ul>
<p>Buy from a route that lets you check the kit works on your platform, and be wary of a device whose ownership history or missing charger is unexplained. This site does not authenticate listings.</p>
<p>If a used sale fails these checks, the new Amazon UK options we have already dated are on [[link:/racing/direct-drive-wheels/|wheels]] and [[link:/racing/cockpits-and-rigs/|cockpits]], with planning still starting from [[link:/racing/planning-a-sim-racing-setup/|planning a sim racing setup]].</p>
<h2>Sources</h2><ul class="sources">
<li>Fanatec support, "Which products can be converted to QR2": https://help.fanatec.com/hc/en-us/articles/30011253510289-Which-products-can-be-converted-to-QR2</li>
<li>Fanatec official EU CSL DD QR2 page, already cited on the platform guide, for the no-PlayStation-upgrade note.</li>
<li>MOZA official wheel-base FAQs, already cited on the platform guide: https://support.mozaracing.com/en/support/solutions/articles/70000627811-wheel-base-faqs</li>
<li>Playseat Challenge ActiFit FAQ and Next Level Racing F-GT support page, already cited for official footprints and the 130 kg maximum.</li>
<li>Makers' current official support, firmware and compatibility lists for the specific model.</li>
</ul>''',
)

FLAT_RACE = dict(
    path="/racing/sim-racing-in-a-uk-flat/",
    direct_answer=(
        "Can you run a sim racing rig in a UK flat?",
        "It can work if the official footprint fits, you can get the rig through the door, and your lease or building rules allow it. Official Playseat Challenge ActiFit figures are 136 x 54 x 96 cm and 9 kg; official Next Level Racing F-GT figures are 140 x 60 x 125 cm in GT mode or 170 x 60 x 100 cm in Formula mode, with a 130 kg maximum. Agree hours with neighbours as a courtesy. We have not measured sound or vibration through a party floor, and we do not publish a decibel figure or a legal noise limit.",
    ),
    title="Sim racing in a UK flat or apartment",
    short="Sim racing in a UK flat",
    crumbs=RACE,
    type="article",
    description="Official rig footprints, doorway checks and neighbour courtesy for sim racing in a UK flat. No invented decibel figures or legal limits.",
    faq=[
        ("Is a folding seat easier in a flat than a fixed cockpit?", "Often, because you can put it away between sessions. Official Playseat Challenge ActiFit figures are 136 x 54 x 96 cm and 9 kg. A fixed official F-GT is larger, at 140 x 60 x 125 cm in GT mode or 170 x 60 x 100 cm in Formula mode. Measure the room and the doorway either way."),
        ("Do you publish a noise figure for a rig in a flat?", "No. We have not measured sound or vibration, and we do not invent a decibel figure or a legal limit. Agree hours with neighbours and check your lease or building rules."),
        ("Do official floor mats make a rig quiet?", "Official pages describe size and, for the Next Level Racing XL mat, an anti-slip underlay. They do not publish a noise figure, so we do not claim one."),
    ],
    related=[
        ("/racing/folding-sim-racing-rigs/", "Folding sim racing rigs", "Official Challenge size and other foldable options."),
        ("/racing/sim-racing-room-size/", "Sim racing room size", "Official footprints and doorway checks."),
        ("/racing/desk-setup-vs-cockpit/", "Desk setup vs cockpit", "When a clamp or stand may be enough."),
        ("/racing/sim-racing-in-a-garage/", "Sim racing in a garage", "Official Logitech ambient-temperature notes, with no invented humidity figure."),
        ("/golf/golf-simulator-in-a-uk-flat/", "Golf simulator in a UK flat", "The same courtesy approach for a golf bay."),
    ],
    body='''<p class="lede">A sim racing rig can live in a UK flat, but the limits are the official footprint, the doorway, your lease or building rules, and courtesy to neighbours. We have not measured sound or vibration through a party floor or wall, and we do not publish a decibel figure or a legal noise limit.</p>
<h2>Space, weight and getting it indoors</h2>
<p>Tape out the floor and check the doorway and stairs against official or already-cited dimensions, using [[link:/racing/sim-racing-room-size/|sim racing room size]]:</p>
<ul>
<li>Official Playseat Challenge ActiFit: 136 x 54 x 96 cm and 9 kg. That folding seat is often easier to store in a flat than a fixed cockpit; see [[link:/racing/folding-sim-racing-rigs/|folding sim racing rigs]].</li>
<li>Official Next Level Racing F-GT: 140 x 60 x 125 cm in GT mode or 170 x 60 x 100 cm in Formula mode, with a 130 kg maximum.</li>
<li>A desk clamp or a wheel stand keeps a smaller footprint if you already have a solid desk; official Logitech wording for its PRO load-cell pedals is that, on the floor, about 30 kg is likely the maximum unless the pedals are secured. Compare formats on [[link:/racing/desk-setup-vs-cockpit/|desk setup vs cockpit]].</li>
</ul>
<p>Leave space to get in and out, and to reach sockets without trailing leads across a walkway. Cable and power notes are on [[link:/racing/sim-racing-cable-management-and-power/|cables and power]].</p>
<h2>Floor mats, courtesy and building rules</h2>
<p>Next Level Racing's official support page for the XL floor mat (product code NLR-A021) lists 186.5 x 89 cm, 3.3 kg, polyester fibre, compatibility with current Next Level Racing cockpits, and an anti-slip underlay that the page says keeps the mat in place. Playseat's official Floor Mat XL FAQ lists 156.5 x 67 cm and 2.8 kg, and says the mat is compatible with all current Playseat racing cockpits. Those are size, weight and compatibility notes. They are not a published noise or vibration figure, so we do not treat a mat as proof that neighbours will not hear a rig.</p>
<p>Check your lease, tenancy or building rules before you bolt a cockpit down or run a rig late in the evening. Agree hours with neighbours rather than assuming a folding seat or a floor mat makes the room quiet. If someone shares a party wall or a floor, start conservatively.</p>
<p>Plan the platform and the mount before you buy, using [[link:/racing/planning-a-sim-racing-setup/|planning a sim racing setup]]. If the flat cannot take a fixed cockpit, a folding seat or a desk set-up is the honest answer, not a smaller unofficial footprint.</p>
<h2>Sources</h2><ul class="sources">
<li>Playseat Challenge ActiFit FAQ, official size and weight: https://www.playseat.com/en-us/pages/faq-challenge-actifit</li>
<li>Next Level Racing F-GT Cockpit (NLR-S010) support page, official size and 130 kg maximum: https://support.nextlevelracing.com/hc/en-us/articles/13018208861199-Next-Level-Racing-F-GT-Cockpit-NLR-S010</li>
<li>Next Level Racing, XL floor mat (NLR-A021): <a href="https://support.nextlevelracing.com/hc/en-us/articles/15786585746319-XL-Premium-Floor-Mat-NLR-A021">Next Level Racing support article for floor mat NLR-A021</a></li>
<li>Playseat Floor Mat XL FAQ, official size and weight: https://www.playseat.com/en-us/pages/faq-floor-mat</li>
<li>Official Logitech G PRO Racing Pedals floor-mount note, already cited on the desk-versus-cockpit guide.</li>
</ul>''',
)

SHIFT = dict(
    path="/racing/shifters-and-handbrakes/",
    direct_answer=(
        "What official notes exist for sim racing shifters and handbrakes?",
        "It depends on the maker and how the accessory is connected. Official Fanatec wording is that the ClubSport Shifter SQ V1.5 works with all Fanatec wheel bases, in H-pattern or sequential mode, via the Shifter 1 RJ12 port, and that the ClubSport Handbrake V2 is plug-and-play with current Fanatec wheel bases, with PC, Xbox and PlayStation support when used with a compatible wheel or base. Official Logitech wording is that the RS Shifter &amp; Handbrake is a 2-in-1 sequential shifter and handbrake with toolless mode switching, a table clamp, and console support when connected to a compatible Logitech G steering wheel. Official MOZA pages list the HGP as a 7+R H-pattern shifter at 1.8 kg, and the HBP as a 0.7 kg dual-mode handbrake, each able to connect by USB or through a compatible MOZA wheel base. Official Thrustmaster pages list the TH8S as a 7+R H-pattern shifter with USB and DIN connectors, and the TSS Handbrake Sparco Mod + as a progressive handbrake and sequential shifter. We list no accessory prices, and we have not tested these units.",
    ),
    title="Sim racing shifters and handbrakes (UK)",
    short="Shifters and handbrakes",
    crumbs=RACE,
    type="article",
    description="Official Fanatec, Logitech, MOZA and Thrustmaster shifter and handbrake notes. No accessory prices, tests or ratings.",
    faq=[
        ("Can a shifter sold for one brand be assumed to work on another wheel base?", "Only if the official page says so. Several official pages describe PC use via USB, and console use only when the accessory is connected through a compatible wheel or base from the same ecosystem. Check that model's current official compatibility list."),
        ("Is the Logitech RS unit a separate shifter and a separate handbrake?", "Official Logitech wording is that it is a 2-in-1 sequential shifter and handbrake with toolless mode switching, and that you can pair two units for a dedicated shifter and a dedicated handbrake."),
        ("Do you list Amazon UK prices for these accessories?", "No. We have not fetched dated Amazon UK snapshots for these shifters and handbrakes, so we do not invent a price."),
    ],
    related=[
        ("/racing/wheel-quick-release/", "Wheel quick release", "Official QR standards, which are separate from shifter ports."),
        ("/racing/sim-racing-wheels-ps5-xbox-pc/", "Wheels by platform", "Confirm the wheel's platform before you add an accessory."),
        ("/racing/used-sim-racing-kit/", "Used sim racing kit", "Check cables, firmware and compatibility on a used add-on too."),
        ("/racing/planning-a-sim-racing-setup/", "Planning order", "Platform and wheel come before extras."),
        ("/racing/sim-racing-glossary/", "Sim racing glossary", "Load cell, direct drive and other official terms."),
    ],
    body='''<p class="lede">A shifter or handbrake is an add-on, and official compatibility is usually about the port, the platform and the exact wheel or base, not about a generic "it will just work" claim. The notes below come from official product and support pages. We have not tested these accessories, we list no prices for them, and this is not a ranking.</p>
<h2>Official notes, by maker</h2>
<div class="tbl"><table>
<thead><tr><th scope="col">Accessory (official page)</th><th scope="col">What the official page says</th></tr></thead>
<tbody>
<tr><th scope="row">Fanatec ClubSport Shifter SQ V1.5</th><td>Official guide: full metal construction, 7-gear H-pattern mode plus a reverse inhibitor, and a sequential mode, with a slider to switch between them. Compatible with all Fanatec wheel bases. Connects with the included RJ12 cable to the wheel base's Shifter 1 port, which the page says allows use on PC and consoles. It can also be used as a standalone product on PC with the ClubSport USB Adapter; official wording is that it will not work on consoles using that adapter. Mounting options include bottom and side mounts, a table clamp (sold as a related accessory on that page), and a note that the side-mounting rails can also attach the ClubSport Handbrake V2.</td></tr>
<tr><th scope="row">Fanatec ClubSport Handbrake V2</th><td>Official guide, last updated 12 February 2026: load-cell sensor, adjustable preload, three angle positions, invertible orientation, and travel adjustment with a removable spacer at 60, 70 and 80 mm. Compatible and plug-and-play with all current Fanatec wheel bases and most older CSL Elite and ClubSport wheel bases. Official wording is that it is fully compatible with PC, and with Xbox One / Xbox Series X|S when used with a compatible steering wheel, and with PlayStation 4/5 when used with a compatible wheel base. It can also be connected to the handbrake port on listed Fanatec pedals, including the CSL Elite Pedals V2, or used standalone on PC with the ClubSport USB Adapter in Handbrake Mode. Official advice is to update wheel-base firmware before use.</td></tr>
<tr><th scope="row">Logitech RS Shifter &amp; Handbrake</th><td>Official product page: 2-in-1 sequential shifter and handbrake with toolless mode switching, or two units paired for a dedicated shifter and handbrake. Official handbrake wording includes a 20-degree angle of movement and a dual-stage spring. A height-adjustable handle and a table clamp are listed, with the clamp described as having a steel core. Official Logitech specification page: unit 157 mm high (359 mm at maximum handle height) by 136 mm by 114 mm, 1625 g; clamp 800 g; 2.5 m cable; G HUB software; Windows 10 or later; PlayStation 5, PlayStation 4, Xbox Series X|S and Xbox One when connected to a compatible Logitech G steering wheel. Supported hardware listed there includes PRO Racing Wheels and, on PC, G29, G920 and G923 with a Racing Adapter.</td></tr>
<tr><th scope="row">MOZA HGP Shifter</th><td>Official support page: 7+R H-pattern, 100 x 140 x 250 mm, 1.8 kg, 15-bit non-contact angle sensor, USB-B to PC or RJ11 to a compatible MOZA wheel base. Mounting is described for aluminium profile rigs; a Universal Mounting Plate is listed as sold separately for desktop use, and a dedicated table clamp is also mentioned. Official FAQ wording is that Xbox compatibility requires connection through a compatible MOZA wheel base, such as the R3, via the RJ11 cable.</td></tr>
<tr><th scope="row">MOZA HBP Handbrake</th><td>Official support page: 153 x 68.3 x 365.5 mm, 0.7 kg, 16-bit non-contact angle sensor, adjustable resistance with swappable springs, and horizontal (rally/drift) or vertical (road car) lever mounting. Connection is USB direct to a PC, or into a compatible MOZA wheel base. Official FAQ wording is that it works with all MOZA wheel bases, with the Universal Mounting Plate sold separately for desktop use.</td></tr>
<tr><th scope="row">Thrustmaster TH8S Shifter Add-On</th><td>Official product page: 8-position (7+1) H-pattern shift plate, metal shift lever, dual USB and DIN connectors. Official wording is that it is compatible on PS5, PS4, Xbox One and Xbox Series X|S with all Thrustmaster Force Feedback racing wheels, and with all racing wheels on PC, with the list of compatible racing wheels on the Thrustmaster support site. A built-in clamp is listed for tables, desks and supports 0.04 to 1.6 in (0.1 to 4 cm) thick, with no tools required. Official dimensions: 220 mm depth, 130 mm width, 240 mm height, 0.6 kg.</td></tr>
<tr><th scope="row">Thrustmaster TSS Handbrake Sparco Mod +</th><td>Official product page: progressive handbrake and sequential shifter modes, listed as 90 percent metal (steel and aluminium), with Hall-effect magnetic sensors. Official dimensions: 25.8 cm length, 13.6 cm width, 32.7 cm height, 2070 g. Official wording describes compatibility on PC with all racing wheels, and on consoles with listed Thrustmaster bases when connected through the DIN connector. It can be attached to a cockpit with built-in screw threads, or to a desk with the TM Racing Clamp, which the page says is sold separately. The same page publishes older console game lists; treat those as the lists on that page, and check Thrustmaster's current official compatibility information for a game you actually play.</td></tr>
</tbody>
</table></div>
<p>Choose the wheel and platform first, using [[link:/racing/planning-a-sim-racing-setup/|planning a sim racing setup]] and [[link:/racing/sim-racing-wheels-ps5-xbox-pc/|wheels for PS5, Xbox and PC]], then confirm the add-on against that official list. A used shifter or handbrake still needs the correct cable and firmware; see [[link:/racing/used-sim-racing-kit/|used sim racing kit]].</p>
<h2>Sources</h2><ul class="sources">
<li>Fanatec, guide to the ClubSport Shifter SQ V1.5: https://www.fanatec.com/us/en/explorer/products/shifters/guide-to-fanatecs-clubsport-shifter-sq-v15/</li>
<li>Fanatec, guide to the ClubSport Handbrake V2 (updated 12 February 2026): https://www.fanatec.com/us/en/explorer/products/shifters/guide-to-fanatecs-clubsport-handbrake-v2/</li>
<li>Logitech G, RS Shifter &amp; Handbrake product page: https://www.logitechg.com/en-us/shop/p/rs-shifter-handbrake</li>
<li>Logitech support, RS Shifter &amp; Handbrake specification: https://support.logi.com/hc/en-us/articles/24839358816023-Specification-RS-Shifter-Handbrake</li>
<li>MOZA support, HGP Shifter: https://support.mozaracing.com/en/support/solutions/articles/70000684329-moza-hgp-shifter-product-support</li>
<li>MOZA support, HBP Handbrake: https://support.mozaracing.com/en/support/solutions/articles/70000684331-moza-hbp-handbrake-product-support</li>
<li>Thrustmaster, TH8S Shifter Add-On: https://www.thrustmaster.com/en-us/products/th8s-shifter-add-on/</li>
<li>Thrustmaster, TSS Handbrake Sparco Mod +: https://www.thrustmaster.com/en-us/products/tss-handbrake-sparco-mod/</li>
</ul>''',
)

QR = dict(
    path="/racing/wheel-quick-release/",
    direct_answer=(
        "What official notes exist for sim racing wheel quick releases?",
        "Official Fanatec wording is that QR2 is a new mechanical design with a squared, tapered shape and spring-loaded locking pins, and that it is not compatible with QR1. Both the steering wheel and the wheel base need QR2 components to use QR2, with different Base-Side types for different bases (Type-C for CSL DD and Gran Turismo DD Pro, Type-M for Podium bases, Type-F for ClubSport DD). Official Logitech wording is that the RS QR Adapter attaches aftermarket steering wheels with 70 mm and 50.8 mm PCD bolt patterns to compatible Logitech G direct drive bases on PC, with front- or rear-mounting options. We have not tested these couplings, and we list no QR prices.",
    ),
    title="Sim racing wheel quick release (UK)",
    short="Wheel quick release",
    crumbs=RACE,
    type="article",
    description="Official Fanatec QR2 and Logitech RS QR Adapter notes for swapping steering wheels. No QR prices, tests or ratings.",
    faq=[
        ("Will a Fanatec QR2 wheel click onto a QR1 base?", "Not without converting the matching side. Official Fanatec wording is that QR2 is not compatible with QR1, and that both the steering wheel and the wheel base must be equipped with QR2 components to use QR2."),
        ("What bolt pattern does the Logitech RS QR Adapter officially support?", "The official Logitech G product page says it supports 70 mm and 50.8 mm PCD aftermarket steering wheels, with front- or rear-mounting options, on compatible Logitech G direct drive bases on PC."),
        ("Do you list a UK price for a quick release?", "No. We have not fetched a dated Amazon UK snapshot for these QR parts, so we do not invent a price."),
    ],
    related=[
        ("/racing/used-sim-racing-kit/", "Used sim racing kit", "A used wheel and base can be different QR standards."),
        ("/racing/direct-drive-wheels/", "Direct drive wheels", "The wheel bases we have already listed."),
        ("/racing/fanatec-csl-dd-vs-moza-r5-vs-logitech-g-pro/", "CSL DD vs MOZA R5 vs G PRO", "Three direct drive options, official figures and dated prices."),
        ("/racing/shifters-and-handbrakes/", "Shifters and handbrakes", "Add-ons use ports, not the steering-wheel QR."),
        ("/racing/sim-racing-wheels-ps5-xbox-pc/", "Wheels by platform", "Confirm the base's platform before you change rims."),
    ],
    body='''<p class="lede">A quick release is the coupling between a steering wheel and a wheel base. Official pages are specific about which sides have to match. We have not tested these systems, we list no prices for the QR parts themselves, and this is not a ranking.</p>
<h2>Fanatec QR2, from official support</h2>
<p>Fanatec's official support article "Which products can be converted to QR2" describes QR2 as an all-new quick-release system and the first major change to internal Fanatec compatibility since the ClubSport Wheel Base in 2011. Official wording is that the mechanism uses a squared and tapered shape with spring-loaded locking pins, and that this shape is not compatible with QR1, which uses a round shaft and spring-loaded metal balls, although many QR1 products can be upgraded.</p>
<p>To use QR2, official wording is that both the steering wheel and the wheel base must be equipped with QR2 components: Wheel-Side on the wheel, Base-Side on the base. Official Wheel-Side options listed there are:</p>
<ul>
<li>QR2 Pro Wheel-Side, CNC-machined aluminium, described as meeting FIA requirements.</li>
<li>QR2 Wheel-Side, diecast aluminium.</li>
<li>QR2 Lite Wheel-Side, carbon fibre-reinforced composite, designed for CSL steering wheels, with a shorter official compatibility list than the metal Wheel-Sides.</li>
</ul>
<p>Official Base-Side types are also different products: Type-C for the CSL DD and Gran Turismo DD Pro, Type-M for Podium wheel bases, and Type-F for ClubSport DD and ClubSport DD+. Official wording is that all QR2 Wheel-Side variants are compatible with all QR2 Base-Side variants. The official QR2 Wheel-Side product page also says spring-loaded locking pins allow you to hot-swap between wheel styles without needing to restart the sim or the wheel base, and that both sides must be QR2.</p>
<p>The same support article lists which wheels and bases can be upgraded, and which legacy wheels and bases are not compatible with QR2, including the CSL Elite Wheel Base family and ClubSport Wheel Base V2.5. Check that list for the exact model, especially on a used sale; see [[link:/racing/used-sim-racing-kit/|used sim racing kit]]. Official wording also says that when you upgrade from QR1 to QR2, the distance between the wheel base and the steering wheel may change slightly.</p>
<h2>Logitech RS QR Adapter, from the official product page</h2>
<p>Logitech G's official RS QR Adapter page describes a quick-release adapter for attaching aftermarket steering wheels to compatible Logitech G direct drive bases on PC. Official wording is that it supports 70 mm and 50.8 mm PCD aftermarket steering wheels, with front- or rear-mounting options, and that wheels with integrated controls can be connected to the PC via a USB cable supplied with the aftermarket wheel. The same page says you can use your own shifters or handbrakes. We have not tested this adapter, and we do not list a price for it.</p>
<p>Shifters and handbrakes are a separate connection, not this wheel QR; see [[link:/racing/shifters-and-handbrakes/|shifters and handbrakes]]. Confirm the wheel base's platform first on [[link:/racing/sim-racing-wheels-ps5-xbox-pc/|wheels for PS5, Xbox and PC]].</p>
<h2>Sources</h2><ul class="sources">
<li>Fanatec support, "Which products can be converted to QR2": https://help.fanatec.com/hc/en-us/articles/30011253510289-Which-products-can-be-converted-to-QR2</li>
<li>Fanatec, QR2 Wheel-Side product page: https://www.fanatec.com/us/en/p/sim-racing-accessories/qr2_ws/qr2-wheel-side</li>
<li>Logitech G, RS QR Adapter product page: https://www.logitechg.com/en-us/shop/p/rs-qr-adapter</li>
</ul>''',
)

GAMES = dict(
    path="/racing/sim-racing-games-and-platforms/",
    direct_answer=(
        "Which official platform and system notes should you check before buying a sim racing game?",
        "Start with the official publisher or platform page for the game, then the official hardware page for your wheel. Official iRacing system requirements (fetched 30 Nov 2026) list Windows 11 64-bit, a 4-core CPU minimum, 16 GB of DDR4 or better RAM, a dedicated GPU with 6 GB of video memory, DirectX 11 and at least 40 GB of storage, and they do not support Mac, Linux or virtual machines. Official EA F1 25 PC requirements list Windows 10 64-bit version 21H1 or newer, DirectX 12 and 100 GB of space, with a minimum of 8 GB of RAM. Official PlayStation UK wording is that Gran Turismo 7 is available on PS5 and PS4, with PlayStation VR2 optional, and that PS Plus is required for online play. Official Forza Support wording is that Forza Motorsport on PC is available through PC Game Pass, the Microsoft Store and Steam, with cross-play and cross-save with Xbox Series X|S. A 505 Games FAQ lists Assetto Corsa Competizione on PlayStation 5 and Xbox Series X|S as well as earlier console versions. Hardware still has to match: official Fanatec wording is that the CSL DD cannot be upgraded for PlayStation, and official MOZA wording is that most of its bases are for Windows PCs.",
    ),
    title="Sim racing games and platform requirements (UK)",
    short="Games and platforms",
    crumbs=RACE,
    type="article",
    description="Official iRacing, F1 25, Gran Turismo 7, Forza Motorsport and ACC platform notes, plus wheel compatibility already cited. No game prices or reviews.",
    faq=[
        ("Does a PlayStation wheel automatically work in every PS5 racing game?", "No. Confirm both the official wheel-platform page and the official game page. Some bases cannot be upgraded later; Fanatec's official wording is that the CSL DD cannot be upgraded for PlayStation."),
        ("What operating system does official iRacing support?", "The official iRacing system-requirements page we fetched on 30 Nov 2026 lists Windows 11 64-bit as supported, notes that Microsoft ended support for Windows 10 in October 2025, and says virtual machines, Mac OS and Linux are not supported."),
        ("Do you list game prices?", "No. Store prices change, and we have not kept a dated game-price snapshot, so we do not invent one."),
    ],
    related=[
        ("/racing/sim-racing-wheels-ps5-xbox-pc/", "Wheels by platform", "Official and listing-title notes for the wheels we list."),
        ("/racing/planning-a-sim-racing-setup/", "Planning order", "Confirm the platform before you buy a wheel or a game."),
        ("/racing/monitors-triple-screens-vr/", "Monitors, triples and VR", "Official PSVR2 notes already cited, including the under-12 restriction."),
        ("/racing/shifters-and-handbrakes/", "Shifters and handbrakes", "Console add-ons often need a compatible wheel or base."),
        ("/racing/sim-racing-for-beginners/", "Sim racing for beginners", "A shorter first-buy path in the same order."),
    ],
    body='''<p class="lede">The game you want to play and the wheel you can connect are separate official questions. The figures below come from publisher or platform pages we fetched, and from hardware notes already cited on this site. We have not tested these games, we list no game prices, and this is not a ranking.</p>
<h2>Official game and platform notes</h2>
<div class="tbl"><table>
<thead><tr><th scope="col">Game</th><th scope="col">Official platform or system notes</th></tr></thead>
<tbody>
<tr><th scope="row">iRacing</th><td>Official iRacing system-requirements page, fetched 30 Nov 2026: supported operating system is Windows 11 64-bit; Microsoft ended support for Windows 10 in October 2025, and iRacing recommends upgrading. Not supported: virtual machines, Mac OS or Linux. Minimum: 4-core CPU, a dedicated GPU with 6 GB of video memory, 16 GB of DDR4 or better RAM, DirectX 11, and 40 GB of available internal storage (225 GB recommended for all cars and tracks). A controller is listed as a minimum; a steering wheel and pedal set is recommended. Official wording also says 5G/LTE wireless connections and medium or high Earth orbit satellite connections are not supported. VR is optional, and official wording is that VR use should meet the "Recommended" PC specs on that page.</td></tr>
<tr><th scope="row">EA Sports F1 25 (PC)</th><td>Official EA system-requirements page: Windows 10 64-bit version 21H1 or newer, DirectX 12, and 100 GB of available space. Official minimum: AMD Ryzen 3 1200 or Intel Core i5-6400, 8 GB of RAM, AMD RX 570 (8 GB) or NVIDIA GTX 1060 (6 GB), and 1 Mbps up with less than 60 ms ping. Official recommended: AMD Ryzen 5 2600X or Intel Core i5-9600K, 16 GB of RAM, AMD RX 6600 XT or NVIDIA RTX 2070, and 3 Mbps up with less than 30 ms ping. The same official table lists separate GPU examples for VR and ray tracing. This page is EA's PC requirements page; check EA's current official product page for console editions.</td></tr>
<tr><th scope="row">Gran Turismo 7</th><td>Official PlayStation UK game page: available on PS5 and PS4, released 4 March 2022, published by Sony Interactive Entertainment. Official wording includes PS Plus required for online play, optional in-game purchases, optional online play, and PlayStation VR2 as optional (the headset is not for children under 12; official PSVR2 notes already cited on this site also include a minimum 2 m x 2 m roomscale play area). We do not list a store price.</td></tr>
<tr><th scope="row">Forza Motorsport</th><td>Official Forza Support "PC Specs" page: Forza Motorsport on PC is available through PC Game Pass, the Microsoft Store and Steam, and the page lists cross-play and cross-save with Xbox Series X|S players, plus DirectInput support with layout remapping and force-feedback on wheels. The same page says Forza Motorsport on PC does not support Intel GPUs at launch. We have not reproduced a CPU or GPU table from that page here, because the copy we fetched did not include a complete component table we could quote in full. Check the current official Forza Support article for those figures.</td></tr>
<tr><th scope="row">Assetto Corsa Competizione</th><td>A 505 Games publisher FAQ for the PlayStation 5 and Xbox Series X|S release lists the game on those platforms, and discusses PS4 and Xbox One versions with a free upgrade path described at the time of that FAQ. Official wording in that FAQ includes up to 30 cars on next-generation consoles, 60 fps, and 4K support on PS5 and Xbox Series X, with Xbox Series S described as operating at full HD. That FAQ is a launch-era publisher page (dated 15 February 2022 on the site), so treat storage, price and feature notes on it as the wording of that page, and confirm the current official store listing for the edition you want. We do not list a game price.</td></tr>
</tbody>
</table></div>
<h2>The wheel still has to match the platform</h2>
<p>Official hardware notes already on [[link:/racing/sim-racing-wheels-ps5-xbox-pc/|wheels for PS5, Xbox and PC]] have not changed because you picked a game:</p>
<ul>
<li>Fanatec's official EU page says the CSL DD cannot be upgraded for PlayStation.</li>
<li>MOZA's official FAQ says most of its bases are for Windows PCs and that it does not support PS4 or PS5.</li>
<li>Listing titles we recorded on 24 Nov 2026 included Logitech G923 and RS50 as PS5/PC, Thrustmaster T300 RS GT as PS5, PS4 and PC, Fanatec Gran Turismo DD Pro as PC, PS5 and PS4, and Fanatec CSL DD as PC.</li>
</ul>
<p>Confirm the exact SKU, then the game, then the mount, using [[link:/racing/planning-a-sim-racing-setup/|planning a sim racing setup]]. Add-on compatibility is on [[link:/racing/shifters-and-handbrakes/|shifters and handbrakes]].</p>
<h2>Sources</h2><ul class="sources">
<li>iRacing official system requirements, fetched 30 Nov 2026: https://www.iracing.com/membership/system-requirements/</li>
<li>EA, F1 25 official PC system requirements: https://www.ea.com/games/f1/f1-25/system-requirements</li>
<li>PlayStation UK, Gran Turismo 7 official game page: https://www.playstation.com/en-gb/games/gran-turismo-7/</li>
<li>Forza Support, Forza Motorsport PC Specs: https://support.forza.net/hc/en-us/articles/21425361544211-Forza-Motorsport-PC-Specs</li>
<li>505 Games, FAQ: Assetto Corsa Competizione PlayStation 5 and Xbox Series X/S release (15 February 2022): https://505games.com/faq-assetto-corsa-competizione-playstation-5-and-xbox-series-x-s-release/</li>
<li>Wheel platform notes already cited on [[link:/racing/sim-racing-wheels-ps5-xbox-pc/|wheels for PS5, Xbox and PC]].</li>
</ul>''',
)

GARAGE_RACE = dict(
    path="/racing/sim-racing-in-a-garage/",
    direct_answer=(
        "Can you put a sim racing rig in a UK garage?",
        "It can work if the official footprint and any published driver-weight limit fit, you can get power to the rig safely, and the room stays within any official operating notes for the hardware. Official Logitech support wording is that, provided the wheelbase is run between 10°C and 40°C ambient, the active cooling system will speed up to keep components in a safe range, then reduce torque and, if needed, shut the base down until it has cooled; if it shuts down, wait at least 30 minutes and do not unplug the power supply. Official Playseat Challenge ActiFit figures are 136 x 54 x 96 cm and 9 kg; official Next Level Racing F-GT figures include a 130 kg maximum. We have not found a published humidity target for these cockpits, so we do not invent one.",
    ),
    title="Sim racing in a UK garage or utility room",
    short="Sim racing in a garage",
    crumbs=RACE,
    type="article",
    description="Official Logitech wheelbase temperature notes and cockpit weight figures for a UK garage rig. No invented humidity or noise limits.",
    faq=[
        ("Do you publish a humidity target for a garage rig?", "No. We have not found a published humidity figure for the cockpits and wheel bases we cite here, so we do not invent one."),
        ("What official temperature range does Logitech give for a wheelbase?", "Official Logitech support wording is 10°C to 40°C ambient. Outside that, or if the base still overheats, the same article describes reduced torque and then a shutdown until the fan has cooled the components."),
        ("Is a garage floor automatically suitable?", "Not automatically. Check official footprints, the doorway, and a safe power route. Official load-cell pedal notes still ask you to stop floor-mounted pedals sliding. We do not invent a floor-load figure."),
    ],
    related=[
        ("/racing/sim-racing-in-a-uk-flat/", "Sim racing in a UK flat", "Official footprints and neighbour courtesy, still with no noise figure."),
        ("/racing/sim-racing-cable-management-and-power/", "Cables and power", "Sockets, slack and extension-lead caution."),
        ("/racing/sim-racing-room-size/", "Sim racing room size", "Official footprints and doorway checks."),
        ("/golf/damp-garage-golf-simulator/", "Damp garage golf simulator", "Official keep-dry notes for golf hardware, with no invented humidity target."),
        ("/golf/garage-electrics-for-a-golf-simulator/", "UK garage electrics", "Registered electrician advice if you need a new circuit."),
    ],
    body='''<p class="lede">A UK garage can house a sim racing rig, but the checks are official size and weight, a safe power route, and any published operating notes for the wheel base. We have not found a published humidity target for the cockpits and bases we cite here, so we do not invent one. We have also not measured garage noise or vibration.</p>
<h2>Footprint, weight and power</h2>
<p>Measure the floor, the doorway and the route in, using [[link:/racing/sim-racing-room-size/|sim racing room size]]. Official figures already cited include the Playseat Challenge ActiFit at 136 x 54 x 96 cm and 9 kg, and the Next Level Racing F-GT at 140 x 60 x 125 cm in GT mode or 170 x 60 x 100 cm in Formula mode, with a 130 kg maximum. Leave space to get in and out of the seat.</p>
<p>Plan sockets and cable slack with [[link:/racing/sim-racing-cable-management-and-power/|cables and power]]. If you need a new circuit or a supply to a garage that does not already have a sound socket, the same electrical-safety path as the golf guides applies: use a registered electrician who works to BS 7671. Do not daisy-chain extension leads. Details are on [[link:/golf/garage-electrics-for-a-golf-simulator/|UK garage electrics]].</p>
<h2>Official temperature note, and what we do not invent</h2>
<p>Official Logitech support, in "What happens if my wheelbase gets too hot?", says that provided the wheelbase is run between 10°C and 40°C (50 to 104°F) ambient, the active cooling system will increase in speed to maintain a safe operating temperature. In the event the wheelbase gets too hot, official wording is that it will decrease torque output to prevent overheating, and if conditions do not improve the wheelbase will shut down until the fan has returned the components to normal operating temperature. If it shuts down, official advice is to wait at least 30 minutes before resuming use, and not to unplug the power supply, so the active cooling can keep running.</p>
<p>That is an official ambient-temperature and overheat note for a Logitech wheelbase. It is not a humidity, damp-floor or condensation figure. We have not found a published humidity target for these cockpits or for the Fanatec and MOZA bases we list, so we do not publish one. If the garage is damp or unheated, treat that as a reason to read the current official manual for your exact model rather than as a gap we can fill with an invented number.</p>
<p>Official load-cell pedal notes still matter on a smooth garage floor: Logitech's official wording for its PRO pedals is that, on the floor, about 30 kg is likely the maximum unless the pedals are secured. See [[link:/racing/desk-setup-vs-cockpit/|desk setup vs cockpit]] and [[link:/racing/load-cell-vs-potentiometer-pedals/|load-cell pedals]].</p>
<p>Plan the platform first with [[link:/racing/planning-a-sim-racing-setup/|planning a sim racing setup]]. If the garage is also used for a golf net, official golf keep-dry notes are on [[link:/golf/damp-garage-golf-simulator/|damp UK garages]]; those golf notes do not automatically apply to a wheel base.</p>
<h2>Sources</h2><ul class="sources">
<li>Logitech support, "What happens if my wheelbase gets too hot?": https://support.logi.com/hc/en-us/articles/8742449365143-What-happens-if-my-wheelbase-gets-too-hot</li>
<li>Playseat Challenge ActiFit FAQ: https://www.playseat.com/en-us/pages/faq-challenge-actifit</li>
<li>Next Level Racing F-GT Cockpit (NLR-S010) support page: https://support.nextlevelracing.com/hc/en-us/articles/13018208861199-Next-Level-Racing-F-GT-Cockpit-NLR-S010</li>
<li>Official Logitech G PRO Racing Pedals floor-mount note, already cited on the desk-versus-cockpit guide.</li>
<li>Electrical Safety First, already cited on the garage-electrics guide, for new circuits and extension-lead advice.</li>
</ul>''',
)

ROUND8_MORE_PAGES = [
    ALIGN,
    FLOOR,
    SHORT,
    USED_RACE,
    FLAT_RACE,
    SHIFT,
    QR,
    GAMES,
    GARAGE_RACE,
]
