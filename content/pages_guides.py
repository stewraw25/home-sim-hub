# Long-tail UK buying guides. Imported by content/pages.py.
# Markers: [[SITE_NAME]], [[p:slug]], [[buy:slug|text]], [[price:slug]],
# [[link:/path/|text]], [[svg:key]], [[checked]], [[BP]]

GOLF = [("Home golf", "/golf/")]
RACE = [("Sim racing", "/racing/")]

SRC_GOLF = '''<h2>Sources</h2><ul class="sources">
<li>Garmin Approach R10 owner's manual, "Preparing for a Shot": https://www8.garmin.com/manuals/webhelp/GUID-E2BBF6BE-4276-436F-B697-59ABEFD61933/EN-US/GUID-88F65277-47D4-403D-8F79-719CAA256D6B.html</li>
<li>Garmin Approach R50 owner's manual (PDF): https://www8.garmin.com/manuals/webhelp/GUID-D31AA1A2-C026-46EB-9699-FA94F1E8AF0B/EN-US/Approach_R50_OM_EN-US.pdf</li>
<li>Garmin forum reply from Garmin staff on R50 room space: https://forums.garmin.com/outdoor-recreation/golf/f/approach-r50/404415/room-dimensions</li>
<li>Rapsodo golf FAQ (MLM2PRO set-up and indoor space): https://rapsodo.com/pages/frequently-asked-golf-questions-faq</li>
<li>Rapsodo, recommended ceiling height for golf simulators: https://rapsodo.com/blogs/golf/recommended-ceiling-height-for-golf-simulator</li>
<li>SkyTrak ST MAX user guide (PDF): https://resources.skytrakgolf.com/hubfs/ST%20MAX%20USER%20GUIDE.pdf</li>
<li>SkyTrak, plan your space: https://www.skytrakgolf.com/pages/plan-your-space</li>
<li>Shop Indoor Golf (retailer) Square Golf Omni specs: https://shopindoorgolf.com/products/square-omni-launch-monitor</li>
<li>Shot Scope LM1 UK product page and specifications: https://shotscope.com/uk/shop/products/golf-launch-monitors/lm1-launch-monitor/</li>
<li>Amazon UK listings checked on [[checked]] (direct Amazon UK links with no affiliate tag).</li>
</ul>'''

SRC_SOFT = '''<h2>Sources</h2><ul class="sources">
<li>Shot Scope LM1 UK product page: https://shotscope.com/uk/shop/products/golf-launch-monitors/lm1-launch-monitor/</li>
<li>Rapsodo golf FAQ: https://rapsodo.com/pages/frequently-asked-golf-questions-faq</li>
<li>FlightScope Mevo and Mevo+ FAQ: https://flightscope.com/pages/faq</li>
<li>Uneekor UK EYE MINI LITE product page: https://uneekor.com/en-gb/products/eye-mini-lite-standalone</li>
<li>Uneekor EYE MINI LITE manual (PDF): https://download.uneekor.com/docs/EYE_MINI_LITE_Manual.pdf</li>
<li>Bushnell Golf Europe Launch Pro specifications: https://bushnellgolfeurope.com/product/launch-pro/</li>
<li>Amazon UK listings checked on [[checked]] (Garmin, SkyTrak software notes).</li>
</ul>'''

SRC_RACE = '''<h2>Sources</h2><ul class="sources">
<li>Playseat Challenge ActiFit FAQ: https://www.playseat.com/en-us/pages/faq-challenge-actifit</li>
<li>Next Level Racing F-GT support page: https://support.nextlevelracing.com/hc/en-us/articles/13018208861199-Next-Level-Racing-F-GT-Cockpit-NLR-S010</li>
<li>Amazon UK listings checked on [[checked]] (direct Amazon UK links with no affiliate tag).</li>
</ul>'''

CEILING_PAGE = dict(
    path="/golf/golf-simulator-ceiling-height/",
    direct_answer=("What ceiling height do you need for a home golf simulator?", "Makers cite 2.74 m to 3.05 m+ (9 to 10 ft+), measured from the top of the hitting mat to the lowest overhead obstruction. SkyTrak says 10 ft typically offers ample clearance and many golfers manage with 9 ft. Rapsodo says 9 ft may suit golfers around 5 ft 8 in and under, while taller players may need 10 or 11 ft."),
    howto=dict(
        name="How to measure ceiling height for a UK golf simulator",
        steps=[
            ("Find the lowest obstruction", "Look for garage door tracks, openers, beams, loft hatches, pendant lights or extractor hoods, not only the plasterboard ceiling."),
            ("Measure from the hitting mat", "Place the mat where you will hit and measure from its top surface to that lowest point. Hitting mats add thickness (for example, the GIRAFFYCO mat is listed at 31 mm)."),
            ("Compare with the maker's figures", "Check the launch monitor and enclosure makers' published heights (commonly 2.74 m to 3.05 m+)."),
            ("Do a slow driver swing test", "Stand on the mat at the planned tee and make a slow driver swing, including the follow-through, to confirm club-head clearance."),
        ],
    ),
    title="Golf simulator ceiling height: UK garage and room guide",
    short="Ceiling height",
    crumbs=GOLF,
    type="article",
    description="How to measure golf simulator ceiling height in a UK garage or spare room, using SkyTrak, Rapsodo and Garmin published figures in metres.",
    faq=[
        ("Do you measure ceiling height from the floor or the hitting mat?", "Measure from the top of the hitting mat to the lowest overhead obstruction. Mats add thickness, and garage door tracks often sit lower than the ceiling board."),
        ("Is a 2.4 m UK room high enough for a driver?", "2.4 m (about 7 ft 10 in) is below the 2.74 m (9 ft) figure that SkyTrak and Rapsodo discuss. Confirm with a slow driver swing from your mat; many low rooms cannot take a full driver safely."),
        ("Does a taller golfer need a higher ceiling?", "Rapsodo's ceiling-height guidance says 9 ft may suit golfers around 5 ft 8 in and under, while taller players may need 10 or 11 ft. Always test your own swing."),
    ],
    related=[
        ("/golf/room-size-guide/", "Full room size guide", "Width, depth and the interactive room checker."),
        ("/golf/garage-golf-simulator/", "Garage golf simulator guide", "Door tracks, enclosures and layout in a UK garage."),
        ("/compare/radar-vs-camera-launch-monitors/", "Radar vs camera monitors", "Camera units save floor depth; ceiling height still applies."),
        ("/golf/planning-a-home-golf-simulator/", "Planning order", "Measure the room first, then choose a monitor type."),
        ("/golf/golf-simulator-small-rooms/", "Small rooms", "When a spare-room ceiling is too low for a driver."),
    ],
    body='''<p class="lede">Ceiling height is the measurement that stops the most UK home bays. A room can be wide and deep enough and still be too low for a driver if a garage door track, beam or loft hatch sits in the swing arc.</p>
<div class="callout">Measure from the <strong>top of the hitting mat</strong> to the <strong>lowest</strong> thing overhead, then compare that figure with the launch monitor maker's published guidance and a slow driver swing from the planned tee.</div>
[[svg:bay-dimensions]]
<h2>Published ceiling figures</h2>
<p>These are maker figures, not our tests. Converted to metres for UK rooms:</p>
<div class="tbl"><table>
<thead><tr><th>Source</th><th>Published height</th><th>What they add</th></tr></thead>
<tbody>
<tr><td>SkyTrak, plan your space</td><td>10 ft (3.05 m) typically offers ample clearance; many golfers manage with 9 ft (2.74 m)</td><td>Do a slow practice swing with a driver from the hitting position</td></tr>
<tr><td>Rapsodo, recommended ceiling height</td><td>9 ft (2.74 m) may suit golfers around 5 ft 8 in and under; taller players may need 10 or 11 ft (3.05 to 3.35 m)</td><td>Height is tied to the golfer as well as the room</td></tr>
<tr><td>Garmin Approach manuals</td><td>Adequate ceiling height with nothing obstructing the swing</td><td>Check lights, beams and enclosure frames as well as the ceiling board</td></tr>
</tbody>
</table></div>
<h2>How to measure a UK garage or spare room</h2>
<ol>
<li>Stand where the tee will be, not in the middle of an empty garage.</li>
<li>Identify the lowest obstruction on the swing line: up-and-over door tracks, an opener motor, a roof beam, a loft hatch, a pendant light or a sloping ceiling.</li>
<li>Put the hitting mat down. Mats add height. The [[buy:giraffyco-hitting-mat|GIRAFFYCO 1.5 x 1.2 m mat]] is listed at 31 mm thick.</li>
<li>Measure vertically from the top of the mat to that lowest point. Record metres and centimetres.</li>
<li>Make a slow driver swing, including the follow-through, and watch the club head.</li>
</ol>
<h2>Low rooms and what you can still do</h2>
<p>If the measured height is under about 2.74 m, a full driver into an indoor bay may not be safe. Some golfers restrict the club set (for example irons and wedges only), use a garden net where the sky is the ceiling, or look at a different room. We have not tested those work-arounds; they are planning options to discuss against the maker's own limits.</p>
<p>Ceiling height is separate from room depth. A beside-the-ball camera unit can save floor depth, but it does not lower the club head at the top of the swing. See the [[link:/golf/room-size-guide/|room size guide]] for width and depth, and the [[link:/golf/garage-golf-simulator/|garage guide]] for door-track checks.</p>
''' + SRC_GOLF)

