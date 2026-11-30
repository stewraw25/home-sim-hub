# Further overnight UK guides. Imported by content/pages.py.
# Markers: [[SITE_NAME]], [[p:slug]], [[buy:slug|text]], [[price:slug]],
# [[link:/path/|text]], [[svg:key]], [[checked]], [[BP]]

GOLF = [("Home golf", "/golf/")]
RACE = [("Sim racing", "/racing/")]

SRC_PLAN = '''<h2>Sources</h2><ul class="sources">
<li>SkyTrak, plan your space: https://www.skytrakgolf.com/pages/plan-your-space</li>
<li>Rapsodo, recommended ceiling height for golf simulators: https://rapsodo.com/blogs/golf/recommended-ceiling-height-for-golf-simulator</li>
<li>Garmin Approach R10 owner's manual, "Preparing for a Shot": https://www8.garmin.com/manuals/webhelp/GUID-E2BBF6BE-4276-436F-B697-59ABEFD61933/EN-US/GUID-88F65277-47D4-403D-8F79-719CAA256D6B.html</li>
<li>Square Golf UK, Home Launch Monitor set-up: https://squaregolf.co.uk/products/square-golf-home-launch-monitor</li>
<li>Amazon UK listings checked on [[checked]].</li>
</ul>'''

SRC_SQUARE = '''<h2>Sources</h2><ul class="sources">
<li>Square Golf UK, Home Launch Monitor (set-up, size and features): https://squaregolf.co.uk/products/square-golf-home-launch-monitor</li>
<li>Square Golf official FAQ (HOME vs OMNI, subscriptions and credits, left- and right-handed play, third-party software): https://squaregolf.com/pages/faq-gq</li>
<li>SkyTrak ST MAX official product page: https://www.skytrakgolf.com/products/stmax</li>
<li>SkyTrak, plan your space: https://www.skytrakgolf.com/pages/plan-your-space</li>
<li>Amazon UK listings checked on [[checked]] (Square Golf indoor [[price:square-golf-indoor]], SkyTrak ST MAX [[price:skytrak-st-max]]).</li>
</ul>'''

SRC_ELEC = '''<h2>Sources</h2><ul class="sources">
<li>Electrical Safety First, find a registered electrician: https://www.electricalsafetyfirst.org.uk/find-a-registered-electrician</li>
<li>Electrical Safety First, extension leads, cable reels and block adaptors: https://www.electricalsafetyfirst.org.uk/safety-advice/home-and-people/house-maintenance/extension-leads-cable-reels-and-block-adaptors</li>
<li>Electrical Safety First, electrical safety advice for the garden: https://www.electricalsafetyfirst.org.uk/safety-advice/home-and-people/garden/</li>
<li>Planning Portal, building regulations for electrical work: https://interactive.planningportal.co.uk/faqs/do-i-need-building-regulations-approval-for-alterations-to-or-installation-of-electrics</li>
</ul>'''

SRC_PUTT = '''<h2>Sources</h2><ul class="sources">
<li>Square Golf UK, Home Launch Monitor (full swing and putting): https://squaregolf.co.uk/products/square-golf-home-launch-monitor</li>
<li>SkyTrak ST MAX user guide (putting modes and gimme distances): https://resources.skytrakgolf.com/hubfs/ST%20MAX%20USER%20GUIDE-100125.pdf</li>
<li>SkyTrak knowledge base, 6.x Set Up Match Guide (putting settings): https://resources.skytrakgolf.com/6.x-set-up-match-guide</li>
</ul>'''

SRC_GLOSS = '''<h2>Sources</h2><ul class="sources">
<li>SkyTrak ST MAX official product page (listed ball and club data, including smash factor): https://www.skytrakgolf.com/products/stmax</li>
<li>Shot Scope LM1 UK product page: https://shotscope.com/uk/shop/products/golf-launch-monitors/lm1-launch-monitor/</li>
<li>Garmin Approach R10 owner's manual: https://www8.garmin.com/manuals/webhelp/GUID-E2BBF6BE-4276-436F-B697-59ABEFD61933/EN-US/GUID-88F65277-47D4-403D-8F79-719CAA256D6B.html</li>
<li>Square Golf UK, Home Launch Monitor (listed ball and club data): https://squaregolf.co.uk/products/square-golf-home-launch-monitor</li>
</ul>'''

SRC_PROJ = '''<h2>Sources</h2><ul class="sources">
<li>BenQ AH700ST specifications: https://www.benq.com/en-us/projector/golf/ah700st/spec.html</li>
<li>BenQ TH671ST specifications: https://www.benq.com/en-us/projector/home-projectors/th671st/spec.html</li>
<li>Optoma GT1080HDR official specifications: https://www.optomausa.com/product/gt1080hdr</li>
<li>Amazon UK listings checked on [[checked]].</li>
</ul>'''

SRC_RACE = '''<h2>Sources</h2><ul class="sources">
<li>Playseat Challenge ActiFit FAQ: https://www.playseat.com/en-us/pages/faq-challenge-actifit</li>
<li>Next Level Racing F-GT support page: https://support.nextlevelracing.com/hc/en-us/articles/13018208861199-Next-Level-Racing-F-GT-Cockpit-NLR-S010</li>
<li>Amazon UK listings checked on [[checked]] (links tagged stewraw25-21).</li>
</ul>'''

