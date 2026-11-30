# Round 12: long-tail UK golf and sim-racing guides, brand hubs, comparisons, internal links.
# Official or already-dated figures only. No blocked superlatives.

GOLF = [("Home golf", "/golf/")]
RACE = [("Sim racing", "/racing/")]
COMPARE = [("Compare", "/compare/")]

def _page(path, q, a, title, short, crumbs, desc, faq, related, body):
    return dict(path=path, direct_answer=(q, a), title=title, short=short, crumbs=crumbs,
                type="article", description=desc, faq=faq, related=related, body=body)

SQUARE = _page(
    "/golf/square-golf/",
    "What official Square Golf figures does this site record for a UK home bay?",
    "The official Square Golf UK Home page places the centre of a 15 x 15 cm hitting area 42 cm in front of the monitor and 23 cm to the right, with the unit on flat ground at the same height as the ball. Official FAQ wording is that the HOME Edition is indoor only and is not recommended outdoors, and that it should be kept out of direct sunlight, in a room with little or no sunlight, with the front of the monitor not facing sunlight. Official FAQ wording also says there is no monthly or annual subscription for basic practice, including the driving range, and that course simulation uses credits, with 1,000 welcome credits included. The official UK pricing page, read 30 Nov 2026, listed credits from £2.99 for 100 to £19.99 for 1,000, and the official UK store price for the Home unit was £699.99 on that date, with the official store also showing the unit as sold out. The Amazon UK indoor listing we checked on [[checked]] was [[price:square-golf-indoor]]. Those Home placement figures must not be assumed for Square Golf Omni.",
    "Square Golf Home launch monitor (UK official notes)",
    "Square Golf", GOLF,
    "Official Square Golf UK Home placement, indoor-only and credit notes, plus dated Amazon UK and official store prices. Not a review or a test.",
    [
        ("Where does Square Golf Home sit?", "Beside the ball. The official UK Home page places the centre of the 15 x 15 cm hitting area 42 cm in front of the monitor, when looking face-on, and 23 cm to the right, on flat ground at the same height as the ball."),
        ("Can you use the Home unit outdoors?", "No. Official FAQ wording is that the HOME Edition is indoor only and is not recommended outdoors. Keep it out of direct sunlight, in a room with little or no sunlight, and do not point the front of the monitor at sunlight."),
        ("Do the same placement figures apply to Square Golf Omni?", "No. The 42 cm and 23 cm figures are from the official UK Home page. We do not assume they apply to Omni. The Omni Amazon UK listing we checked sits beside the golfer; a retailer page already labelled on this site gives about 14 to 20 in from the tee, which is not an official Square figure."),
    ],
    [
        ("/golf/square-golf-vs-skytrak-st-max/", "Square Golf vs SkyTrak ST MAX", "Two indoor camera units, official placement side by side."),
        ("/golf/awesome-golf/", "Awesome Golf", "Official device list and dated UK price."),
        ("/golf/how-to-choose-a-golf-launch-monitor/", "How to choose a launch monitor", "Radar or camera, then software, then the dated price."),
    ],
    """<p class="lede">This hub gathers official Square Golf UK Home placement, indoor-only and credit notes already cited on this site, plus dated prices. It is not a review, and we have not tested the unit. Figures for the Home model must not be copied onto Omni.</p>
<h2>Official Home placement</h2>
<p>Square Golf Home is a beside-the-ball camera unit. The official UK Home page places the centre of the hitting area 42 cm in front of the monitor when looking face-on, and 23 cm to the right. The hitting area is 15 cm by 15 cm. The unit should sit on flat ground at the same height as the ball.</p>
<p>Official FAQ wording is that both right- and left-handed golfers are supported. You select handedness in the app, and the device may need to be repositioned when you switch. Width notes for a shared bay are on [[link:/golf/left-handed-golf-simulator-setup/|left-handed set-up]]. Lighting notes, including official Square sunlight wording, are on [[link:/golf/golf-simulator-lighting-and-glare/|lighting and glare]].</p>
<p>Official FAQ wording also describes Full Swing &amp; Putting on Square software. Putting length is covered on [[link:/golf/putting-at-home/|putting at home]] and [[link:/golf/putting-green-sizes/|putting green sizes]]. Alignment steps already cited are on [[link:/golf/launch-monitor-setup-and-alignment/|setup and alignment]].</p>
<h2>Indoor use, software and credits</h2>
<p>The official Square UK Home page and FAQ say the HOME Edition is indoor only and is not recommended outdoors. Official wording asks for a room with little or no sunlight, and that the front of the monitor should not face sunlight.</p>
<p>Official FAQ wording says there is no monthly or annual subscription for basic practice, including the driving range, and that course simulation uses a credit system, with 1,000 welcome credits included. The official UK pricing page, read 30 Nov 2026, listed credits from &pound;2.99 for 100 credits to &pound;19.99 for 1,000 credits.</p>
<p>Official GSPro support, read 30 Nov 2026, includes Square (Home) and Square Omni. Official Square FAQ wording also mentions third-party software, including GSPro and E6 CONNECT. See [[link:/golf/gspro/|GSPro]], [[link:/golf/e6-connect/|E6 CONNECT]], [[link:/golf/awesome-golf/|Awesome Golf]] and the [[link:/compare/golf-simulator-software-compatibility/|software compatibility]] matrix. We do not claim support that is not on those official lists.</p>
<h2>Dated prices, and a note on Omni</h2>
<p>The official UK store price for the Home unit was &pound;699.99 on 30 Nov 2026, labelled separately from Amazon, and the official store showed the unit as sold out that day. The Amazon UK indoor listing we checked on [[checked]] was [[price:square-golf-indoor]]. The Square Golf Omni listing we checked on the same Amazon UK date was [[price:square-golf-omni]]. Those are snapshots, not live quotes.</p>
[[p:square-golf-indoor]]
[[p:square-golf-omni]]
<p>A retailer page already labelled on this site gives an Omni side distance of about 14 to 20 in from the tee. That is a retailer figure, not an official Square measurement, and it is not a figure we treat as applying to the Home unit. If you are comparing another indoor camera unit, use [[link:/golf/square-golf-vs-skytrak-st-max/|Square Golf vs SkyTrak ST MAX]].</p>
<h2>Sources</h2><ul class="sources">
<li>Square Golf official UK Home page: https://squaregolf.co.uk/products/square-golf-home-launch-monitor</li>
<li>Square Golf official FAQ: https://squaregolf.com/pages/faq-gq</li>
<li>Square Golf official UK pricing page, read 30 Nov 2026: https://squaregolf.co.uk/pages/pricing</li>
<li>GSPro official supported-devices page, read 30 Nov 2026: https://gsprogolf.com/supported-launch-monitors/index.html</li>
<li>Amazon UK listings, prices checked [[checked]].</li>
<li>Shop Indoor Golf (retailer) Square Golf Omni side-distance note, labelled as a retailer figure: https://shopindoorgolf.com/products/square-omni-launch-monitor</li>
</ul>
"""
)

SHOT_SCOPE = _page(
    "/golf/shot-scope-lm1/",
    "What official Shot Scope LM1 figures does this site record?",
    "The official Shot Scope UK product page places the LM1 about 1.4 to 1.5 m (55 in) behind the ball. The same page describes a 3.5 inch screen and a free mobile app with no Shot Scope subscription, for range and net shot data, not virtual course play. The Amazon UK listing we checked on [[checked]] was [[price:shot-scope-lm1]]. Official GSPro support, read 30 Nov 2026, does not name the LM1, so we do not claim GSPro support. This is not a test or a rating.",
    "Shot Scope LM1 launch monitor (UK official notes)",
    "Shot Scope LM1", GOLF,
    "Official Shot Scope LM1 placement, free-app terms and the dated Amazon UK price. Behind-the-ball radar notes only, not a review.",
    [
        ("Where does the LM1 sit?", "Behind the ball. Shot Scope's official UK specification places it about 1.4 to 1.5 m (55 in) behind the ball."),
        ("Does the LM1 need a paid Shot Scope subscription?", "On the official UK terms we recorded, the LM1 mobile app is free with no subscription, for range and net shot data, not virtual course play."),
        ("Is the LM1 on the official GSPro list?", "No. The official GSPro supported-devices page we read on 30 Nov 2026 does not name the Shot Scope LM1, so we do not claim support."),
    ],
    [
        ("/golf/shot-scope-lm1-vs-garmin-r10/", "Shot Scope LM1 vs Garmin R10", "Two behind-the-ball units under £1,000, official placement side by side."),
        ("/golf/launch-monitors-under-1000/", "Launch monitors under £1,000", "Dated prices and official placement for the units in this band."),
        ("/golf/how-to-choose-a-golf-launch-monitor/", "How to choose a launch monitor", "Radar depth, camera width, then official software terms."),
    ],
    """<p class="lede">The Shot Scope LM1 is the lowest-priced launch monitor we list on Amazon UK, on the dated snapshots used on this site. The notes below are from Shot Scope's official UK product page and that dated listing. We have not tested the unit, and we do not invent course-simulation features that the official page does not describe.</p>
<h2>Official placement</h2>
<p>The LM1 is a behind-the-ball radar unit. Shot Scope's official UK specification places it about 1.4 to 1.5 m (55 in) behind the ball. That is a shorter behind-the-tee figure than Garmin's official Approach R10 range of 1.8 to 2.4 m, but both units still need room behind the tee plus space for the ball to reach a net. Compare those depths on [[link:/golf/shot-scope-lm1-vs-garmin-r10/|LM1 vs R10]] and the [[link:/golf/room-size-guide/|room size guide]].</p>
<p>If total indoor depth is tight, a beside-the-ball camera unit may fit official figures more easily. That choice is explained on [[link:/compare/radar-vs-camera-launch-monitors/|radar vs camera]] and [[link:/golf/how-to-choose-a-golf-launch-monitor/|how to choose a launch monitor]].</p>
<h2>Official app terms and dated price</h2>
<p>Shot Scope's official UK page describes a 3.5 inch screen on the unit and a free mobile app with no Shot Scope subscription, on the terms we recorded. That app is for range and net shot data, not virtual course play. Official membership and credit notes for other brands are on [[link:/compare/launch-monitor-subscriptions/|subscriptions]] and [[link:/golf/golf-simulator-running-costs/|running costs]].</p>
<p>The Amazon UK listing we checked on [[checked]] was [[price:shot-scope-lm1]]. That is a snapshot, not a live quote. A dated net-and-mat basket that uses this unit is on [[link:/golf/golf-simulators-under-1000/|simulators under £1,000]] and in the [[link:/golf/budget-builder/|budget builder]].</p>
[[p:shot-scope-lm1]]
<h2>Software we can and cannot cite</h2>
<p>The official GSPro supported-devices page, read 30 Nov 2026, does not name the Shot Scope LM1, so we do not claim GSPro support. Official ProTee TGC 2019 setup guides we found also do not include Shot Scope. See the [[link:/compare/golf-simulator-software-compatibility/|software compatibility]] matrix for the official lists we have recorded, including explicit “not found” cells.</p>
<p>Alignment and ball notes that apply to radar units generally are on [[link:/golf/launch-monitor-setup-and-alignment/|setup and alignment]] and [[link:/golf/golf-balls-for-a-simulator/|golf balls for a simulator]]. We have not recorded a Shot Scope-specific official ball product in the same way Garmin describes Titleist RCT for the R10, so we do not invent one.</p>
<h2>How official placement compares with other radar units we list</h2>
<p>Official Shot Scope placement is 1.4 to 1.5 m behind the ball. Official Garmin Approach R10 placement, already cited on this site, is 1.8 to 2.4 m behind the tee, with at least 2.4 m of ball flight to the net indoors. Those figures come from each maker's official page or manual. They are not a ranking, and they are not a room we have measured. Use the official figure that applies to the unit you are planning, then check the remaining flight to the net. Worked room checks are on the [[link:/golf/room-size-guide/|room size guide]].</p>
<h2>Sources</h2><ul class="sources">
<li>Shot Scope LM1 UK product page and specifications: https://shotscope.com/uk/shop/products/golf-launch-monitors/lm1-launch-monitor/</li>
<li>GSPro official supported-devices page, read 30 Nov 2026: https://gsprogolf.com/supported-launch-monitors/index.html</li>
<li>Amazon UK listing, price checked [[checked]].</li>
</ul>
"""
)

