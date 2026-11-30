# Round 5 long-tail guides. General planning advice only.
# No prices, tests, ratings, reviews or stats are stated here.

GOLF = [("Home golf", "/golf/")]
RACE = [("Sim racing", "/racing/")]

def _page(path, q, a, title, short, crumbs, desc, faq, related, body):
    return dict(path=path, direct_answer=(q, a), title=title, short=short, crumbs=crumbs,
                type="article", description=desc, faq=faq, related=related, body=body)

LIGHT = _page(
    "/golf/golf-simulator-lighting-and-glare/",
    "How should you light a home golf simulator bay?",
    "Aim for even, soft light that does not fall on the screen or the launch monitor. Cameras and projectors both struggle with strong direct light, so keep bright bulbs out of the ball area and the screen face, and check your launch monitor maker's guidance for its own lighting advice.",
    "Golf simulator lighting and glare (UK)",
    "Lighting and glare", GOLF,
    "General guidance on lighting a home golf bay: avoiding glare on the screen, helping camera monitors and keeping the swing area visible.",
    [("Do camera launch monitors care about light?", "Makers of camera-based units publish their own lighting guidance, so read the official manual for yours. As a general rule, avoid harsh light directly on the ball area."),
     ("Does a darker room help a projector?", "A darker room generally helps a projected image look better, but you still need enough light to see your feet and the club safely.")],
    [("/golf/golf-simulator-projector-placement/", "Projector placement", "Where the projector and its light sit."),
     ("/golf/golf-simulator-impact-screens/", "Impact screens", "Screen surfaces and what they do to the image.")],
    '''<p class="lede">Lighting is easy to ignore until the picture looks washed out or the unit will not read shots. This is general planning advice, not a test of any product, and we quote no figures here.</p>
<h2>Keep light off the screen</h2>
<p>A projector image competes with every other light in the room. Ceiling spotlights aimed at the screen, a window behind you and glossy surfaces opposite the screen all reduce contrast. Where you can, dim or switch off lights that fall on the screen face and use light that is aimed at the floor behind you instead.</p>
<h2>Think about the launch monitor</h2>
<p>Camera and radar units behave differently, and each maker has its own guidance. Our [[link:/compare/radar-vs-camera-launch-monitors/|radar vs camera page]] explains the difference. Read the official manual for your model and follow it over any general advice here.</p>
<h2>See your swing area</h2>
<ul>
<li>Light the floor and hitting area so you can see the mat edge and your feet.</li>
<li>Avoid single bright bulbs low behind you that cast a strong shadow of the club.</li>
<li>Choose fittings that cannot be hit by a club. Check the headroom on our [[link:/golf/golf-simulator-ceiling-height/|ceiling height guide]].</li>
</ul>
<h2>Fixed wiring in a garage or garden room</h2>
<p>New lighting circuits and socket changes in a garage or outbuilding are electrical work. Our [[link:/golf/garage-electrics-for-a-golf-simulator/|garage electrics guide]] covers the questions to ask a qualified electrician.</p>
<h2>Sources</h2><ul class="sources"><li>Check your launch monitor and projector maker's official manuals for their lighting guidance.</li></ul>''')

LIGHT["related"] = [
    ("/golf/golf-simulator-projector-placement/", "Projector placement", "Where the projector and its light sit."),
    ("/golf/golf-simulator-impact-screens/", "Impact screens", "Screen surfaces and what they do to the image."),
    ("/golf/garage-electrics-for-a-golf-simulator/", "Garage electrics", "Fixed wiring questions for a bay."),
]