PLANNING_PAGE = dict(
    path="/golf/planning-a-home-golf-simulator/",
    direct_answer=("In what order should you plan a UK home golf simulator?", "Measure the room first (ceiling height from the top of the hitting mat, then width and depth). Use those figures to choose a launch monitor type (behind-the-ball radar or beside-the-ball camera). Then choose how the ball will be stopped (a practice net or a framed enclosure and impact screen). Only after that, add a short-throw projector if you want a projected picture, and check each maker's software and subscription terms."),
    howto=dict(
        name="How to plan a UK home golf simulator in order",
        steps=[
            ("Measure ceiling height, width and depth", "Measure from the top of the hitting mat to the lowest overhead obstruction, then the width and depth of the room or garage."),
            ("Choose a launch monitor type that fits the depth", "A behind-the-ball radar unit needs more floor depth; a beside-the-ball camera unit saves the space behind the golfer. Ceiling height still applies either way."),
            ("Choose a net or an enclosure and screen", "A practice net is enough for shot data on a phone or tablet. A padded enclosure and impact screen are what you add for a projected course."),
            ("Check software terms, then power and safety", "Confirm what is included or gated by a membership, then check sockets, lighting, padding and the space behind the screen."),
        ],
    ),
    title="How to plan a home golf simulator (UK order)",
    short="Planning order",
    crumbs=GOLF,
    type="article",
    description="A UK planning order for a home golf simulator: measure the room, choose a launch monitor type, then a net or enclosure, then software and safety checks.",
    faq=[
        ("Should you buy the launch monitor before you measure the room?", "No. Ceiling height and room depth decide which type of monitor will fit. Measure first, then choose between a behind-the-ball radar unit and a beside-the-ball camera unit."),
        ("When do you need an enclosure and projector?", "When you want a projected picture of the shot and virtual courses on a screen. You can start with a launch monitor, mat and practice net, then add an enclosure, impact screen and short-throw projector later."),
    ],
    related=[
        ("/golf/room-size-guide/", "Room size guide", "Height, width and depth, plus the interactive checker."),
        ("/golf/golf-simulator-ceiling-height/", "Ceiling height guide", "How to measure from the mat to the lowest obstruction."),
        ("/compare/radar-vs-camera-launch-monitors/", "Radar vs camera", "Which monitor type fits a shorter or deeper room."),
        ("/golf/budget-golf-simulator-builds/", "Budget hardware baskets", "Example dated totals once you know the parts list."),
    ],
    body='''<p class="lede">Buying parts out of order is how UK home bays end up with a launch monitor that does not fit the garage, or a projector with no screen to throw onto. Work through the room first, then the monitor type, then the stopping surface, then software.</p>
[[svg:bay-dimensions]]
<h2>1. Measure the room</h2>
<p>Three figures decide almost everything else:</p>
<ul>
<li><strong>Ceiling height</strong> from the top of the hitting mat to the lowest beam, light or garage door track. Makers commonly cite 2.74 m to 3.05 m+ (9 to 10 ft+). See the [[link:/golf/golf-simulator-ceiling-height/|ceiling height guide]].</li>
<li><strong>Width</strong>, including enough room for a full swing. SkyTrak suggests adding 1 to 2 ft if left- and right-handed golfers will share the bay.</li>
<li><strong>Depth</strong>, from the back wall to the screen or net, including space behind a radar unit if you use one.</li>
</ul>
<p>SkyTrak also suggests a slow driver swing from the planned tee before you order anything. Use the [[link:/golf/room-size-guide/|room size guide]] to compare your numbers with each maker's published figures.</p>
<h2>2. Choose the launch monitor type</h2>
<p>If the room is short, a beside-the-ball camera unit (for example [[buy:skytrak-st-max|SkyTrak ST MAX]] or [[buy:square-golf-indoor|Square Golf indoor]]) saves the 1.8 to 2.7 m that a radar unit wants behind the tee. If you have 4.3 m+ of depth, a behind-the-ball radar unit such as the [[buy:shot-scope-lm1|Shot Scope LM1]], [[buy:garmin-approach-r10|Garmin Approach R10]] or [[buy:rapsodo-mlm2pro|Rapsodo MLM2PRO]] can fit, subject to each maker's placement. See [[link:/compare/radar-vs-camera-launch-monitors/|radar vs camera]].</p>
<h2>3. Choose how the ball will be stopped</h2>
<p>A [[link:/golf/golf-nets-for-the-garden/|practice net or cage]] is enough for shot numbers on a phone or tablet. A [[link:/golf/golf-simulator-enclosures/|framed enclosure]] and [[link:/golf/golf-simulator-impact-screens/|impact screen]] are what you add for a projected picture. Leave the maker's stated gap behind the fabric (we also flag at least 30 cm) and pad enclosure frames as Garmin's manuals ask.</p>
<h2>4. Add a mat, and a projector only if you need a picture</h2>
<p>A [[link:/golf/golf-hitting-mats/|hitting mat]] protects the floor and is the surface you measure height from. A [[link:/golf/golf-simulator-projectors/|short-throw projector]] is only required for a projected bay. Work out throw distance from the screen width and the maker's throw ratio before you drill. See [[link:/golf/golf-simulator-projector-placement/|projector placement and mounting]].</p>
<h2>5. Check software, power and safety last</h2>
<ul>
<li>What is included, gated by a membership, or sold as a third-party licence: [[link:/golf/golf-simulator-software/|software and subscriptions]].</li>
<li>Sockets, extension leads and whether a new circuit should be installed by a registered electrician: [[link:/golf/garage-electrics-for-a-golf-simulator/|UK garage electrics]].</li>
<li>Padding, rebound, lighting and neighbours: [[link:/golf/golf-simulator-safety-and-neighbours/|safety and neighbours]].</li>
</ul>
<p>If you want worked hardware totals, the [[link:/golf/budget-golf-simulator-builds/|budget builds]] page adds up dated Amazon UK snapshots only. They are not live quotes and they exclude software fees.</p>
''' + SRC_PLAN)