R10_VS_R50 = _page(
    "/golf/garmin-approach-r10-vs-r50/",
    "How do the Garmin Approach R10 and Approach R50 compare on official Garmin pages?",
    "The R10 is a behind-the-ball radar unit. Garmin's official owner's manual places it 1.8 to 2.4 m (6 to 8 ft) behind the tee, with at least 2.4 m (8 ft) of ball flight to the net indoors, and official Garmin wording says Home Tee Hero on the R10 runs through the Garmin Golf app on a phone or tablet. The R50 is a beside-the-ball camera unit. Garmin's official manual places it about 0.5 m (1.5 ft) to the side of the tee, and official Garmin wording describes a built-in 10 inch colour touchscreen, an HDMI output, and putting on Home Tee Hero with the R50. Official Garmin wording, dated 17 Oct 2025, also says the R50 can measure total spin and spin axis indoors and outdoors and can be used with any type of golf ball, while indoor radar spin measurement uses Titleist RCT balls. Amazon UK prices checked on [[checked]] were [[price:garmin-approach-r10]] for the R10 and [[price:garmin-approach-r50]] for the R50. This is not a test or a rating.",
    "Garmin Approach R10 vs Approach R50 (UK official specs)",
    "R10 vs R50", GOLF,
    "Official Garmin placement, screen, ball and Home Tee Hero notes for the Approach R10 and R50, plus Amazon UK prices dated on each product card.",
    [
        ("Which one needs more room depth?", "The R10. Official Garmin placement puts it 1.8 to 2.4 m behind the tee, with at least 2.4 m of ball flight to the net indoors. The R50 sits about 0.5 m beside the tee. Official Garmin wording is that the R50 requires less indoor space than the R10 because the radar unit needs to be behind you."),
        ("Does the R50 need a separate computer for Home Tee Hero?", "Official Garmin wording is that the built-in 10 inch colour touchscreen can serve as the simulator by itself, and that you can also connect a monitor or projector to the HDMI output. Home Tee Hero on the R10 runs through the Garmin Golf app on a phone or tablet."),
        ("Do they use the same golf ball indoors?", "Official Garmin wording is that you can use any type of golf ball with the R50. For indoor radar spin measurement on units such as the R10, Garmin describes Titleist RCT balls. Garmin and Titleist also describe RCT balls for indoor use with the R10."),
    ],
    [
        ("/golf/garmin-approach-r10/", "Garmin Approach R10", "Official behind-the-tee placement and the dated Amazon UK price."),
        ("/golf/garmin-approach-r50/", "Garmin Approach R50", "Official side placement, built-in screen, and the dated price."),
        ("/golf/how-to-choose-a-golf-launch-monitor/", "How to choose a launch monitor", "Radar depth versus camera width, then software."),
    ],
    """<p class="lede">Both units are Garmin launch monitors, but they sit in different places and show data on different screens. The comparison below uses Garmin's official manuals and Garmin's official 17 Oct 2025 blog on the two models, plus Amazon UK prices checked on [[checked]]. We have not tested either unit, and we do not rank them.</p>
<h2>Official placement and room</h2>
<div class="tbl"><table>
<thead><tr><th scope="col">Check</th><th scope="col">Approach R10</th><th scope="col">Approach R50</th></tr></thead>
<tbody>
<tr><th scope="row">How it tracks</th><td>Radar, behind the ball (official manual and official Garmin blog)</td><td>Three-camera system, beside the ball (official manual and official Garmin blog)</td></tr>
<tr><th scope="row">Placement (official)</th><td>1.8 to 2.4 m (6 to 8 ft) behind the tee, and at least 2.4 m (8 ft) of ball flight to the net indoors</td><td>About 0.5 m (1.5 ft) to the side of the tee, facing it. A Garmin staff forum reply, already cited, also asks for a full swing plus 2 x 2 ft clear in front of the R50</td></tr>
<tr><th scope="row">Indoor space, in Garmin's words</th><td>Needs official depth behind the golfer</td><td>Official Garmin wording: requires less space to set up indoors than the R10, because the radar unit needs to be behind you</td></tr>
<tr><th scope="row">Handedness</th><td>Stays behind the tee</td><td>A left-handed golfer usually needs the unit moved to the other side</td></tr>
</tbody>
</table></div>
<p>Worked room checks are on the [[link:/golf/room-size-guide/|room size guide]] and [[link:/golf/left-handed-golf-simulator-setup/|left-handed set-up]].</p>
<h2>Screen, software and balls</h2>
<div class="tbl"><table>
<thead><tr><th scope="col">Check</th><th scope="col">Approach R10</th><th scope="col">Approach R50</th></tr></thead>
<tbody>
<tr><th scope="row">Where you see the picture</th><td>Official Garmin wording: Home Tee Hero runs through the Garmin Golf app on a phone or tablet. The R10 requires a paired smartphone with that app</td><td>Official Garmin wording: a built-in 10 inch colour touchscreen can serve as the simulator by itself, and you can connect a monitor or projector to the HDMI output</td></tr>
<tr><th scope="row">Home Tee Hero</th><td>Official Garmin wording: virtual rounds on more than 43,000 courses, on both units, through the app on the R10</td><td>The same official course figure, on the built-in screen or on a connected display. Official wording also says you can putt with the R50 on Home Tee Hero</td></tr>
<tr><th scope="row">Spin, as Garmin describes it</th><td>Official Garmin wording: indoors, radar units measure total spin if you use Titleist RCT balls, and calculate spin axis from launch direction and club path</td><td>Official Garmin wording: can measure total spin and spin axis indoors and outdoors, and can be used with any type of golf ball. Face-to-path uses a tracking sticker</td></tr>
<tr><th scope="row">Club measurement, as Garmin describes it</th><td>Measures at the club head</td><td>Requires a sticker and measures the speed and path of that point on the club face</td></tr>
<tr><th scope="row">Battery, official Garmin wording</th><td>Up to 10 hours</td><td>Up to 4 hours</td></tr>
</tbody>
</table></div>
<p>A Garmin Golf membership is required for virtual rounds, as already recorded on [[link:/compare/launch-monitor-subscriptions/|subscriptions]]. We have not re-checked a UK membership price here. Official GSPro support, read 30 Nov 2026, includes both the Garmin Approach R10 and the Approach R50; see [[link:/golf/gspro/|GSPro]].</p>
<p>Official Garmin putting wording we can cite is for the R50 on Home Tee Hero. We still do not have a stable official page that describes putting support on the R10, so we do not claim it. See [[link:/golf/putting-at-home/|putting at home]].</p>
<h2>Dated Amazon UK prices</h2>
<p>On [[checked]] the R10 listing was [[price:garmin-approach-r10]] and the R50 listing was [[price:garmin-approach-r50]]. The R10 listing we used also said it was an international product sold from abroad, which may differ from a UK version. Listed sizes on those cards were 8.9 x 7.1 x 2.5 cm and 340 g for the R10, and 26.9 x 19.1 x 41.9 cm and 9 lb for the R50. Those listing facts sit beside the official battery figures above.</p>
[[p:garmin-approach-r10]]
[[p:garmin-approach-r50]]
<p>Brand hubs with the full source lists are [[link:/golf/garmin-approach-r10/|Approach R10]] and [[link:/golf/garmin-approach-r50/|Approach R50]]. To compare the R50 with another camera unit, see [[link:/golf/garmin-r50-vs-skytrak-st-max/|R50 vs SkyTrak ST MAX]]. To compare the R10 with another radar unit, see [[link:/golf/garmin-r10-vs-rapsodo-mlm2pro/|R10 vs MLM2PRO]] or [[link:/golf/shot-scope-lm1-vs-garmin-r10/|LM1 vs R10]].</p>
<h2>Sources</h2><ul class="sources">
<li>Garmin Approach R10 owner's manual, “Preparing for a Shot”: https://www8.garmin.com/manuals/webhelp/GUID-E2BBF6BE-4276-436F-B697-59ABEFD61933/EN-US/GUID-88F65277-47D4-403D-8F79-719CAA256D6B.html</li>
<li>Garmin Approach R50 owner's manual (PDF): https://www8.garmin.com/manuals/webhelp/GUID-D31AA1A2-C026-46EB-9699-FA94F1E8AF0B/EN-US/Approach_R50_OM_EN-US.pdf</li>
<li>Garmin official blog, three differences between the Approach R50 and R10, 17 Oct 2025: https://www.garmin.com/en-US/blog/outdoor/3-key-differences-between-garmin-approach-r50-and-r10/</li>
<li>Garmin forum reply from Garmin staff on R50 room space: https://forums.garmin.com/outdoor-recreation/golf/f/approach-r50/404415/room-dimensions</li>
<li>Garmin newsroom note on Approach R10 and Titleist RCT: https://www.garmin.com/en-US/newsroom/press-release/sports-fitness/garmin-announces-approach-r10-integration-with-titleist-golf-balls/</li>
<li>Amazon UK listings, prices checked [[checked]].</li>
</ul>
"""
)