LH = _page(
    "/golf/left-handed-golf-simulator-setup/",
    "What changes in a home golf bay for a left-handed golfer?",
    "Camera units that sit beside the ball need to move to the other side of the tee for a left-handed golfer. SkyTrak's official space guidance also asks for an extra 1 to 2 ft of width if left- and right-handed golfers share a bay. Behind-the-ball radar units stay on the target line, subject to each maker's official placement. Check the official guide for your model and software before you buy.",
    "Left-handed golf simulator setup (UK)",
    "Left-handed setup", GOLF,
    "Left-handed home golf bay layout from official SkyTrak width notes and beside-the-ball camera placement, plus a checklist for shared bays.",
    [("Where does a camera launch monitor sit for a left-handed golfer?", "Beside-the-ball camera units move to the other side of the tee. Garmin's official R50 manual places that unit about 0.5 m (1.5 ft) to the side of the tee, facing it, so the side follows the player. Official Bushnell LPi pages list a 7 x 10 inch hitting zone but no side-distance figure, so use Bushnell's current guide."),
     ("How much extra width does a shared left- and right-handed bay need?", "SkyTrak's official plan-your-space guidance suggests an extra 1 to 2 ft of width if both left- and right-handed golfers will use the bay. That is a SkyTrak figure, not a universal standard."),
     ("Do behind-the-ball radar units move for a left-hander?", "They sit behind the tee on the target line. Garmin's R10 official manual places that unit 1.8 to 2.4 m behind the tee; Shot Scope's UK specification places the LM1 about 1.4 to 1.5 m behind the ball. Check the official guide for any offset.")],
    [("/golf/planning-a-home-golf-simulator/", "Planning a home golf simulator", "The full planning checklist."),
     ("/golf/room-size-guide/", "Room size guide", "Width and depth, including SkyTrak's both-handed width note."),
     ("/golf/launch-monitors/", "Launch monitors on Amazon UK", "The units we have listed.")],
    '''<p class="lede">Most published set-ups assume a right-handed golfer. The changes that we can cite are official placement and width notes, not tests from us. Confirm the current official guide for the exact model you buy.</p>
<h2>Beside-the-ball camera units</h2>
<p>Camera units sit beside the ball, so they have to move when a left-handed golfer tees up. The [[link:/golf/room-size-guide/|room size guide]] already notes this. Official figures we have:</p>
<ul>
<li>Garmin's Approach R50 official manual: about 0.5 m (1.5 ft) to the side of the tee, facing it.</li>
<li>Official Bushnell LPi pages list a 7 x 10 inch hitting zone and do not, on that page, give a side-of-ball distance, so do not invent one.</li>
<li>Square Golf's official UK Home page publishes a right-of-ball placement figure. We have not quoted a left-of-ball distance from that page, so follow Square's current official guide for a left-handed set-up.</li>
<li>SkyTrak official ST MAX guidance places the unit beside the ball. Use the current official quick-start or user guide for the handedness you need.</li>
</ul>
<h2>Behind-the-ball radar units</h2>
<p>Radar units sit on the floor behind the tee, on or near the target line. Official examples already cited on this site: Garmin Approach R10, 1.8 to 2.4 m behind the tee with the ball at least 2.4 m from the net; Rapsodo MLM2PRO, 7.5 ft behind the ball (official FAQ, 30 Nov 2026); Shot Scope LM1, about 1.4 to 1.5 m (55 in) behind the ball. Check each official guide for any left-handed offset before you mark the floor.</p>
<h2>Shared left- and right-handed bays</h2>
<p>SkyTrak's official plan-your-space page suggests a 12 ft room width for a more spacious feel, plus an extra 1 to 2 ft if both left- and right-handed golfers will use the bay. If two players share a camera unit, plan how the unit moves between shots and keep the hitting zone clear. See the [[link:/golf/room-size-guide/|room size checker]] and [[link:/golf/planning-a-home-golf-simulator/|planning order]].</p>
<h2>Software, mats and nets</h2>
<ul>
<li>Confirm that the simulator software has a left-handed player option. See [[link:/golf/golf-simulator-software/|software and subscriptions]].</li>
<li>A hitting mat should give stance room on the side you stand. See [[link:/golf/golf-hitting-mats/|hitting mats]].</li>
<li>Leave the maker's stated space behind a net or impact screen, as on the [[link:/golf/golf-simulator-safety-and-neighbours/|safety]] page. Handedness does not reduce that gap.</li>
</ul>
<h2>Sources</h2><ul class="sources">
<li>SkyTrak, plan your space (width and extra 1 to 2 ft for both-handed use): https://www.skytrakgolf.com/pages/plan-your-space</li>
<li>Garmin Approach R50 owner's manual (PDF): https://www8.garmin.com/manuals/webhelp/GUID-D31AA1A2-C026-46EB-9699-FA94F1E8AF0B/EN-US/Approach_R50_OM_EN-US.pdf</li>
<li>Garmin Approach R10 owner's manual, "Preparing for a Shot": https://www8.garmin.com/manuals/webhelp/GUID-E2BBF6BE-4276-436F-B697-59ABEFD61933/EN-US/GUID-88F65277-47D4-403D-8F79-719CAA256D6B.html</li>
<li>Rapsodo golf FAQ (MLM2PRO set-up): https://rapsodo.com/pages/frequently-asked-golf-questions-faq</li>
<li>Shot Scope LM1 UK product page: https://shotscope.com/uk/shop/products/golf-launch-monitors/lm1-launch-monitor/</li>
<li>Bushnell Launch Pro Indoor official page (hitting zone): https://www.bushnellgolf.com/products/lpi-personal-launch-monitor</li>
<li>Square Golf UK, Home Launch Monitor: https://squaregolf.co.uk/products/square-golf-home-launch-monitor</li>
</ul>''')