SQUARE_VS_STMAX_PAGE = dict(
    path="/golf/square-golf-vs-skytrak-st-max/",
    direct_answer=("How do the Square Golf indoor monitor and SkyTrak ST MAX compare?", "Both sit beside the ball and are listed for indoor use. The Square Golf Home official UK page places the hitting-area centre 42 cm in front of the monitor and 23 cm to the right, in a 15 x 15 cm zone. SkyTrak's ST MAX product page says the unit sits beside the ball, with a 4 x 4 in hitting zone, but does not publish a side-distance figure on that page. On Amazon UK on [[checked]] the Square Golf indoor unit was £649.00 and the ST MAX was £1,699.00."),
    title="Square Golf vs SkyTrak ST MAX",
    short="Square Golf vs ST MAX",
    crumbs=GOLF,
    type="article",
    description="Square Golf Home (indoor) and SkyTrak ST MAX compared from official product pages: placement, hitting zone, software terms and Amazon UK prices checked 24 Nov 2026.",
    faq=[
        ("Where does each unit sit relative to the ball?", "Both sit beside the ball, not behind the golfer. Square Golf's official UK Home page says the centre of the 15 x 15 cm hitting area should be 42 cm in front of the monitor and 23 cm to the right, on flat ground at the same height as the ball. SkyTrak's ST MAX page says it sits beside the ball, with a 4 x 4 in hitting zone, but that page does not give a side-distance in centimetres or inches."),
        ("Do they need a monthly subscription?", "Square Golf's official FAQ says there is no monthly or annual subscription for basic practice, including the driving range, and that course simulation uses a credit system with 1,000 welcome credits included. The SkyTrak ST MAX Amazon UK listing checked on [[checked]] included 1 year of software, with an annual renewal after year 1 for sim packages on the terms we recorded."),
        ("Can left- and right-handed golfers share the bay?", "Yes, but a beside-the-ball unit usually has to move. Square Golf's FAQ says you should set handedness in the app and may need to reposition the monitor. SkyTrak suggests adding 1 to 2 ft of room width if both left- and right-handed golfers will use the bay."),
    ],
    related=[
        ("/golf/garmin-r50-vs-skytrak-st-max/", "Garmin R50 vs SkyTrak ST MAX", "Another beside-the-ball camera comparison."),
        ("/compare/radar-vs-camera-launch-monitors/", "Radar vs camera", "Why beside-the-ball units save room depth."),
        ("/golf/launch-monitors-under-1000/", "Launch monitors under £1,000", "The Square Golf indoor unit sat in this price band when we checked."),
    ],
    body='''<p class="lede">The Square Golf indoor launch monitor and the SkyTrak ST MAX are both beside-the-ball units aimed at indoor rooms. This comparison uses official product and FAQ pages, plus the Amazon UK prices we recorded on [[checked]]. We have not tested either unit. The Square Golf Omni is a different model and is not the unit compared here.</p>
<h2>Side by side (official figures and checked prices)</h2>
<div class="tbl"><table>
<thead><tr><th>Factor</th><th>Square Golf Home / indoor listing</th><th>SkyTrak ST MAX</th></tr></thead>
<tbody>
<tr><td>Amazon UK price ([[checked]])</td><td>[[price:square-golf-indoor]]</td><td>[[price:skytrak-st-max]]</td></tr>
<tr><td>Official UK store price (checked 30 Nov 2026)</td><td>£699.99 on squaregolf.co.uk (Home Launch Monitor). This is a store price, not an Amazon snapshot.</td><td>Not taken from the US store; use the Amazon UK snapshot above</td></tr>
<tr><td>Where it sits</td><td>Beside the ball. Official UK page: hitting-area centre 42 cm in front and 23 cm to the right of the monitor; 15 x 15 cm zone; unit on flat ground at the same height as the ball</td><td>Beside the ball (official ST MAX page). Hitting zone 4 in x 4 in. That page does not publish a side-distance figure</td></tr>
<tr><td>Indoor or outdoor</td><td>HOME Edition is indoor only; official FAQ says it is not recommended outdoors. Keep out of direct sunlight</td><td>Listed as indoor on the official ST MAX page. Infrared LED array as the light source</td></tr>
<tr><td>Tracking (maker)</td><td>High-speed cameras and built-in infrared LED lighting (official UK page). Official FAQ: HOME has two high-speed cameras; specially marked balls are required for spin</td><td>Photometric camera and dual Doppler radar; club stickers not required (official ST MAX page)</td></tr>
<tr><td>Listed size and battery</td><td>Official UK page: device 19 x 7 x 7 cm; 8 hours on a removable lithium-ion battery. (The Amazon listing also gives package dimensions of 62.5 x 12.5 x 7.5 cm and 1.75 kg.)</td><td>Official: 6.875 in H x 8.75 in W x 2.5 in D; rechargeable lithium-polymer battery, up to 4 hours continuous use</td></tr>
<tr><td>Software terms (as recorded)</td><td>Official FAQ: no monthly or annual subscription for basic practice, including the driving range; course simulation uses credits; 1,000 welcome credits included; credits do not expire. Official FAQ also lists GSPro, E6 CONNECT and Awesome Golf as compatible, with separate third-party licences</td><td>Amazon UK listing checked on [[checked]] included 1 year of software, with annual renewal after year 1 for sim packages on the terms we recorded</td></tr>
<tr><td>Left- and right-handed play</td><td>Official FAQ: supported; set handedness in the app; the device may need to be repositioned</td><td>SkyTrak plan-your-space: add 1 to 2 ft of width if both will use the bay; the unit sits beside the ball so it will need moving to the other side</td></tr>
</tbody>
</table></div>
<p class="small">Prices on Amazon change. The official UK store price was observed on 30 Nov 2026 and may also change. Check the current page before you buy.</p>
<h2>Amazon UK product details</h2>
[[p:square-golf-indoor]][[p:skytrak-st-max]]
<h2>Room notes from the makers</h2>
<p>Neither of these units needs the 1.8 to 2.7 m behind the tee that a radar monitor wants, which is why they appear in shorter UK rooms and garages. Ceiling height still matters: SkyTrak says 10 ft typically offers ample clearance and many golfers manage with 9 ft, and you should still do a slow driver swing. Square Golf's official set-up adds a lighting constraint: little or no sunlight, and the front of the monitor should not face the sun.</p>
<p>For the wider camera-unit set, see [[link:/golf/garmin-r50-vs-skytrak-st-max/|Garmin R50 vs SkyTrak ST MAX]] and [[link:/compare/radar-vs-camera-launch-monitors/|radar vs camera]].</p>
''' + SRC_SQUARE)