CHOOSE = _page(
    "/golf/how-to-choose-a-golf-launch-monitor/",
    "How should you choose a golf launch monitor for a UK home bay?",
    "Measure the room first, then choose a monitor type that fits official placement, then check official software and subscription terms, then look at dated prices. Behind-the-ball radar units need official depth behind the tee plus ball flight: Shot Scope LM1 about 1.4 to 1.5 m, Garmin Approach R10 1.8 to 2.4 m plus at least 2.4 m to the net, and Rapsodo MLM2PRO 7.5 ft behind, at least 8 ft to the net, a little more than 15 ft total (official FAQ, 30 Nov 2026). Beside-the-ball camera units need official side placement and lighting, for example Garmin Approach R50 about 0.5 m beside the tee, and Square Golf Home 42 cm in front and 23 cm to the right in a 15 x 15 cm zone. This page is a decision order, not a ranking.",
    "How to choose a golf launch monitor (UK)",
    "Choose a launch monitor", GOLF,
    "A UK decision order for choosing a home launch monitor: measure official placement first, then software terms, then dated Amazon UK prices. Not a ranking.",
    [
        ("Should you choose a model before measuring the room?", "No. Official placement figures differ by model. Use the measuring checklist first, then decide whether a behind-the-ball or beside-the-ball unit can meet those figures."),
        ("Do all units need a paid membership?", "No. Shot Scope's official UK terms for the LM1 app had no subscription for range and net data. Square Golf's official UK pricing page has no monthly subscription; course play uses credits. Garmin listings and official notes say virtual rounds need an active Garmin Golf membership. Check each official page."),
        ("Is this a ranked list?", "No. It is a reading and decision order that uses official placement and official software terms already cited on this site, plus dated prices. We have not tested the units and we do not score them."),
    ],
    [
        ("/golf/planning-a-home-golf-simulator/", "Planning a home golf simulator", "Measure, then choose a monitor type, then a net or enclosure."),
        ("/compare/radar-vs-camera-launch-monitors/", "Radar vs camera", "Official depth versus official side placement."),
        ("/golf/launch-monitors/", "Launch monitors hub", "The units we list, with dated Amazon UK prices."),
    ],
    """<p class="lede">Choose the launch monitor after you have measured the room, not before. Official placement, lighting and software terms decide what can actually go in the space. Dated prices come last. This is a decision order, not a product ranking, and we have not tested the units.</p>
<h2>1. Measure against official figures</h2>
<p>Measure ceiling height from the hitting mat to the lowest obstruction, then width and depth, including door swings and any area a car still uses. Official SkyTrak figures, from the plan-your-space page re-read 30 Nov 2026, are a 10 ft ceiling that typically offers ample clearance, many golfers saying 9 ft is enough, 12 ft of width generally suggested, plus 1 to 2 ft of extra width for a shared bay, and a 17 ft comfortable room depth from SkyTrak's experience. Official Rapsodo FAQ wording, read 30 Nov 2026, is 7.5 ft behind the ball, at least 8 ft to the net, and a little more than 15 ft total. Use the [[link:/golf/room-measuring-checklist/|room measuring checklist]] and the [[link:/golf/room-size-guide/|room size guide]].</p>
<p>If the remaining depth cannot meet official behind-the-ball totals, look at a camera unit before you look at a radar unit. If the remaining width cannot meet official side placement and swing room, do not assume a camera unit will fit either. A slow driver swing test from the intended hitting spot is still required; we do not invent a lower swing height for irons.</p>
<h2>2. Match the monitor type to that space</h2>
<div class="tbl"><table>
<thead><tr><th scope="col">Type</th><th scope="col">Official placement already cited</th><th scope="col">Examples on this site</th></tr></thead>
<tbody>
<tr><th scope="row">Radar, behind the ball</th><td>Shot Scope LM1 about 1.4 to 1.5 m behind the ball. Garmin R10 1.8 to 2.4 m behind the tee plus at least 2.4 m of ball flight. Rapsodo MLM2PRO 7.5 ft behind, at least 8 ft to the net, a little more than 15 ft total</td><td>[[link:/golf/shot-scope-lm1/|Shot Scope LM1]], [[link:/golf/garmin-approach-r10/|Garmin Approach R10]], [[link:/golf/rapsodo-mlm2pro/|Rapsodo MLM2PRO]]</td></tr>
<tr><th scope="row">Camera, beside the ball</th><td>Garmin R50 about 0.5 m beside the tee. Square Golf Home: hitting-area centre 42 cm in front and 23 cm to the right, 15 x 15 cm zone. SkyTrak ST MAX sits beside the ball, with a 4 x 4 in hitting zone; SkyTrak does not publish an official side-distance on the pages we cite</td><td>[[link:/golf/garmin-approach-r50/|Garmin Approach R50]], [[link:/golf/square-golf/|Square Golf Home]], [[link:/golf/skytrak-st-max/|SkyTrak ST MAX]]</td></tr>
</tbody>
</table></div>
<p>Indoor-only wording matters too. Official Square FAQ wording says the HOME Edition is indoor only. Official Bushnell pages separate Launch Pro (indoor and outdoor) from LPi (indoor only). Official Garmin wording describes the R50 for indoor and outdoor use, and the R10 for indoor or range use in the listing we checked. See [[link:/golf/golf-simulator-garden-room/|garden rooms]] if the space is an outbuilding.</p>
<h2>3. Read official software and membership terms</h2>
<p>A free range app is not the same as official course-simulation support. Shot Scope's official UK terms for the LM1 cover range and net data, not virtual course play. Square Golf official credits are for course play after free basic practice. Garmin virtual rounds need a Garmin Golf membership, on the terms already recorded. SkyTrak, Bushnell and Uneekor have official membership or package notes on [[link:/compare/launch-monitor-subscriptions/|subscriptions]] and [[link:/golf/golf-simulator-running-costs/|running costs]].</p>
<p>If you want GSPro, start with the official supported-devices list, read 30 Nov 2026: it includes the Garmin R10 and R50, Rapsodo MLM2PRO, Square Home and Omni, Uneekor EYE MINI and LITE, Foresight GC3, Bushnell Launch Pro and FlightScope Mevo+, and it names SkyTrak as not officially supported. The Shot Scope LM1 is not on that list. See [[link:/golf/gspro/|GSPro]] and [[link:/compare/golf-simulator-software-compatibility/|software compatibility]]. A Windows 10 or 11 PC is required for GSPro; see [[link:/golf/golf-simulator-computer-and-devices/|computers and devices]].</p>
<h2>4. Only then look at dated prices</h2>
<p>Amazon UK snapshots on [[checked]] included Shot Scope LM1 at [[price:shot-scope-lm1]], Garmin Approach R10 at [[price:garmin-approach-r10]], Rapsodo MLM2PRO at [[price:rapsodo-mlm2pro]], Square Golf indoor at [[price:square-golf-indoor]], SkyTrak ST MAX at [[price:skytrak-st-max]], and Garmin Approach R50 at [[price:garmin-approach-r50]]. A later check on 30 Nov 2026 added the Bushnell Golf LPi Circle B Edition at [[price:bushnell-lpi]]. Those are planning snapshots, not live quotes and not a ranking.</p>
<p>Worked baskets are on [[link:/golf/budget-golf-simulator-builds/|budget builds]], [[link:/golf/golf-simulators-under-1000/|under £1,000]] and [[link:/golf/golf-simulators-under-2500/|under £2,500]]. You can add a dated total yourself on the [[link:/golf/budget-builder/|budget builder]], which still excludes a computer or tablet.</p>
<p>Head-to-head pages that stay with official specs include [[link:/golf/garmin-approach-r10-vs-r50/|R10 vs R50]], [[link:/golf/shot-scope-lm1-vs-garmin-r10/|LM1 vs R10]], [[link:/golf/garmin-r10-vs-rapsodo-mlm2pro/|R10 vs MLM2PRO]], [[link:/golf/square-golf-vs-skytrak-st-max/|Square Golf vs ST MAX]], [[link:/golf/garmin-r50-vs-skytrak-st-max/|R50 vs ST MAX]] and [[link:/golf/skytrak-st-max-vs-rapsodo-mlm2pro/|ST MAX vs MLM2PRO]].</p>
<h2>Sources</h2><ul class="sources">
<li>Official placement, membership and software sources already cited on the brand hubs, room size guide, and software compatibility page on this site, including Garmin, Shot Scope, Square Golf, SkyTrak, Rapsodo and GSPro pages read or recorded as dated on those guides.</li>
<li>Amazon UK listings, prices checked [[checked]], plus the Bushnell LPi check on 30 Nov 2026.</li>
</ul>
"""
)