CABLE = _page(
    "/racing/sim-racing-cable-management-and-power/",
    "How should you manage cables and power for a sim racing rig?",
    "Plan where the wheel base, pedals, PC and any screens plug in before you build, keep power cables tidy and away from moving parts, and use the maker's supplied power supplies. Do not overload a socket or extension lead, and ask a qualified electrician if you need new sockets.",
    "Sim racing cable management and power (UK)",
    "Cables and power", RACE,
    "General guidance on cable routing, power supplies and socket planning for a sim racing rig, without any product claims.",
    [("Can I use an extension lead for a sim rig?", "Many people do, but check the rating on the lead, do not daisy chain, and read the maker's guidance for any high-power unit. If unsure, ask a qualified electrician."),
     ("Should power and USB cables be bundled together?", "General practice is to keep them tidy but not tightly wound together, and clear of moving parts such as pedals and the wheel.")],
    [("/racing/room-and-setup-guide/", "Room and setup guide", "Space and layout for a rig."),
     ("/racing/cockpits-and-rigs/", "Cockpits and rigs", "The frames we have listed."),
     ("/racing/direct-drive-wheels/", "Direct drive wheels", "Bases that need their own power supply."),
     ("/racing/folding-sim-racing-rigs/", "Folding sim racing rigs", "Leave cable slack if the frame folds away."),
     ("/golf/golf-simulator-power-and-ventilation/", "Power and ventilation", "The same socket and lead caution.")],
    '''<p class="lede">A rig with wheel base, pedals, shifter, handbrake and screens can have a lot of cables. This is general planning advice with no product figures. Follow the maker's instructions for anything you buy.</p>
<h2>Plan before you build</h2>
<ul>
<li>List every device that needs mains power and every device that needs a USB connection to the PC.</li>
<li>Work out where the PC sits relative to the rig, because cable length decides a lot.</li>
<li>Leave slack for seat adjustment and any rig that folds or moves. See [[link:/racing/wheel-stands-vs-cockpits/|wheel stands vs cockpits]].</li>
</ul>
<h2>Keep cables away from moving parts</h2>
<p>Route cables along the frame, clear of pedal arms, the wheel base shaft and the seat slider, and fix them with clips or ties that are not over-tightened.</p>
<h2>Power supplies and sockets</h2>
<p>Use the power supplies supplied with each product. Do not overload a socket or chain extension leads. If you need extra sockets in a garage or spare room, that is fixed wiring: see the questions on our [[link:/golf/garage-electrics-for-a-golf-simulator/|garage electrics guide]], which apply equally to a rig, and use a qualified electrician. The same cautious notes are collected on [[link:/golf/golf-simulator-power-and-ventilation/|golf simulator power and ventilation]].</p>
<h2>Official connections on listed hardware</h2>
<p>The two standalone pedal sets we list have official connection notes worth planning around: Fanatec's CSL Elite Pedals V2 official page describes an RJ12 connection to a compatible Fanatec wheel base, or USB to a PC. Logitech's official G PRO pages describe USB to a PC, or a connection through a compatible Logitech wheel. Leave slack on those cables if the rig folds; see [[link:/racing/folding-sim-racing-rigs/|folding sim racing rigs]]. Plan the whole order on [[link:/racing/planning-a-sim-racing-setup/|planning a sim racing setup]].</p>
<h2>Sources</h2><ul class="sources">
<li>Official manuals for each device you buy.</li>
<li>Fanatec, CSL Elite Pedals V2 product page (RJ12 or USB): https://www.fanatec.com/us/en/p/pedals/csl_ep_v2/csl-elite-pedals-v2</li>
<li>Logitech G, PRO Racing Pedals product pages and set-up guide.</li>
</ul>''')