PROJECTOR_PLACE_PAGE = dict(
    path="/golf/golf-simulator-projector-placement/",
    direct_answer=("Where should a golf simulator projector sit?", "A short-throw projector sits closer to the impact screen so the golfer is less likely to cast a shadow. For a 2.4 m wide 16:9 image, multiply width by the maker's throw ratio: BenQ TH671ST and AH700ST (0.69–0.83) sit about 1.66 to 1.99 m from the screen; the Optoma GT1080HDR (0.49:1 fixed) sits around 1.18 m away. Confirm ceiling offset and mount clearance in the maker's manual before drilling."),
    title="Golf simulator projector placement and mounting",
    short="Projector placement",
    crumbs=GOLF,
    type="article",
    description="Where to place a short-throw golf simulator projector: throw-ratio distances and mounting checks from official BenQ and Optoma specifications.",
    faq=[
        ("How do you work out projector distance?", "Multiply the image width by the official throw ratio. For a 2.4 m wide 16:9 screen, 0.69 to 0.83 gives about 1.66 to 1.99 m (BenQ TH671ST and AH700ST) and 0.49:1 gives about 1.18 m (Optoma GT1080HDR)."),
        ("Why use a short-throw lens in a golf bay?", "The projector can sit ahead of, or only just above, the hitting area, so your body and club are less likely to break the light path and throw a shadow on the impact screen."),
        ("Can keystone correction replace careful mounting?", "Keystone can square a slightly off-axis image. The BenQ AH700ST lists 2D horizontal and vertical keystone of ±30 degrees, plus Screen Fill presets. It is still better to mount at the distance and offset in the maker's manual, and to confirm joist or shelf strength before you drill."),
    ],
    related=[
        ("/golf/golf-simulator-projectors/", "Throw ratios and brightness", "The three checked Amazon UK models compared."),
        ("/golf/golf-simulator-impact-screens/", "Impact screens", "Screen widths used in the throw-distance sums."),
        ("/golf/garage-golf-simulator/", "Garage golf simulator guide", "How a projector sits in a UK garage bay."),
    ],
    body='''<p class="lede">Throw ratio, screen width and mounting height decide whether the picture fills the impact screen without the golfer standing in the beam. The distances below are calculated from official throw ratios. Always check the maker's installation manual for lens offset and mount pattern before you drill into a ceiling or joist.</p>
<h2>Throw distance for a 2.4 m wide 16:9 image</h2>
<p>Distance is roughly image width multiplied by throw ratio. These figures are already set out, with sources, on the [[link:/golf/golf-simulator-projectors/|projector comparison]].</p>
<div class="tbl"><table>
<thead><tr><th>Model</th><th>Official throw ratio</th><th>Approx. distance for 2.4 m width</th><th>Brightness (maker)</th><th>Price checked</th></tr></thead>
<tbody>
<tr><td>[[buy:benq-th671st|BenQ TH671ST]]</td><td>0.69 – 0.83 (1.2x zoom)</td><td>1.66 – 1.99 m</td><td>3,000 ANSI lm, lamp</td><td>[[price:benq-th671st]]</td></tr>
<tr><td>[[buy:optoma-gt1080hdr|Optoma GT1080HDR]]</td><td>0.49:1 (fixed)</td><td>~1.18 m</td><td>3,800 lm, lamp</td><td>[[price:optoma-gt1080hdr]]</td></tr>
<tr><td>[[buy:benq-ah700st|BenQ AH700ST]]</td><td>0.69 – 0.83 (1.2x zoom)</td><td>1.66 – 1.99 m</td><td>4,000 ANSI lm, laser</td><td>[[price:benq-ah700st]]</td></tr>
</tbody>
</table></div>
<h2>Mounting checks</h2>
<ul>
<li>Place the projector so the golfer and the club stay out of the light path. That usually means a short-throw unit on the ceiling, a shelf or a mount ahead of the hitting mat, aimed at the impact screen.</li>
<li>A zoom lens (BenQ 0.69–0.83) gives a range of mount distances for the same image size, which helps if a joist is in a fixed place. A fixed 0.49:1 lens (Optoma GT1080HDR) sits closer and needs a more exact mount distance.</li>
<li>The BenQ AH700ST lists 2D keystone of ±30 degrees and Screen Fill presets (16:9, 16:10, 4:3, 1:1) for frames that are not 16:9. Use those to tidy a slight misalignment, not to replace the official throw distance.</li>
<li>Confirm the ceiling or shelf can take the projector's weight (listed on each Amazon card and in the maker's spec) and that the mount pattern matches the official manual. We have not listed ceiling mounts on this site.</li>
<li>Keep the lens and the screen out of direct sunlight. Camera launch monitors such as Square Golf also ask for little or no sunlight on the unit itself.</li>
<li>Run power and HDMI so that cables cannot be hit by a club or a rebound. For sockets and new circuits, see [[link:/golf/garage-electrics-for-a-golf-simulator/|UK garage electrics]].</li>
</ul>
<p>Checked projectors: [[buy:benq-th671st|BenQ TH671ST]], [[buy:optoma-gt1080hdr|Optoma GT1080HDR]] and [[buy:benq-ah700st|BenQ AH700ST]]. Full cards and lumen and lamp-life notes are on the [[link:/golf/golf-simulator-projectors/|projectors page]].</p>
''' + SRC_PROJ)