ENCLOSURES_PAGE = dict(
    path="/golf/golf-simulator-enclosures/",
    direct_answer=("What does a golf simulator enclosure add to a net?", "An enclosure is a frame with an impact screen (or net) and side and often roof panels that catch mishits and give a projection surface. The SimSpace enclosure listed on Amazon UK on [[checked]] is 118.11 x 98.43 in (about 3.00 x 2.50 m) and was £1,349.00. Leave the maker's stated buffer behind the screen, and pad the frame as Garmin's manuals ask."),
    title="Golf simulator enclosures for UK home bays",
    short="Enclosures",
    crumbs=GOLF,
    type="article",
    description="What a golf simulator enclosure is, how it differs from a practice net, and the SimSpace frame size and Amazon UK price checked 24 Nov 2026.",
    itemlist=[
        ("SimSpace golf simulator enclosure", "/golf/golf-simulator-enclosures/#simspace-enclosure"),
        ("SimSpace Deluxe impact screen", "/golf/golf-simulator-impact-screens/#simspace-impact-screen"),
        ("GoSports golf simulator impact screen", "/golf/golf-simulator-impact-screens/#gosports-impact-screen"),
    ],
    faq=[
        ("How much space should you leave behind an enclosure?", "Leave the clearance the screen, net or enclosure maker states. Official SimSpace care guidance, already cited on this site, is to install a SimSpace screen 12 to 16 inches from any wall, to prevent damage. That official figure is for SimSpace screens. If the maker of the screen or net you actually use publishes a different clearance, follow that."),
        ("Do enclosure frames need padding?", "Garmin's launch monitor manuals ask for padding on enclosure frames to reduce ricochet if a mishit strikes the tube rather than the screen or side netting."),
        ("What size is the SimSpace enclosure on Amazon UK?", "The Amazon UK listing checked on [[checked]] gives a frame size of 118.11 x 98.43 inches, which is about 3.00 m x 2.50 m, at £1,349.00. Confirm the current listing and which dimension is width, depth or height before you order."),
    ],
    related=[
        ("/golf/golf-simulator-impact-screens/", "Impact screens", "Screen sizes and how they sit in a frame."),
        ("/golf/simulators/", "Home simulator bay parts", "How an enclosure sits with the monitor, mat and projector."),
        ("/golf/garage-golf-simulator/", "Garage golf simulator guide", "Checking frame height against door tracks."),
    ],
    body='''<p class="lede">A practice net stops the ball. An enclosure is a framed bay that holds an impact screen, adds side (and often roof) netting for mishits, and gives you a surface for a projector.</p>
<h2>Enclosure vs practice net</h2>
<div class="tbl"><table>
<thead><tr><th>Set-up</th><th>What it does</th><th>Typical next step</th></tr></thead>
<tbody>
<tr><td>Practice net or cage</td><td>Stops the ball for range practice with a launch monitor and phone or tablet</td><td>[[link:/golf/golf-nets-for-the-garden/|Garden nets]] and [[link:/golf/nets-and-mats/|nets and mats]]</td></tr>
<tr><td>Enclosure with impact screen</td><td>Catches mishits at the sides and holds a screen for projected courses</td><td>Add a [[link:/golf/golf-simulator-projectors/|short-throw projector]] and [[link:/golf/golf-simulator-software/|simulator software]]</td></tr>
</tbody>
</table></div>
<p>You can start with a net and add an enclosure later. If you plan a projected bay from the start, measure width and height against the frame, not only against the room walls.</p>
<h2>Checked enclosure on Amazon UK</h2>
<p>The SimSpace listing checked on [[checked]] gives a frame size of 118.11 x 98.43 inches (about 3.00 m x 2.50 m) and an item weight of 15 kg. It describes a click-lock tube frame that the listing says needs no screws or tools. We have not assembled it. Check which figure is width, depth and height on the current listing, and compare those with your room and the lowest overhead obstruction in the [[link:/golf/golf-simulator-ceiling-height/|ceiling height guide]].</p>
[[p:simspace-enclosure]]
<h2>Fit and safety checks</h2>
<ul>
<li>Leave the clearance the screen, net or enclosure maker states. Official SimSpace care guidance, already cited on this site, is 12 to 16 inches from any wall for a SimSpace screen. Follow the maker you actually use if they publish a different figure.</li>
<li>Garmin's manuals ask for a net or screen high and wide enough for high or wayward shots, and for padding on enclosure frames to reduce ricochet.</li>
<li>If left- and right-handed golfers share the bay, SkyTrak suggests adding 1 to 2 ft of width, and a beside-the-ball camera unit will need moving to the other side of the mat.</li>
<li>Keep cars, windows and anything fragile outside the hitting area.</li>
</ul>
<p>Screens that fit a frame are covered in the [[link:/golf/golf-simulator-impact-screens/|impact screen guide]]. For a worked garage sequence, see [[link:/golf/garage-golf-simulator/|setting up a golf simulator in a UK garage]].</p>
''' + SRC_GOLF)

SCREENS_PAGE = dict(
    path="/golf/golf-simulator-impact-screens/",
    direct_answer=("What impact screen sizes were listed on Amazon UK?", "Two replacement or bay screens were listed when we checked on [[checked]]: the SimSpace Deluxe screen at 2.4 x 2.5 m (£67.99, 2.73 kg, 20 bungee cords in the listing) and the GoSports screen with listed dimensions of 2.9 x 2.29 m / 108 x 82.5 in (£117.88). Leave the maker's buffer behind the fabric and pair the width with a short-throw projector throw ratio."),
    title="Golf simulator impact screens: sizes and set-up",
    short="Impact screens",
    crumbs=GOLF,
    type="article",
    description="Golf simulator impact screen sizes on Amazon UK, how much space to leave behind the fabric, and how screen width affects short-throw projector distance.",
    itemlist=[
        ("SimSpace Deluxe impact screen 2.4 x 2.5 m", "/golf/golf-simulator-impact-screens/#simspace-impact-screen"),
        ("GoSports golf simulator impact screen", "/golf/golf-simulator-impact-screens/#gosports-impact-screen"),
    ],
    faq=[
        ("How far should an impact screen sit from the wall?", "Leave the clearance the screen, net or enclosure maker states. Official SimSpace care guidance, already cited on this site, is to install a SimSpace screen 12 to 16 inches from any wall, to prevent damage. That official figure is for SimSpace screens. If the maker of the screen or net you actually use publishes a different clearance, follow that."),
        ("How does screen width change projector placement?", "Multiply image width by the projector's throw ratio. For a 2.4 m wide 16:9 image, BenQ TH671ST and AH700ST (0.69–0.83) sit about 1.66 to 1.99 m away; the Optoma GT1080HDR (0.49:1) sits around 1.18 m away."),
    ],
    related=[
        ("/golf/golf-simulator-projectors/", "Short-throw projectors", "Throw ratios, lumens and Amazon UK models."),
        ("/golf/golf-simulator-enclosures/", "Enclosures", "Frames that hold the screen and side netting."),
        ("/golf/simulators/", "Home simulator bay parts", "How the screen fits with the monitor and mat."),
    ],
    body='''<p class="lede">An impact screen stops the ball and acts as the picture surface for a projector. Size, how it attaches to the frame, and how much free space sits behind it all need checking before you drill or order a projector.</p>
<h2>Checked screens on Amazon UK</h2>
<div class="tbl"><table>
<thead><tr><th>Screen</th><th>Listed size</th><th>Listing notes</th><th>Price checked</th></tr></thead>
<tbody>
<tr><td>[[buy:simspace-impact-screen|SimSpace Deluxe impact screen]]</td><td>2.4 x 2.5 m</td><td>Listing includes 20 bungee cords; says the driving net is not included; item weight 2.73 kg</td><td>[[price:simspace-impact-screen]]</td></tr>
<tr><td>[[buy:gosports-impact-screen|GoSports golf simulator impact screen]]</td><td>Listing facts: 2.9 m wide x 2.29 m high (108 x 82.5 in); title also mentions 6.5 x 7 ft or 9 x 7 ft options</td><td>Listing says it is sized to fit a GoSports 10 x 7 ft ELITE net; item weight 9.9 lb</td><td>[[price:gosports-impact-screen]]</td></tr>
</tbody>
</table></div>
<p class="small">Sizes and option names are taken from the Amazon UK listings checked on [[checked]]. Confirm the exact size you are ordering on the current page, because some listings offer more than one width.</p>
[[p:simspace-impact-screen]][[p:gosports-impact-screen]]
<h2>Set-up points from makers' guidance</h2>
<ul>
<li>Leave the clearance the screen, net or enclosure maker states. Official SimSpace care guidance, already cited on this site, is 12 to 16 inches from any wall for a SimSpace screen. Follow the maker you actually use if they publish a different figure.</li>
<li>Pair screen width with a [[link:/golf/golf-simulator-projectors/|short-throw projector]]. Distance is roughly image width multiplied by throw ratio.</li>
<li>Garmin's manuals ask for a screen or net high and wide enough for high or wayward shots, and for padded frames around it.</li>
<li>A practice net is a different product: it may not be a projection surface. See [[link:/golf/golf-simulator-enclosures/|enclosures]] if you are moving from a net to a projected bay.</li>
</ul>
''' + SRC_GOLF)

