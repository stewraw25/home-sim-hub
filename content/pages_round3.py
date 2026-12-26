# Seasonal and beginner pages for the 30 Nov 2026 overnight build.
# Markers: [[SITE_NAME]], [[p:slug]], [[buy:slug|text]], [[price:slug]],
# [[link:/path/|text]], [[checked]], [[BP]]

GOLF = [("Home golf", "/golf/")]
RACE = [("Sim racing", "/racing/")]

SRC_CHECKED = '''<h2>Sources</h2><ul class="sources">
<li>Amazon UK listings checked on [[checked]] (direct Amazon UK links with no affiliate tag). The totals and prices on this page are those dated snapshots, not live quotes.</li>
<li>[[SITE_NAME]] planning and room figures already cited from Garmin, Rapsodo, SkyTrak and Square Golf official pages: see [[link:/golf/planning-a-home-golf-simulator/|planning order]] and the [[link:/golf/room-size-guide/|room size guide]].</li>
</ul>'''

SRC_RACE = '''<h2>Sources</h2><ul class="sources">
<li>Amazon UK listings checked on [[checked]] (direct Amazon UK links with no affiliate tag).</li>
<li>Official platform and drive-type notes already cited on [[link:/racing/sim-racing-wheels-ps5-xbox-pc/|PC vs console wheels]] and [[link:/racing/direct-drive-vs-belt/|direct drive vs belt]].</li>
</ul>'''