SMALL_ROOMS_PAGE = dict(
    path="/golf/golf-simulator-small-rooms/",
    direct_answer=("Can a golf simulator fit in a small UK spare room?", "It depends on ceiling height first, then depth. Makers cite 2.74 m to 3.05 m+ of height from the top of the hitting mat. A beside-the-ball camera unit saves the 1.8 to 2.7 m a radar unit wants behind the tee, so it is the usual path in a short room. Many UK spare rooms are lower than 2.74 m; if a slow driver swing cannot clear the ceiling, a full indoor driver bay may not be safe."),
    title="Golf simulators for small UK rooms and spare rooms",
    short="Small rooms",
    crumbs=GOLF,
    type="article",
    description="How to plan a golf simulator in a small UK spare room: ceiling height first, then depth, and when a camera unit or garden net may fit.",
    faq=[
        ("Is a 2.4 m ceiling high enough for a driver?", "2.4 m is below the 2.74 m (9 ft) figure discussed by SkyTrak and Rapsodo. Confirm with a slow driver swing from your mat. Many low rooms cannot take a full driver safely indoors."),
        ("Which launch monitor type suits a short spare room?", "A beside-the-ball camera unit, because it does not need 1.8 to 2.7 m of floor behind the golfer. You still need swing room, ball-to-screen or net distance, and enough height."),
    ],
    related=[
        ("/golf/golf-simulator-ceiling-height/", "Ceiling height guide", "How to measure from the mat to the lowest obstruction."),
        ("/compare/radar-vs-camera-launch-monitors/", "Radar vs camera", "Why camera units save depth."),
        ("/golf/golf-simulator-garden-room/", "Garden rooms and sheds", "When the spare room is too small and a garden net or garden room is the alternative."),
    ],
    body='''<p class="lede">A spare room can work as a practice bay, but UK rooms are often limited by ceiling height before they are limited by floor area. Measure first, then choose a monitor type that fits the depth you actually have.</p>
<h2>Check height before you think about depth</h2>
<p>Makers cite 2.74 m to 3.05 m+ (9 to 10 ft+), measured from the top of the hitting mat. Rapsodo also ties height to the golfer: 9 ft may suit players around 5 ft 8 in and under, while taller players may need 10 or 11 ft. A pendant light, loft hatch or sloped ceiling can cut into that figure. See the [[link:/golf/golf-simulator-ceiling-height/|ceiling height guide]] and do a slow driver swing from the planned tee.</p>
<p>If the room is too low for a driver, options include using only shorter clubs, practising into a [[link:/golf/golf-nets-for-the-garden/|garden net]] where the sky is the ceiling, or choosing a different room. We have not tested those work-arounds; they are planning choices to hold against the maker's own limits.</p>
<h2>Then check depth and width</h2>
<p>A behind-the-ball radar unit (Shot Scope LM1, Garmin R10, Rapsodo MLM2PRO) typically needs about 4.3 m or more of total depth. A beside-the-ball camera unit (Square Golf indoor, SkyTrak ST MAX, Garmin R50) sits 0.4 to 0.5 m to the side in the official figures we have, or 42 cm in front and 23 cm to the side for Square Golf Home, and so can fit a shorter room. Width still has to clear the swing, and SkyTrak suggests adding 1 to 2 ft if both left- and right-handed golfers will play.</p>
<h2>What tends to fit a tight indoor room</h2>
<ul>
<li>A camera launch monitor, a stance or strike [[link:/golf/golf-hitting-mats/|mat]], and a compact practice net, with shot data on a phone or tablet.</li>
<li>A projected bay only if height, width and the official projector throw distance all fit. See [[link:/golf/planning-a-home-golf-simulator/|the planning order]] and [[link:/golf/golf-simulator-enclosures/|enclosures]].</li>
<li>Quiet hours, padding and the gap behind a net or screen: [[link:/golf/golf-simulator-safety-and-neighbours/|safety and neighbours]].</li>
</ul>
<p>Example hardware totals, using dated Amazon UK prices only, are on [[link:/golf/budget-golf-simulator-builds/|budget builds]].</p>
''' + SRC_PLAN)

GARDEN_ROOM_PAGE = dict(
    path="/golf/golf-simulator-garden-room/",
    direct_answer=("Can you put a golf simulator in a UK garden room or shed?", "A garden practice net is the usual outdoor path, because the sky is the ceiling. A fully enclosed, dry garden room can be planned like any other indoor bay: measure height, width and depth, then choose a monitor type. Officially, the Square Golf HOME Edition is indoor only and is not recommended outdoors. Garden power and outdoor-rated leads should be planned with a registered electrician."),
    title="Golf simulators in a UK garden room or shed",
    short="Garden rooms and sheds",
    crumbs=GOLF,
    type="article",
    description="Plan a UK garden net, garden room or shed golf practice set-up: when a net is enough, when an indoor-only monitor stays indoors, and notes on power.",
    faq=[
        ("Can the Square Golf Home launch monitor be used in the garden?", "Square Golf's official FAQ says the HOME Edition is designed for indoor use only and is not recommended for outdoor operation. Its UK product page also says to keep it out of direct sunlight. The OMNI Edition is a different model, listed as indoor and outdoor, and is not the Amazon indoor unit we compared on this site."),
        ("Is a shed the same as an indoor bay?", "Only if it is dry, has a ceiling height that clears a driver from the mat, and has a safe electrical supply. Many sheds are too low or too narrow. Measure them the same way as a spare room."),
    ],
    related=[
        ("/golf/golf-nets-for-the-garden/", "Garden golf nets", "Checked pop-up nets and steel cages, with listed sizes."),
        ("/golf/golf-simulator-small-rooms/", "Small indoor rooms", "When the house already has a spare room to measure first."),
        ("/golf/garage-electrics-for-a-golf-simulator/", "UK garage and outdoor electrics", "Registered electricians, extension leads and outdoor-rated cables."),
    ],
    body='''<p class="lede">A garden gives you ceiling height that many spare rooms do not. It also brings weather, neighbours and a different electrical set-up. Treat a pop-up net on the lawn as one path, and a dry, enclosed garden room as another.</p>
<h2>Garden net (open air)</h2>
<p>A practice net or cage, a hitting mat and a portable launch monitor are the simplest outdoor set-up. Checked net sizes and prices are on [[link:/golf/golf-nets-for-the-garden/|garden nets]]. Leave the maker's stated space behind the net, and think about windows, paths and neighbouring gardens before you hit a driver.</p>
<p>Not every launch monitor is meant for the garden. Square Golf's official FAQ says the HOME Edition is indoor only. Camera units in general often ask you to keep sunlight off the lenses. A radar unit used outdoors still needs the maker's placement distance behind the ball, and you should check that maker's own outdoor guidance.</p>
<h2>Enclosed garden room or converted shed</h2>
<p>Plan it like any other indoor bay: measure from the mat to the lowest point of the roof, then width and depth, then choose a monitor type. See [[link:/golf/golf-simulator-small-rooms/|small rooms]] and the [[link:/golf/planning-a-home-golf-simulator/|planning order]]. Many sheds are lower than the 2.74 m figures makers discuss for a driver. Insulation, damp and a level floor matter for mats, screens and electronics, but we have not surveyed garden buildings and do not give a standard shed size.</p>
<h2>Power and weather</h2>
<p>Electrical Safety First says outdoor extension leads, reels and connectors should be suitable for outdoor use and weather-resistant. If you need a new supply to a garden room or shed, use a [[link:/golf/garage-electrics-for-a-golf-simulator/|registered electrician]] rather than a trailing indoor lead as a permanent supply. Keep launch monitors and projectors dry and out of direct sun, in line with each maker's set-up notes.</p>
''' + SRC_PLAN)