SHARED_GARAGE = _page(
    "/golf/golf-simulator-in-a-shared-garage/",
    "Can you put a golf simulator in a UK garage that still has to take a car?",
    "Yes, if the floor that remains after the car is parked still meets official placement figures, and if the swing, net or screen cannot hit the car, glass or the door mechanism. Measure the remaining width and depth, then the lowest obstruction from the hitting mat, usually a door track, opener or beam. Official figures to compare include SkyTrak's generally suggested 12 ft of width, plus 1 to 2 ft for a shared bay, and a 17 ft comfortable room depth from SkyTrak's experience (plan-your-space page, re-read 30 Nov 2026), Rapsodo official FAQ wording of a little more than 15 ft total (30 Nov 2026), Garmin R10 1.8 to 2.4 m behind the tee plus at least 2.4 m of ball flight, and Garmin R50 about 0.5 m beside the tee. We do not invent a standard car length or a standard UK garage size. This is a measuring and safety order, not a layout we have tested.",
    "Golf simulator in a shared UK garage",
    "Shared garage", GOLF,
    "How to measure a UK garage that still parks a car against official launch-monitor space figures. Safety and keep-dry notes, no invented car size.",
    [
        ("Do you publish a standard car length to subtract from the garage?", "No. Measure the remaining floor after the car is in its usual place, including doors, mirrors and the path you use to walk around it. Then compare that remaining width and depth with official placement figures."),
        ("What if the remaining depth is shorter than official radar totals?", "Then a behind-the-ball radar unit may not meet official figures while the car is parked. A beside-the-ball camera unit can be the next official check, but only if the remaining width, lighting and swing room still work. A net may fit a short garage more easily than SkyTrak's official 17 ft comfortable room depth (plan-your-space page, re-read 30 Nov 2026)."),
        ("Is it safe to hit toward a parked car?", "No. Plan the hitting direction so a miss or a rebound cannot reach the car, windows, lights or the door mechanism. Official safety notes are on the safety and neighbours guide. We have not tested a shared-garage layout."),
    ],
    [
        ("/golf/garage-golf-simulator/", "Garage golf simulator", "Door tracks, damp, electrics and official space figures."),
        ("/golf/golf-simulator-safety-and-neighbours/", "Safety and neighbours", "Rebound, glass and shared spaces."),
        ("/golf/how-to-choose-a-golf-launch-monitor/", "How to choose a launch monitor", "Match official placement to the remaining floor."),
    ],
    """<p class="lede">A garage that still parks a car can take a practice bay only if the remaining floor meets official placement figures and the swing cannot reach the car or the door gear. Measure the space that is actually left. We do not invent a standard UK garage size or a standard car length, and we have not tested a shared-garage layout.</p>
<h2>Measure the remaining floor, not the empty garage</h2>
<p>Park the car where it usually sits. Then measure:</p>
<ol>
<li>The remaining width and depth, including wing mirrors, opening doors, and the path you use to walk around the car.</li>
<li>Ceiling height from the top of the hitting mat to the lowest obstruction, usually a door track, opener or beam, at the intended tee.</li>
<li>The route the door takes when it opens, so a net, enclosure or projector mount is not in that path.</li>
</ol>
<p>Compare those remaining figures with official placement already cited on this site. SkyTrak's official plan-your-space page, re-read 30 Nov 2026, generally suggests 12 ft of width, plus 1 to 2 ft of extra width for a shared left- and right-handed bay, says a 10 ft ceiling typically offers ample clearance and that many golfers say 9 ft is enough, and, from SkyTrak's experience, a 17 ft room depth offers a comfortable and spacious setting. Official Rapsodo FAQ wording, read 30 Nov 2026, is 7.5 ft behind the ball, at least 8 ft to the net, and a little more than 15 ft total. Garmin's official R10 placement is 1.8 to 2.4 m behind the tee plus at least 2.4 m of ball flight. Garmin's official R50 placement is about 0.5 m beside the tee. Square Golf official Home placement is a 15 x 15 cm zone 42 cm in front and 23 cm to the right of the monitor. Shot Scope's official LM1 placement is about 1.4 to 1.5 m behind the ball.</p>
<p>A typical single garage is often described on this site as around 2.4 to 3 m wide. That is an example used for planning, not an official UK garage standard. Always use your measured remaining floor. See the [[link:/golf/room-size-guide/|room size guide]], [[link:/golf/garage-golf-simulator/|garage golf simulator]] and [[link:/golf/how-to-measure-a-golf-simulator-room/|how to measure a room]].</p>
<h2>If the remaining depth is short</h2>
<p>Official behind-the-ball totals can be the first limit once a car is taking length. If the remaining depth is under a little more than 15 ft, official Rapsodo indoor total, or cannot fit the official R10 behind-the-tee plus ball-flight lengths, a radar unit may only work if the car is rolled out before practice. A beside-the-ball camera unit still needs official side width, lighting and swing room. Official Square wording also asks for little or no sunlight, which is a real garage-door issue.</p>
<p>If SkyTrak's official 17 ft comfortable room depth (plan-your-space page, re-read 30 Nov 2026) will not fit, start with a net rather than a full screen bay. Official SimSpace guidance already cited on this site is a 12 to 16 in gap from the screen or net to the wall, and a 10 to 12 ft standing distance. See [[link:/golf/enclosure-vs-open-bay/|enclosure vs open bay]] and [[link:/golf/golf-net-vs-impact-screen/|net vs impact screen]].</p>
<h2>Safety, damp and electrics</h2>
<p>Do not hit toward the car, windows, stored gear, lights or the door mechanism. Leave official wall gaps, and think about rebound from a net or screen in a narrow remaining aisle. Neighbour and shared-space notes, without invented decibel figures, are on [[link:/golf/golf-simulator-safety-and-neighbours/|safety and neighbours]] and [[link:/golf/golf-simulator-noise-and-neighbours/|noise and neighbours]].</p>
<p>Keep electronics dry. Official ST MAX care notes say not to allow the unit to get wet and not to expose it to extreme temperatures. Damp walls and floors are covered on [[link:/golf/damp-garage-golf-simulator/|damp UK garages]]. New sockets, lighting or an extractor are work for a qualified electrician; see [[link:/golf/garage-electrics-for-a-golf-simulator/|garage electrics]] and [[link:/golf/golf-simulator-power-and-ventilation/|power and ventilation]].</p>
<p>If the same garage also has to take a sim racing rig, official cockpit footprints are a separate measurement. Do not add a car, a bay and a cockpit into one invented official total. See [[link:/racing/golf-and-sim-racing-in-one-room/|golf bay and sim racing in one room]].</p>
<h2>Sources</h2><ul class="sources">
<li>SkyTrak, plan your space: https://www.skytrakgolf.com/pages/plan-your-space</li>
<li>SkyTrak ST MAX user guide (PDF): https://resources.skytrakgolf.com/hubfs/ST%20MAX%20USER%20GUIDE.pdf</li>
<li>Rapsodo golf FAQ, read 30 Nov 2026: https://rapsodo.com/pages/frequently-asked-golf-questions-faq</li>
<li>Garmin Approach R10 owner's manual, “Preparing for a Shot”: https://www8.garmin.com/manuals/webhelp/GUID-E2BBF6BE-4276-436F-B697-59ABEFD61933/EN-US/GUID-88F65277-47D4-403D-8F79-719CAA256D6B.html</li>
<li>Garmin Approach R50 owner's manual (PDF): https://www8.garmin.com/manuals/webhelp/GUID-D31AA1A2-C026-46EB-9699-FA94F1E8AF0B/EN-US/Approach_R50_OM_EN-US.pdf</li>
<li>Square Golf official UK Home page: https://squaregolf.co.uk/products/square-golf-home-launch-monitor</li>
<li>Shot Scope LM1 UK product page: https://shotscope.com/uk/shop/products/golf-launch-monitors/lm1-launch-monitor/</li>
<li>SimSpace official gap and standing-distance figures already cited on the enclosure, impact-screen and room guides on this site.</li>
</ul>
"""
)

COMPUTERS = _page(
    "/golf/golf-simulator-computer-and-devices/",
    "What computer or device does a home golf simulator need, on official pages?",
    "It depends on the software. Official GSPro wording, re-read 30 Nov 2026, is that GSPro is only available for Windows PCs, on Windows 10 or Windows 11, and is not available for macOS or iOS. The same official FAQ lists recommended hardware for 1080p and 4K play, quoted below as published; we have not tested those specifications. Official Garmin wording is that Home Tee Hero on the Approach R10 runs through the Garmin Golf app on a phone or tablet, and that the Approach R50 built-in 10 inch touchscreen can serve as the simulator by itself. Shot Scope and Square official notes already cited describe mobile apps. This site's budget builder still excludes a computer or tablet, and we do not list computer prices.",
    "Golf simulator computers and devices (UK)",
    "Computers and devices", GOLF,
    "Official GSPro Windows 10 or 11 hardware wording, plus official phone, tablet and built-in screen notes. Not a PC test, and no computer prices.",
    [
        ("Can you run GSPro on a Mac or an iPad?", "No. Official GSPro FAQ wording, re-read 30 Nov 2026, is that GSPro is only available for Windows PCs, and that it is not currently available for macOS or iOS."),
        ("Do you have to buy a gaming PC for every launch monitor?", "No. Official Garmin wording is that the Approach R50 built-in 10 inch touchscreen can serve as the simulator by itself. Home Tee Hero on the R10 runs through the Garmin Golf app on a phone or tablet. Official Shot Scope and Square notes already cited also describe mobile apps. GSPro is the package that officially requires a Windows 10 or 11 PC."),
        ("Do you sell or price computers on this site?", "No. We have not checked computer or laptop listings, and the budget builder excludes a computer or tablet. Official GSPro hardware figures are quoted as published, without a sterling price."),
    ],
    [
        ("/golf/gspro/", "GSPro", "Official support list and the $250 a year price, read 30 Nov 2026."),
        ("/compare/golf-simulator-software-compatibility/", "Software compatibility", "Official GSPro, E6 CONNECT, Awesome Golf and TGC 2019 lists."),
        ("/golf/garmin-approach-r10-vs-r50/", "Garmin R10 vs R50", "Official Home Tee Hero screen and app notes."),
    ],
    """<p class="lede">The device you need follows the software, not the other way around. Some official maker apps run on a phone or tablet, or on a built-in screen. GSPro officially needs a Windows 10 or 11 PC. The figures below are quoted from official pages. We have not tested a computer, and we do not list computer prices.</p>
<h2>Official GSPro device and hardware wording</h2>
<p>Official GSPro FAQ wording, re-read 30 Nov 2026 on the same supported-devices page already used on this site, is that GSPro requires a Windows PC (Windows 10 or Windows 11) and is not currently available for macOS or iOS. The same FAQ lists three hardware tiers. We quote them as published and have not tested them. The minimum tier is printed as “GTX 3060”; that is GSPro's wording, not a card name we have verified.</p>
<div class="tbl"><table>
<thead><tr><th scope="col">Official GSPro label, as published</th><th scope="col">Free space</th><th scope="col">Graphics, as printed</th><th scope="col">Memory</th><th scope="col">Also listed</th></tr></thead>
<tbody>
<tr><th scope="row">Recommended minimum hardware for 1080p play</th><td>10GB</td><td>GTX 3060 (as printed)</td><td>16GB</td><td>Stable internet connection; Ethernet port and/or Bluetooth depending on the launch monitor</td></tr>
<tr><th scope="row">Recommended hardware for a great 1080p experience</th><td>20GB</td><td>RTX 3070/3060ti GPU</td><td>16GB</td><td>Not listed on this FAQ tier</td></tr>
<tr><th scope="row">Recommended hardware for a great 4k experience</th><td>20GB</td><td>RTX 3080 (or better) GPU</td><td>32GB</td><td>Not listed on this FAQ tier</td></tr>
</tbody>
</table></div>
<p>Official GSPro pricing already dated on this site is $250 a year, read 30 Nov 2026. We do not convert that figure to sterling. Supported launch monitors and maker prerequisites are on [[link:/golf/gspro/|GSPro]] and the [[link:/compare/golf-simulator-software-compatibility/|software compatibility]] matrix. The official FAQ also links a longer knowledge-base hardware list; we have not copied that longer list here.</p>
<h2>Phones, tablets and built-in screens</h2>
<p>Not every official software path needs a Windows PC:</p>
<ul>
<li>Official Garmin wording is that Home Tee Hero on the Approach R10 runs through the Garmin Golf app on a phone or tablet, and that the R10 requires a paired smartphone with that app.</li>
<li>Official Garmin wording is that the Approach R50 built-in 10 inch colour touchscreen can serve as the simulator by itself, and that you can also connect a monitor or projector to the HDMI output.</li>
<li>Shot Scope's official UK page describes a mobile app for LM1 range and net data.</li>
<li>Official Square FAQ wording describes an app, including handedness selection, and credits for course play.</li>
</ul>
<p>Official minimum computer lists for Awesome Golf (Windows help page, updated 26 Nov 2026) and TGC 2019 (ProTee support, dated 27 Sep 2024) are on their hubs. We have not recorded a dated official computer list for E6 CONNECT, so we do not invent one. Those official device lists, where we have them, stay on their hubs: [[link:/golf/e6-connect/|E6 CONNECT]], [[link:/golf/awesome-golf/|Awesome Golf]] and [[link:/golf/tgc-2019/|TGC 2019]].</p>
<h2>What this means for a UK budget</h2>
<p>The [[link:/golf/budget-builder/|budget builder]] and the dated baskets on [[link:/golf/budget-golf-simulator-builds/|budget builds]] still exclude a computer or tablet, delivery, and any licence we have not dated. If you plan to use GSPro, add a Windows 10 or 11 PC that you have checked against the official FAQ, in addition to the hardware total. Power and sockets for a PC, projector and launch monitor are planning items on [[link:/golf/golf-simulator-power-and-ventilation/|power and ventilation]]; any new circuit is work for a qualified electrician.</p>
<p>Official software compatibility, including units that are not on the GSPro list, is on [[link:/golf/golf-simulator-software/|golf simulator software]].</p>
<h2>Sources</h2><ul class="sources">
<li>GSPro official page (Windows 10 or 11, not macOS or iOS, published hardware tiers, $250 a year), re-read 30 Nov 2026: https://gsprogolf.com/supported-launch-monitors/index.html</li>
<li>Garmin official blog, three differences between the Approach R50 and R10, 17 Oct 2025: https://www.garmin.com/en-US/blog/outdoor/3-key-differences-between-garmin-approach-r50-and-r10/</li>
<li>Shot Scope LM1 UK product page: https://shotscope.com/uk/shop/products/golf-launch-monitors/lm1-launch-monitor/</li>
<li>Square Golf official FAQ: https://squaregolf.com/pages/faq-gq</li>
</ul>
"""
)