BUDGET_PAGE = dict(
    path="/golf/budget-golf-simulator-builds/",
    js=True,
    direct_answer=("What did example UK home golf set-ups add up to on 24 Nov 2026?", "Summed from Amazon UK prices checked on [[checked]]: a garden net, strike mat and Shot Scope LM1 came to £245.54; a pop-up net, mid-size mat and Garmin R10 came to £540.93; a 3 m cage, stance mat and Rapsodo MLM2PRO came to £773.98; a SimSpace enclosure, GoSports screen, BenQ TH671ST, stance mat and Garmin R10 came to £2,757.86. These are dated baskets, not live quotes, and they exclude software subscriptions and delivery."),
    title="Budget golf simulator builds by UK price band",
    short="Budget builds",
    crumbs=GOLF,
    type="article",
    description="Example UK home golf simulator baskets by price band, summed from Amazon UK prices checked 24 Nov 2026, from a garden net to a full garage bay.",
    faq=[
        ("Are the basket totals live prices?", "No. Every line uses the Amazon UK price we recorded on [[checked]]. Add the current Amazon prices before you buy, and allow for delivery and any software subscription."),
        ("Do these baskets include simulator software?", "No. Hardware only. Shot Scope LM1 includes a free mobile app for shot data. Garmin virtual rounds and some other makers' course play need a paid membership. See the [[link:/golf/golf-simulator-software/|software guide]]."),
        ("Can I swap parts between baskets?", "Yes. These are example combinations from the products we have already checked, not fixed kits. Check room depth and ceiling height before you swap a behind-the-ball radar unit into a short room."),
    ],
    related=[
        ("/golf/launch-monitors-under-1000/", "Launch monitors under £1,000", "The monitors used in the lower baskets."),
        ("/golf/golf-simulator-software/", "Software and subscriptions", "Ongoing fees that are not in the basket totals."),
        ("/golf/room-size-guide/", "Room size guide", "Check height, width and depth before you order."),
    ],
    body='''<p class="lede">These are example baskets built from Amazon UK items we have already listed, added up at the prices checked on [[checked]]. They are planning snapshots, not live quotes and not kits we have built or tested. Check the current Amazon price, delivery, and any software fee before you order.</p>
<div class="callout">Totals below are hardware only. They do not include subscription or third-party simulator licences, a computer or tablet you may already own, or delivery.</div>
<div class="room-tool" id="budget-calculator" data-budget-cats="launch-monitor,net,mat,enclosure,screen,projector">
<h2>Add up a hardware basket from the checked prices</h2>
<p class="small">Tick any combination of the Amazon UK items already listed on this site. The total uses the prices recorded on [[checked]]. It is a planning snapshot, not a live quote, and it excludes software, delivery and a computer or tablet. Nothing is sent off this page.</p>
<div id="budget-groups"></div>
<p class="budget-total" id="budget-total" role="status" aria-live="polite">Enable JavaScript to add items up, or use the example baskets below.</p>
<script type="application/json" id="budget-data">[[BUDGET_JSON]]</script>
</div>
<h2>Example baskets (prices checked [[checked]])</h2>
<div class="tbl"><table>
<thead><tr><th>Band (snapshot total)</th><th>Example parts</th><th>What it is for</th><th>Sum</th></tr></thead>
<tbody>
<tr><td>Garden net and entry monitor</td><td>[[buy:amazon-basics-golf-net|Amazon Basics net]] ([[price:amazon-basics-golf-net]]) + [[buy:spurk-winter-strike-mat|Spurk strike mat]] ([[price:spurk-winter-strike-mat]]) + [[buy:shot-scope-lm1|Shot Scope LM1]] ([[price:shot-scope-lm1]])</td><td>Outdoor or casual range practice with a free mobile app and no course-sim subscription on the Shot Scope terms we recorded</td><td>£245.54</td></tr>
<tr><td>Pop-up net and Garmin R10</td><td>[[buy:forza-7ft-net|FORZA 7 ft net]] ([[price:forza-7ft-net]]) + [[buy:costway-hitting-mat|COSTWAY mat]] ([[price:costway-hitting-mat]]) + [[buy:garmin-approach-r10|Garmin Approach R10]] ([[price:garmin-approach-r10]])</td><td>Portable net practice; Garmin virtual rounds need a Garmin Golf membership</td><td>£540.93</td></tr>
<tr><td>3 m cage and Rapsodo MLM2PRO</td><td>[[buy:hillman-pgm-3m-cage|Hillman PGM 3 m cage]] ([[price:hillman-pgm-3m-cage]]) + [[buy:giraffyco-hitting-mat|GIRAFFYCO mat]] ([[price:giraffyco-hitting-mat]]) + [[buy:rapsodo-mlm2pro|Rapsodo MLM2PRO]] ([[price:rapsodo-mlm2pro]])</td><td>Larger net and a stance mat; Rapsodo membership is required for full simulation tiers</td><td>£773.98</td></tr>
<tr><td>Camera monitor and SimSpace net</td><td>[[buy:square-golf-indoor|Square Golf indoor]] ([[price:square-golf-indoor]]) + [[buy:simspace-deluxe-net|SimSpace Deluxe net]] ([[price:simspace-deluxe-net]]) + [[buy:giraffyco-hitting-mat|GIRAFFYCO mat]] ([[price:giraffyco-hitting-mat]])</td><td>Beside-the-ball camera unit with a larger framed net; check the maker's set-up guide for placement</td><td>£981.98</td></tr>
<tr><td>SkyTrak ST MAX and framed net</td><td>[[buy:skytrak-st-max|SkyTrak ST MAX]] ([[price:skytrak-st-max]]) + [[buy:simspace-deluxe-net|SimSpace Deluxe net]] ([[price:simspace-deluxe-net]]) + [[buy:giraffyco-hitting-mat|GIRAFFYCO mat]] ([[price:giraffyco-hitting-mat]])</td><td>Beside-the-ball camera unit; the Amazon listing included 1 year of software when we checked</td><td>£2,031.98</td></tr>
<tr><td>Garage bay with R10 and lamp projector</td><td>[[buy:simspace-enclosure|SimSpace enclosure]] ([[price:simspace-enclosure]]) + [[buy:gosports-impact-screen|GoSports screen]] ([[price:gosports-impact-screen]]) + [[buy:benq-th671st|BenQ TH671ST]] ([[price:benq-th671st]]) + [[buy:giraffyco-hitting-mat|GIRAFFYCO mat]] ([[price:giraffyco-hitting-mat]]) + [[buy:garmin-approach-r10|Garmin R10]] ([[price:garmin-approach-r10]])</td><td>Projected bay; needs enough depth for a radar unit (Garmin: 1.8 to 2.4 m behind the tee plus 2.4 m ball-to-net)</td><td>£2,757.86</td></tr>
<tr><td>Garage bay with SkyTrak ST MAX</td><td>Same enclosure, screen, TH671ST and mat, plus [[buy:skytrak-st-max|SkyTrak ST MAX]] ([[price:skytrak-st-max]])</td><td>Same bay with a beside-the-ball camera unit, which can suit a shorter garage</td><td>£4,027.86</td></tr>
</tbody>
</table></div>
<p class="small">Arithmetic uses the checked unit prices only. A different screen, projector or mat will change the total. The BenQ AH700ST laser projector was [[price:benq-ah700st]] when checked, £1,010.01 above the TH671ST, which would raise the two garage-bay totals by that amount.</p>
<h2>What to check before you copy a basket</h2>
<ul>
<li>[[link:/golf/golf-simulator-ceiling-height/|Ceiling height]] from the top of the mat to the lowest track or beam.</li>
<li>Room depth: behind-the-ball radar units typically need official depth such as Rapsodo's little more than 15 ft (about 4.57 m+) total, FAQ fetched 30 Nov 2026; camera units save the space behind the golfer. See [[link:/compare/radar-vs-camera-launch-monitors/|radar vs camera]].</li>
<li>Software terms on the [[link:/golf/golf-simulator-software/|software and subscriptions]] page.</li>
<li>The current Amazon price and seller, not only the [[checked]] snapshot.</li>
</ul>
''' + SRC_GOLF)