SAFETY_PAGE = dict(
    path="/golf/golf-simulator-safety-and-neighbours/",
    direct_answer=("What safety checks does a home golf bay need?", "Leave the maker's stated gap behind the net or impact screen (we also flag at least 30 cm), pad enclosure frames as Garmin's manuals ask, and keep cars, windows and anything fragile out of the hitting area. Camera launch monitors often need little or no direct sunlight on the unit. We have not measured noise; talk to neighbours if the bay shares a wall or is used late in a garage."),
    title="Golf simulator safety, lighting and neighbours (UK)",
    short="Safety and neighbours",
    crumbs=GOLF,
    type="article",
    description="UK home golf simulator safety: ball rebound, padded frames, side netting, lighting for camera units, and living next to a garage or spare-room bay.",
    faq=[
        ("How much space should sit behind a screen or net?", "Use the clearance the screen, net or enclosure maker states, and at least 30 cm so stretched fabric cannot strike the wall. Use the larger figure."),
        ("Do enclosure frames need padding?", "Garmin's launch monitor manuals ask for padding on enclosure frames to reduce ricochet if a mishit hits the tube rather than the screen or side netting."),
        ("Have you measured how loud a bay is?", "No. We have not tested products or recorded sound levels. A garage door, an impact screen and a late session can still bother neighbours, so that is a courtesy and layout question, not a figure we can quote."),
    ],
    related=[
        ("/golf/golf-simulator-enclosures/", "Enclosures", "Frame size, padding and the gap behind the screen."),
        ("/golf/golf-simulator-ceiling-height/", "Ceiling height", "Clearing the club at the top of the swing."),
        ("/golf/garage-electrics-for-a-golf-simulator/", "Garage electrics", "Sockets, leads and a registered electrician."),
    ],
    body='''<p class="lede">A home bay has to stop the ball safely and leave enough room for a full swing. The checks below come from makers' published manuals and from ordinary neighbourly use. We have not tested rebound, noise or lighting ourselves, and we do not publish sound levels.</p>
<h2>Ball rebound, nets and frames</h2>
<ul>
<li>Leave the maker's stated free space behind a net or impact screen, and at least 30 cm, so the fabric cannot hit the wall when a ball strikes it.</li>
<li>Garmin's manuals ask for a net or screen high and wide enough for high or wayward shots, and for padding on enclosure frames to reduce ricochet.</li>
<li>Side netting on an enclosure is there to catch mishits that miss the screen. A bare net in a garden still needs a clear area around it. See [[link:/golf/golf-simulator-enclosures/|enclosures]] and [[link:/golf/golf-nets-for-the-garden/|garden nets]].</li>
<li>Keep cars, windows, people and anything fragile out of the hitting area, including behind the screen and to the sides.</li>
<li>Do a slow driver swing from the planned tee so the club cannot hit a ceiling, door track, light or frame. See [[link:/golf/golf-simulator-ceiling-height/|ceiling height]].</li>
</ul>
<h2>Lighting for camera units</h2>
<p>Beside-the-ball camera monitors often ask you to control the light that reaches the lenses. Square Golf's official UK page says the Home unit is indoor only, should be used in a room with little or no sunlight, and should not face the sun. SkyTrak's ST MAX page lists an infrared LED array as its light source and lists the unit for indoor use. If you add a projector, keep sunlight off the impact screen as well. Radar units have their own placement rules; check that maker's lighting notes rather than assuming the same limits.</p>
<h2>Neighbours and noise</h2>
<p>We have not measured decibels. An impact screen, a garage door and a late-night session can still travel through a shared wall or down a terrace. Practical steps, none of which we have tested as a "fix", include using the bay at considerate hours, closing the garage door, and telling neighbours if you are starting a regular practice routine. A garden net needs the same courtesy toward adjacent windows and paths.</p>
''' + SRC_PLAN)

