# Round 5 remaining guides: price-band baskets, running costs, screen care,
# sim racing room size, sortable comparison tables, and the site search page.

GOLF = [("Home golf", "/golf/")]
RACE = [("Sim racing", "/racing/")]
COMP = [("Compare brands", "/compare/")]

UNDER_1000 = dict(
    path="/golf/golf-simulators-under-1000/",
    direct_answer=(
        "Can you put together a UK home golf simulator for under £1,000?",
        "Yes, as a net-and-monitor practice set-up, using Amazon UK prices we have already recorded. Four hardware baskets added up under £1,000: £245.54, £540.93, £773.98 and £981.98 on 24 Nov 2026. None of those includes a short-throw projector. A projected bay using the projectors we have listed did not add up under £1,000 on those snapshots. Totals exclude software, delivery and a computer.",
    ),
    title="Golf simulators under £1,000 (UK dated baskets)",
    short="Simulators under £1,000",
    crumbs=GOLF,
    type="article",
    description="UK home golf simulator hardware baskets under £1,000, summed from Amazon UK prices checked 24 Nov 2026. Projected bays sat above this band.",
    faq=[
        ("Does under £1,000 include a projector and impact screen?", "Not in the baskets we can add up from listings we have checked. The lowest short-throw projector we recorded was £738.99 (BenQ TH671ST, 30 Nov 2026). Adding that to a net, mat and launch monitor pushed the total over £1,000."),
        ("Are these live prices?", "No. They use Amazon UK prices recorded on 24 Nov 2026. Check the current listing, delivery and any software fee before you buy."),
        ("How is this different from launch monitors under £1,000?", "That page lists individual launch monitors under £1,000. This page adds up a monitor, a net and a mat into example set-ups in the same price band."),
    ],
    related=[
        ("/golf/launch-monitors-under-1000/", "Launch monitors under £1,000", "The individual monitors used in these baskets."),
        ("/golf/golf-simulators-under-2500/", "Simulators under £2,500", "The next price band, including some projected set-ups."),
        ("/golf/budget-golf-simulator-builds/", "Budget calculator", "Add up any checked items, including ones that exceed £1,000."),
        ("/golf/golf-simulator-running-costs/", "Running and upkeep costs", "Software fees that are not in these hardware totals."),
    ],
    js=True,
    body='''<p class="lede">These example baskets use only Amazon UK items already listed on this site, added up at the prices checked on 24 Nov 2026. They are planning snapshots, not kits we have built or tested, and they are not a ranking.</p>
<div class="callout">Hardware only. Software memberships, course credits, delivery and a computer or tablet are not included. A projected garage bay, using the projectors we have listed, did not land under £1,000 on these snapshots. See [[link:/golf/golf-simulators-under-2500/|simulators under £2,500]] for those examples.</div>
<div class="tbl"><table>
<thead><tr><th>Example set-up</th><th>Parts (prices checked 24 Nov 2026)</th><th>What you get</th><th>Sum</th></tr></thead>
<tbody>
<tr><td>Garden net and Shot Scope LM1</td><td>[[buy:amazon-basics-golf-net|Amazon Basics net]] ([[price:amazon-basics-golf-net]]) + [[buy:spurk-winter-strike-mat|Spurk strike mat]] ([[price:spurk-winter-strike-mat]]) + [[buy:shot-scope-lm1|Shot Scope LM1]] ([[price:shot-scope-lm1]])</td><td>Range-style practice with shot numbers. Shot Scope's published terms for the LM1 mobile app had no subscription, for range and net data, not course simulation.</td><td>£245.54</td></tr>
<tr><td>Pop-up net and Garmin R10</td><td>[[buy:forza-7ft-net|FORZA 7 ft net]] ([[price:forza-7ft-net]]) + [[buy:costway-hitting-mat|COSTWAY mat]] ([[price:costway-hitting-mat]]) + [[buy:garmin-approach-r10|Garmin Approach R10]] ([[price:garmin-approach-r10]])</td><td>Portable net practice. The R10 listing says virtual rounds need an active Garmin Golf membership.</td><td>£540.93</td></tr>
<tr><td>3 m cage and Rapsodo MLM2PRO</td><td>[[buy:hillman-pgm-3m-cage|Hillman PGM 3 m cage]] ([[price:hillman-pgm-3m-cage]]) + [[buy:giraffyco-hitting-mat|GIRAFFYCO mat]] ([[price:giraffyco-hitting-mat]]) + [[buy:rapsodo-mlm2pro|Rapsodo MLM2PRO]] ([[price:rapsodo-mlm2pro]])</td><td>A larger net and a stance mat. Rapsodo membership is required for full simulation tiers, on the terms we recorded.</td><td>£773.98</td></tr>
<tr><td>Square Golf indoor and framed net</td><td>[[buy:square-golf-indoor|Square Golf indoor]] ([[price:square-golf-indoor]]) + [[buy:simspace-deluxe-net|SimSpace Deluxe net]] ([[price:simspace-deluxe-net]]) + [[buy:giraffyco-hitting-mat|GIRAFFYCO mat]] ([[price:giraffyco-hitting-mat]])</td><td>A beside-the-ball camera unit and a larger net. Official Square UK pricing has no monthly subscription; course play uses credits.</td><td>£981.98</td></tr>
</tbody>
</table></div>
<p class="small">£245.54 is £46.74 + £26.80 + £172.00. £540.93 is £59.49 + £52.44 + £429.00. £773.98 is £251.99 + £122.99 + £399.00. £981.98 is £649.00 + £209.99 + £122.99.</p>
<h2>Why a projected bay missed this band</h2>
<p>The lowest short-throw projector we have listed is the [[buy:benq-th671st|BenQ TH671ST]] at [[price:benq-th671st]] on 30 Nov 2026. Adding that lamp projector, a [[buy:simspace-impact-screen|SimSpace impact screen]] at [[price:simspace-impact-screen]], a mat and a launch monitor takes the hardware over £1,000. Those projected examples are on the [[link:/golf/golf-simulators-under-2500/|under £2,500]] page.</p>
<p>Check room depth and ceiling height before you copy a basket that uses a behind-the-ball radar unit. See the [[link:/golf/room-size-guide/|room size guide]] and the [[link:/golf/budget-golf-simulator-builds/|budget calculator]].</p>
<h2>Sources</h2><ul class="sources">
<li>Amazon UK listings checked on 24 Nov 2026 (the hardware in the four baskets above).</li>
<li>Shot Scope LM1 UK product page (free mobile app, no subscription, on the terms we recorded): https://shotscope.com/uk/shop/products/golf-launch-monitors/lm1-launch-monitor/</li>
<li>Square Golf official UK pricing page: https://squaregolf.co.uk/pages/pricing</li>
</ul>''',
)