ERGO = _page(
    "/racing/sim-racing-seating-position/",
    "How should you set your seating position for sim racing?",
    "Sit so you can fully press each pedal without stretching, hold the wheel with a slight bend in your elbows, and see the screen comfortably without leaning. Adjust one thing at a time, and stop if anything hurts.",
    "Sim racing seating position (UK)",
    "Seating position", RACE,
    "A general checklist for setting wheel, pedal and screen positions in a sim racing rig, with no medical or performance claims.",
    [("Is there one correct seating position?", "No. Bodies and cars differ, so use this as a starting checklist and adjust for comfort."),
     ("Does a cockpit make positioning easier?", "A frame with adjustable rails can make it easier to dial in, but it depends on the model. Check the maker's adjustment range.")],
    [("/racing/wheel-stands-vs-cockpits/", "Wheel stands vs cockpits", "Which suits your space."),
     ("/racing/pedals/", "Pedals", "The pedal sets we have listed."),
     ("/racing/monitors-triple-screens-vr/", "Monitors, triples and VR", "Screen options."),
     ("/racing/desk-setup-vs-cockpit/", "Desk setup vs cockpit", "How the mount changes pedal and wheel placement."),
     ("/racing/load-cell-vs-potentiometer-pedals/", "Load-cell pedals", "Official force figures, and why a secure mount matters.")],
    '''<p class="lede">A comfortable position helps you stay relaxed over a longer session. This is a general checklist, not medical advice, and we make no performance claims.</p>
<ol>
<li><strong>Pedals first:</strong> sit so you can press each pedal fully with a slight bend left in your knee.</li>
<li><strong>Wheel next:</strong> with your back against the seat, your arms should reach the wheel with a slight bend in the elbows.</li>
<li><strong>Screen last:</strong> place the screen so you can see it without leaning forward. See [[link:/racing/monitors-triple-screens-vr/|monitors, triples and VR]].</li>
</ol>
<h2>The mount changes what you can adjust</h2>
<p>A desk and a wheel stand leave you in your existing chair, so pedal reach and wheel height are harder to lock in. Official Next Level Racing F-GT figures already cited on this site are 140 x 60 x 125 cm in GT mode or 170 x 60 x 100 cm in Formula mode; those two official layouts put the pedals and wheel in different places, so set the mode first. A folding seat such as the official Playseat Challenge ActiFit (136 x 54 x 96 cm, 9 kg) has its own adjustment range; check the current maker page. Compare mounts on [[link:/racing/desk-setup-vs-cockpit/|desk setup vs cockpit]] and [[link:/racing/folding-sim-racing-rigs/|folding sim racing rigs]].</p>
<p>If you use load-cell pedals on the floor, official Logitech G PRO guidance is that 30 kg is likely the maximum unless the pedals are secured, and that lower values may be needed to stop them sliding. That is maker guidance, not a seating angle. See [[link:/racing/load-cell-vs-potentiometer-pedals/|load-cell pedals explained]].</p>
<h2>Adjust and recheck</h2>
<p>Change one setting at a time and drive for a while before changing another. Take breaks, and stop if you feel pain or numbness. Seek advice from a health professional if it persists.</p>
<p>New to all this? Start with [[link:/racing/sim-racing-for-beginners/|sim racing for beginners]], or the longer [[link:/racing/planning-a-sim-racing-setup/|planning order]].</p>
<h2>Sources</h2><ul class="sources">
<li>Seat, wheel and pedal makers' adjustment guidance for your own equipment.</li>
<li>Playseat Challenge ActiFit FAQ: https://www.playseat.com/en-us/pages/faq-challenge-actifit</li>
<li>Next Level Racing F-GT support page: https://support.nextlevelracing.com/hc/en-us/articles/13018208861199-Next-Level-Racing-F-GT-Cockpit-NLR-S010</li>
<li>Logitech, PRO Racing Pedals set-up guide (PDF), floor-mounted Brake Force note: https://www.logitech.com/assets/66192/pro-racing-pedals-web-qsg.pdf</li>
</ul>''')

ROUND5_PAGES = [LIGHT, LH, CABLE, ERGO]