ELECTRICS_PAGE = dict(
    path="/golf/garage-electrics-for-a-golf-simulator/",
    direct_answer=("Do you need a registered electrician for a garage golf simulator?", "If you only plug a launch monitor or projector into an existing, sound socket, you may not need new wiring. If you need more sockets, a new circuit, or a supply to a garage or garden room, Electrical Safety First recommends a registered electrician who works to BS 7671 and can issue a safety certificate. Do not daisy-chain extension leads, and do not treat an indoor lead as a permanent garage or garden supply."),
    title="UK garage electrics for a golf simulator",
    short="Garage electrics",
    crumbs=GOLF,
    type="article",
    description="UK electrical basics for a garage or garden-room golf simulator: registered electricians, extension leads, and when new circuits may be notifiable.",
    faq=[
        ("Can I run a garage simulator from a house extension lead?", "Electrical Safety First says not to rely on extension leads as a substitute for enough wall sockets, not to plug one lead into another, and to have extra sockets installed by a registered electrician if you use leads regularly. Garden and outdoor leads should be outdoor-rated and weather-resistant. A trailing indoor lead is not a standing garage or shed supply."),
        ("Is a new garage circuit notifiable?", "Electrical work in a home, garage or shed must comply with building regulations in England and Wales. A new circuit or a new consumer unit is typically notifiable work. A registered electrician on a competent-person scheme can often self-certify. Rules in Scotland and Northern Ireland differ, so check locally."),
    ],
    related=[
        ("/golf/garage-golf-simulator/", "Garage golf simulator guide", "Room layout, door tracks and bay parts."),
        ("/golf/golf-simulator-garden-room/", "Garden rooms and sheds", "Outdoor-rated leads and indoor-only monitors."),
        ("/golf/planning-a-home-golf-simulator/", "Planning order", "Where electrics sit in the planning sequence."),
    ],
    body='''<p class="lede">A home golf bay may only need an existing wall socket for a launch monitor and a laptop. It may also need extra sockets, a projector feed or a supply out to a garage or garden room. This page restates official UK safety guidance. It is not a wiring guide, and it is not a substitute for a registered electrician.</p>
<div class="callout">For any new circuit, consumer unit, or outdoor supply, use a registered electrician who works to BS 7671. Electrical Safety First explains why, and hosts a postcode search for registered electricians. We do not recommend a named firm here.</div>
<h2>When an existing socket may be enough</h2>
<p>A portable launch monitor and a tablet often draw a modest load from a single, undamaged 13 A socket. Check each appliance's rating plate rather than guessing, and unplug the circuit if you see scorch marks, smell hot plastic, or hear arcing. Electrical Safety First lists those as danger signs.</p>
<h2>Extension leads and cable reels</h2>
<p>From Electrical Safety First's guidance on extension leads, cable reels and block adaptors:</p>
<ul>
<li>Most extension leads are rated at 13 A (some older ones at 10 A). Do not plug in a set of appliances that together exceed the rating.</li>
<li>Use only one extension device per wall socket. Do not plug one lead into another (daisy chaining).</li>
<li>Cable reels must be fully unwound to reach their rated current and should have a thermal cut-out.</li>
<li>If you regularly rely on leads, have additional wall sockets installed by a registered electrician.</li>
<li>In the garden, use leads, reels and connectors that are suitable for outdoor use and weather-resistant.</li>
</ul>
<h2>New circuits, garages and building regulations</h2>
<p>Electrical work in a home, garden, garage or shed in England and Wales must comply with building regulations. Installing a new circuit or a new consumer unit is typically notifiable work. A registered electrician on a recognised competent-person scheme can usually self-certify and issue the paperwork. If you are not using a registered installer, building control may need to be notified before the work starts. Check the Planning Portal guidance, and note that Scotland and Northern Ireland have their own systems.</p>
<p>A registered electrician will decide whether a garage can be fed from a spare way in the house consumer unit or needs a different arrangement. That is a design decision under BS 7671, not something this site can specify for your building.</p>
<h2>Projectors, PCs and a bay full of plugs</h2>
<p>A projected bay can add a projector, a computer, a launch monitor charger and lighting. Add the rated currents from the appliance plates, keep cables out of the swing and rebound zone, and treat a bundle of trailing leads as a sign you may need more sockets. We do not publish sample load calculations, because they depend on your installation.</p>
''' + SRC_ELEC)

PUTTING_PAGE = dict(
    path="/golf/putting-at-home/",
    direct_answer=("Can a home golf simulator also read putts?", "Some can, some finish the hole in software instead. Square Golf's official UK Home page lists full swing and putting on one platform. SkyTrak's official ST MAX user guide and match-setup guide include Auto Putt, Putt It Out, Manual Input, Auto Fixed and Auto Two Putt, with gimme distances of 0, 3, 5 or 10 ft in Putt It Out. We have not listed putting mats on this site, and we have not tested putting accuracy."),
    title="Putting at home and on a golf simulator (UK)",
    short="Putting at home",
    crumbs=GOLF,
    type="article",
    description="How official golf simulator software handles putting, and how a home putting mat differs from a hitting mat, cited from Square Golf and SkyTrak documentation.",
    faq=[
        ("Does every launch monitor read putts?", "No. Some units and some software modes add putts automatically or let you type in a score, instead of measuring a rolled ball. Check the maker's current documentation for the exact model you have."),
        ("Do you sell or list putting mats?", "Not yet. The mats on this site are hitting mats and a strike strip, checked on Amazon UK on [[checked]]. A putting mat is a different product, and we have not recorded prices or sizes for one."),
    ],
    related=[
        ("/golf/golf-hitting-mats/", "Hitting mats", "Stance mats and strike strips for full swings."),
        ("/golf/golf-simulator-software/", "Simulator software", "How course play and memberships are gated."),
        ("/golf/square-golf-vs-skytrak-st-max/", "Square Golf vs SkyTrak ST MAX", "Two indoor units whose official pages mention putting or putting modes."),
    ],
    body='''<p class="lede">Putting at home is either a mat on the floor that you hole out on, or a software step at the end of a virtual hole. The two are easy to mix up. This page only quotes official software and product notes. We have not tested putting on any launch monitor, and we have not listed putting mats or roll-out greens on Amazon UK.</p>
<h2>What official simulator software says</h2>
<p>SkyTrak's ST MAX user guide and its 6.x match-setup guide list these putting options for course play:</p>
<ul>
<li><strong>Auto Putt</strong> — a tour-average make chance for the distance you have left (the match guide notes this can produce a decimal score).</li>
<li><strong>Putt It Out</strong> — you putt until the ball reaches the cup. Gimme distances of 0, 3, 5 or 10 ft can be set.</li>
<li><strong>Manual Input</strong> — you assign the number of putts once you are on the green.</li>
<li><strong>Auto Fixed</strong> and <strong>Auto Two Putt</strong> — set distances for automatic 1, 2 or 3 putts, or add two strokes once on the green.</li>
</ul>
<p>Square Golf's official UK Home Launch Monitor page says you can practise with the driver through to the putter on one platform, under a "Full Swing &amp; Putting" heading. It does not, on that page, list gimme distances. Check the Square Golf app or manual for the current putting modes.</p>
<p>For other brands, including Garmin, we have not quoted putting rules here because we did not have a stable official page to cite in this build. Use the maker's current support documentation.</p>
<h2>Putting mats versus hitting mats</h2>
<p>A [[link:/golf/golf-hitting-mats/|hitting mat]] is built for iron and wood strikes and to protect a floor or lawn. A putting mat is a different surface, usually longer and smoother, meant for a rolling ball. We have not checked putting-mat listings, so we do not quote sizes or prices. If you add one beside a simulator, allow floor length for the putt and keep it out of the full-swing area.</p>
''' + SRC_PUTT)