UNDER_2500 = dict(
    path="/golf/golf-simulators-under-2500/",
    direct_answer=(
        "What UK home golf simulator set-ups added up under £2,500?",
        "On dated Amazon UK snapshots, the four under-£1,000 net-and-monitor baskets still sit in this band, plus a SkyTrak ST MAX framed-net set-up at £2,031.98 (24 Nov 2026) and two projected examples: £1,311.96 and £1,718.41 (24 Nov 2026). A Bushnell LPi projected example added up to £2,355.31 using the LPi price from 30 Nov 2026 and the other parts from 24 Nov 2026. The SimSpace enclosure garage-bay baskets we recorded at £2,757.86 and £4,027.86 sat above £2,500. Totals exclude software, delivery and a computer.",
    ),
    title="Golf simulators under £2,500 (UK dated baskets)",
    short="Simulators under £2,500",
    crumbs=GOLF,
    type="article",
    description="UK home golf simulator baskets under £2,500 from dated Amazon UK prices, including some projected set-ups, with mixed 24 and 30 Nov 2026 dates labelled.",
    faq=[
        ("Does a SkyTrak ST MAX and net include a projector?", "Not in the £2,031.98 basket. That total is the ST MAX, a SimSpace Deluxe net and a GIRAFFYCO mat, checked on 24 Nov 2026. Adding the BenQ TH671ST at £738.99 would take it over £2,500."),
        ("Why is the Bushnell LPi basket dated differently?", "The LPi Amazon UK price was fetched on 30 Nov 2026. The net, mat, screen and projector in that example were checked on 24 Nov 2026. Both dates are shown."),
        ("What sat just over £2,500?", "A SimSpace enclosure, GoSports screen, BenQ TH671ST, GIRAFFYCO mat and Garmin R10 added up to £2,757.86 on 30 Nov 2026, using each item's last checked price. That basket is on the budget builds page."),
    ],
    related=[
        ("/golf/golf-simulators-under-1000/", "Simulators under £1,000", "Net-and-monitor baskets in the lower band."),
        ("/golf/budget-golf-simulator-builds/", "All budget baskets", "Including the enclosure bays that exceeded £2,500."),
        ("/golf/golf-simulator-running-costs/", "Running and upkeep costs", "Software fees on top of these totals."),
        ("/golf/golf-simulator-projectors/", "Projectors", "The short-throw units used in the projected examples."),
    ],
    js=True,
    body='''<p class="lede">This band includes every under-£1,000 net-and-monitor basket, then the next step up: a higher-priced camera unit into a net, or a projected picture using a short-throw projector we have already listed. Dates are shown next to each total.</p>
<div class="callout">Hardware only. Software, delivery and a computer are not included. The enclosure-based garage bays on the [[link:/golf/budget-golf-simulator-builds/|budget builds]] page added up to £2,757.86 and £4,027.86 on 24 Nov 2026, so they sit above this band.</div>
<h2>Still in this band: net-and-monitor baskets (24 Nov 2026)</h2>
<p>The four set-ups on [[link:/golf/golf-simulators-under-1000/|simulators under £1,000]] also sit here: £245.54, £540.93, £773.98 and £981.98.</p>
<h2>Camera unit into a framed net (24 Nov 2026)</h2>
<div class="tbl"><table>
<thead><tr><th>Example set-up</th><th>Parts</th><th>Sum</th></tr></thead>
<tbody>
<tr><td>SkyTrak ST MAX and framed net</td><td>[[buy:skytrak-st-max|SkyTrak ST MAX]] ([[price:skytrak-st-max]]) + [[buy:simspace-deluxe-net|SimSpace Deluxe net]] ([[price:simspace-deluxe-net]]) + [[buy:giraffyco-hitting-mat|GIRAFFYCO mat]] ([[price:giraffyco-hitting-mat]]). The ST MAX listing included one year of software when we checked. Official SkyTrak membership renewals are priced in US dollars on SkyTrak's site.</td><td>£2,031.98</td></tr>
</tbody>
</table></div>
<p class="small">£2,031.98 is £1,699.00 + £209.99 + £122.99. Adding the [[buy:benq-th671st|BenQ TH671ST]] at [[price:benq-th671st]] would take this basket to £2,790.09, which is over £2,500.</p>
<h2>Projected examples</h2>
<div class="tbl"><table>
<thead><tr><th>Example set-up</th><th>Parts and dates</th><th>Sum</th></tr></thead>
<tbody>
<tr><td>Shot Scope LM1 projected net bay</td><td>[[buy:shot-scope-lm1|Shot Scope LM1]] + [[buy:simspace-deluxe-net|SimSpace Deluxe net]] + [[buy:giraffyco-hitting-mat|GIRAFFYCO mat]] + [[buy:simspace-impact-screen|SimSpace impact screen]] + [[buy:benq-th671st|BenQ TH671ST]], all checked 24 Nov 2026. Needs radar depth behind the tee (Shot Scope: about 1.4 to 1.5 m) plus space to the screen.</td><td>£1,311.96</td></tr>
<tr><td>Square Golf indoor projected net bay</td><td>[[buy:square-golf-indoor|Square Golf indoor]] + the same net, [[buy:costway-hitting-mat|COSTWAY mat]], SimSpace screen and TH671ST, all checked 24 Nov 2026. Official Square UK Home page: indoor only.</td><td>£1,718.41</td></tr>
<tr><td>Bushnell LPi projected net bay</td><td>[[buy:bushnell-lpi|Bushnell LPi]] at [[price:bushnell-lpi]] on 30 Nov 2026, plus the SimSpace net, COSTWAY mat, SimSpace screen and TH671ST from 24 Nov 2026. Official LPi pages: indoor only; software subscription required for data.</td><td>£2,355.31</td></tr>
</tbody>
</table></div>
<p class="small">£1,311.96 is £172.00 + £209.99 + £122.99 + £67.99 + £738.99. £1,718.41 is £649.00 + £209.99 + £52.44 + £67.99 + £738.99. £2,355.31 is £1,285.90 + £209.99 + £52.44 + £67.99 + £738.99.</p>
<p>A projected bay still needs safe ball-to-screen distance, ceiling height from the mat, and the maker's gap behind the screen. See the [[link:/golf/room-size-guide/|room size guide]] and [[link:/golf/impact-screen-care/|impact screen care]].</p>
<h2>Sources</h2><ul class="sources">
<li>Amazon UK listings checked on 24 Nov 2026, and the Bushnell LPi listing fetched on 30 Nov 2026.</li>
<li>Official SkyTrak membership page (US dollar plan prices): https://www.skytrakgolf.com/pages/membership</li>
<li>Official Bushnell LPi page: https://www.bushnellgolf.com/products/lpi-personal-launch-monitor</li>
<li>Square Golf official UK Home page: https://squaregolf.co.uk/products/square-golf-home-launch-monitor</li>
</ul>''',
)