R10_VS_MLM_PAGE = dict(
    path="/golf/garmin-r10-vs-rapsodo-mlm2pro/",
    direct_answer=("How do the Garmin Approach R10 and Rapsodo MLM2PRO compare?", "Both are behind-the-ball radar units listed under £400 on Amazon UK on [[checked]] (R10 £429.00, MLM2PRO £399.00). Garmin places the R10 1.8 to 2.4 m behind the tee, with the ball at least 2.4 m from the net. The official Rapsodo golf FAQ, fetched 30 Nov 2026, places the MLM2PRO 7.5 ft behind the ball, with at least 8 ft to the net, a little more than 15 ft of total indoor depth. Garmin virtual rounds need a Garmin Golf membership; Rapsodo membership is required for full simulation and replay tiers."),
    title="Garmin Approach R10 vs Rapsodo MLM2PRO",
    short="R10 vs MLM2PRO",
    crumbs=GOLF,
    type="article",
    description="Garmin Approach R10 and Rapsodo MLM2PRO compared from makers' manuals and Amazon UK prices checked 24 Nov 2026: placement, room depth and software terms.",
    faq=[
        ("Which of the two needs more room depth?", "The official Rapsodo golf FAQ, fetched 30 Nov 2026, cites a little more than 15 ft (about 4.57 m) total indoor depth for the MLM2PRO, including 7.5 ft behind the ball and at least 8 ft to the net. Garmin places the R10 1.8 to 2.4 m behind the tee and wants at least 2.4 m of ball flight to the net, which also points to a deeper room than a beside-the-ball camera unit."),
        ("Do both need a subscription for course play?", "Yes, for full simulation features as published when we checked. Garmin's listings say virtual rounds need an active Garmin Golf membership. Rapsodo's FAQ says membership is required for full simulation and replay tiers. Neither is a free-app device in the way Shot Scope describes the LM1."),
    ],
    related=[
        ("/golf/shot-scope-lm1-vs-garmin-r10/", "Shot Scope LM1 vs Garmin R10", "The two lowest-priced behind-the-ball units compared."),
        ("/golf/launch-monitors-under-1000/", "Launch monitors under £1,000", "Includes Shot Scope LM1 and Square Golf indoor as well."),
        ("/golf/garmin-r50-vs-skytrak-st-max/", "Garmin R50 vs SkyTrak ST MAX", "Two beside-the-ball camera units compared."),
        ("/compare/launch-monitor-subscriptions/", "Subscriptions compared", "Software terms across eight brands."),
    ],
    body='''<p class="lede">The Garmin Approach R10 and Rapsodo MLM2PRO are the two behind-the-ball units that sat closest together on price when we checked Amazon UK on [[checked]]. This comparison uses each maker's published placement figures and the software terms already recorded on this site. We have not tested either unit.</p>
<h2>Side by side (makers' figures and checked prices)</h2>
<div class="tbl"><table>
<thead><tr><th>Factor</th><th>Garmin Approach R10</th><th>Rapsodo MLM2PRO</th></tr></thead>
<tbody>
<tr><td>Amazon UK price ([[checked]])</td><td>[[price:garmin-approach-r10]]</td><td>[[price:rapsodo-mlm2pro]]</td></tr>
<tr><td>Where it sits</td><td>Behind the ball (radar)</td><td>Behind the ball (Rapsodo describes dual optical cameras plus radar)</td></tr>
<tr><td>Placement (maker)</td><td>1.8 to 2.4 m (6 to 8 ft) behind the tee</td><td>7.5 ft behind the ball (official FAQ, 30 Nov 2026)</td></tr>
<tr><td>Ball flight / total depth (maker)</td><td>Ball at least 2.4 m from the net</td><td>At least 8 ft to the net; a little more than 15 ft total (official FAQ, 30 Nov 2026)</td></tr>
<tr><td>Listed size and weight</td><td>8.9 x 7.1 x 2.5 cm; 340 g; up to 10 hours battery (listing)</td><td>Product dimensions 14 x 24 x 10 cm; 453.59 g (listing)</td></tr>
<tr><td>Software terms (as recorded)</td><td>Shot metrics and practice range; Garmin Golf membership required for virtual rounds</td><td>Core session data; Rapsodo membership for full simulation and replay tiers</td></tr>
<tr><td>Indoor spin note</td><td>Garmin and Titleist describe Titleist RCT balls for indoor use with the Approach R10; see the golf balls guide</td><td>Official MLM2PRO FAQ: any golf ball for speed, launch and carry; a Titleist or Callaway RPT ball is required to show spin numbers (RPT is not RCT)</td></tr>
<tr><td>Other listing notes</td><td>Amazon UK listing says this is an international product sold from abroad, which may differ from a UK version</td><td>Listing describes it as a mobile launch monitor plus golf simulator</td></tr>
</tbody>
</table></div>
<h2>Amazon UK product details</h2>
[[p:garmin-approach-r10]][[p:rapsodo-mlm2pro]]
<h2>How to choose between them on paper</h2>
<ul>
<li>Room depth comes first. If you cannot spare a little more than 15 ft (official Rapsodo FAQ, 30 Nov 2026), look at a beside-the-ball camera unit instead (see [[link:/compare/radar-vs-camera-launch-monitors/|radar vs camera]]).</li>
<li>Software: both use a paid membership for full course simulation on the terms we recorded. If you want a free app and on-unit screen only, see the [[buy:shot-scope-lm1|Shot Scope LM1]] ([[price:shot-scope-lm1]]).</li>
<li>Seller and returns: read the current Amazon listing, including the R10 international-product note.</li>
</ul>
''' + SRC_GOLF)