GIFTS_PAGE = dict(
    path="/golf/golf-simulator-gifts/",
    direct_answer=("What golf simulator equipment can you give as a UK Christmas gift?", "From Amazon UK listings already checked on [[checked]], gift-sized hardware starts at a practice net from £46.74, a strike mat at £26.80, and the Shot Scope LM1 launch monitor at £172.00. A net, strike mat and LM1 added up to £245.54 that day. Larger camera units and projectors cost more. These are dated prices, not live quotes, and they exclude software fees and delivery."),
    title="Golf simulator gift ideas for UK golfers (Christmas 2026)",
    short="Golf simulator gifts",
    crumbs=GOLF,
    type="article",
    description="UK Christmas 2026 gift ideas for home golf practice, using only Amazon UK launch monitors, nets and mats already checked on 24 Nov 2026.",
    faq=[
        ("Will these arrive before Christmas?", "We have not recorded a seller's Christmas cut-off date. Check the current Amazon UK listing for delivery dates before you order, and allow time if the recipient needs a net, a mat and a launch monitor together."),
        ("Do any of these gifts need a subscription?", "The Shot Scope LM1 uses the free Shot Scope app, with no subscription on the terms we recorded. Garmin virtual rounds and some other makers' course play need a paid membership. See the software guide."),
        ("Are these prices live?", "No. Every figure is the Amazon UK price we recorded on [[checked]]. Check the listing before you buy."),
    ],
    related=[
        ("/golf/budget-golf-simulator-builds/", "Budget builds and calculator", "Dated baskets and a tick-box total from the same prices."),
        ("/golf/launch-monitors-under-1000/", "Launch monitors under £1,000", "The monitors used in the smaller gift ideas."),
        ("/golf/golf-simulator-for-beginners/", "Golf simulator for beginners", "What to buy first if this is someone's first bay."),
    ],
    body='''<p class="lede">If you want to give home golf practice as a UK Christmas 2026 gift, start with hardware we have already checked on Amazon UK, and treat the prices as snapshots from [[checked]], not live quotes. Check the current listing for delivery dates; we have not recorded a Christmas cut-off.</p>
<div class="callout">These are example combinations, not a ranking and not kits we have tested. Software memberships, delivery and wrapping are not included.</div>
<h2>Smaller hardware gifts (prices checked [[checked]])</h2>
<div class="tbl"><table>
<thead><tr><th>Item</th><th>What it is</th><th>Price checked</th></tr></thead>
<tbody>
<tr><td>[[buy:spurk-winter-strike-mat|Spurk strike mat]]</td><td>A compact hitting surface to protect a floor or lawn. A putting mat is a different product; three putting mats fetched on 30 Nov 2026 are listed on the putting-at-home page.</td><td>[[price:spurk-winter-strike-mat]]</td></tr>
<tr><td>[[buy:amazon-basics-golf-net|Amazon Basics golf net]]</td><td>A pop-up practice net. Leave the maker's stated space behind it.</td><td>[[price:amazon-basics-golf-net]]</td></tr>
<tr><td>[[buy:forza-7ft-net|FORZA 7 ft net]]</td><td>A slightly larger portable net from the same checked list.</td><td>[[price:forza-7ft-net]]</td></tr>
<tr><td>[[buy:costway-hitting-mat|COSTWAY hitting mat]]</td><td>A stance-size hitting mat.</td><td>[[price:costway-hitting-mat]]</td></tr>
<tr><td>[[buy:shot-scope-lm1|Shot Scope LM1]]</td><td>A behind-the-ball radar launch monitor. The Shot Scope app had no subscription on the terms we recorded. Needs room depth for a radar unit.</td><td>[[price:shot-scope-lm1]]</td></tr>
</tbody>
</table></div>
<p>One dated combination: the Amazon Basics net, Spurk strike mat and Shot Scope LM1 added up to £245.54 on [[checked]]. See [[link:/golf/budget-golf-simulator-builds/|budget builds]] for the working.</p>
<h2>Mid-size practice gifts</h2>
<div class="tbl"><table>
<thead><tr><th>Item</th><th>What it is</th><th>Price checked</th></tr></thead>
<tbody>
<tr><td>[[buy:garmin-approach-r10|Garmin Approach R10]]</td><td>A behind-the-ball radar unit. Garmin virtual rounds need a Garmin Golf membership.</td><td>[[price:garmin-approach-r10]]</td></tr>
<tr><td>[[buy:rapsodo-mlm2pro|Rapsodo MLM2PRO]]</td><td>A behind-the-ball radar unit. Full simulation tiers need a Rapsodo membership.</td><td>[[price:rapsodo-mlm2pro]]</td></tr>
<tr><td>[[buy:square-golf-indoor|Square Golf indoor]]</td><td>A beside-the-ball camera unit for indoor use only. Official Square FAQ: no monthly fee for basic practice; course play uses credits.</td><td>[[price:square-golf-indoor]]</td></tr>
<tr><td>[[buy:giraffyco-hitting-mat|GIRAFFYCO hitting mat]]</td><td>A larger stance mat from the checked list.</td><td>[[price:giraffyco-hitting-mat]]</td></tr>
<tr><td>[[buy:hillman-pgm-3m-cage|Hillman PGM 3 m cage]]</td><td>A larger practice cage; measure the garden or garage first.</td><td>[[price:hillman-pgm-3m-cage]]</td></tr>
</tbody>
</table></div>
<p>A dated pop-up net, COSTWAY mat and Garmin R10 added up to £540.93 on [[checked]]. A 3 m cage, GIRAFFYCO mat and Rapsodo MLM2PRO added up to £773.98.</p>
<h2>Larger gifts (check the room first)</h2>
<p>A projected bay or a higher-priced camera unit is a big present and only fits if the room does. On [[checked]], the [[buy:skytrak-st-max|SkyTrak ST MAX]] was £1,699.00 and the [[buy:benq-th671st|BenQ TH671ST]] short-throw projector was £738.99. Use the [[link:/golf/room-size-guide/|room size checker]] before you order anything this size, and read [[link:/golf/golf-simulator-for-beginners/|golf simulator for beginners]] if this is their first set-up.</p>
[[p:shot-scope-lm1]][[p:garmin-approach-r10]][[p:square-golf-indoor]][[p:amazon-basics-golf-net]][[p:spurk-winter-strike-mat]]
''' + SRC_CHECKED)