RUNNING = dict(
    path="/golf/golf-simulator-running-costs/",
    direct_answer=(
        "What does a home golf simulator cost to run?",
        "The ongoing costs we can cite are official software and credit prices, not electricity. Shot Scope's LM1 app had no subscription on the terms we recorded. Square Golf's official UK pricing page (read 30 Nov 2026) has no monthly subscription; course play uses credits, from £2.99 for 100 credits to £19.99 for 1,000, after 1,000 welcome credits. SkyTrak's official membership page lists Essential at $99.99, Core Foresight at $299.99, Core Trackman at $349.99 and Elite at $599.99 per year. Official Bushnell LPi pages require a software subscription for ball and club data, and mention GSPro at $250 a year with an active Gold plan. We could not read a sterling figure from Garmin's official UK membership page, so check that page for the current UK price. We do not publish estimated electricity costs.",
    ),
    title="Golf simulator running and upkeep costs (UK)",
    short="Running and upkeep costs",
    crumbs=GOLF,
    type="article",
    description="Official software and credit prices for home golf simulators, plus screen care notes. Electricity is not estimated. Figures dated where we fetched them.",
    faq=[
        ("Do you give an annual electricity figure?", "No. A projector, a computer, lighting and your tariff all change the total, and we have not measured consumption."),
        ("Does every launch monitor need a paid membership?", "No. Shot Scope states the LM1 mobile app is free with no subscription for range and net data. Square Golf's official UK pricing page has no monthly subscription; course play is pay-as-you-play credits. Garmin listings say virtual rounds need an active Garmin Golf membership."),
        ("What official SkyTrak plan prices did you record?", "On the official SkyTrak membership page, read on 30 Nov 2026: Essential $99.99, Core Foresight $299.99, Core Trackman $349.99 and Elite $599.99, each per year, in US dollars as published. The ST MAX Amazon listing included one year of software when we checked on 24 Nov 2026."),
    ],
    related=[
        ("/golf/golf-simulator-software/", "Software and subscriptions", "How course play is gated, by brand."),
        ("/compare/launch-monitor-subscriptions/", "Subscription comparison", "A wider brand view, including units we have not listed on Amazon UK."),
        ("/golf/impact-screen-care/", "Impact screen care", "Cleaning and replacement notes from SimSpace."),
        ("/golf/golf-simulators-under-2500/", "Hardware baskets under £2,500", "The up-front totals these running costs sit on top of."),
    ],
    body='''<p class="lede">Hardware snapshots on this site are the up-front bill. The figures below are official software or credit prices, or a statement that we could not read a UK figure. We have not estimated electricity, bulbs or how long a screen will last in your bay.</p>
<h2>Software and credits we can cite</h2>
<div class="tbl"><table>
<thead><tr><th>Brand or product</th><th>What official pages or our recorded terms say</th><th>When we read it</th></tr></thead>
<tbody>
<tr><td>Shot Scope LM1</td><td>Shot Scope's UK page: the LM1 mobile app is free with no subscription, for range and net shot data, not virtual course play.</td><td>Recorded with the 24 Nov 2026 hardware check</td></tr>
<tr><td>Square Golf</td><td>Official UK pricing page: no monthly subscriptions. Practice modes are included. Course play uses credits (1 credit = 1 hole for 1 player). A purchase includes 1,000 welcome credits. Further credits: £2.99 for 100, £5.99 for 220, £9.99 for 440, £17.99 for 770, £19.99 for 1,000.</td><td>Official pricing page read 30 Nov 2026</td></tr>
<tr><td>SkyTrak</td><td>Official membership page, prices valid for one year, published in US dollars: Essential $99.99, Core Foresight $299.99, Core Trackman $349.99, Elite $599.99. We have not converted these to sterling. The ST MAX Amazon UK listing included one year of software when checked on 24 Nov 2026.</td><td>Official membership page read 30 Nov 2026</td></tr>
<tr><td>Bushnell LPi / Launch Pro software</td><td>Official LPi pages: ball and club data require a software subscription, and club data needs the included markers. Official Launch Pro pages mention GSPro at $250 a year, which requires an active Gold membership. Check Bushnell or Foresight current UK or EU terms for sterling prices.</td><td>Official Bushnell pages cited on this site; GSPro figure from the official Launch Pro page</td></tr>
<tr><td>Garmin Approach R10 and R50</td><td>Amazon UK listings say virtual rounds need an active Garmin Golf membership or subscription. We opened Garmin's official UK membership page on 30 Nov 2026 and could not read a sterling price from that page, so we do not quote one. Use the official UK page for the current figure.</td><td>Listings 24 Nov 2026; UK membership page opened 30 Nov 2026</td></tr>
<tr><td>Rapsodo MLM2PRO</td><td>On the terms we recorded, a Rapsodo membership is required for full simulation and replay tiers. Check Rapsodo's current official pricing for the figure that applies to you.</td><td>As recorded with the 24 Nov 2026 hardware check</td></tr>
</tbody>
</table></div>
<h2>What we do not estimate</h2>
<ul>
<li>Electricity for a projector, computer, launch monitor charger or lighting. Those loads depend on the exact equipment and your tariff. See [[link:/golf/garage-electrics-for-a-golf-simulator/|garage electrics]] for wiring questions, not for running-cost calculations.</li>
<li>How many years an impact screen or hitting mat will last in your bay. Wear depends on use, as SimSpace says on its care guide. Replacement notes are on [[link:/golf/impact-screen-care/|impact screen care]].</li>
<li>Third-party sim licences (for example GSPro) except where a maker's official page already states a figure, as Bushnell does for the $250 a year GSPro note above.</li>
</ul>
<p>Add the current software term to any [[link:/golf/budget-golf-simulator-builds/|hardware basket]] before you treat a total as complete.</p>
<h2>Sources</h2><ul class="sources">
<li>Square Golf official UK pricing: https://squaregolf.co.uk/pages/pricing</li>
<li>SkyTrak official membership plans: https://www.skytrakgolf.com/pages/membership</li>
<li>Shot Scope LM1 UK product page: https://shotscope.com/uk/shop/products/golf-launch-monitors/lm1-launch-monitor/</li>
<li>Bushnell Launch Pro official page (GSPro $250 a year and Gold membership note): https://www.bushnellgolf.com/products/launch-pro</li>
<li>Bushnell Launch Pro Indoor official page (subscription for data): https://www.bushnellgolf.com/products/lpi-personal-launch-monitor</li>
<li>Garmin Golf official UK membership page (no sterling price quoted from our reading): https://www.garmin.com/en-GB/p/850633/</li>
</ul>''',
)