SOFTWARE_PAGE = dict(
    path="/golf/golf-simulator-software/",
    direct_answer=("Which golf launch monitors need a paid software subscription?", "Shot Scope LM1 includes its mobile app with no subscription (shot data, not course simulation). FlightScope Mevo+ bundles E6 courses and can link to GSPro without a FlightScope fee (a GSPro licence is separate). Foresight GC3 keeps ball and club data on the free Foresight+ tier, on official Foresight help updated 22 Oct 2026; courses and third-party software need a paid tier unless the account holds an eligible FSX licence. Garmin, Rapsodo, SkyTrak (after the included first year on the listing we checked), Uneekor and Bushnell Launch Pro require a paid membership for full course play or some third-party links."),
    title="Golf simulator software and subscriptions (UK)",
    short="Simulator software",
    crumbs=GOLF,
    type="article",
    description="How golf simulator software works in a UK home bay, which launch monitor brands include a free app, and which require a paid membership for course play.",
    faq=[
        ("Is GSPro included with a launch monitor?", "No. GSPro is a separate third-party licence. FlightScope Mevo+ can connect to it without a FlightScope hardware fee. Uneekor EYE MINI / LITE and Bushnell Launch Pro require an active paid software tier from the hardware maker as well as a GSPro licence."),
        ("Can I run simulator software without a gaming PC?", "Sometimes. Shot Scope LM1 has a 3.5 inch screen and a mobile app. Garmin Approach R50 has a built-in 10 inch touchscreen. Garmin R10, Rapsodo MLM2PRO and some Uneekor models support a phone or tablet app. Uneekor EYE MINI LITE requires a wired Windows PC."),
        ("Are annual subscription prices listed here?", "Dated official figures we have recorded, including GSPro at $250 a year and SkyTrak membership plans, both read on 30 Nov 2026, are on the [[link:/compare/golf-simulator-software-compatibility/|software compatibility]] page, the [[link:/golf/gspro/|GSPro hub]] and [[link:/golf/golf-simulator-running-costs/|running costs]]. Makers change fees, so check the current official page before you buy the hardware."),
    ],
    related=[
        ("/compare/golf-simulator-software-compatibility/", "Software compatibility", "Official GSPro, E6 CONNECT, Awesome Golf and TGC 2019 lists."),
        ("/golf/gspro/", "GSPro", "Official support and the $250 a year price, read 30 Nov 2026."),
        ("/compare/launch-monitor-subscriptions/", "Subscriptions by brand", "The full eight-brand terms table."),
        ("/golf/golf-simulator-running-costs/", "Running costs", "Dated official membership and credit prices."),
        ("/golf/launch-monitor-vs-simulator/", "Launch monitor vs simulator", "What a monitor includes versus a full bay."),
    ],
    body='''<p class="lede">A launch monitor records the shot. Simulator software turns those numbers into a range session or a virtual course on a phone, a built-in screen, or a projector. Some of that software is included; some is gated behind a membership; some is a third-party licence you buy separately.</p>
<div class="callout">Dated official prices we have recorded, including GSPro at $250 a year and SkyTrak membership figures, both read on 30 Nov 2026, are on the [[link:/compare/golf-simulator-software-compatibility/|software compatibility]] page and the software hubs. Makers change fees, so confirm the current figure on the official page before you order hardware. Hardware prices below were checked on [[checked]].</div>
<h2>Three kinds of software</h2>
<ol>
<li><strong>The maker's practice app or on-unit display</strong> — shot numbers, sometimes a range view, sometimes club-by-club history.</li>
<li><strong>The maker's course or simulation membership</strong> — virtual rounds, extra replay tools, or the link that opens a third-party simulator.</li>
<li><strong>Third-party simulators</strong> — programs such as [[link:/golf/gspro/|GSPro]], [[link:/golf/e6-connect/|E6 CONNECT]], [[link:/golf/awesome-golf/|Awesome Golf]] or [[link:/golf/tgc-2019/|TGC 2019]], sold separately, and only usable if the launch monitor (and any required membership) actually supports them. Official lists are on [[link:/compare/golf-simulator-software-compatibility/|software compatibility]].</li>
</ol>
<h2>What each brand includes or gates</h2>
<p>This table restates terms already collected for the [[link:/compare/launch-monitor-subscriptions/|subscriptions comparison]], with sources at the foot of that page and this one.</p>
<div class="tbl"><table>
<thead><tr><th>Brand and model</th><th>Included for practice or data</th><th>Gated or separate</th></tr></thead>
<tbody>
<tr><td>Shot Scope LM1 ([[price:shot-scope-lm1]])</td><td>On-unit 3.5 inch screen and free Shot Scope mobile app</td><td>No Shot Scope subscription; this is range and net data, not course simulation</td></tr>
<tr><td>FlightScope Mevo+ (£1,759 UK retail, not an Amazon UK card on this site)</td><td>FS Golf app and bundled E6 courses; direct GSPro link</td><td>No FlightScope hardware subscription; a GSPro licence is still separate</td></tr>
<tr><td>Foresight GC3 (£7,500 UK retail, not an Amazon UK card on this site)</td><td>Ball and club data on the free Foresight+ tier</td><td>Silver $199 or Gold $599 a year in US dollars for more, on official Foresight help updated 22 Oct 2026; an eligible FSX licence includes Silver and Course Pass</td></tr>
<tr><td>Garmin R10 / R50 ([[price:garmin-approach-r10]] / [[price:garmin-approach-r50]])</td><td>Shot metrics and practice range (R50 also has a built-in 10 inch touchscreen)</td><td>Garmin Golf membership required for virtual rounds</td></tr>
<tr><td>Rapsodo MLM2PRO ([[price:rapsodo-mlm2pro]])</td><td>Core launch monitor session data</td><td>Rapsodo membership for full simulation and replay tiers</td></tr>
<tr><td>SkyTrak ST MAX ([[price:skytrak-st-max]])</td><td>Amazon UK listing checked on [[checked]] included 1 year of software</td><td>Annual renewal after year 1 for sim packages, on the listing terms we recorded</td></tr>
<tr><td>Uneekor EYE MINI / LITE (£1,699–£2,999 UK)</td><td>Player Package (range and core data)</td><td>Paid Uneekor tier for third-party sim (including GSPro) and AI Trainer; EYE MINI LITE needs a wired Windows PC</td></tr>
<tr><td>Bushnell Launch Pro (£2,490 Europe)</td><td>Ball data plus a 30-day trial</td><td>Foresight+ Silver or Gold membership for club data and simulation; UK buyers should check UK or EU sourcing (Bushnell notes US-spec units need a US internet connection every 45 days)</td></tr>
</tbody>
</table></div>
<h2>Planning a bay around software</h2>
<ul>
<li>If you only want numbers into a net, a free-app unit such as the Shot Scope LM1 may be enough. See [[link:/golf/budget-golf-simulator-builds/|budget builds]].</li>
<li>If you want projected courses, budget for the membership or third-party licence as well as the [[link:/golf/golf-simulator-projectors/|projector]] and [[link:/golf/golf-simulator-impact-screens/|screen]].</li>
<li>Check whether you need a Windows gaming PC, or whether a phone, tablet or built-in screen will run the features you care about.</li>
</ul>
''' + SRC_SOFT)

MATS_PAGE = dict(
    path="/golf/golf-hitting-mats/",
    direct_answer=("What hitting mat sizes were listed on Amazon UK?", "Three mats were checked on [[checked]]: the Spurk Winter Strike Mat, a compact 300 x 110 mm strike strip (£26.80); the COSTWAY mat, listed at 5 x 3 ft / 5 x 4 ft options with one listed size of 152 x 92 cm (£52.44); and the GIRAFFYCO stance mat at 1.5 x 1.2 m and 31 mm thick (£122.99). Garmin's R10 manual says a radar unit behind a mat should sit with its bottom edge above the mat surface."),
    title="Golf hitting mats for home practice (UK)",
    short="Hitting mats",
    crumbs=GOLF,
    type="article",
    description="Golf hitting mats on Amazon UK compared by listed size and thickness, including stance mats and strike strips, with prices checked 24 Nov 2026.",
    itemlist=[
        ("Spurk Winter Strike Mat", "/golf/golf-hitting-mats/#spurk-winter-strike-mat"),
        ("COSTWAY golf hitting mat", "/golf/golf-hitting-mats/#costway-hitting-mat"),
        ("GIRAFFYCO 1.5 x 1.2 m hitting mat", "/golf/golf-hitting-mats/#giraffyco-hitting-mat"),
    ],
    faq=[
        ("Do you need a full stance mat or only a strike strip?", "A strike strip such as the Spurk mat (300 x 110 mm) protects a small patch of lawn or floor at the ball. A stance mat such as the GIRAFFYCO 1.5 x 1.2 m mat is large enough to stand and hit on the same surface. Which you need depends on whether you already have a level, stable stance area."),
        ("Where should a radar launch monitor sit relative to the mat?", "Garmin's Approach R10 manual notes that the bottom edge of the launch monitor should sit above the top surface of the hitting mat."),
        ("Does mat thickness change ceiling clearance?", "Yes, a little. Measure ceiling height from the top of the mat. The GIRAFFYCO listing gives a total thickness of 31 mm (16 mm turf plus a 15 mm EVA base)."),
    ],
    related=[
        ("/golf/nets-and-mats/", "Nets and mats hub", "Practice nets and cages as well as mats."),
        ("/golf/golf-simulator-ceiling-height/", "Ceiling height guide", "Why you measure from the top of the mat."),
        ("/compare/nets-and-mats-brands/", "Net and mat brands compared", "Side-by-side sizes and checked prices."),
        ("/golf/golf-mats-compared/", "Hitting mats compared", "The same three mats in one dated table."),
    ],
    body='''<p class="lede">A hitting mat protects the floor or lawn and gives a level surface for a launch monitor. The listings we checked on [[checked]] split into a small strike strip and larger mats you can stand on.</p>
<h2>Checked mats compared</h2>
<div class="tbl"><table>
<thead><tr><th>Mat</th><th>Listed size</th><th>Listed thickness / notes</th><th>Price checked</th></tr></thead>
<tbody>
<tr><td>[[buy:spurk-winter-strike-mat|Spurk Winter Strike Mat]]</td><td>300 mm x 110 mm</td><td>Compact fairway or winter strike strip; not a full stance mat</td><td>[[price:spurk-winter-strike-mat]]</td></tr>
<tr><td>[[buy:costway-hitting-mat|COSTWAY golf hitting mat]]</td><td>Title lists 5 x 3 ft / 5 x 4 ft options; one listed size is 152 x 92 cm</td><td>Listing describes a layered turf mat with rubber tees and alignment sticks in the pack</td><td>[[price:costway-hitting-mat]]</td></tr>
<tr><td>[[buy:giraffyco-hitting-mat|GIRAFFYCO 1.5 x 1.2 m mat]]</td><td>150 x 120 cm</td><td>31 mm total (16 mm short turf plus 15 mm EVA base), large enough to stand and hit on the same mat</td><td>[[price:giraffyco-hitting-mat]]</td></tr>
</tbody>
</table></div>
<p class="small">Where a listing offers more than one size, confirm the option on the current Amazon page. Prices were checked on [[checked]] and change often.</p>
[[p:spurk-winter-strike-mat]][[p:costway-hitting-mat]][[p:giraffyco-hitting-mat]]
<h2>Using a mat with a launch monitor or bay</h2>
<ul>
<li>If you use a radar unit behind the ball, Garmin's R10 manual says the bottom edge of the monitor should sit above the mat.</li>
<li>Measure [[link:/golf/golf-simulator-ceiling-height/|ceiling height]] from the top of the mat, not from the bare floor.</li>
<li>Pair the mat with a [[link:/golf/golf-nets-for-the-garden/|garden net]] or an [[link:/golf/golf-simulator-enclosures/|enclosure]] so the ball has a defined stopping point.</li>
</ul>
''' + SRC_GOLF)