JANUARY_PAGE = dict(
    path="/golf/january-golf-simulator-setup/",
    direct_answer=("How should you plan a UK home golf simulator in January?", "Start by measuring ceiling height from the top of the hitting mat, then width and depth. Use those figures to choose a launch monitor type, then a net or an enclosure, then software. January is a planning month: confirm the room, add up dated hardware prices, and only then order. Do not skip the slow swing test, padding, and a registered electrician if you need a new circuit."),
    howto=dict(
        name="How to plan a UK home golf simulator in January",
        steps=[
            ("Measure the room in the first week", "Measure ceiling height from the top of the hitting mat, then width and depth, and do a slow driver swing from the planned tee."),
            ("Choose a launch monitor type that fits the depth", "A beside-the-ball camera unit saves the space a radar unit wants behind the tee. Compare your numbers with the room size checker."),
            ("Add up a hardware basket at dated prices", "Use the budget calculator or the example baskets, then check the current Amazon UK price, delivery date and any software fee."),
            ("Check safety, lighting and sockets before you install", "Leave the maker's gap behind a net or screen, pad enclosure frames, and use a registered electrician for any new circuit."),
        ],
    ),
    title="January home golf simulator set-up plan (UK)",
    short="January set-up plan",
    crumbs=GOLF,
    type="article",
    description="A January plan for starting a UK home golf simulator: measure the room, choose a monitor type, add up dated hardware prices, then check safety and electrics.",
    faq=[
        ("Should you buy the launch monitor on 1 January?", "Not before you measure. Ceiling height and room depth decide which type of monitor will fit. Follow the planning order, then check the current listing price, which may differ from the 24 Nov 2026 snapshots on this site."),
        ("Is January a good time to build a garage bay?", "A garage is often slightly emptier after Christmas, which makes measuring easier. It is still a cold, sometimes damp space. Keep electronics dry, and plan sockets with a registered electrician if you need new ones."),
        ("Should you add a putting mat in the same order?", "Only if you have a clear, level floor of the right length, separate from the full-swing area. Official SKLZ Accelerator Pro length is 9 feet; the Wellputt listing is 4 m. Putting mats fetched on 30 Nov 2026 are listed on the putting-at-home page."),
        ("Do the November price snapshots still apply in January?", "They are a planning baseline only. Re-check the live Amazon UK price, delivery estimate and any software membership before you pay."),
    ],
    related=[
        ("/golf/planning-a-home-golf-simulator/", "Planning order", "Measure, then monitor type, then net or enclosure, then software."),
        ("/golf/room-size-guide/", "Room size checker", "Compare your measurements with official maker figures."),
        ("/golf/budget-golf-simulator-builds/", "Budget calculator", "Add up dated Amazon UK hardware prices."),
        ("/golf/winter-golf-practice-at-home/", "Winter practice at home", "Indoor nets, putting mats and this January planning path."),
    ],
    body='''<p class="lede">Treat January as a planning month, not a rush to buy on New Year's Day. Measure the room first, choose a monitor type that fits, add up hardware at known prices, then order and install with the safety and electrical checks already on this site.</p>
<h2>Week 1 — measure</h2>
<p>Use the [[link:/golf/room-size-guide/|room size checker]] with your own figures, measured from the top of the hitting mat. Do a slow driver swing from the planned tee. If the ceiling is under 2.74 m, read [[link:/golf/golf-simulator-small-rooms/|small rooms]] and [[link:/golf/golf-simulator-ceiling-height/|ceiling height]] before you think about a driver bay.</p>
<h2>Week 2 — choose the parts in order</h2>
<p>Follow the [[link:/golf/planning-a-home-golf-simulator/|planning order]]: monitor type (radar behind the tee, or camera beside the ball), then a [[link:/golf/golf-nets-for-the-garden/|net]] or an [[link:/golf/golf-simulator-enclosures/|enclosure and screen]], then software terms, then a projector only if you want a projected picture. A first set-up can be a net, a mat and a launch monitor, with the enclosure added later.</p>
<h2>Week 3 — add up the hardware, then check the live listing</h2>
<p>The [[link:/golf/budget-golf-simulator-builds/|budget calculator]] uses Amazon UK prices recorded on [[checked]]. Those totals are planning snapshots. Before you pay, check the current price, delivery date and whether a membership is required. See [[link:/golf/golf-simulator-software/|software and subscriptions]].</p>
<h2>Week 4 — install carefully</h2>
<ul>
<li>Leave the clearance the screen, net or enclosure maker states. Official SimSpace care guidance, already cited on this site, is 12 to 16 inches from any wall for a SimSpace screen. Follow the maker you actually use if they publish a different figure. Pad enclosure frames as Garmin's manuals ask. See [[link:/golf/golf-simulator-safety-and-neighbours/|safety and neighbours]].</li>
<li>If you need more sockets or a new garage circuit, use a registered electrician. See [[link:/golf/garage-electrics-for-a-golf-simulator/|UK garage electrics]].</li>
<li>Camera units such as Square Golf Home are indoor only and should be kept out of direct sun.</li>
</ul>
<p>If this is a first bay, start with [[link:/golf/golf-simulator-for-beginners/|golf simulator for beginners]].</p>
<h2>Delivery, software trials and a putting mat</h2>
<p>January can be a quiet month for installers and a busy month for returns traffic. Before you order, read the current Amazon delivery estimate, not only the snapshot price. Some software memberships offer a short trial; check the maker's current terms rather than assuming a January discount, which we have not recorded.</p>
<p>If you already have a hitting mat and want a separate practice surface, three putting mats were fetched on 30 Nov 2026. The official SKLZ Accelerator Pro is 9 feet long; the Wellputt listing is 4 m. Measure a clear indoor path before you treat either as a January add-on. See [[link:/golf/putting-at-home/|putting at home]].</p>
<p>Write down, in one note: ceiling height from the mat, width, depth, monitor type, net or enclosure choice, software fee if any, and the live delivery date. That list is enough to order at the end of the month without rushing on New Year's Day.</p>
''' + SRC_CHECKED)