SCREEN_CARE = dict(
    path="/golf/impact-screen-care/",
    direct_answer=(
        "How do you care for a golf simulator impact screen, and when do you replace it?",
        "SimSpace's official care guide (dated 6 August 2024) says to unpack the screen promptly, hang the impact face inward, leave 12 to 16 inches from any wall, shield the edges, use new unmarked balls and clean clubs, stand at least 10 to 12 feet away, clean with a carpet shampooer or a reliable cleaner, and dry with a fan or a hairdryer on low heat rather than air-drying, which can leave water stains. Wrinkles can ease over a few days to a few weeks; stubborn creases may be ironed on a very low setting on the back of the screen. SimSpace says screens show wear over time, depending on use and the player's skill, and it sells replacement Platinum and UltraMAX enclosure screens for its six enclosure sizes. We have not tested wear rates.",
    ),
    title="Golf impact screen care and replacement (UK)",
    short="Impact screen care",
    crumbs=GOLF,
    type="article",
    description="Impact screen care and replacement from SimSpace's official guide: unpacking, wall gap, cleaning, drying and official replacement screens.",
    faq=[
        ("How far should a SimSpace screen sit from the wall?", "SimSpace's official care guide says to install the screen 12 to 16 inches from any wall, to prevent damage."),
        ("How should you dry a SimSpace screen after cleaning?", "The same official guide says to use a fan or a hairdryer on a low heat setting. It says to avoid air-drying a wet screen, because that can leave water stains."),
        ("Do you list official UK replacement-screen prices?", "Not as a separate official sterling snapshot. On 24 Nov 2026 we listed a SimSpace Deluxe impact screen on Amazon UK at £67.99 (2.4 x 2.5 m) and a GoSports screen at £117.88. SimSpace's official shop also sells replacement Platinum and UltraMAX enclosure screens for its six enclosure sizes; check that shop for the current size and price."),
    ],
    related=[
        ("/golf/golf-simulator-impact-screens/", "Impact screen sizes", "The Amazon UK screens we have listed."),
        ("/golf/golf-simulator-enclosures/", "Enclosures", "The framed bays that hold a screen."),
        ("/golf/golf-simulator-running-costs/", "Running and upkeep costs", "Software fees and what we do not estimate."),
        ("/golf/golf-simulator-safety-and-neighbours/", "Safety and neighbours", "Rebound space and padded frames."),
    ],
    body='''<p class="lede">The care steps below are taken from SimSpace's official Impact Screen Care and Use Guide, dated 6 August 2024. They apply to SimSpace screens. We have not tested screens or replacement intervals. For the GoSports screen we listed, use that maker's current official care notes.</p>
<h2>What SimSpace's official care guide says</h2>
<ul>
<li>Remove the screen from its packaging as soon as it arrives, to reduce creasing.</li>
<li>Identify the front, which is designed to take golf-ball impacts, and hang that face inward.</li>
<li>Install the screen 12 to 16 inches from any wall.</li>
<li>Adjust tension: the guide says a tighter screen gives more bounce-back and less wear, and a looser screen gives less bounce-back and may wear faster.</li>
<li>Keep the bottom of the screen near the floor, and shield all edges from direct hits.</li>
<li>Wrinkles may ease under gravity over a few days to a few weeks. For a stubborn crease, the guide allows a clothes iron on a very low setting on the back of the screen.</li>
<li>Use new, unmarked golf balls and clean the clubs regularly.</li>
<li>Stand at least 10 to 12 feet from the screen, which the guide also links to safety and lower bounce-back.</li>
<li>Clean dirt and stains with a carpet shampooer or a reliable cleaner.</li>
<li>Do not air-dry a wet screen. Dry it with a fan or a hairdryer on low heat, because air-drying can leave water stains.</li>
<li>Screens show signs of wear over time, depending on how often they are used and the player's skill. The guide does not give a shot count for replacement.</li>
</ul>
<p>Those distances should be read together with the ball-to-screen space your launch monitor and enclosure need. See the [[link:/golf/room-size-guide/|room size guide]].</p>
<h2>Replacement screens</h2>
<p>SimSpace's official UK collection states that it stocks replacement Platinum enclosure screens and replacement UltraMAX enclosure screens, made to fit its six enclosure sizes. Check the current official product page for the size that matches your enclosure and for the current price. We have not recorded a separate official sterling snapshot for those enclosure replacements.</p>
<p>On Amazon UK on 24 Nov 2026 we listed a [[buy:simspace-impact-screen|SimSpace Deluxe impact screen]] at [[price:simspace-impact-screen]] (2.4 x 2.5 m, 20 bungee cords in the listing) and a [[buy:gosports-impact-screen|GoSports golf simulator impact screen]] at [[price:gosports-impact-screen]]. Those are standalone listings, not automatically the same product as an official enclosure replacement panel.</p>
[[p:simspace-impact-screen]][[p:gosports-impact-screen]]
<h2>Sources</h2><ul class="sources">
<li>SimSpace Golf, Impact Screen Care and Use Guide, 6 August 2024: https://simspacegolf.com/blogs/articles/simspace-golf-impact-screen-care-use-guide</li>
<li>SimSpace official UK impact screen collection (replacement enclosure screens): https://simspacegolf.com/collections/impact-screens</li>
<li>Amazon UK listings checked on 24 Nov 2026 (SimSpace Deluxe impact screen and GoSports impact screen).</li>
</ul>''',
)