GT_VS_FORMULA = _page(
    "/racing/gt-vs-formula-seating/",
    "What official difference is there between GT and Formula seating on the cockpits this site lists?",
    "The Next Level Racing F-GT official support page already cited on this site gives two footprints for the same cockpit: 140 x 60 x 125 cm in the GT position, and 170 x 60 x 100 cm in the Formula position, with a 130 kg maximum. Those are official sizes for two sitting positions on one frame, not two different products, and not a joint-angle test we have run. The official Playseat Challenge ActiFit size already cited is 136 x 54 x 96 cm and 9 kg; we have not recorded official GT and Formula positions for that folding seat. Tape both F-GT footprints if you are choosing that frame, including space to get in and out.",
    "GT vs Formula sim racing seating (UK)",
    "GT vs Formula seating", RACE,
    "Official Next Level Racing F-GT GT and Formula footprints, plus the official Playseat Challenge size. No invented joint angles or ratings.",
    [
        ("Are the official F-GT GT and Formula figures two different cockpits?", "No. They are two official sitting positions on the same Next Level Racing F-GT frame: 140 x 60 x 125 cm in GT, and 170 x 60 x 100 cm in Formula, with a 130 kg maximum."),
        ("Which position is shorter in official length?", "The official GT position is 140 cm long. The official Formula position is 170 cm long. Formula is also listed at 100 cm high, against 125 cm in GT. Measure the position you will actually use, and leave space to get in and out."),
        ("Does the Playseat Challenge have official GT and Formula positions?", "We have not recorded official GT and Formula positions for the Challenge. The official size we cite is 136 x 54 x 96 cm and 9 kg. Do not assume the F-GT figures apply to it."),
    ],
    [
        ("/racing/next-level-racing-vs-playseat/", "Next Level Racing vs Playseat", "Official footprints and dated prices for the frames we list."),
        ("/racing/sim-racing-seating-position/", "Seating position", "A checklist after the mount is decided, with no invented angles."),
        ("/racing/sim-racing-room-size/", "Sim racing room size", "Official sizes and doorway checks."),
    ],
    """<p class="lede">GT and Formula here means two official sitting positions on the Next Level Racing F-GT, not a ranking of racing styles and not a set of joint angles we have measured. The Playseat Challenge official size is listed separately, because we have not recorded official GT and Formula positions for that folding seat.</p>
<h2>Official F-GT footprints</h2>
<div class="tbl"><table>
<thead><tr><th scope="col">Position, official NLR wording</th><th scope="col">Official size already cited</th><th scope="col">Official maximum</th></tr></thead>
<tbody>
<tr><th scope="row">GT</th><td>140 x 60 x 125 cm</td><td>130 kg, for the F-GT frame</td></tr>
<tr><th scope="row">Formula</th><td>170 x 60 x 100 cm</td><td>The same 130 kg official maximum</td></tr>
</tbody>
</table></div>
<p>The Formula position is 30 cm longer on those official figures, and 25 cm lower. If the room or a doorway is tight, tape 170 x 60 cm as well as 140 x 60 cm, and include space to get in and out. Official Next Level Racing wording already cited on this site also says the F-GT includes strengthening kits for direct drive wheels. Check that wording against the wheel you plan to fit, on [[link:/racing/direct-drive-vs-belt/|direct drive vs belt]] and [[link:/racing/wheelbase-torque/|wheelbase torque]].</p>
[[p:nlr-f-gt]]
<p>The Amazon UK price we checked on [[checked]] is on the card above. That snapshot does not change the official footprints.</p>
<h2>What we do not invent</h2>
<p>We do not publish hip, knee or pedal angles, and we do not treat one position as a better fit for a named game. Official seating checks that you can make after the frame is chosen, without invented angles, are on [[link:/racing/sim-racing-seating-position/|seating position]]. The illustrative seating diagram on that guide is labelled as illustrative and not to scale.</p>
<p>The official Playseat Challenge ActiFit size already cited is 136 x 54 x 96 cm and 9 kg. We have not recorded official packed size, and we have not recorded official GT and Formula positions for that seat. Do not apply the F-GT 140 cm or 170 cm figures to it. See [[link:/racing/folding-sim-racing-rigs/|folding sim racing rigs]] and [[link:/racing/next-level-racing-vs-playseat/|Next Level Racing vs Playseat]].</p>
[[p:playseat-challenge]]
<p>Room, doorway and spare-room checks that use these official footprints are on [[link:/racing/sim-racing-room-size/|room size]] and [[link:/racing/sim-racing-in-a-spare-room/|sim racing in a spare room]]. A desk or wheel-stand path, including the listed Grefinity stand at 57.4 x 48 x 80 cm, is on [[link:/racing/desk-setup-vs-cockpit/|desk setup vs cockpit]].</p>
<h2>Sources</h2><ul class="sources">
<li>Next Level Racing F-GT support page: https://support.nextlevelracing.com/hc/en-us/articles/13018208861199-Next-Level-Racing-F-GT-Cockpit-NLR-S010</li>
<li>Playseat Challenge ActiFit FAQ: https://www.playseat.com/en-us/pages/faq-challenge-actifit</li>
<li>Amazon UK listings, prices checked [[checked]].</li>
</ul>
"""
)