BEGINNER_GOLF_PAGE = dict(
    path="/golf/golf-simulator-for-beginners/",
    direct_answer=("What does a beginner need for a UK home golf simulator?", "Start by measuring the room, then choose a launch monitor type that fits, then a hitting mat and a net. That is enough to see shot numbers on a phone or tablet. A projected simulator adds an enclosure, an impact screen, a short-throw projector and course software, which may carry a membership fee. You do not need every part on day one."),
    title="Golf simulator for beginners (UK)",
    short="Golf for beginners",
    crumbs=GOLF,
    type="article",
    description="A UK beginner's path to a home golf simulator: measure the room, start with a monitor, mat and net, then add a screen and projector only if you want a projected bay.",
    faq=[
        ("What is the difference between a launch monitor and a simulator?", "A launch monitor measures the shot. A simulator adds a screen, enclosure, projector and course software around one. You can start with the monitor, a mat and a net."),
        ("How much did a simple first set-up add up to on 24 Nov 2026?", "A garden net, strike mat and Shot Scope LM1 came to £245.54 on Amazon UK that day. That is a dated hardware snapshot, not a live quote, and it excludes software and delivery."),
        ("Do you need a putting mat on day one?", "No. A hitting mat and a net cover full swings. Add a putting mat only if you have a clear floor of the right length. Official SKLZ Accelerator Pro length is 9 feet; the Wellputt listing is 4 m."),
    ],
    related=[
        ("/golf/planning-a-home-golf-simulator/", "Planning order", "The sequence to follow before you buy."),
        ("/golf/launch-monitor-vs-simulator/", "Launch monitor vs simulator", "What comes in the box, and what you add later."),
        ("/golf/golf-simulator-gifts/", "Gift ideas", "Checked hardware that also works as a first set-up."),
    ],
    body='''<p class="lede">A beginner does not need a full garage cinema to start practising at home. Measure the room, then start with a launch monitor, a hitting mat and a net. Add a projected screen later if the space and budget allow.</p>
<h2>1. Measure first</h2>
<p>Ceiling height from the top of the hitting mat, then width and depth, decide which monitor type will fit. Use the [[link:/golf/room-size-guide/|room size checker]] and the [[link:/golf/planning-a-home-golf-simulator/|planning order]]. If a slow driver swing cannot clear the ceiling, a full indoor driver bay may not be safe.</p>
<h2>2. Understand the two types of launch monitor</h2>
<p>A behind-the-ball radar unit (for example the Shot Scope LM1, Garmin R10 or Rapsodo MLM2PRO) needs more floor depth. A beside-the-ball camera unit (for example Square Golf indoor or SkyTrak ST MAX) saves the space behind you, but is often listed for indoor use and can be sensitive to sunlight. See [[link:/compare/radar-vs-camera-launch-monitors/|radar vs camera]].</p>
<h2>3. Start with a mat, a net and shot data</h2>
<p>A [[link:/golf/golf-hitting-mats/|hitting mat]] protects the floor. A [[link:/golf/golf-nets-for-the-garden/|practice net]] stops the ball. The launch monitor shows numbers on a phone, tablet or its own screen. On [[checked]], a simple net, strike mat and Shot Scope LM1 basket added up to £245.54. Use the [[link:/golf/budget-golf-simulator-builds/|budget calculator]] to try other combinations; those prices are dated snapshots.</p>
<h2>4. Add a projected bay only if you want the picture</h2>
<p>An [[link:/golf/golf-simulator-enclosures/|enclosure]], [[link:/golf/golf-simulator-impact-screens/|impact screen]] and [[link:/golf/golf-simulator-projectors/|short-throw projector]] turn the same monitor into a course-play bay. Check software terms: some apps are free for practice, while virtual courses may need a membership or credits. See [[link:/golf/golf-simulator-software/|software]].</p>
<h2>5. Safety, neighbours and power</h2>
<p>Leave the maker's gap behind the net or screen, pad frames, and think about neighbours if you use a garage late. New sockets or a garage circuit should be installed by a registered electrician. See [[link:/golf/golf-simulator-safety-and-neighbours/|safety]] and [[link:/golf/garage-electrics-for-a-golf-simulator/|garage electrics]].</p>
<h2>6. Common first-buy mistakes</h2>
<ul>
<li>Ordering a behind-the-ball radar unit before measuring depth. Garmin's R10 manual wants 1.8 to 2.4 m behind the tee, plus ball flight to the net.</li>
<li>Buying a hitting mat and expecting it to double as a putting green. They are different surfaces. Putting mats we fetched on 30 Nov 2026 are on [[link:/golf/putting-at-home/|putting at home]].</li>
<li>Choosing a projector before the enclosure and screen size are known. Throw distance depends on the image size; see [[link:/golf/golf-simulator-projectors/|projectors]].</li>
<li>Ignoring software fees. A unit can look affordable on Amazon and still need a membership for course play.</li>
</ul>
<h2>7. What you can leave until later</h2>
<p>A putting mat, a second hitting surface, a better projector, or a shift from a garden net to a framed enclosure can wait until you know you will use the first set-up. The order still starts with the room, then the monitor type, then something to stand on and something to stop the ball.</p>
''' + SRC_CHECKED)