RACE_ROOM = dict(
    path="/racing/sim-racing-room-size/",
    direct_answer=(
        "How big a room do you need for a sim racing rig?",
        "Use the official or listed footprints, then add space to get in and out and the depth of your screen. A Grefinity wheel stand is listed at 57.4 x 48 x 80 cm. Playseat's official Challenge ActiFit FAQ lists 136 x 54 x 96 cm and 9 kg when unfolded. Next Level Racing's official F-GT support page lists 140 x 60 x 125 cm in GT mode or 170 x 60 x 100 cm in Formula mode, with a 130 kg maximum. The F-GT monitor stand listing is 20.32 x 60.96 x 114.3 cm. We do not have an official ceiling height for these cockpits, and we do not publish a standard UK doorway width. Measure your door against the packed size the maker lists.",
    ),
    title="Sim racing room size guide (UK)",
    short="Sim racing room size",
    crumbs=RACE,
    type="article",
    description="How much room a sim racing rig needs, from official Playseat and Next Level Racing footprints, plus screen depth, doorway checks and triples.",
    faq=[
        ("Is there an official ceiling height for these cockpits?", "The official pages we cite publish floor footprints and, for the F-GT, a 130 kg maximum. They do not, in the sources below, give a ceiling height. Leave room to stand up from the seat and to fit a monitor stand; the F-GT monitor stand listing is 114.3 cm high."),
        ("Does a desk-clamp wheel need a spare room?", "No extra floor footprint is listed for a desk clamp, because you use an existing desk and chair. The desk still has to stay put under force, as noted on the room and set-up guide."),
        ("How much space do triple screens add?", "The Next Level Racing Elite freestanding triple stand is described officially for three monitors from 21 to 43 inches. We have not quoted a floor footprint for that stand from an official page, so measure the current official dimensions plus the desk or cockpit in front of it."),
    ],
    related=[
        ("/racing/room-and-setup-guide/", "Room and set-up guide", "The same footprints, with product cards and mount types."),
        ("/racing/next-level-racing-vs-playseat/", "Next Level Racing vs Playseat", "Folding seats compared with the F-GT."),
        ("/racing/wheel-stands-vs-cockpits/", "Wheel stands vs cockpits", "Which format suits a small room."),
        ("/racing/monitors-triple-screens-vr/", "Monitors, triples and VR", "Display sizes and the Elite stand's official VESA range."),
    ],
    body='''<p class="lede">A sim racing rig is smaller than a golf bay, but the screen and the path in and out of the seat still use floor space. The figures below are official or listed footprints we have already cited. Walk them in tape before you order.</p>
<h2>Floor footprints we can cite</h2>
<div class="tbl"><table>
<thead><tr><th>Set-up</th><th>Dimensions</th><th>Source</th></tr></thead>
<tbody>
<tr><td>[[buy:grefinity-wheel-stand|Grefinity height-adjustable wheel stand]]</td><td>57.4 x 48 x 80 cm; 10.1 kg. You still need your own chair.</td><td>Amazon UK listing, 24 Nov 2026</td></tr>
<tr><td>[[buy:playseat-challenge|Playseat Challenge ActiFit]]</td><td>136 x 54 x 96 cm (L x W x H); 9 kg; recommended driver length at least 120 cm; folds away</td><td>Official Playseat FAQ</td></tr>
<tr><td>[[buy:nlr-gtlite-pro|Next Level Racing GTLite Pro]]</td><td>Described as foldable; check the current official dimensions, which we have not quoted beyond the listing</td><td>Amazon UK listing, 24 Nov 2026</td></tr>
<tr><td>[[buy:nlr-f-gt|Next Level Racing F-GT]]</td><td>GT mode 140 x 60 x 125 cm; Formula mode 170 x 60 x 100 cm; 130 kg maximum</td><td>Official Next Level Racing support page</td></tr>
<tr><td>[[buy:nlr-f-gt-monitor-stand|Next Level Racing F-GT monitor stand]]</td><td>20.32 x 60.96 x 114.3 cm; 9.07 kg</td><td>Amazon UK listing, 24 Nov 2026</td></tr>
</tbody>
</table></div>
<p>Add space to get in and out of the seat, and the depth of a TV, a single monitor or a triple stand in front of the wheel. A fuller product-card version of this table is on the [[link:/racing/room-and-setup-guide/|room and set-up guide]].</p>
<h2>Doorways, packing away and ceiling</h2>
<ul>
<li>If the rig has to come in through a doorway or be stored between sessions, compare your opening with the packed size the maker lists. We do not publish a standard UK door width.</li>
<li>The Challenge ActiFit official FAQ is the packed-away folding seat we can cite with a source. The GTLite Pro is also described as foldable; confirm its current official packed size.</li>
<li>We have not found an official ceiling height on the Playseat or Next Level Racing pages cited here. Leave clearance to stand up from the seat and to fit the monitor stand you choose.</li>
</ul>
<h2>Screens and VR</h2>
<p>A single TV or monitor on a desk or the F-GT monitor stand is the usual starting point. Next Level Racing's official Elite freestanding triple-stand page lists three screens from 21 to 43 inches and the VESA patterns already cited on [[link:/racing/monitors-triple-screens-vr/|monitors, triples and VR]]. Measure the stand's current official footprint plus viewing distance; we have not invented a room width for triples.</p>
<p>Official PlayStation UK pages say PlayStation VR2 needs a PS5, is not compatible with PS4, and is not for use by children under age 12. We have not quoted an official play-area size from those pages, so follow PlayStation's current set-up guidance if you race in VR.</p>
<p>Example hardware totals that still exclude a room's flooring or decorating costs are on [[link:/racing/budget-sim-racing-rigs/|budget sim racing rigs]].</p>
<h2>Sources</h2><ul class="sources">
<li>Playseat Challenge ActiFit FAQ: https://www.playseat.com/en-us/pages/faq-challenge-actifit</li>
<li>Next Level Racing F-GT support page: https://support.nextlevelracing.com/hc/en-us/articles/13018208861199-Next-Level-Racing-F-GT-Cockpit-NLR-S010</li>
<li>Next Level Racing Elite Freestanding Triple Monitor Stand (NLR-E036) support page: https://support.nextlevelracing.com/hc/en-us/articles/13069802702351-Elite-Free-Standing-Triple-Monitor-Stand-Black-Edition-NLR-E036</li>
<li>PlayStation VR2 official UK product page: https://www.playstation.com/en-gb/ps-vr2/</li>
<li>Amazon UK listings checked on 24 Nov 2026 (Grefinity stand, Next Level Racing GTLite Pro and F-GT monitor stand).</li>
</ul>''',
)