PEDALS_PAGE = dict(
    path="/racing/pedals/",
    direct_answer=("Which sim racing pedals were listed on Amazon UK?", "Two standalone pedal sets were checked on [[checked]]: Fanatec CSL Elite Pedals V2 at £214.99 and Logitech G PRO Racing Pedals at £269.99. Pedals are also bundled with the Logitech G923 (£199.99), Thrustmaster T300 RS GT (£296.99), MOZA R5 bundle (£389.00) and Fanatec Gran Turismo DD Pro (£504.95). Confirm console or PC support on the current listing."),
    title="Sim racing pedals on Amazon UK",
    short="Pedals",
    crumbs=RACE,
    type="article",
    description="Standalone and bundled sim racing pedals on Amazon UK, including Fanatec CSL Elite Pedals V2 and Logitech G PRO, with prices checked 24 Nov 2026.",
    itemlist=[
        ("Fanatec CSL Elite Pedals V2", "/racing/pedals/#fanatec-csl-elite-pedals-v2"),
        ("Logitech G PRO Racing Pedals", "/racing/pedals/#logitech-g-pro-pedals"),
        ("Logitech G923 wheel and pedals", "/racing/direct-drive-wheels/#logitech-g923"),
        ("MOZA R5 direct drive bundle", "/racing/direct-drive-wheels/#moza-r5-bundle"),
    ],
    faq=[
        ("Do I need to buy pedals separately?", "Not always. The Logitech G923, Thrustmaster T300 RS GT, MOZA R5 bundle and Fanatec Gran Turismo DD Pro listings we checked include pedals with the wheel or base. Standalone sets such as Fanatec CSL Elite Pedals V2 and Logitech G PRO Racing Pedals are for upgrades or PC bases sold without a pedal set."),
        ("Can I mix pedal brands with a wheel base?", "On PC, USB pedal sets can often be mixed across brands, but you should confirm the current maker guidance. On PlayStation, licensing usually sits in the wheel base, so check that the pedals and base are supported together."),
    ],
    related=[
        ("/racing/direct-drive-wheels/", "Wheels and wheel bases", "Geared, belt and direct drive units, some sold with pedals."),
        ("/racing/budget-sim-racing-rigs/", "Budget sim racing baskets", "Example totals that include bundled or separate pedals."),
        ("/compare/sim-racing-brands/", "Sim racing brands compared", "Platform and price-band table."),
        ("/racing/load-cell-vs-potentiometer-pedals/", "Load-cell pedals explained", "Official Fanatec and Logitech force figures for these two sets."),
        ("/racing/planning-a-sim-racing-setup/", "Planning order", "Platform and wheel before you choose standalone pedals."),
    ],
    body='''<p class="lede">Pedals are either bundled with a wheel base or sold as a standalone set. The notes below come from Amazon UK listings checked on [[checked]] and from the brand comparison already on this site. We have not tested the pedals.</p>
<h2>Standalone pedal sets</h2>
<div class="tbl"><table>
<thead><tr><th>Set</th><th>How it was listed</th><th>Price checked</th></tr></thead>
<tbody>
<tr><td>[[buy:fanatec-csl-elite-pedals-v2|Fanatec CSL Elite Pedals V2]]</td><td>Standalone Fanatec pedal set (the brand comparison on this site groups Fanatec pedals as load-cell). Confirm PC or console support on the current listing.</td><td>[[price:fanatec-csl-elite-pedals-v2]]</td></tr>
<tr><td>[[buy:logitech-g-pro-pedals|Logitech G PRO Racing Pedals]]</td><td>Standalone Logitech pedal set. Confirm platform support on the current listing.</td><td>[[price:logitech-g-pro-pedals]]</td></tr>
</tbody>
</table></div>
[[p:fanatec-csl-elite-pedals-v2]][[p:logitech-g-pro-pedals]]
<h2>Bundles that already include pedals</h2>
<div class="tbl"><table>
<thead><tr><th>Bundle</th><th>Platforms in the listing title</th><th>Price checked</th></tr></thead>
<tbody>
<tr><td>[[buy:logitech-g923|Logitech G923 wheel and pedals]]</td><td>PS5 / PC</td><td>[[price:logitech-g923]]</td></tr>
<tr><td>[[buy:thrustmaster-t300-rs-gt|Thrustmaster T300 RS GT]]</td><td>PS5, PS4, PC (wheel and 3-pedal set)</td><td>[[price:thrustmaster-t300-rs-gt]]</td></tr>
<tr><td>[[buy:moza-r5-bundle|MOZA R5 direct drive bundle]]</td><td>See the Amazon UK listing</td><td>[[price:moza-r5-bundle]]</td></tr>
<tr><td>[[buy:fanatec-gt-dd-pro|Fanatec Gran Turismo DD Pro]]</td><td>PC, PS5, PS4</td><td>[[price:fanatec-gt-dd-pro]]</td></tr>
</tbody>
</table></div>
<p>Official Fanatec wording for the CSL Elite Pedals V2 is a load-cell brake with up to 90 kg measured foot force on the pedal plate and Hall-effect sensors on the throttle and clutch. Official Logitech wording for the G PRO Racing Pedals is a load-cell brake with force recognition up to 100 kg, and a G HUB default of 30 kg to reach full input. Those official figures, and a note about floor-mounted use, are on [[link:/racing/load-cell-vs-potentiometer-pedals/|load-cell pedals explained]]. We do not state a sensor type for bundled kits where we lack an official page to cite.</p>
<p>The Fanatec CSL DD wheel base ([[price:fanatec-csl-dd]]) is listed as PC and is sold as a base, so a separate pedal set is part of that path. See [[link:/racing/direct-drive-wheels/|wheels and bases]] and [[link:/racing/cockpits-and-rigs/|cockpits and rigs]] for mounts, and [[link:/racing/planning-a-sim-racing-setup/|planning a sim racing setup]] for the order of decisions.</p>
''' + SRC_RACE)