BEGINNER_RACE_PAGE = dict(
    path="/racing/sim-racing-for-beginners/",
    direct_answer=("What does a beginner need for a UK home sim racing rig?", "Confirm the wheel works on your PC or console first, then choose a wheel-and-pedal kit or a direct drive base, then a mount (a desk clamp, a wheel stand or a folding seat), then a screen you already own. On [[checked]], a Grefinity stand and Logitech G923 added up to £249.98, and a Playseat Challenge ActiFit with the same wheel added up to £341.54. Those totals exclude a computer, console, game and screen."),
    title="Sim racing for beginners (UK)",
    short="Sim racing for beginners",
    crumbs=RACE,
    type="article",
    description="A UK beginner's path to a home sim racing rig: check PC or console support, start with a wheel kit and a mount, then add a stronger base or cockpit later.",
    faq=[
        ("Should a beginner buy a direct drive wheel first?", "Not necessarily. A wheel-and-pedal kit is often sold as one package and is simpler to start with. Direct drive bases can cost less than a complete kit if you only buy the base, but you still need a compatible wheel and pedals, and a mount the maker lists as supported."),
        ("Will a PC wheel work on a PS5?", "Only if that exact SKU is licensed or listed for PlayStation. Fanatec's official EU page says the CSL DD cannot be upgraded for PlayStation. Check the [[link:/racing/sim-racing-wheels-ps5-xbox-pc/|platform page]] and the listing you are about to buy."),
        ("Do you list a starter monitor?", "Yes. On 30 Nov 2026 we fetched a Philips 27M2N3200NF 27 inch 144 Hz monitor at £79.00, among others. A TV you already own is still enough to start."),
    ],
    related=[
        ("/racing/sim-racing-wheels-ps5-xbox-pc/", "PC vs console wheels", "Official notes and checked listing titles."),
        ("/racing/wheels-by-budget/", "Wheels by budget", "Dated prices for kits and direct drive bases."),
        ("/racing/budget-sim-racing-rigs/", "Budget rig baskets", "Example dated totals that include a mount."),
    ],
    body='''<p class="lede">A first sim racing set-up needs a wheel that works on your PC or console, pedals, something solid to mount them on, and a screen. You can start with a kit and a stand, then change the base or the cockpit later.</p>
<h2>1. Check the platform first</h2>
<p>Console support is built into a specific licensed SKU. It is not something you can assume from the brand name. Read [[link:/racing/sim-racing-wheels-ps5-xbox-pc/|PC vs console wheels]] before you buy. A PC-titled base may not work on a PlayStation at all.</p>
<h2>2. Understand the drive types, without chasing a feel ranking</h2>
<p>In a direct drive base, the rim mounts on the motor shaft. A belt kit, such as the official T300RS series, uses belts between the motor and the rim. Logitech's official G923 page lists a 2.3 Nm TRUEFORCE system and does not call that wheel direct drive. See [[link:/racing/direct-drive-vs-belt/|direct drive vs belt]]. We have not tested how they feel.</p>
<h2>3. Start with a kit and a mount</h2>
<p>On [[checked]], a [[buy:grefinity-wheel-stand|Grefinity wheel stand]] and [[buy:logitech-g923|Logitech G923]] added up to £249.98, and a [[buy:playseat-challenge|Playseat Challenge ActiFit]] with the same wheel added up to £341.54. Those baskets are hardware only. You still need a supported PC or console, a game, and a TV or monitor. More dated totals are on [[link:/racing/budget-sim-racing-rigs/|budget sim racing rigs]] and [[link:/racing/wheels-by-budget/|wheels by budget]].</p>
<h2>4. Measure the floor space</h2>
<p>A wheel stand takes roughly 57 x 48 cm on its listing; a folding Playseat Challenge ActiFit unfolds to 136 x 54 cm. See the [[link:/racing/room-and-setup-guide/|room and set-up guide]] and [[link:/racing/wheel-stands-vs-cockpits/|stands vs cockpits]]. If you later add a direct drive base, check that the mount maker lists it as supported.</p>
<h2>5. A screen can wait if you already have a TV</h2>
<p>One television or monitor is enough to start. A TV you already own is enough for the first sessions. On 30 Nov 2026 we also fetched three 27 inch monitors, from [[price:philips-27m2n3200nf]] (Philips 27M2N3200NF, 1920 x 1080, 144 Hz) to [[price:asus-vg27aqml5a]] (ASUS TUF VG27AQML5A, 2560 x 1440, 300 Hz), and a PlayStation VR2 Horizon bundle at [[price:psvr2-horizon-bundle]]. Official PlayStation pages say PS VR2 needs a PS5 and is not for children under 12. See [[link:/racing/monitors-triple-screens-vr/|monitors, triples and VR]].</p>
<h2>6. When to step up the wheel or the cockpit</h2>
<p>Stay on the first kit until the mount is solid and the platform is right. If you later want a direct drive base, compare official torque and what is in the box on [[link:/racing/fanatec-csl-dd-vs-moza-r5-vs-logitech-g-pro/|CSL DD vs R5 vs G PRO]]. The Logitech G PRO kit we fetched on 30 Nov 2026 was £728.97 and usually dispatched within 3 to 7 months, with pedals sold separately, so it is a poor surprise add-on if you need the wheel soon.</p>
<p>If the stand starts to move, look at a folding seat such as the Playseat Challenge ActiFit (official 136 x 54 x 96 cm) or a fixed cockpit such as the Next Level Racing F-GT. See [[link:/racing/next-level-racing-vs-playseat/|Next Level Racing vs Playseat]].</p>
''' + SRC_RACE)

ROUND3_PAGES = [
    GIFTS_PAGE,
    JANUARY_PAGE,
    BEGINNER_GOLF_PAGE,
    BEGINNER_RACE_PAGE,
]