COMPARE_TABLES = dict(
    path="/compare/launch-monitors-and-wheels/",
    direct_answer=(
        "How can you sort the listed launch monitors and wheels?",
        "Use the tables on this page. They are built from the Amazon UK catalogue on this site plus official or listing notes we have already cited: price snapshot, indoor or outdoor use, placement, and wheel platform. You can sort and filter them in the browser. Prices stay dated; they are not live quotes.",
    ),
    title="Sortable launch monitor and wheel comparison (UK)",
    short="Sortable tables",
    crumbs=COMP,
    type="article",
    description="Sortable, filterable UK launch monitor and wheel tables from dated Amazon prices and official placement or platform notes.",
    js=True,
    faq=[
        ("Are the prices live?", "No. Most hardware was checked on 24 Nov 2026. The Bushnell LPi and the Logitech G PRO wheel were fetched on 30 Nov 2026. Each row shows its snapshot date."),
        ("What does a placement filter mean?", "Behind means a radar unit that sits behind the golfer. Beside means a camera unit that sits next to the ball. Follow the official distance in the row, not the filter label alone."),
    ],
    related=[
        ("/compare/", "Compare brands hub", "The wider brand matrices."),
        ("/golf/launch-monitors/", "Launch monitor cards", "Full Amazon UK listings."),
        ("/racing/direct-drive-wheels/", "Wheel and pedal cards", "Full Amazon UK listings."),
        ("/compare/radar-vs-camera-launch-monitors/", "Radar vs camera", "Why placement changes the room you need."),
    ],
    body='''<p class="lede">These tables only include products we have listed, with placement, indoor or outdoor notes, and wheel platforms taken from official pages or from the listings we already cite. Sort a column or narrow the filters. JavaScript stays in your browser; nothing is sent to us.</p>
<div class="callout">Snapshot prices can change. Check Amazon for the figure that applies today. Indoor or outdoor labels say "Check official page" where we do not have a clear official setting to cite.</div>
<h2>Launch monitors</h2>
<div class="table-tools" data-table-tools="lm-compare">
  <div class="filter-bar" data-filter-group data-attr="data-placement" data-target="#lm-compare">
    <span class="filter-label">Placement</span>
    <button type="button" class="is-active" data-filter="all" aria-pressed="true">All</button>
    <button type="button" data-filter="behind" aria-pressed="false">Behind the ball</button>
    <button type="button" data-filter="beside" aria-pressed="false">Beside the ball</button>
  </div>
  <div class="filter-bar" data-filter-group data-attr="data-setting" data-target="#lm-compare">
    <span class="filter-label">Indoor or outdoor</span>
    <button type="button" class="is-active" data-filter="all" aria-pressed="true">All</button>
    <button type="button" data-filter="indoor" aria-pressed="false">Indoor only</button>
    <button type="button" data-filter="both" aria-pressed="false">Indoor and outdoor</button>
    <button type="button" data-filter="check" aria-pressed="false">Check official page</button>
  </div>
</div>
<div class="tbl"><table class="js-sort" id="lm-compare">
<thead><tr>
<th><button type="button" class="sort-btn" data-sort="name" data-type="text">Model</button></th>
<th><button type="button" class="sort-btn" data-sort="price" data-type="number">Price snapshot</button></th>
<th><button type="button" class="sort-btn" data-sort="checked" data-type="text">Checked</button></th>
<th><button type="button" class="sort-btn" data-sort="placement" data-type="text">Placement</button></th>
<th><button type="button" class="sort-btn" data-sort="setting" data-type="text">Indoor or outdoor</button></th>
<th>Software note</th>
</tr></thead>
<tbody>[[LM_COMPARE_ROWS]]</tbody>
</table></div>
<h2>Wheels and bases</h2>
<div class="table-tools" data-table-tools="wh-compare">
  <div class="filter-bar" data-filter-group data-attr="data-platform" data-target="#wh-compare">
    <span class="filter-label">Platform</span>
    <button type="button" class="is-active" data-filter="all" aria-pressed="true">All</button>
    <button type="button" data-filter="pc" aria-pressed="false">PC</button>
    <button type="button" data-filter="ps5" aria-pressed="false">PS5</button>
    <button type="button" data-filter="ps4" aria-pressed="false">PS4</button>
  </div>
</div>
<div class="tbl"><table class="js-sort" id="wh-compare">
<thead><tr>
<th><button type="button" class="sort-btn" data-sort="name" data-type="text">Model</button></th>
<th><button type="button" class="sort-btn" data-sort="price" data-type="number">Price snapshot</button></th>
<th><button type="button" class="sort-btn" data-sort="checked" data-type="text">Checked</button></th>
<th>What the listing includes</th>
<th><button type="button" class="sort-btn" data-sort="platform" data-type="text">Platform</button></th>
</tr></thead>
<tbody>[[WH_COMPARE_ROWS]]</tbody>
</table></div>
<p class="small">The Logitech G PRO row uses the 30 Nov 2026 snapshot and was usually dispatched within 3 to 7 months on that day. Pedals are sold separately on official Logitech G pages.</p>
<h2>Sources</h2><ul class="sources">
<li>Official and listing sources already cited on the launch monitor, wheel and comparison pages, including Garmin manuals, Shot Scope UK, Rapsodo FAQ, Square Golf UK, Bushnell LPi, SkyTrak, Fanatec EU CSL DD, MOZA R5 and Logitech G official pages.</li>
<li>Amazon UK prices: site-wide check 24 Nov 2026, with later 30 Nov 2026 snapshots on the Bushnell LPi and Logitech G PRO wheel.</li>
</ul>''',
)