BUDGET_RACE_PAGE = dict(
    path="/racing/budget-sim-racing-rigs/",
    direct_answer=("What did example UK sim racing set-ups add up to on 24 Nov 2026?", "Summed from Amazon UK prices checked on [[checked]]: a Grefinity wheel stand and Logitech G923 came to £249.98; a Playseat Challenge ActiFit and G923 came to £341.54; a Next Level Racing GTLite Pro and MOZA R5 bundle came to £668.00; a GT Omega PRIME Lite frame, INERTIA seat, Fanatec CSL DD and CSL Elite Pedals V2 came to £1,069.78. These are dated hardware baskets, not live quotes, and they exclude a PC or console, games and delivery."),
    title="Budget sim racing rigs by UK price band",
    short="Budget racing rigs",
    crumbs=RACE,
    type="article",
    description="Example UK sim racing baskets by price band, summed from Amazon UK prices checked 24 Nov 2026, from a wheel stand to a profile cockpit.",
    faq=[
        ("Are the basket totals live prices?", "No. They use Amazon UK prices recorded on [[checked]]. Check the current listing, delivery, and whether you already own a PC, console or TV."),
        ("Do these baskets include a screen or a computer?", "No. Hardware for the wheel, pedals and mount only. You still need a PC or a supported console and a TV or monitor. On 30 Nov 2026 we fetched 27 inch monitors from £79.00, which would sit on top of these totals if you need to buy a screen."),
        ("Why is there no Logitech G PRO basket?", "The Amazon UK G PRO kit we fetched on 30 Nov 2026 was usually dispatched within 3 to 7 months, and official pages say pedals are sold separately. Until the lead time is usable, it is a poor example for a first-rig total."),
    ],
    related=[
        ("/racing/room-and-setup-guide/", "Room and set-up guide", "Footprints for stands and cockpits."),
        ("/racing/pedals/", "Pedals guide", "Bundled versus standalone pedal sets."),
        ("/compare/sim-racing-brands/", "Sim racing brands compared", "Platform notes for PS5 and PC."),
        ("/racing/monitors-triple-screens-vr/", "Monitors, triples and VR", "Display prices fetched 30 Nov 2026."),
        ("/racing/fanatec-csl-dd-vs-moza-r5-vs-logitech-g-pro/", "CSL DD vs R5 vs G PRO", "Official torque and what is in each box."),
    ],
    body='''<p class="lede">These example baskets use Amazon UK items already listed on this site, added up at the prices checked on [[checked]]. They are planning snapshots, not kits we have built or tested. Confirm platform support (PS5, PS4 or PC) on the current listing.</p>
<div class="callout">Totals are wheel, pedal and mount hardware only. They do not include a computer, console, game, TV or monitor, or delivery.</div>
<h2>Example baskets (prices checked [[checked]])</h2>
<div class="tbl"><table>
<thead><tr><th>Band (snapshot total)</th><th>Example parts</th><th>Floor space note (maker or listing)</th><th>Sum</th></tr></thead>
<tbody>
<tr><td>Desk or stand and geared wheel</td><td>[[buy:grefinity-wheel-stand|Grefinity stand]] ([[price:grefinity-wheel-stand]]) + [[buy:logitech-g923|Logitech G923]] ([[price:logitech-g923]])</td><td>Stand listed at 57.4 x 48 x 80 cm, 10.1 kg; you still need a chair or existing desk space</td><td>£249.98</td></tr>
<tr><td>Folding seat and geared wheel</td><td>[[buy:playseat-challenge|Playseat Challenge ActiFit]] ([[price:playseat-challenge]]) + [[buy:logitech-g923|Logitech G923]] ([[price:logitech-g923]])</td><td>Playseat FAQ: 136 x 54 x 96 cm, 9 kg, folds away</td><td>£341.54</td></tr>
<tr><td>Folding cockpit and entry direct drive</td><td>[[buy:nlr-gtlite-pro|Next Level Racing GTLite Pro]] ([[price:nlr-gtlite-pro]]) + [[buy:moza-r5-bundle|MOZA R5 bundle]] ([[price:moza-r5-bundle]])</td><td>GTLite Pro is a foldable cockpit; check current maker dimensions and direct-drive mounting guidance</td><td>£668.00</td></tr>
<tr><td>Folding seat and PlayStation direct drive</td><td>[[buy:playseat-challenge|Playseat Challenge ActiFit]] ([[price:playseat-challenge]]) + [[buy:fanatec-gt-dd-pro|Fanatec GT DD Pro]] ([[price:fanatec-gt-dd-pro]])</td><td>Same folding seat footprint; GT DD Pro listing covers PC, PS5 and PS4. Confirm the seat can take the base torque using the maker's guidance.</td><td>£646.50</td></tr>
<tr><td>Profile frame, seat, PC direct drive and separate pedals</td><td>[[buy:gt-omega-prime-lite|GT Omega PRIME Lite]] ([[price:gt-omega-prime-lite]]) + [[buy:gt-omega-inertia-seat|INERTIA seat]] ([[price:gt-omega-inertia-seat]]) + [[buy:fanatec-csl-dd|Fanatec CSL DD]] ([[price:fanatec-csl-dd]]) + [[buy:fanatec-csl-elite-pedals-v2|CSL Elite Pedals V2]] ([[price:fanatec-csl-elite-pedals-v2]])</td><td>Frame and seat are sold separately; CSL DD listing is PC</td><td>£1,069.78</td></tr>
</tbody>
</table></div>
<p class="small">£1,069.78 is £359.90 + £229.90 + £264.99 + £214.99. A monitor stand such as the [[buy:nlr-f-gt-monitor-stand|Next Level Racing F-GT monitor stand]] ([[price:nlr-f-gt-monitor-stand]]) or [[buy:nlr-elite-triple-stand|Elite triple stand]] ([[price:nlr-elite-triple-stand]]) would sit on top of these totals if you need one.</p>
<h2>What to check before you copy a basket</h2>
<ul>
<li>Platform: PlayStation licensing usually sits in the wheel base. The CSL DD path above is PC.</li>
<li>Footprint: see the [[link:/racing/room-and-setup-guide/|room and set-up guide]] and the [[link:/racing/wheel-stands-vs-cockpits/|wheel stand vs cockpit]] page.</li>
<li>Direct drive torque: check the cockpit or seat maker's mounting guidance before you pair a folding seat with a direct drive base.</li>
</ul>
<h2>What a screen or headset adds to these totals</h2>
<p>The baskets above still exclude a display. On 30 Nov 2026 we fetched three 27 inch monitors that can sit on a desk or, where the stand allows, on a cockpit monitor stand: a Philips 27M2N3200NF at [[price:philips-27m2n3200nf]], an ASUS TUF VG279QE5A at [[price:asus-vg279qe5a]], and an ASUS TUF VG27AQML5A at [[price:asus-vg27aqml5a]]. Adding the Philips snapshot to the Grefinity and G923 basket would have taken that hardware total from £249.98 to £328.98, still excluding a PC or console. A PlayStation VR2 Horizon bundle was [[price:psvr2-horizon-bundle]] on the same day, with only one left in stock, and official PlayStation pages require a PS5.</p>
<p>We did not add a Logitech G PRO basket, because the Amazon UK kit we fetched on 30 Nov 2026 was usually dispatched within 3 to 7 months, and official pages say pedals are sold separately. If that lead time later shortens, the official 11 Nm wheel is compared with the CSL DD and MOZA R5 on [[link:/racing/fanatec-csl-dd-vs-moza-r5-vs-logitech-g-pro/|this three-way page]].</p>
<h2>How to reuse a basket without copying it blindly</h2>
<ul>
<li>Swap the wheel only after you have checked the platform of the new SKU. A PC-only base cannot stand in for a PlayStation kit.</li>
<li>If you already own a TV, you can leave the monitor off the total.</li>
<li>Folding seats and fixed cockpits are compared by official footprints on [[link:/racing/next-level-racing-vs-playseat/|Next Level Racing vs Playseat]].</li>
</ul>
''' + SRC_RACE)