GLOSSARY_PAGE = dict(
    path="/golf/launch-monitor-glossary/",
    direct_answer=("What do launch monitor numbers such as smash factor and carry mean?", "Smash factor is ball speed divided by club-head speed. Carry is how far the ball travels in the air; total distance adds the roll. Launch angle is the upward angle of the ball just after impact; spin is usually given as backspin and sidespin. These are standard definitions used on makers' data lists, including SkyTrak's official ST MAX page, not results from our tests."),
    title="Golf launch monitor glossary (UK)",
    short="Launch monitor glossary",
    crumbs=GOLF,
    type="article",
    description="Plain-English definitions of golf launch monitor terms such as ball speed, club speed, smash factor, carry, launch angle and spin, based on makers' published data lists.",
    faq=[
        ("What is smash factor?", "Smash factor is ball speed divided by club-head speed. It is a measure of how efficiently club speed is transferred to the ball. SkyTrak's official ST MAX data list includes smash factor alongside club path and face-to-path."),
        ("What is the difference between carry and total distance?", "Carry is the air distance to the first landing. Total distance adds the run or roll after landing. Both appear on official data lists from Square Golf and SkyTrak."),
    ],
    related=[
        ("/golf/launch-monitors/", "Launch monitors on Amazon UK", "The units these numbers come from."),
        ("/golf/golf-simulator-software/", "Software and subscriptions", "Where the numbers are displayed."),
        ("/compare/", "Compare brands", "Which brands measure ball data, club data, or both."),
    ],
    body='''<p class="lede">Launch monitors report a short list of numbers after each shot. The wording below is the ordinary meaning of those terms as used on official data lists. We have not tested devices and we do not quote "typical" values, because those would be invented statistics.</p>
<div class="tbl"><table>
<thead><tr><th>Term</th><th>What it means</th><th>Where it is listed</th></tr></thead>
<tbody>
<tr><td>Ball speed</td><td>The speed of the ball just after impact.</td><td>SkyTrak ST MAX, Square Golf Home, Shot Scope LM1 (official or UK pages)</td></tr>
<tr><td>Club-head speed (club speed)</td><td>The speed of the club head at or just before impact.</td><td>SkyTrak ST MAX; Shot Scope LM1 UK page (club speed and ball speed)</td></tr>
<tr><td>Smash factor</td><td>Ball speed divided by club-head speed.</td><td>SkyTrak ST MAX official data list; Shot Scope LM1 UK page (real-time smash factor)</td></tr>
<tr><td>Launch angle</td><td>The upward angle of the ball's initial flight.</td><td>SkyTrak ST MAX; Square Golf Home</td></tr>
<tr><td>Side angle / direction</td><td>The left or right starting direction of the ball relative to the target line.</td><td>SkyTrak ST MAX (side angle); Square Golf Home (direction)</td></tr>
<tr><td>Backspin and sidespin</td><td>Backspin is spin about a horizontal axis that helps the ball stay in the air; sidespin is spin that curves the flight. Some indoor camera units need marked or RCT-type balls to read spin. Square Golf's official FAQ says the HOME Edition needs specially marked balls for spin.</td><td>SkyTrak ST MAX; Square Golf Home (spin rates); Rapsodo indoor spin notes on our radar-vs-camera page</td></tr>
<tr><td>Carry</td><td>Air distance to the first landing, before roll.</td><td>SkyTrak ST MAX; Square Golf Home; Shot Scope LM1 (carry and total)</td></tr>
<tr><td>Run (roll) and total distance</td><td>Run is the roll after landing. Total distance is carry plus run.</td><td>Square Golf Home (run and total); SkyTrak ST MAX (total distance)</td></tr>
<tr><td>Apex / max height</td><td>The highest point of the ball's flight.</td><td>Square Golf Home (apex); SkyTrak ST MAX (max height)</td></tr>
<tr><td>Descent angle</td><td>The downward angle of the ball as it comes down to land.</td><td>SkyTrak ST MAX</td></tr>
<tr><td>Club path</td><td>The direction the club head is travelling at impact, in-to-out or out-to-in relative to the target line.</td><td>SkyTrak ST MAX; Square Golf Home (swing path)</td></tr>
<tr><td>Face angle / face to target</td><td>Where the club face is pointing at impact, relative to the target line.</td><td>SkyTrak ST MAX; Square Golf Home</td></tr>
<tr><td>Face to path</td><td>The difference between face angle and club path, which has a strong bearing on curve.</td><td>SkyTrak ST MAX</td></tr>
<tr><td>Angle of attack (attack angle)</td><td>Whether the club head is travelling up or down at impact.</td><td>Square Golf Home (angle of attack)</td></tr>
<tr><td>Dynamic loft</td><td>The loft of the club face at impact, which can differ from the loft stamped on the club.</td><td>Square Golf Home</td></tr>
</tbody>
</table></div>
<p>Not every unit reports every number. A budget monitor may show ball speed, launch and carry, while club path or spin needs a different model, a membership, or a marked ball. See [[link:/golf/launch-monitors/|launch monitors]] and [[link:/golf/golf-simulator-software/|software]].</p>
''' + SRC_GLOSS)

MORE_GOLF_PAGES = [
    PLANNING_PAGE,
    SQUARE_VS_STMAX_PAGE,
    PROJECTOR_PLACE_PAGE,
    SMALL_ROOMS_PAGE,
    GARDEN_ROOM_PAGE,
    SAFETY_PAGE,
    ELECTRICS_PAGE,
    PUTTING_PAGE,
    GLOSSARY_PAGE,
]