SEARCH_PAGE = dict(
    path="/search/",
    direct_answer=(
        "How do you search this site?",
        "Use the search box in the header, or the form on this page. Results are filtered in your browser from a small index built when the site is generated. Nothing you type is sent to a third-party search engine by this page.",
    ),
    title="Search [[SITE_NAME]]",
    short="Search",
    crumbs=[],
    type="article",
    description="Search the UK home golf and sim racing guides on this site. Results are filtered in your browser from a small built-in index.",
    js=True,
    related=[
        ("/sitemap/", "HTML sitemap", "A full list of pages if you prefer to browse."),
        ("/faq/", "FAQ hub", "Short answers across golf and racing."),
        ("/compare/launch-monitors-and-wheels/", "Sortable tables", "Filter launch monitors and wheels."),
        ("/glossary/", "Glossary hub", "Smash factor, carry, spin axis and sim racing terms."),
    ],
    faq=[
        ("How does search work on this site?", "The form filters a small JSON index of page titles and short descriptions in your browser. Nothing you type is sent to a third-party search engine by this page."),
        ("What if JavaScript is off?", "You can still browse the [[link:/sitemap/|HTML sitemap]], which lists every page."),
        ("Where should you start if you are not sure of the words?", "The [[link:/glossary/|glossary hub]] defines launch monitor and sim racing terms from official lists."),
    ],
    body='''<p class="lede">Type a word or phrase such as ceiling height, putting mat or direct drive. Matches come from page titles and short descriptions in a JSON index written at build time.</p>
<form class="search-page-form" role="search" action="[[BP]]/search/" method="get">
<label for="search-q">Search guides</label>
<div class="search-page-row">
<input type="search" id="search-q" name="q" maxlength="120" autocomplete="off">
<button type="submit" class="btn">Search</button>
</div>
</form>
<p id="search-status" class="small" role="status" aria-live="polite">Enter a search to see matching pages.</p>
<ul id="search-results" class="search-results"></ul>
<p class="small">If JavaScript is off, you can still browse the [[link:/sitemap/|sitemap]].</p>''',
)

ROUND5_MORE_PAGES = [UNDER_1000, UNDER_2500, RUNNING, SCREEN_CARE, RACE_ROOM, COMPARE_TABLES, SEARCH_PAGE]