G923_VS_T300 = _page(
    "/racing/logitech-g923-vs-thrustmaster-t300/",
    "How do the Logitech G923 and Thrustmaster T300 RS GT compare on official pages and dated prices?",
    "Both are wheel-and-pedal sets we list for PlayStation and PC, and neither is described as a direct drive base on the official pages we cite. Logitech's official G923 page lists a 2.3 Nm TRUEFORCE system and does not call the G923 a direct drive base. Thrustmaster's official T300RS series page, which covers the T300RS GT, describes a dual-belt system linked to a 25 W brushless motor, with Hall-effect magnetic sensors listed at up to 16-bit resolution. We have not recorded an official newton-metre figure for the T300 RS GT, so we do not invent one. Amazon UK prices checked on [[checked]] were [[price:logitech-g923]] for the G923 and [[price:thrustmaster-t300-rs-gt]] for the T300 RS GT. This is not a test or a rating.",
    "Logitech G923 vs Thrustmaster T300 RS GT (UK)",
    "G923 vs T300", RACE,
    "Official Logitech G923 2.3 Nm TRUEFORCE and Thrustmaster T300 RS GT dual-belt notes, plus Amazon UK prices dated on each product card. Not a feel test.",
    [
        ("Is either of these a direct drive wheel?", "Not on the official pages we cite. The official G923 page lists a 2.3 Nm TRUEFORCE system and does not describe that wheel as direct drive. The official T300RS page describes a dual-belt system linked to a 25 W brushless motor."),
        ("Why is there no newton-metre figure for the T300 RS GT?", "We have not recorded an official peak-torque figure in newton-metres for that set. A 25 W motor rating is not the same kind of number as a peak-torque rating, and we do not convert one into the other."),
        ("What did they cost on Amazon UK?", "On [[checked]] the G923 was [[price:logitech-g923]] and the T300 RS GT was [[price:thrustmaster-t300-rs-gt]]. Both listings we checked include a pedal set. Those are snapshots, not live quotes."),
    ],
    [
        ("/racing/logitech-g/", "Logitech G", "G923, RS50 and G PRO official notes and dated prices."),
        ("/racing/thrustmaster-t300-rs-gt/", "Thrustmaster T300 RS GT", "Official belt-drive wording and the dated price."),
        ("/racing/direct-drive-vs-belt/", "Direct drive vs belt", "Official drive-type wording, including these two kits."),
    ],
    """<p class="lede">These two kits are the belt- or non-direct-drive wheel-and-pedal sets most often compared on this site. The notes below are from official maker pages and Amazon UK prices checked on [[checked]]. We have not tested the wheels, and we do not rank how they feel.</p>
<h2>Official drive type and motor figures</h2>
<div class="tbl"><table>
<thead><tr><th scope="col">Check</th><th scope="col">Logitech G923</th><th scope="col">Thrustmaster T300 RS GT</th></tr></thead>
<tbody>
<tr><th scope="row">Official drive-type wording</th><td>Official G923 page: a 2.3 Nm TRUEFORCE racing system. TRUEFORCE is described there as force feedback tied to in-game physics. The page does not call the G923 a direct drive base</td><td>Official T300RS series page, which covers the T300RS GT: a dual-belt system linked to a 25 W brushless motor, with Hall-effect (H.E.A.R.T) magnetic sensors listed at up to 16-bit resolution</td></tr>
<tr><th scope="row">Official peak torque we can cite</th><td>2.3 Nm, on the official G923 page</td><td>Not recorded. We do not invent a newton-metre figure, and we do not treat 25 W as a torque rating</td></tr>
<tr><th scope="row">Pedals, on the listings we checked</th><td>Sold as a wheel and pedals set</td><td>Sold as a wheel and three-pedal set</td></tr>
<tr><th scope="row">Platforms, on the listings we checked</th><td>PS5 / PC on the Amazon UK title we used</td><td>PS5, PS4 and PC on the Amazon UK listing we used</td></tr>
<tr><th scope="row">Amazon UK price on [[checked]]</th><td>[[price:logitech-g923]]</td><td>[[price:thrustmaster-t300-rs-gt]]</td></tr>
</tbody>
</table></div>
<p>Newton-metre figures from one maker are not a test we have run against another maker's motor rating. Official direct drive peak-torque figures on this site, such as MOZA R5 at 5.5 Nm and Fanatec CSL DD at 5 Nm peak, or 8 Nm with the optional Boost Kit 180, are collected on [[link:/racing/wheelbase-torque/|wheelbase torque]] and [[link:/racing/direct-drive-vs-belt/|direct drive vs belt]].</p>
[[p:logitech-g923]]
[[p:thrustmaster-t300-rs-gt]]
<h2>Platform and mount checks</h2>
<p>Confirm the current listing if you need a named console. Official platform notes for the wider wheel list, including units that cannot be upgraded for PlayStation, are on [[link:/racing/sim-racing-wheels-ps5-xbox-pc/|wheels for PS5, Xbox and PC]]. Game publisher notes are on [[link:/racing/sim-racing-games-and-platforms/|games and platforms]].</p>
<p>A belt or non-direct-drive kit still needs a solid mount. Official Playseat Challenge and Next Level Racing F-GT footprints, and the listed Grefinity stand size, are on [[link:/racing/wheel-stands-vs-cockpits/|wheel stands vs cockpits]] and [[link:/racing/gt-vs-formula-seating/|GT vs Formula seating]]. Dated hardware baskets that pair the G923 with a stand or a folding seat are on [[link:/racing/budget-sim-racing-rigs/|budget sim racing rigs]].</p>
<p>Brand hubs with the source lists are [[link:/racing/logitech-g/|Logitech G]] and [[link:/racing/thrustmaster-t300-rs-gt/|Thrustmaster T300 RS GT]]. A direct drive comparison that uses official torque is [[link:/racing/moza-r5-vs-logitech-g923/|MOZA R5 vs Logitech G923]].</p>
<h2>Sources</h2><ul class="sources">
<li>Logitech G official G923 product page (2.3 Nm TRUEFORCE heading): https://www.logitechg.com/en-us/shop/p/g923-trueforce-sim-racing-wheel</li>
<li>Thrustmaster official T300RS page (T300RS series including T300RS GT: dual-belt system, 25 W brushless motor): https://www.thrustmaster.com/en-us/products/t300rs/</li>
<li>Amazon UK listings, prices checked [[checked]].</li>
</ul>
"""
)

SPARE_ROOM = _page(
    "/racing/sim-racing-in-a-spare-room/",
    "Can a sim racing rig fit in a UK spare room, on official footprints?",
    "It can if the taped official footprint, plus space to get in and out and to open the door, still fits the room. Official sizes already cited include the Playseat Challenge ActiFit at 136 x 54 x 96 cm and 9 kg, the Next Level Racing F-GT at 140 x 60 x 125 cm in the GT position or 170 x 60 x 100 cm in the Formula position, with a 130 kg maximum, and the listed Grefinity wheel stand at 57.4 x 48 x 80 cm and 10.1 kg. We have not recorded an official packed size for the Challenge, so do not assume the 136 x 54 cm figure shrinks by a set amount when folded. Neighbour courtesy applies in a spare room; we do not invent a decibel figure.",
    "Sim racing in a UK spare room",
    "Spare room", RACE,
    "Official Playseat, Next Level Racing and listed stand footprints for a UK spare room or box room. No invented packed size or noise figure.",
    [
        ("Which official footprint should you tape first in a small room?", "Tape the size of the mount you will actually use, including space to get in and out. The official Challenge size is 136 x 54 cm on the floor. The official F-GT Formula position is longer, at 170 x 60 cm. A listed wheel stand can be smaller, at 57.4 x 48 cm, but you still need a chair and desk or table space."),
        ("Can you rely on a folded size for under-stair storage?", "Not from this site. We have not recorded an official packed size for the Playseat Challenge, so measure the folded frame rather than assuming the official 136 x 54 x 96 cm figure shrinks by a set amount."),
        ("Do you publish a noise limit for a spare room in a UK house?", "No. We do not invent a decibel figure. Use the same neighbour-courtesy notes as the flat and garage guides, and check any tenancy or house-share rules that apply."),
    ],
    [
        ("/racing/sim-racing-room-size/", "Sim racing room size", "Official sizes, doorway checks and clearance."),
        ("/racing/folding-sim-racing-rigs/", "Folding sim racing rigs", "Official Playseat Challenge size, no invented packed figure."),
        ("/racing/sim-racing-in-a-uk-flat/", "Sim racing in a UK flat", "Official footprints and neighbour courtesy."),
    ],
    """<p class="lede">A spare room or box room can take a rig if the official footprint still leaves a path to the door and a way to get in and out of the seat. Tape the size from the maker, not a guess. We have not tested spare-room layouts, and we do not invent a packed size or a noise figure.</p>
<h2>Official footprints to tape</h2>
<div class="tbl"><table>
<thead><tr><th scope="col">Mount already listed</th><th scope="col">Official or listed size already cited</th><th scope="col">What else to leave</th></tr></thead>
<tbody>
<tr><th scope="row">[[buy:playseat-challenge|Playseat Challenge ActiFit]]</th><td>Official 136 x 54 x 96 cm, 9 kg</td><td>Space to get in and out, and cable slack if the frame folds. No official packed size recorded</td></tr>
<tr><th scope="row">[[buy:nlr-f-gt|Next Level Racing F-GT]]</th><td>Official GT 140 x 60 x 125 cm, or Formula 170 x 60 x 100 cm, 130 kg maximum</td><td>Tape both positions if you might use Formula. Official wording already cited includes strengthening kits for direct drive wheels</td></tr>
<tr><th scope="row">[[buy:grefinity-wheel-stand|Grefinity wheel stand]]</th><td>Listed 57.4 x 48 x 80 cm, 10.1 kg, price [[price:grefinity-wheel-stand]] on [[checked]]</td><td>You still need a chair and a desk or table. Check the stand maker's guidance before fitting a direct drive base</td></tr>
</tbody>
</table></div>
<p>Door swings, loft hatches and wardrobes often take more of a spare room than the footprint itself. Official doorway and clearance notes are on [[link:/racing/sim-racing-room-size/|room size]] and [[link:/racing/room-and-setup-guide/|room and set-up]]. Compare a desk clamp with a frame on [[link:/racing/desk-setup-vs-cockpit/|desk setup vs cockpit]]. GT and Formula official lengths are on [[link:/racing/gt-vs-formula-seating/|GT vs Formula seating]].</p>
<h2>Power, cables and courtesy</h2>
<p>Plan sockets and cable slack so a folding frame can move, and so leads are not across the doorway. Official extension-lead caution already cited is on [[link:/racing/sim-racing-cable-management-and-power/|cables and power]]. Any new circuit is work for a qualified electrician.</p>
<p>A spare room often shares a wall or a floor with a bedroom. We do not invent a decibel figure or a legal night-time limit. Use the same courtesy notes as [[link:/racing/sim-racing-in-a-uk-flat/|sim racing in a UK flat]], and check any tenancy or house-share rule that applies. Official Logitech temperature notes, if the room is unheated, are on [[link:/racing/sim-racing-in-a-garage/|sim racing in a garage]].</p>
<p>If the same room also has to take a golf net or launch monitor, official golf placement is a separate measurement. Do not add a cockpit length to a radar depth and treat the sum as an official figure. See [[link:/racing/golf-and-sim-racing-in-one-room/|golf bay and sim racing in one room]].</p>
<p>Dated baskets that pair a folding seat or a stand with a wheel are on [[link:/racing/budget-sim-racing-rigs/|budget sim racing rigs]] and [[link:/racing/sim-racing-budget-tiers/|budget tiers]].</p>
<h2>Sources</h2><ul class="sources">
<li>Playseat Challenge ActiFit FAQ: https://www.playseat.com/en-us/pages/faq-challenge-actifit</li>
<li>Next Level Racing F-GT support page: https://support.nextlevelracing.com/hc/en-us/articles/13018208861199-Next-Level-Racing-F-GT-Cockpit-NLR-S010</li>
<li>Amazon UK listings, including the Grefinity stand listed size, prices checked [[checked]].</li>
</ul>
"""
)

