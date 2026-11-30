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
    "Golf Simulator Lighting and Glare",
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
    "The bay itself is mostly the same, but you should check that your launch monitor, software and room layout all support left-handed play, because placement and settings are mirrored. Confirm support in the maker's official documentation before you buy.",
    "Left-Handed Golf Simulator Setup",
    "Left-handed setup", GOLF,
    "A planning checklist for left-handed golfers building a home golf bay, covering unit placement, software settings and shared bays.",
    [("Do all launch monitors support left-handed golfers?", "We do not assume so. Check the official documentation for your model and the software you plan to use."),
     ("Can a right and a left-handed golfer share a bay?", "Often yes, but check that the unit position, the mat and the screen work for both, and note any setting change needed between players.")],
    [("/golf/planning-a-home-golf-simulator/", "Planning a home golf simulator", "The full planning checklist."),
     ("/golf/room-size-guide/", "Room size guide", "Width and depth for a comfortable swing."),
     ("/golf/launch-monitors/", "Launch monitors on Amazon UK", "The units we have listed.")],
    '''<p class="lede">Most guides assume a right-handed golfer. This page is a short checklist for left-handed players and shared bays. We have not tested any product for left-handed use, so verify each point with the maker.</p>
<h2>Checklist</h2>
<ul>
<li><strong>Launch monitor placement:</strong> beside-the-ball and behind-the-ball units sit in different places, and the side can change with handedness. Follow the official setup guide for your handedness.</li>
<li><strong>Software setting:</strong> confirm that your chosen software has a left-handed option. See [[link:/golf/golf-simulator-software/|software and subscriptions]].</li>
<li><strong>Room layout:</strong> allow swing space on both sides. See the [[link:/golf/room-size-guide/|room size guide]].</li>
<li><strong>Mat and net:</strong> check the mat is not directional in a way that matters to you. See [[link:/golf/golf-hitting-mats/|hitting mats]].</li>
</ul>
<h2>Sharing a bay</h2>
<p>If a right-handed and a left-handed golfer share the bay, decide where the unit lives and whether it moves between players, and write down the steps so nobody has to guess.</p>
<h2>Sources</h2><ul class="sources"><li>Official documentation for the launch monitor and software you choose.</li></ul>''')

CABLE = _page(
    "/racing/sim-racing-cable-management-and-power/",
    "How should you manage cables and power for a sim racing rig?",
    "Plan where the wheel base, pedals, PC and any screens plug in before you build, keep power cables tidy and away from moving parts, and use the maker's supplied power supplies. Do not overload a socket or extension lead, and ask a qualified electrician if you need new sockets.",
    "Sim Racing Cable Management and Power",
    "Cables and power", RACE,
    "General guidance on cable routing, power supplies and socket planning for a sim racing rig, without any product claims.",
    [("Can I use an extension lead for a sim rig?", "Many people do, but check the rating on the lead, do not daisy chain, and read the maker's guidance for any high-power unit. If unsure, ask a qualified electrician."),
     ("Should power and USB cables be bundled together?", "General practice is to keep them tidy but not tightly wound together, and clear of moving parts such as pedals and the wheel.")],
    [("/racing/room-and-setup-guide/", "Room and setup guide", "Space and layout for a rig."),
     ("/racing/cockpits-and-rigs/", "Cockpits and rigs", "The frames we have listed."),
     ("/racing/direct-drive-wheels/", "Direct drive wheels", "Bases that need their own power supply.")],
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
<p>Use the power supplies supplied with each product. Do not overload a socket or chain extension leads. If you need extra sockets in a garage or spare room, that is fixed wiring: see the questions on our [[link:/golf/garage-electrics-for-a-golf-simulator/|garage electrics guide]], which apply equally to a rig, and use a qualified electrician.</p>
<h2>Sources</h2><ul class="sources"><li>Official manuals for each device you buy.</li></ul>''')

ERGO = _page(
    "/racing/sim-racing-seating-position/",
    "How should you set your seating position for sim racing?",
    "Sit so you can fully press each pedal without stretching, hold the wheel with a slight bend in your elbows, and see the screen comfortably without leaning. Adjust one thing at a time, and stop if anything hurts.",
    "Sim Racing Seating Position",
    "Seating position", RACE,
    "A general checklist for setting wheel, pedal and screen positions in a sim racing rig, with no medical or performance claims.",
    [("Is there one correct seating position?", "No. Bodies and cars differ, so use this as a starting checklist and adjust for comfort."),
     ("Does a cockpit make positioning easier?", "A frame with adjustable rails can make it easier to dial in, but it depends on the model. Check the maker's adjustment range.")],
    [("/racing/wheel-stands-vs-cockpits/", "Wheel stands vs cockpits", "Which suits your space."),
     ("/racing/pedals/", "Pedals", "The pedal sets we have listed."),
     ("/racing/monitors-triple-screens-vr/", "Monitors, triples and VR", "Screen options.")],
    '''<p class="lede">A comfortable position helps you stay relaxed over a longer session. This is a general checklist, not medical advice, and we make no performance claims.</p>
<ol>
<li><strong>Pedals first:</strong> sit so you can press each pedal fully with a slight bend left in your knee.</li>
<li><strong>Wheel next:</strong> with your back against the seat, your arms should reach the wheel with a slight bend in the elbows.</li>
<li><strong>Screen last:</strong> place the screen so you can see it without leaning forward. See [[link:/racing/monitors-triple-screens-vr/|monitors, triples and VR]].</li>
</ol>
<h2>Adjust and recheck</h2>
<p>Change one setting at a time and drive for a while before changing another. Take breaks, and stop if you feel pain or numbness. Seek advice from a health professional if it persists.</p>
<p>New to all this? Start with [[link:/racing/sim-racing-for-beginners/|sim racing for beginners]].</p>
<h2>Sources</h2><ul class="sources"><li>Seat, wheel and pedal makers' adjustment guidance for your own equipment.</li></ul>''')

ROUND5_PAGES = [LIGHT, LH, CABLE, ERGO]