STANDS_PAGE = dict(
    path="/racing/wheel-stands-vs-cockpits/",
    direct_answer=("Should you use a wheel stand or a full cockpit in a UK room?", "A wheel stand such as the Grefinity unit (57.4 x 48 x 80 cm, 10.1 kg, £49.99) keeps your existing chair and packs down small. A folding cockpit such as the Playseat Challenge ActiFit (136 x 54 x 96 cm, 9 kg, £141.55) or Next Level Racing GTLite Pro (£279.00) gives a fixed seat position and can be stored. A fixed cockpit such as the Next Level Racing F-GT uses 140 x 60 cm in GT mode or 170 x 60 cm in Formula mode (£439.99). Prices checked on [[checked]]."),
    title="Sim racing wheel stands vs cockpits (UK)",
    short="Stands vs cockpits",
    crumbs=RACE,
    type="article",
    description="Wheel stands, folding seats and fixed sim racing cockpits compared by listed footprint and Amazon UK prices checked 24 Nov 2026.",
    itemlist=[
        ("Grefinity height-adjustable wheel stand", "/racing/wheel-stands-vs-cockpits/#grefinity-wheel-stand"),
        ("Playseat Challenge ActiFit", "/racing/wheel-stands-vs-cockpits/#playseat-challenge"),
        ("Next Level Racing GTLite Pro", "/racing/wheel-stands-vs-cockpits/#nlr-gtlite-pro"),
        ("Next Level Racing F-GT", "/racing/wheel-stands-vs-cockpits/#nlr-f-gt"),
        ("GT Omega PRIME Lite", "/racing/wheel-stands-vs-cockpits/#gt-omega-prime-lite"),
    ],
    faq=[
        ("What is the smallest checked footprint?", "The Grefinity wheel stand is listed at 57.4 x 48 x 80 cm and 10.1 kg, but you still need floor space for the chair you already own. Among seats, the Playseat Challenge ActiFit is listed at 136 x 54 x 96 cm and 9 kg and folds away."),
        ("When does a folding seat need extra checks?", "If you plan to mount a direct drive wheel base, check the seat or cockpit maker's mounting template and torque guidance. A folding frame may have different limits from a fixed or aluminium-profile cockpit."),
    ],
    related=[
        ("/racing/cockpits-and-rigs/", "Cockpits, seats and stands", "Full product cards for every checked mount."),
        ("/racing/room-and-setup-guide/", "Room and set-up guide", "How much floor space each format uses."),
        ("/racing/budget-sim-racing-rigs/", "Budget racing baskets", "Example stand and cockpit totals."),
        ("/racing/sim-racing-budget-tiers/", "Budget tiers", "The same baskets grouped into dated bands."),
        ("/racing/sim-racing-room-size/", "Sim racing room size", "Doorway checks and official footprints."),
    ],
    body='''<p class="lede">The mount decides how much of the room the rig occupies when you play and when you pack it away. The footprints below come from Amazon UK listings checked on [[checked]] and from Playseat and Next Level Racing support pages.</p>
<p>If you want to keep your own chair and the smallest listed floor footprint, start with a wheel stand. If the rig has to fold away, look at the official Challenge ActiFit packed-away seat or a foldable cockpit such as the GTLite Pro. A fixed cockpit such as the F-GT needs a dedicated patch of floor; official GT mode is 140 x 60 x 125 cm, Formula mode 170 x 60 x 100 cm, with a 130 kg maximum. Dated hardware totals for each format are on [[link:/racing/sim-racing-budget-tiers/|sim racing budget tiers]] and [[link:/racing/budget-sim-racing-rigs/|budget rigs]]. Measure the doorway and the floor with the [[link:/racing/sim-racing-room-size/|room size]] guide before you order.</p>
<h2>Three formats compared</h2>
<div class="tbl"><table>
<thead><tr><th>Format</th><th>Checked example</th><th>Listed or maker footprint</th><th>Price checked</th></tr></thead>
<tbody>
<tr><td>Wheel stand (no seat)</td><td>[[buy:grefinity-wheel-stand|Grefinity height-adjustable stand]]</td><td>57.4 x 48 x 80 cm; 10.1 kg. You use an existing chair.</td><td>[[price:grefinity-wheel-stand]]</td></tr>
<tr><td>Folding seat or folding cockpit</td><td>[[buy:playseat-challenge|Playseat Challenge ActiFit]] or [[buy:nlr-gtlite-pro|NLR GTLite Pro]]</td><td>Challenge: 136 x 54 x 96 cm; 9 kg (Playseat FAQ). GTLite Pro is described as foldable; check the current maker dimensions.</td><td>[[price:playseat-challenge]] – [[price:nlr-gtlite-pro]]</td></tr>
<tr><td>Fixed or dual-position cockpit</td><td>[[buy:nlr-f-gt|Next Level Racing F-GT]]</td><td>GT mode 140 x 60 x 125 cm; Formula mode 170 x 60 x 100 cm; 130 kg max (NLR support)</td><td>[[price:nlr-f-gt]]</td></tr>
<tr><td>Aluminium profile frame (seat sold separately)</td><td>[[buy:gt-omega-prime-lite|GT Omega PRIME Lite]] + [[buy:gt-omega-inertia-seat|INERTIA seat]]</td><td>Frame and seat are separate listings; allow space for the assembled frame, seat and pedal tray</td><td>[[price:gt-omega-prime-lite]] + [[price:gt-omega-inertia-seat]]</td></tr>
</tbody>
</table></div>
[[p:grefinity-wheel-stand]][[p:playseat-challenge]][[p:nlr-gtlite-pro]][[p:nlr-f-gt]][[p:gt-omega-prime-lite]]
<p>A TV or monitor still needs a place to sit. Checked stands include the [[buy:nlr-f-gt-monitor-stand|F-GT monitor stand]] ([[price:nlr-f-gt-monitor-stand]]) and the [[buy:nlr-elite-triple-stand|Elite triple monitor stand]] ([[price:nlr-elite-triple-stand]]). Full cards for seats and stands are on the [[link:/racing/cockpits-and-rigs/|cockpits and rigs]] page.</p>
<h2>Choosing a format for a UK room</h2>
<ul>
<li>If the rig has to disappear between sessions, look first at a stand plus an existing chair, or a folding seat whose packed size you have checked.</li>
<li>If you want a repeatable driving position and can leave the frame in place, a fixed or profile cockpit is the more stable mount, subject to the maker's torque guidance for direct drive bases.</li>
<li>Walk the footprint in tape on the floor, including space to get in and out, before you order. The [[link:/racing/room-and-setup-guide/|room and set-up guide]] collects the same dimensions in one place.</li>
</ul>
''' + SRC_RACE)

LM1_VS_R10_PAGE = dict(
    path="/golf/shot-scope-lm1-vs-garmin-r10/",
    direct_answer=("How do the Shot Scope LM1 and Garmin Approach R10 compare?", "Both are behind-the-ball radar units. The Shot Scope LM1 was £172.00 on Amazon UK on [[checked]], sits about 1.4 to 1.5 m (55 in) behind the ball, and includes a 3.5 inch screen plus a free mobile app with no Shot Scope subscription (shot data, not course simulation). The Garmin Approach R10 was £429.00, sits 1.8 to 2.4 m behind the tee with at least 2.4 m of ball flight to the net, and needs a Garmin Golf membership for virtual rounds. The R10 listing also notes it is an international product sold from abroad."),
    title="Shot Scope LM1 vs Garmin Approach R10",
    short="LM1 vs R10",
    crumbs=GOLF,
    type="article",
    description="Shot Scope LM1 and Garmin Approach R10 compared from makers' specifications and Amazon UK prices checked 24 Nov 2026: placement, software and room depth.",
    faq=[
        ("Which of the two has no software subscription?", "Shot Scope states that the LM1 mobile app is free with no subscription. It covers range and net shot data, not virtual course play. Garmin's listings say virtual rounds on the R10 need an active Garmin Golf membership."),
        ("Do they need the same room depth?", "Both sit behind the ball, so both need a deeper room than a beside-the-ball camera unit. Shot Scope places the LM1 about 1.4 to 1.5 m behind the ball. Garmin places the R10 1.8 to 2.4 m behind the tee and wants at least 2.4 m from ball to net."),
    ],
    related=[
        ("/golf/garmin-r10-vs-rapsodo-mlm2pro/", "Garmin R10 vs Rapsodo MLM2PRO", "The two closest-priced behind-the-ball units under £400."),
        ("/golf/launch-monitors-under-1000/", "Launch monitors under £1,000", "Includes Square Golf indoor as well."),
        ("/golf/budget-golf-simulator-builds/", "Budget builds", "Example baskets that use the LM1 or the R10."),
    ],
    body='''<p class="lede">The Shot Scope LM1 and Garmin Approach R10 are the two lowest-priced behind-the-ball radar units we recorded on Amazon UK on [[checked]]. This comparison uses each maker's published placement figures and the software terms already recorded on this site. We have not tested either unit.</p>
<h2>Side by side (makers' figures and checked prices)</h2>
<div class="tbl"><table>
<thead><tr><th>Factor</th><th>Shot Scope LM1</th><th>Garmin Approach R10</th></tr></thead>
<tbody>
<tr><td>Amazon UK price ([[checked]])</td><td>[[price:shot-scope-lm1]]</td><td>[[price:garmin-approach-r10]]</td></tr>
<tr><td>Where it sits</td><td>Behind the ball (radar)</td><td>Behind the ball (radar)</td></tr>
<tr><td>Placement (maker)</td><td>About 1.4 to 1.5 m (55 in) behind the ball (Shot Scope UK spec)</td><td>1.8 to 2.4 m (6 to 8 ft) behind the tee</td></tr>
<tr><td>Ball flight (maker)</td><td>Check Shot Scope guide plus net clearance</td><td>Ball at least 2.4 m from the net</td></tr>
<tr><td>On-unit display</td><td>3.5 inch colour screen (Shot Scope UK page / listing)</td><td>No built-in course screen; pairs with a compatible smartphone and the Garmin Golf app (listing)</td></tr>
<tr><td>Software terms (as recorded)</td><td>Free Shot Scope mobile app, no subscription; range and net data, not course simulation</td><td>Shot metrics and practice range; Garmin Golf membership required for virtual rounds</td></tr>
<tr><td>Listed size and power</td><td>Product dimensions 20.32 x 20.32 x 30.48 cm; 625.96 g (listing)</td><td>8.9 x 7.1 x 2.5 cm; 340 g; up to 10 hours battery (listing)</td></tr>
<tr><td>Other listing notes</td><td>Sold as a UK Shot Scope product on the listing we checked</td><td>Amazon UK listing says this is an international product sold from abroad, which may differ from a UK version</td></tr>
</tbody>
</table></div>
<h2>Amazon UK product details</h2>
[[p:shot-scope-lm1]][[p:garmin-approach-r10]]
<h2>How to choose between them on paper</h2>
<ul>
<li>If you want shot numbers into a net with no membership, the LM1 matches that brief on Shot Scope's published terms.</li>
<li>If you want Garmin's practice tools and can pay a membership for virtual rounds, compare the R10's current Garmin Golf terms and the international-product note on the listing.</li>
<li>Both need room behind the golfer. If depth is tight, see [[link:/compare/radar-vs-camera-launch-monitors/|radar vs camera]] and the [[link:/golf/garmin-r10-vs-rapsodo-mlm2pro/|R10 vs MLM2PRO]] page for the next price step up.</li>
</ul>
''' + SRC_GOLF)


GUIDE_PAGES = [
    CEILING_PAGE,
    ENCLOSURES_PAGE,
    SCREENS_PAGE,
    BUDGET_PAGE,
    R10_VS_MLM_PAGE,
    SOFTWARE_PAGE,
    MATS_PAGE,
    LM1_VS_R10_PAGE,
]

RACING_GUIDE_PAGES = [
    PEDALS_PAGE,
    BUDGET_RACE_PAGE,
    STANDS_PAGE,
]