TORQUE = _page(
    "/racing/wheelbase-torque/",
    "What official wheelbase torque figures does this site record?",
    "Official peak-torque figures already cited are Logitech G923 at 2.3 Nm, MOZA R5 at 5.5 Nm, Fanatec CSL DD at 5 Nm peak or 8 Nm with the optional Boost Kit 180, Logitech RS50 at up to 8 Nm peak, and Logitech G PRO at 11 Nm direct drive. Thrustmaster's official T300RS page lists a 25 W brushless motor with a dual-belt system; we have not recorded an official newton-metre figure for the T300 RS GT, and we do not convert watts into newton-metres. We have not recorded an official peak-torque figure for the Fanatec Gran Turismo DD Pro. These are maker figures, not a test or a ranking of how the wheels feel.",
    "Sim racing wheelbase torque (official Nm, UK)",
    "Wheelbase torque", RACE,
    "Official newton-metre figures for the sim racing bases we list, with a clear note where no official Nm was recorded. Not a feel test.",
    [
        ("Are official newton-metre figures a ranking?", "No. They are maker figures, and they are not always quoted on the same basis from one maker to another. We have not tested the bases and we do not rank how they feel."),
        ("Why is the T300 RS GT listed in watts, not newton-metres?", "Thrustmaster's official T300RS page lists a 25 W brushless motor. We have not recorded an official peak-torque figure in newton-metres for that set, and a watt rating is not the same kind of number."),
        ("Does a higher official torque figure mean any cockpit will take the base?", "No. Check that the stand or cockpit maker lists the base as supported. Official Next Level Racing wording already cited says the F-GT includes strengthening kits for direct drive wheels. A folding frame is not automatically approved for every base we list."),
    ],
    [
        ("/racing/direct-drive-vs-belt/", "Direct drive vs belt", "Official wording on how the motor is connected to the rim."),
        ("/racing/fanatec-csl-dd-vs-moza-r5-vs-logitech-g-pro/", "CSL DD vs R5 vs G PRO", "Three official direct drive peak-torque figures, side by side."),
        ("/racing/wheels-by-budget/", "Wheels by budget", "Dated Amazon UK prices after the platform is known."),
    ],
    """<p class="lede">Newton-metres on this page are official peak-torque figures already cited from maker pages, or a clear note that we have not recorded one. They are not a feel test, and they are not a ranking. A watt rating is listed only where that is what the official page publishes.</p>
<h2>Official figures already recorded</h2>
<div class="tbl"><table>
<thead><tr><th scope="col">Wheel or base</th><th scope="col">Official motor figure we can cite</th><th scope="col">Official or listing drive type</th><th scope="col">Amazon UK price</th></tr></thead>
<tbody>
<tr><th scope="row">[[buy:logitech-g923|Logitech G923]]</th><td>2.3 Nm TRUEFORCE, official G923 page</td><td>Not described as direct drive on that official page</td><td>[[price:logitech-g923]] on [[checked]]</td></tr>
<tr><th scope="row">[[buy:thrustmaster-t300-rs-gt|Thrustmaster T300 RS GT]]</th><td>25 W brushless motor, official T300RS series page. No official Nm recorded here</td><td>Dual-belt system, official T300RS page</td><td>[[price:thrustmaster-t300-rs-gt]] on [[checked]]</td></tr>
<tr><th scope="row">[[buy:moza-r5-bundle|MOZA R5 bundle]]</th><td>5.5 Nm, official MOZA wording already cited</td><td>Direct drive</td><td>[[price:moza-r5-bundle]] on [[checked]]</td></tr>
<tr><th scope="row">[[buy:fanatec-csl-dd|Fanatec CSL DD]]</th><td>5 Nm peak, or 8 Nm with the optional Boost Kit 180, official EU CSL DD page</td><td>Direct drive: wheel mounted on the motor shaft, no belt or gear in between</td><td>[[price:fanatec-csl-dd]] on [[checked]], PC base only on the listing we checked</td></tr>
<tr><th scope="row">[[buy:logitech-rs50|Logitech G RS50]]</th><td>Up to 8 Nm peak, official RS50 System page</td><td>Direct drive, set on that page against gear- or belt-driven motors</td><td>[[price:logitech-rs50]] on [[checked]]</td></tr>
<tr><th scope="row">[[buy:logitech-g-pro-wheel|Logitech G PRO Racing Wheel]]</th><td>11 Nm direct drive, official Logitech G pages already cited</td><td>Direct drive. Official pages state pedals are sold separately</td><td>[[price:logitech-g-pro-wheel]] on 30 Nov 2026; that listing said usually dispatched within 3 to 7 months</td></tr>
<tr><th scope="row">[[buy:fanatec-gt-dd-pro|Fanatec Gran Turismo DD Pro]]</th><td>No official peak-torque figure recorded on this site</td><td>Listed with the direct drive bases we cover; the listing we checked named PC, PS5 and PS4</td><td>[[price:fanatec-gt-dd-pro]] on [[checked]]</td></tr>
</tbody>
</table></div>
<p>The Logitech G PRO figure and dispatch note are from the 30 Nov 2026 listing check already used on this site, together with official Logitech G wording of 11 Nm direct drive. Check the current listing before you rely on availability.</p>
<h2>What the figures do not tell you</h2>
<ul>
<li>Peak newton-metres are not always quoted on the same basis from one maker to another, so they are not a score.</li>
<li>A 25 W official motor rating is not a newton-metre figure, and we do not convert it.</li>
<li>Platform support is separate from torque. Official notes already cited include that the Fanatec CSL DD cannot be upgraded for PlayStation. Confirm the platform on [[link:/racing/sim-racing-wheels-ps5-xbox-pc/|wheels for PS5, Xbox and PC]].</li>
<li>The mount has to be listed as suitable for the base. Official Next Level Racing wording already cited says the F-GT includes strengthening kits for direct drive wheels. A folding seat is not automatically approved for every base we list. See [[link:/racing/wheel-stands-vs-cockpits/|wheel stands vs cockpits]] and [[link:/racing/gt-vs-formula-seating/|GT vs Formula seating]].</li>
</ul>
<p>Dated kits and direct drive baskets are on [[link:/racing/wheels-by-budget/|wheels by budget]]. Head-to-head official torque comparisons include [[link:/racing/fanatec-csl-dd-vs-moza-r5-vs-logitech-g-pro/|CSL DD vs R5 vs G PRO]], [[link:/racing/moza-r5-vs-logitech-g923/|MOZA R5 vs G923]] and [[link:/racing/logitech-g923-vs-thrustmaster-t300/|G923 vs T300 RS GT]].</p>
<h2>Sources</h2><ul class="sources">
<li>Logitech G official G923 product page (2.3 Nm TRUEFORCE): https://www.logitechg.com/en-us/shop/p/g923-trueforce-sim-racing-wheel</li>
<li>Logitech G official RS50 System page (up to 8 Nm peak): https://www.logitechg.com/en-us/shop/p/rs50-system</li>
<li>Official Logitech G PRO 11 Nm wording already cited on the Logitech G hub on this site.</li>
<li>Thrustmaster official T300RS page (dual-belt, 25 W brushless motor): https://www.thrustmaster.com/en-us/products/t300rs/</li>
<li>Fanatec official EU CSL DD QR2 (5 Nm, Boost Kit 180 to 8 Nm): https://www.fanatec.com/eu/en/p/wheel-bases/csl_dd_qr2l_90_eu/csl-dd-qr2l-5-nm-eu</li>
<li>Official MOZA R5 5.5 Nm wording already cited on the MOZA R5 hub on this site.</li>
<li>Amazon UK listings, prices checked [[checked]] and 30 Nov 2026 as shown on each card.</li>
</ul>
"""
)

ONE_ROOM = _page(
    "/racing/golf-and-sim-racing-in-one-room/",
    "Can a golf bay and a sim racing rig share one UK room?",
    "Only if each official footprint still fits, either at the same time or with one set packed or rolled out of the way, and only if a golf swing or rebound cannot reach the rig, screen or seat. Official golf figures already cited include SkyTrak's generally suggested 12 ft of width and a 17 ft comfortable room depth from SkyTrak's experience (plan-your-space page, re-read 30 Nov 2026), Rapsodo official FAQ wording of a little more than 15 ft total (30 Nov 2026), and radar depths such as Garmin R10 1.8 to 2.4 m behind the tee plus at least 2.4 m of ball flight. Official racing footprints already cited include the Playseat Challenge at 136 x 54 x 96 cm and the Next Level Racing F-GT at 140 x 60 x 125 cm (GT) or 170 x 60 x 100 cm (Formula). We do not add those figures into one official combined layout, and we have not tested a shared room.",
    "Golf bay and sim racing rig in one UK room",
    "Golf and racing in one room", RACE,
    "Official golf placement and official racing footprints for a shared UK room. Separate measurements, no invented combined layout or test.",
    [
        ("Do you publish one official size for a combined golf and racing room?", "No. Official golf placement and official racing footprints are separate measurements. Add them together only as your own tape on the floor, not as a figure we have tested or as a maker's combined layout."),
        ("Can a folding racing seat solve a short room?", "It can free floor space only if you actually fold or move it, and only if the official golf figures still fit the remaining floor. We have not recorded an official packed size for the Playseat Challenge, so measure the folded frame rather than assuming a set reduction."),
        ("What is the main safety issue in a shared room?", "A golf swing, a missed shot or a rebound from a net or screen must not be able to reach the wheel, pedals, seat, monitor or anyone sitting on the rig. Official safety notes are on the golf safety guide. We have not tested a shared layout."),
    ],
    [
        ("/golf/planning-a-home-golf-simulator/", "Planning a home golf simulator", "Measure official golf figures first."),
        ("/racing/planning-a-sim-racing-setup/", "Planning a sim racing setup", "Platform first, then official footprints."),
        ("/golf/golf-simulator-in-a-shared-garage/", "Shared garage", "The same measuring idea when a car still uses the space."),
    ],
    """<p class="lede">A spare room or garage can hold a golf bay and a racing rig only if each official footprint still works, and only if the two uses cannot hit each other. Treat them as two separate measuring jobs. We do not publish a combined official layout, and we have not tested a shared room.</p>
<h2>Measure each use on its own official figures</h2>
<p>For the golf bay, compare your tape with official figures already cited: SkyTrak generally suggested 12 ft of width, plus 1 to 2 ft of extra width for a shared left- and right-handed bay, a 10 ft ceiling that typically offers ample clearance with many golfers saying 9 ft is enough, and a 17 ft comfortable room depth from SkyTrak's experience (plan-your-space page, re-read 30 Nov 2026); Rapsodo official FAQ wording, read 30 Nov 2026, of 7.5 ft behind the ball, at least 8 ft to the net, and a little more than 15 ft total; Garmin R10 1.8 to 2.4 m behind the tee plus at least 2.4 m of ball flight; Garmin R50 about 0.5 m beside the tee; Square Golf Home 42 cm in front and 23 cm to the right in a 15 x 15 cm zone. Official SimSpace guidance already cited is a 12 to 16 in wall gap and a 10 to 12 ft standing distance.</p>
<p>For the racing rig, tape official footprints already cited: Playseat Challenge ActiFit 136 x 54 x 96 cm and 9 kg; Next Level Racing F-GT 140 x 60 x 125 cm in GT or 170 x 60 x 100 cm in Formula, 130 kg maximum; or the listed Grefinity stand at 57.4 x 48 x 80 cm, plus a chair. Leave space to get in and out, and to open the door. See [[link:/golf/room-size-guide/|golf room size]] and [[link:/racing/sim-racing-room-size/|sim racing room size]].</p>
<p>Do not add a radar behind-the-tee depth to a 170 cm Formula length and call the sum an official room size. If both must be set up at the same time, tape both footprints, the walkway, door swings, and the net or screen gap. If only one can be up at a time, plan how the other is moved, and remember we have not recorded an official packed size for the Challenge.</p>
<h2>Safety, lighting and power</h2>
<p>The hitting direction must not point at the rig, a monitor, a seat or a walkway. A rebound from a net or impact screen in a short remaining aisle is the same risk as in a [[link:/golf/golf-simulator-in-a-shared-garage/|shared garage]]. Official golf safety notes are on [[link:/golf/golf-simulator-safety-and-neighbours/|safety and neighbours]]. We do not invent a decibel figure for a house that uses both hobbies; see [[link:/golf/golf-simulator-noise-and-neighbours/|golf noise]] and [[link:/racing/sim-racing-in-a-uk-flat/|sim racing in a UK flat]].</p>
<p>Official Square sunlight wording and official projector contrast notes still apply if a camera monitor or a projected screen shares the room with a racing display. See [[link:/golf/golf-simulator-lighting-and-glare/|lighting and glare]].</p>
<p>Count sockets for a launch monitor, a projector or PC, and a wheel base, without daisy-chaining extension leads against official caution already cited. Any new circuit is work for a qualified electrician. See [[link:/golf/golf-simulator-power-and-ventilation/|golf power]] and [[link:/racing/sim-racing-cable-management-and-power/|racing cables and power]].</p>
<p>Reading orders for each hobby are [[link:/golf/start-here/|golf: start here]] and [[link:/racing/start-here/|sim racing: start here]]. Spare-room racing notes are on [[link:/racing/sim-racing-in-a-spare-room/|sim racing in a spare room]].</p>
<h2>Sources</h2><ul class="sources">
<li>SkyTrak, plan your space: https://www.skytrakgolf.com/pages/plan-your-space</li>
<li>Rapsodo golf FAQ, read 30 Nov 2026: https://rapsodo.com/pages/frequently-asked-golf-questions-faq</li>
<li>Garmin Approach R10 and R50 official manuals already cited on the brand hubs on this site.</li>
<li>Square Golf official UK Home page: https://squaregolf.co.uk/products/square-golf-home-launch-monitor</li>
<li>Playseat Challenge ActiFit FAQ: https://www.playseat.com/en-us/pages/faq-challenge-actifit</li>
<li>Next Level Racing F-GT support page: https://support.nextlevelracing.com/hc/en-us/articles/13018208861199-Next-Level-Racing-F-GT-Cockpit-NLR-S010</li>
<li>SimSpace official gap and standing-distance figures already cited on the enclosure and room guides on this site.</li>
</ul>
"""
)

ROUND12_PAGES = [
    SQUARE, SHOT_SCOPE, R10_VS_R50, CHOOSE, SHARED_GARAGE, COMPUTERS,
    GT_VS_FORMULA, G923_VS_T300, SPARE_ROOM, TORQUE, ONE_ROOM,
]


def _insert_before_sources(body, html):
    marker = "<h2>Sources</h2>"
    if marker in body and html not in body:
        return body.replace(marker, html + "\n" + marker, 1)
    return body


def _add_related(page, rows):
    related = list(page.get("related") or [])
    have = {r[0] for r in related}
    for row in rows:
        if row[0] not in have and row[0] != page.get("path"):
            related.append(row)
            have.add(row[0])
    page["related"] = related


def apply_round12_links(pages):
    """Add inbound links and related cards on existing golf and racing guides."""
    by_path = {p["path"]: p for p in pages}
    extras = {
        "/golf/garmin-approach-r10/": (
            '<p>A side-by-side official comparison with the camera-based Approach R50 is on [[link:/golf/garmin-approach-r10-vs-r50/|R10 vs R50]]. A decision order that starts with room depth is on [[link:/golf/how-to-choose-a-golf-launch-monitor/|how to choose a launch monitor]].</p>',
            [("/golf/garmin-approach-r10-vs-r50/", "R10 vs R50", "Official Garmin placement, screen and ball notes."),
             ("/golf/how-to-choose-a-golf-launch-monitor/", "How to choose a launch monitor", "Measure official placement first.")],
        ),
        "/golf/garmin-approach-r50/": (
            '<p>Official Garmin wording on how the R50 differs from the R10, including the built-in screen, HDMI output and Home Tee Hero putting, is collected on [[link:/golf/garmin-approach-r10-vs-r50/|R10 vs R50]].</p>',
            [("/golf/garmin-approach-r10-vs-r50/", "R10 vs R50", "Official Garmin manuals and the 17 Oct 2025 Garmin blog."),
             ("/golf/golf-simulator-computer-and-devices/", "Computers and devices", "When a built-in screen can stand in for a PC.")],
        ),
        "/golf/shot-scope-lm1-vs-garmin-r10/": (
            '<p>A dedicated official-notes hub for the LM1 is on [[link:/golf/shot-scope-lm1/|Shot Scope LM1]].</p>',
            [("/golf/shot-scope-lm1/", "Shot Scope LM1", "Official behind-the-ball placement and free-app terms.")],
        ),
        "/golf/square-golf-vs-skytrak-st-max/": (
            '<p>Official Square Golf Home placement, indoor-only wording and dated prices are gathered on [[link:/golf/square-golf/|Square Golf]].</p>',
            [("/golf/square-golf/", "Square Golf", "Official UK Home placement and credit notes.")],
        ),
        "/golf/garage-golf-simulator/": (
            '<p>If the garage still has to park a car, measure the remaining floor against the same official figures on [[link:/golf/golf-simulator-in-a-shared-garage/|a shared UK garage]].</p>',
            [("/golf/golf-simulator-in-a-shared-garage/", "Shared garage", "Remaining floor, safety and official placement.")],
        ),
        "/golf/gspro/": (
            '<p>Official GSPro Windows 10 or 11 hardware wording, quoted as published, is on [[link:/golf/golf-simulator-computer-and-devices/|computers and devices]].</p>',
            [("/golf/golf-simulator-computer-and-devices/", "Computers and devices", "Official Windows-only wording and published hardware tiers.")],
        ),
        "/golf/launch-monitors/": (
            "",
            [("/golf/square-golf/", "Square Golf", "Official UK Home placement and dated prices."),
             ("/golf/shot-scope-lm1/", "Shot Scope LM1", "Official 1.4 to 1.5 m placement and free-app terms."),
             ("/golf/garmin-approach-r10-vs-r50/", "R10 vs R50", "Official Garmin placement and screen notes."),
             ("/golf/how-to-choose-a-golf-launch-monitor/", "How to choose a launch monitor", "A decision order, not a ranking.")],
        ),
        "/racing/logitech-g/": (
            '<p>A dated, official-spec comparison of the G923 with the Thrustmaster T300 RS GT is on [[link:/racing/logitech-g923-vs-thrustmaster-t300/|G923 vs T300 RS GT]]. Official newton-metre figures across the bases we list are on [[link:/racing/wheelbase-torque/|wheelbase torque]].</p>',
            [("/racing/logitech-g923-vs-thrustmaster-t300/", "G923 vs T300 RS GT", "Official drive-type wording and dated prices."),
             ("/racing/wheelbase-torque/", "Wheelbase torque", "Official Nm figures, and gaps where none was recorded.")],
        ),
        "/racing/thrustmaster-t300-rs-gt/": (
            '<p>Official T300RS dual-belt wording is compared with the official G923 2.3 Nm figure on [[link:/racing/logitech-g923-vs-thrustmaster-t300/|G923 vs T300 RS GT]].</p>',
            [("/racing/logitech-g923-vs-thrustmaster-t300/", "G923 vs T300 RS GT", "Official drive types and dated Amazon UK prices.")],
        ),
        "/racing/direct-drive-vs-belt/": (
            '<p>All official motor figures we have recorded, including where no newton-metre figure exists, are in one table on [[link:/racing/wheelbase-torque/|wheelbase torque]].</p>',
            [("/racing/wheelbase-torque/", "Wheelbase torque", "Official Nm and watt figures, not a feel ranking.")],
        ),
        "/racing/next-level-racing-vs-playseat/": (
            '<p>The official F-GT GT and Formula footprints are unpacked on [[link:/racing/gt-vs-formula-seating/|GT vs Formula seating]]. Spare-room checks that use those sizes are on [[link:/racing/sim-racing-in-a-spare-room/|sim racing in a spare room]].</p>',
            [("/racing/gt-vs-formula-seating/", "GT vs Formula seating", "Official F-GT sizes for the two sitting positions."),
             ("/racing/sim-racing-in-a-spare-room/", "Spare room", "Official footprints in a UK box room.")],
        ),
        "/racing/sim-racing-seating-position/": (
            '<p>Official F-GT GT and Formula lengths, without invented joint angles, are on [[link:/racing/gt-vs-formula-seating/|GT vs Formula seating]].</p>',
            [("/racing/gt-vs-formula-seating/", "GT vs Formula seating", "Official 140 cm and 170 cm F-GT footprints.")],
        ),
        "/racing/folding-sim-racing-rigs/": (
            '<p>If the folding seat has to live in a spare room or share the floor with a golf bay, see [[link:/racing/sim-racing-in-a-spare-room/|sim racing in a spare room]] and [[link:/racing/golf-and-sim-racing-in-one-room/|golf and sim racing in one room]].</p>',
            [("/racing/sim-racing-in-a-spare-room/", "Spare room", "Official footprints and door-swing checks."),
             ("/racing/golf-and-sim-racing-in-one-room/", "Golf and racing in one room", "Separate official measurements, no combined layout.")],
        ),
    }
    for path, (html, rel) in extras.items():
        page = by_path.get(path)
        if not page:
            continue
        if html:
            page["body"] = _insert_before_sources(page.get("body") or "", html)
        _add_related(page, rel)
