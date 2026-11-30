# Round 6 buyer guides. Official or already-cited figures only. No blocked superlatives.

GOLF = [("Home golf", "/golf/")]
RACE = [("Sim racing", "/racing/")]

THROW = dict(
    path="/golf/projector-throw-ratio-and-room-depth/",
    direct_answer=(
        "How does projector throw ratio change with room depth?",
        "Throw distance is image width multiplied by the official throw ratio. For the three short-throw projectors we have listed, official ratios are 0.69 to 0.83 (BenQ TH671ST and AH700ST, 1.2x zoom) and 0.49:1 fixed (Optoma GT1080HDR). On a 2.4 m wide 16:9 image that is about 1.66 to 1.99 m for the BenQ models and about 1.18 m for the Optoma. A lower ratio sits closer to the screen, which leaves more of the room behind the projector for the hitting area and, if you use one, a behind-the-ball launch monitor. Confirm lens offset in the maker's manual before you drill.",
    ),
    title="Golf simulator projector throw ratio and room depth (UK)",
    short="Throw ratio and room depth",
    crumbs=GOLF,
    type="article",
    description="Official short-throw ratios for listed golf projectors, with worked distances for 2.0 m, 2.4 m and 2.9 m image widths. No invented lens figures.",
    js=True,
    faq=[
        ("How do you calculate throw distance?", "Multiply image width by the official throw ratio. For a 2.4 m width: 2.4 x 0.69 = 1.66 m, 2.4 x 0.83 = 1.99 m, and 2.4 x 0.49 = 1.18 m. The first two are the official BenQ zoom range; the third is the official Optoma fixed ratio."),
        ("Is throw distance the same as room depth?", "No. Throw distance is lens to image. You still need a safe hitting area, the official gap behind a net or screen, and any behind-the-ball radar distance. Those figures are on the room size guide."),
        ("Which listed screen widths did you use?", "2.0 m as a worked example, 2.4 m to match the SimSpace Deluxe impact screen listing (2.4 x 2.5 m, 24 Nov 2026), and 2.9 m to match the GoSports listed width of 2.9 m."),
    ],
    related=[
        ("/golf/golf-simulator-projectors/", "Projectors compared", "Official brightness, throw ratios and dated Amazon UK prices."),
        ("/golf/golf-simulator-projector-placement/", "Projector placement", "Mounting checks and keystone notes."),
        ("/golf/golf-simulator-impact-screens/", "Impact screens", "The screen widths used in the sums."),
        ("/golf/room-size-guide/", "Room size guide", "Official ceiling, width and depth figures for the bay itself."),
    ],
    body='''<p class="lede">These distances use only the official throw ratios already cited on the [[link:/golf/golf-simulator-projectors/|projector comparison]]. They are arithmetic, not a test of any bay, and they are not a ranking of the three models.</p>
<h2>Official throw ratios we can cite</h2>
<div class="tbl"><table>
<thead><tr><th>Model</th><th>Official throw ratio</th><th>Source</th><th>Price snapshot</th></tr></thead>
<tbody>
<tr><td>[[buy:benq-th671st|BenQ TH671ST]]</td><td>0.69 to 0.83 (1.2x zoom)</td><td>Official BenQ TH671ST specifications</td><td>[[price:benq-th671st]] on 30 Nov 2026</td></tr>
<tr><td>[[buy:optoma-gt1080hdr|Optoma GT1080HDR]]</td><td>0.49:1 (fixed)</td><td>Official Optoma GT1080HDR product page</td><td>[[price:optoma-gt1080hdr]] on 24 Nov 2026</td></tr>
<tr><td>[[buy:benq-ah700st|BenQ AH700ST]]</td><td>0.69 to 0.83 (1.2x zoom)</td><td>Official BenQ AH700ST specifications</td><td>[[price:benq-ah700st]] on 24 Nov 2026</td></tr>
</tbody>
</table></div>
<h2>Worked distances for three image widths</h2>
<p>All figures assume a 16:9 image at the stated width. If your enclosure uses a different aspect ratio, use the official Screen Fill notes on the AH700ST page and the current official calculator or manual for that model.</p>
<div class="tbl"><table>
<thead><tr><th>Image width</th><th>BenQ 0.69 to 0.83</th><th>Optoma 0.49:1</th><th>Why this width</th></tr></thead>
<tbody>
<tr><td>2.0 m</td><td>1.38 to 1.66 m</td><td>0.98 m</td><td>A worked example below the SimSpace Deluxe listed width</td></tr>
<tr><td>2.4 m</td><td>1.66 to 1.99 m</td><td>1.18 m</td><td>Matches the [[buy:simspace-impact-screen|SimSpace Deluxe screen]] listing (2.4 x 2.5 m)</td></tr>
<tr><td>2.9 m</td><td>2.00 to 2.41 m</td><td>1.42 m</td><td>Matches the [[buy:gosports-impact-screen|GoSports screen]] listed width of 2.9 m</td></tr>
</tbody>
</table></div>
<p class="small">2.0 x 0.69 = 1.38; 2.0 x 0.83 = 1.66; 2.0 x 0.49 = 0.98. 2.4 x 0.69 = 1.656, shown as 1.66; 2.4 x 0.83 = 1.992, shown as 1.99; 2.4 x 0.49 = 1.176, shown as 1.18, as on the projector page. 2.9 x 0.69 = 2.001, shown as 2.00; 2.9 x 0.83 = 2.407, shown as 2.41; 2.9 x 0.49 = 1.421, shown as 1.42.</p>
<div class="room-tool throw-tool" id="throw-tool">
  <h3>Work out a throw distance</h3>
  <p class="small">Uses the official ratios above, in your browser only.</p>
  <div class="room-field">
    <label for="throw-width">Image width (metres)</label>
    <input id="throw-width" type="number" min="1" max="5" step="0.01" value="2.4" inputmode="decimal">
  </div>
  <button type="button" class="btn" id="throw-go">Show distances</button>
  <div id="throw-out" class="room-results" role="status" aria-live="polite"></div>
</div>
<h2>How this sits in the room</h2>
<p>Throw distance is not a room-depth figure on its own. A lower official ratio (0.49:1) sits closer to the screen than 0.69 to 0.83, so more of the floor can stay behind the projector for the mat and, if you use a radar unit, the official space behind the tee (for example Garmin R10, 1.8 to 2.4 m behind the tee, plus at least 2.4 m of ball flight). Camera units that sit beside the ball do not need that behind-the-tee length. Measure the full bay with the [[link:/golf/room-size-guide/|room size guide]] and check mounting in [[link:/golf/golf-simulator-projector-placement/|projector placement]].</p>
<p>Projected hardware baskets, and the note that a projected bay did not add up under £1,000 on our snapshots, are on [[link:/golf/golf-simulators-under-2500/|simulators under £2,500]].</p>
<h2>Sources</h2><ul class="sources">
<li>BenQ TH671ST specifications: https://www.benq.com/en-us/projector/home-projectors/th671st/spec.html</li>
<li>BenQ AH700ST specifications: https://www.benq.com/en-us/projector/golf/ah700st/spec.html</li>
<li>Optoma GT1080HDR official product page: https://www.optomausa.com/product/gt1080hdr</li>
<li>Amazon UK listings checked on 24 Nov 2026 (the three projectors and the two impact screens named above).</li>
</ul>''',
)

SPACES = dict(
    path="/golf/garage-vs-spare-room-vs-loft/",
    direct_answer=(
        "How do a garage, a spare room and a loft compare for a UK home golf simulator?",
        "The same official space figures apply in each: SkyTrak's official plan-your-space page, re-read 30 Nov 2026, says a 10 ft (3.05 m) ceiling typically offers ample clearance and that many golfers say 9 ft (2.74 m) is enough, measured from the hitting mat, generally suggests 12 ft of width, and, from SkyTrak's experience, a 17 ft room depth offers a comfortable and spacious setting. A garage often has door tracks or a beam that cuts into that ceiling figure, which is why we say to measure to the lowest obstruction. A spare room is usually already lined and lit, but may sit closer to those official ceiling and width figures. We do not have official loft-specific headroom, hatch or floor-loading figures, so in a loft you should measure the lowest point on the slope, the hatch, and the floor with the same published numbers, and get advice before you add heavy frames or a projector mount.",
    ),
    title="Garage vs spare room vs loft golf simulator (UK)",
    short="Garage, spare room or loft",
    crumbs=GOLF,
    type="article",
    description="How a UK garage, spare room and loft compare for a home golf bay, using official SkyTrak and Rapsodo space figures. No invented loft loadings.",
    faq=[
        ("Is a garage automatically tall enough?", "Not always. Official ceiling figures are measured from the top of the hitting mat to the lowest obstruction. Garage door tracks and beams often sit lower than the ridge of the ceiling."),
        ("Do you publish official loft hatch or floor-loading figures?", "No. Makers we cite give room height, width and depth, not UK loft hatch sizes or joist loads. Measure the hatch and get advice before you lift an enclosure or a projector into a loft."),
        ("Can a spare room use a behind-the-ball radar unit?", "Only if the room also meets that model's official behind-the-tee and ball-flight distances. Garmin's R10 official manual, for example, places the unit 1.8 to 2.4 m behind the tee with at least 2.4 m of ball flight."),
    ],
    related=[
        ("/golf/garage-golf-simulator/", "Garage golf simulator", "Tracks, opening the door, and garage-bay baskets."),
        ("/golf/golf-simulator-small-rooms/", "Small rooms and spare rooms", "Working near official 9 to 10 ft ceiling figures and the generally suggested 12 ft of width."),
        ("/golf/golf-simulator-ceiling-height/", "Ceiling height", "How to measure from the mat to the lowest obstruction."),
        ("/golf/room-size-guide/", "Room size guide", "The official width and depth figures behind this comparison."),
        ("/golf/garage-electrics-for-a-golf-simulator/", "Garage electrics", "Power questions for a garage bay, not running-cost estimates."),
    ],
    body='''<p class="lede">The room type changes the obstacles you have to measure, not the official numbers themselves. The figures below are the SkyTrak and Rapsodo notes already used on the [[link:/golf/room-size-guide/|room size guide]] and the [[link:/golf/golf-simulator-ceiling-height/|ceiling height]] page. We have not tested a garage, a spare room or a loft.</p>
<div class="tbl"><table>
<thead><tr><th></th><th>Garage</th><th>Spare room</th><th>Loft</th></tr></thead>
<tbody>
<tr><td>Ceiling</td><td>Measure from the mat to the lowest track, motor or beam, not the ridge. SkyTrak discusses 9 ft (2.74 m) and 10 ft (3.05 m). Rapsodo says 9 ft may suit golfers around 5 ft 8 in, while taller players may need more.</td><td>The same official heights, often to a flat plastered ceiling or a light fitting. A spare room can still sit under 2.74 m once the mat is down.</td><td>The same official heights, taken at the lowest point on a slope where you will stand and at the top of the swing. We have no official loft-only figure.</td></tr>
<tr><td>Width and depth</td><td>SkyTrak's official plan-your-space page, re-read 30 Nov 2026, generally suggests 12 ft of width for a more spacious feel, plus 1 to 2 ft if left- and right-handed golfers share the bay, and, from SkyTrak's experience, a 17 ft room depth offers a comfortable and spacious setting.</td><td>The same official plan. A spare room is more often close to those official ceiling and width figures, which is why the [[link:/golf/golf-simulator-small-rooms/|small rooms]] guide starts there.</td><td>The same official plan, plus the shape of the eaves. If the wide part of the loft is narrower than the generally suggested 12 ft of width at standing height, check whether a full swing still clears the eaves.</td></tr>
<tr><td>What else to check</td><td>Whether the car still needs to go in, how the door opens, and power. See the [[link:/golf/garage-golf-simulator/|garage guide]] and [[link:/golf/garage-electrics-for-a-golf-simulator/|garage electrics]].</td><td>Doors, radiators, windows and neighbours on the other side of a wall. See [[link:/golf/golf-simulator-safety-and-neighbours/|safety and neighbours]].</td><td>The hatch size, the stair or ladder, and the floor structure. We do not publish a standard UK hatch size or a joist load. Get advice before you lift an enclosure, a screen or a projector mount into a loft.</td></tr>
<tr><td>Typical hardware path on our snapshots</td><td>A net-and-monitor set-up or a projected enclosure bay, as on the [[link:/golf/golf-simulators-under-2500/|under £2,500]] and budget-builds pages. A projected bay did not add up under £1,000 on those snapshots.</td><td>Often a net, a mat and a launch monitor first, as on [[link:/golf/golf-simulators-under-1000/|simulators under £1,000]], then a screen if the depth allows a short-throw projector.</td><td>We have not built a loft-specific basket. Use the same dated parts lists after you have measured the lowest ceiling and the hatch.</td></tr>
</tbody>
</table></div>
<p>A garden room or shed is a fourth setting, covered separately on the [[link:/golf/golf-simulator-garden-room/|garden room]] guide. If you are still choosing a layout, start with [[link:/golf/planning-a-home-golf-simulator/|planning order]].</p>
<h2>Sources</h2><ul class="sources">
<li>SkyTrak, plan your space: https://www.skytrakgolf.com/pages/plan-your-space</li>
<li>Rapsodo, recommended ceiling height for golf simulators: https://rapsodo.com/blogs/golf/recommended-ceiling-height-for-golf-simulator</li>
<li>Garmin Approach R10 owner's manual, "Preparing for a Shot": https://www8.garmin.com/manuals/webhelp/GUID-E2BBF6BE-4276-436F-B697-59ABEFD61933/EN-US/GUID-88F65277-47D4-403D-8F79-719CAA256D6B.html</li>
</ul>''',
)

ENCLOSURE_VS = dict(
    path="/golf/enclosure-vs-open-bay/",
    direct_answer=(
        "Should you use an enclosure or an open net bay for a home golf simulator?",
        "An enclosure is a framed bay that holds an impact screen and catches mishits at the sides. An open bay is a net or cage with, or without, a separate screen. On 24 Nov 2026 the listed SimSpace enclosure was £1,349.00. Example open-bay nets on the same day ran from the Amazon Basics net at £46.74 to the SimSpace Deluxe net at £209.99 and the Hillman PGM 3 m cage at £251.99. A projected picture needs a screen and a short-throw projector as well; those projected baskets sat above £1,000 on our snapshots. We have not tested either layout.",
    ),
    title="Golf simulator enclosure vs open bay (UK)",
    short="Enclosure vs open bay",
    crumbs=GOLF,
    type="article",
    description="Enclosure versus an open net bay for a UK home golf simulator, using dated Amazon prices and official screen-care and space notes.",
    faq=[
        ("Does an enclosure include a usable impact screen?", "The SimSpace enclosure listing title includes “Impact Display Projection Screen”, but our full-bay baskets still added a separate listed screen because we could not confirm from the listing alone that a projection-ready screen is included. Treat that as uncertain until you check the current official or listing details."),
        ("Can you project onto a net without a screen?", "The projected baskets on this site pair a short-throw projector with a listed impact screen, not with a practice net alone. A net-and-monitor set-up is for shot numbers and stopping the ball, as on the under-£1,000 page."),
        ("Which layout needs more room depth?", "SkyTrak's official plan-your-space page, re-read 30 Nov 2026, says that, from SkyTrak's experience, a 17 ft room depth offers a comfortable and spacious setting. An open net still needs the official gap behind the net or screen and, if you use a radar unit, that model's official behind-the-tee distance."),
    ],
    related=[
        ("/golf/golf-simulator-enclosures/", "Enclosures", "The listed enclosure and official size notes."),
        ("/golf/golf-net-vs-impact-screen/", "Net vs impact screen", "The catching surface itself, for beginners."),
        ("/golf/golf-simulators-under-1000/", "Simulators under £1,000", "Open net-and-monitor baskets from dated prices."),
        ("/golf/golf-simulator-safety-and-neighbours/", "Safety and neighbours", "Rebound space and padded frames."),
    ],
    body='''<p class="lede">The choice is less about a ranking and more about how you stop the ball, whether you want a projected picture, and how much side protection you need. Figures below are official space notes or Amazon UK prices already recorded on this site.</p>
<div class="tbl"><table>
<thead><tr><th></th><th>Open net or cage</th><th>Framed enclosure</th></tr></thead>
<tbody>
<tr><td>What it is</td><td>A practice net or cage, sometimes with a separate impact screen hung in front of it.</td><td>A frame that is built to hold a screen and to catch mishits at the sides and top.</td></tr>
<tr><td>Hardware we have listed</td><td>[[buy:amazon-basics-golf-net|Amazon Basics net]] [[price:amazon-basics-golf-net]], [[buy:forza-7ft-net|FORZA 7 ft net]] [[price:forza-7ft-net]], [[buy:simspace-deluxe-net|SimSpace Deluxe net]] [[price:simspace-deluxe-net]], [[buy:hillman-pgm-3m-cage|Hillman PGM 3 m cage]] [[price:hillman-pgm-3m-cage]], all checked 24 Nov 2026.</td><td>[[buy:simspace-enclosure|SimSpace enclosure]] [[price:simspace-enclosure]] on 24 Nov 2026. Official SimSpace pages also sell enclosure sizes and replacement screens.</td></tr>
<tr><td>Projected picture</td><td>Add a listed [[link:/golf/golf-simulator-impact-screens/|impact screen]] and a [[link:/golf/golf-simulator-projectors/|short-throw projector]]. A projected bay with those projectors did not add up under £1,000 on our snapshots.</td><td>The same screen and projector questions apply. See the uncertainty note about whether the enclosure listing includes a usable screen.</td></tr>
<tr><td>Space</td><td>Use the official net or screen gap, plus any radar distance, from the [[link:/golf/room-size-guide/|room size guide]].</td><td>SkyTrak's official plan-your-space page, re-read 30 Nov 2026, says that, from SkyTrak's experience, a 17 ft room depth offers a comfortable and spacious setting, plus the generally suggested 12 ft of width.</td></tr>
</tbody>
</table></div>
<p>Example dated totals: four open net-and-monitor baskets added up to £245.54, £540.93, £773.98 and £981.98 on 24 Nov 2026, on [[link:/golf/golf-simulators-under-1000/|simulators under £1,000]]. Enclosure garage-bay baskets on the budget-builds page added up to £2,757.86 and £4,027.86 on the same day, which sat above the [[link:/golf/golf-simulators-under-2500/|under-£2,500]] band.</p>
<p>For screen cleaning, wall gap and replacement notes, see [[link:/golf/impact-screen-care/|impact screen care]]. For the catching surface on its own, see [[link:/golf/golf-net-vs-impact-screen/|net vs impact screen]].</p>
<h2>Sources</h2><ul class="sources">
<li>SkyTrak, plan your space: https://www.skytrakgolf.com/pages/plan-your-space</li>
<li>SimSpace official UK impact screen collection: https://simspacegolf.com/collections/impact-screens</li>
<li>Amazon UK listings checked on 24 Nov 2026 (the nets, enclosure and baskets named above).</li>
</ul>''',
)

PUTTING_SIZES = dict(
    path="/golf/putting-green-sizes/",
    direct_answer=(
        "What putting mat sizes were listed for UK home practice?",
        "Three putting mats were listed on Amazon UK on 30 Nov 2026. SKLZ official dimensions for the Accelerator Pro are 9 ft by 16.25 in, with alignment guides at 3, 5 and 7 ft, at £44.99. The Me and My Golf Breaking Ball mat is listed at 11 ft by 2.2 ft (3.4 m by 66 cm) at £49.99. The Wellputt 4 m mat is listed at 400 cm by 50 cm at £104.30. Measure a clear, level path that also leaves stance room at one end. Amazon size fields on the SKLZ listing conflicted with the official page, so we used the official SKLZ figures.",
    ),
    title="Home putting green and putting mat sizes (UK)",
    short="Putting green sizes",
    crumbs=GOLF,
    type="article",
    description="Listed and official putting mat sizes for UK home practice: SKLZ 9 ft, Me and My Golf 11 ft and Wellputt 4 m, with prices dated 30 Nov 2026.",
    faq=[
        ("How much floor length do you need?", "At least the official or listed mat length, plus room to stand at the near end. The Wellputt listing is 4 m long, which is more than many UK hallways can spare in a straight line."),
        ("Why not use the Amazon size fields for the SKLZ mat?", "Those fields conflicted with SKLZ's official 9 ft by 16.25 in figure. This site uses the official SKLZ page for that model."),
        ("Is a putting mat a hitting mat?", "No. A putting mat is for rolling a ball. A hitting mat is for a full or partial swing. Keep the putting mat out of the area where a full swing or a rebounding ball could hit someone."),
    ],
    related=[
        ("/golf/putting-at-home/", "Putting at home", "The fuller guide, including software putting on a simulator."),
        ("/golf/golf-mats-compared/", "Hitting mats compared", "Stance and strike mats, which are a different product."),
        ("/golf/golf-simulator-for-beginners/", "Golf simulator for beginners", "Where putting sits in a first set-up."),
        ("/golf/golf-simulator-small-rooms/", "Small rooms", "If the only clear floor is a hallway or a spare room."),
    ],
    body='''<p class="lede">These are floor-mat sizes, not a built outdoor green, and not a software putting mode. Lengths come from the official SKLZ page or from the Amazon UK listings we recorded on 30 Nov 2026. We have not tested the roll or the speed of any mat.</p>
<div class="tbl"><table>
<thead><tr><th>Mat</th><th>Size we cite</th><th>Source for the size</th><th>Price (30 Nov 2026)</th></tr></thead>
<tbody>
<tr><td>[[buy:sklz-accelerator-pro|SKLZ Accelerator Pro]]</td><td>9 ft by 16.25 in, with alignment guides at 3, 5 and 7 ft</td><td>Official SKLZ product page. Amazon size fields on that listing conflicted, so they were not used.</td><td>[[price:sklz-accelerator-pro]]</td></tr>
<tr><td>[[buy:me-and-my-golf-breaking-ball|Me and My Golf Breaking Ball]]</td><td>11 ft by 2.2 ft (3.4 m by 66 cm), as listed</td><td>Amazon UK listing, 30 Nov 2026</td><td>[[price:me-and-my-golf-breaking-ball]]</td></tr>
<tr><td>[[buy:wellputt-4m|Wellputt 4 m / 13 ft]]</td><td>400 cm by 50 cm, as listed</td><td>Amazon UK listing, 30 Nov 2026</td><td>[[price:wellputt-4m]]</td></tr>
</tbody>
</table></div>
[[p:sklz-accelerator-pro]][[p:me-and-my-golf-breaking-ball]][[p:wellputt-4m]]
<p>Measure the floor before you order, including the stance at one end and any door swing. If the only straight path is shorter than 4 m, the Wellputt 4 m listing will not fit unless you have that length clear. The SKLZ official length is 9 ft, and the Me and My Golf listing is 11 ft.</p>
<p>Simulator putting, including modes that finish the hole for you, is covered on [[link:/golf/putting-at-home/|putting at home]]. A hitting mat is a different product; see [[link:/golf/golf-mats-compared/|hitting mats compared]]. For a first bay, see [[link:/golf/golf-simulator-for-beginners/|golf simulator for beginners]].</p>
<h2>Sources</h2><ul class="sources">
<li>Official SKLZ Accelerator Pro page (9 ft by 16.25 in, and the 3, 5 and 7 ft guides): https://sklz.com/products/accelerator-pro-2687</li>
<li>Amazon UK listings fetched on 30 Nov 2026 (Me and My Golf Breaking Ball, Wellputt 4 m, and the SKLZ price snapshot).</li>
</ul>''',
)

MATS_CMP = dict(
    path="/golf/golf-mats-compared/",
    direct_answer=(
        "How do the listed UK golf hitting mats compare?",
        "Three hitting mats were checked on Amazon UK on 24 Nov 2026. The Spurk Winter Strike Mat is a compact 300 x 110 mm strike strip at £26.80, not a stance mat. The COSTWAY listing gives 5 x 3 ft / 5 x 4 ft options, with one listed size of 152 x 92 cm, at £52.44. The GIRAFFYCO stance mat is listed at 150 x 120 cm and 31 mm thick (16 mm turf plus a 15 mm EVA base) at £122.99. Where a listing offers more than one size, confirm the option on the current Amazon page. Garmin's R10 official manual says a radar unit behind a mat should sit with its bottom edge above the mat surface.",
    ),
    title="Golf hitting mats compared (UK dated prices)",
    short="Hitting mats compared",
    crumbs=GOLF,
    type="article",
    description="UK golf hitting mats compared by listed size, thickness and Amazon prices checked 24 Nov 2026, from a strike strip to a 1.5 x 1.2 m stance mat.",
    faq=[
        ("What is the difference between a strike strip and a stance mat?", "A strike strip such as the Spurk 300 x 110 mm mat is only the patch around the ball. A stance mat such as the GIRAFFYCO 150 x 120 cm mat is large enough to stand and hit on the same surface."),
        ("Do the prices include a tee or alignment sticks?", "The COSTWAY listing describes rubber tees and alignment sticks in the pack. Confirm what the current option includes. The other two listings should be checked the same way before you buy."),
        ("Does mat thickness change ceiling height?", "Yes, a little. Measure ceiling height from the top of the mat. The GIRAFFYCO listing gives 31 mm total thickness."),
    ],
    related=[
        ("/golf/golf-hitting-mats/", "Hitting mats guide", "The original mat page, with the same three listings."),
        ("/golf/putting-green-sizes/", "Putting mat sizes", "Putting mats are a different product, with their own lengths."),
        ("/golf/golf-net-vs-impact-screen/", "Net vs impact screen", "What the ball meets after it leaves the mat."),
        ("/golf/golf-simulator-ceiling-height/", "Ceiling height", "Why the measurement starts on top of the mat."),
    ],
    body='''<p class="lede">This is a dated comparison of the three hitting mats already listed on this site, not a test of turf feel or durability. Prices and sizes were recorded on 24 Nov 2026. A putting mat is listed separately on [[link:/golf/putting-green-sizes/|putting green sizes]].</p>
<div class="tbl"><table>
<thead><tr><th>Mat</th><th>Role</th><th>Listed size</th><th>Listed thickness or pack notes</th><th>Price (24 Nov 2026)</th></tr></thead>
<tbody>
<tr><td>[[buy:spurk-winter-strike-mat|Spurk Winter Strike Mat]]</td><td>Strike strip</td><td>300 mm x 110 mm</td><td>A compact fairway or winter strip; you stand off the mat unless you add a separate stance surface</td><td>[[price:spurk-winter-strike-mat]]</td></tr>
<tr><td>[[buy:costway-hitting-mat|COSTWAY golf hitting mat]]</td><td>Stance mat (listing options)</td><td>Title lists 5 x 3 ft / 5 x 4 ft options; one listed size is 152 x 92 cm</td><td>Listing describes a layered turf mat with rubber tees and alignment sticks in the pack. Confirm the size option on the current page.</td><td>[[price:costway-hitting-mat]]</td></tr>
<tr><td>[[buy:giraffyco-hitting-mat|GIRAFFYCO 1.5 x 1.2 m mat]]</td><td>Stance mat</td><td>150 x 120 cm</td><td>31 mm total (16 mm short turf plus 15 mm EVA base)</td><td>[[price:giraffyco-hitting-mat]]</td></tr>
</tbody>
</table></div>
[[p:spurk-winter-strike-mat]][[p:costway-hitting-mat]][[p:giraffyco-hitting-mat]]
<h2>What changes in a bay</h2>
<ul>
<li>If you use a radar launch monitor behind the ball, Garmin's official R10 manual says the bottom edge of the unit should sit above the top of the mat. See [[link:/golf/golf-hitting-mats/|hitting mats]] for that note in context.</li>
<li>Measure [[link:/golf/golf-simulator-ceiling-height/|ceiling height]] from the top of the mat, not the bare floor.</li>
<li>A left-handed or shared bay still needs stance room on the side you stand; see [[link:/golf/left-handed-golf-simulator-setup/|left-handed set-up]].</li>
<li>Pair the mat with a net or an enclosure so the ball has a defined stopping point, as compared on [[link:/golf/enclosure-vs-open-bay/|enclosure vs open bay]].</li>
</ul>
<p>These three mats appear in the dated baskets on [[link:/golf/golf-simulators-under-1000/|simulators under £1,000]] and the [[link:/golf/budget-golf-simulator-builds/|budget builds]] page.</p>
<h2>Sources</h2><ul class="sources">
<li>Amazon UK listings checked on 24 Nov 2026 (the three hitting mats in the table).</li>
<li>Garmin Approach R10 owner's manual, "Preparing for a Shot": https://www8.garmin.com/manuals/webhelp/GUID-E2BBF6BE-4276-436F-B697-59ABEFD61933/EN-US/GUID-88F65277-47D4-403D-8F79-719CAA256D6B.html</li>
</ul>''',
)

NET_VS_SCREEN = dict(
    path="/golf/golf-net-vs-impact-screen/",
    direct_answer=(
        "Should a beginner start with a golf net or an impact screen?",
        "A practice net stops the ball and is enough for a launch monitor that shows shot numbers on a phone or tablet. An impact screen is a fabric surface you can also project a course onto, and it needs a short-throw projector and usually a frame or enclosure. On 24 Nov 2026, listed nets started at £46.74 (Amazon Basics) and listed screens were £67.99 (SimSpace Deluxe, 2.4 x 2.5 m) and £117.88 (GoSports). The lowest listed short-throw projector was the BenQ TH671ST at £738.99, so a projected bay with those parts did not add up under £1,000. We have not tested nets or screens.",
    ),
    title="Golf net vs impact screen for beginners (UK)",
    short="Net vs impact screen",
    crumbs=GOLF,
    type="article",
    description="Practice net versus impact screen for a first UK home golf bay, with dated 24 Nov 2026 prices and the space each set-up still needs.",
    faq=[
        ("Can you use a net and add a screen later?", "Yes, as a planning path. Several dated baskets already use a framed net plus a later listed screen and projector, on the under-£2,500 page. Check that the net or frame can hold the screen you buy."),
        ("Do you stand closer to a net than to a screen?", "Follow the official or listed gap for that product, not a figure we invent. SimSpace's official care guide also says to stand at least 10 to 12 feet from its screen, which it links to safety and lower bounce-back."),
        ("Does a beginner need a projector on day one?", "No. The four under-£1,000 baskets on this site are net-and-monitor set-ups without a projector."),
    ],
    related=[
        ("/golf/enclosure-vs-open-bay/", "Enclosure vs open bay", "The frame that may hold the net or the screen."),
        ("/golf/golf-simulator-for-beginners/", "Golf simulator for beginners", "The full first-bay order of work."),
        ("/golf/impact-screen-care/", "Impact screen care", "Official SimSpace unpacking, cleaning and drying notes."),
        ("/golf/golf-simulators-under-1000/", "Simulators under £1,000", "Dated net-and-monitor baskets with no projector."),
    ],
    body='''<p class="lede">For a first bay, a net and a launch monitor are enough to see shot numbers. An impact screen is the next step if you want a projected picture. The prices below were checked on 24 Nov 2026 and are not live quotes.</p>
<div class="tbl"><table>
<thead><tr><th></th><th>Practice net or cage</th><th>Impact screen</th></tr></thead>
<tbody>
<tr><td>What it does</td><td>Stops the ball. Some nets are pop-up; some are framed cages.</td><td>Stops the ball on a fabric surface that a short-throw projector can also throw a picture onto.</td></tr>
<tr><td>Listed examples (24 Nov 2026)</td><td>[[buy:amazon-basics-golf-net|Amazon Basics]] [[price:amazon-basics-golf-net]]; [[buy:forza-7ft-net|FORZA 7 ft]] [[price:forza-7ft-net]]; [[buy:simspace-deluxe-net|SimSpace Deluxe net]] [[price:simspace-deluxe-net]]; [[buy:hillman-pgm-3m-cage|Hillman PGM 3 m cage]] [[price:hillman-pgm-3m-cage]].</td><td>[[buy:simspace-impact-screen|SimSpace Deluxe screen]] [[price:simspace-impact-screen]] (2.4 x 2.5 m); [[buy:gosports-impact-screen|GoSports screen]] [[price:gosports-impact-screen]] (listed 2.9 x 2.29 m).</td></tr>
<tr><td>What you still need</td><td>A hitting mat and a launch monitor. See [[link:/golf/golf-simulators-under-1000/|simulators under £1,000]].</td><td>A frame or enclosure, a mat, a launch monitor, and a short-throw projector if you want a picture. The lowest listed projector was [[buy:benq-th671st|BenQ TH671ST]] at [[price:benq-th671st]].</td></tr>
</tbody>
</table></div>
<p>SimSpace's official care guide (6 August 2024) asks for a 12 to 16 inch gap from any wall, new unmarked balls, and a 10 to 12 ft standing distance from its screen. Those notes are set out on [[link:/golf/impact-screen-care/|impact screen care]]. Throw distance from the projector to the screen is a separate sum, on [[link:/golf/projector-throw-ratio-and-room-depth/|throw ratio and room depth]].</p>
<p>If you are choosing a frame as well as a catching surface, see [[link:/golf/enclosure-vs-open-bay/|enclosure vs open bay]]. Planning order for a first set-up is on [[link:/golf/golf-simulator-for-beginners/|golf simulator for beginners]].</p>
<h2>Sources</h2><ul class="sources">
<li>Amazon UK listings checked on 24 Nov 2026 (the nets, screens and BenQ TH671ST named above).</li>
<li>SimSpace Golf, Impact Screen Care and Use Guide, 6 August 2024: https://simspacegolf.com/blogs/articles/simspace-golf-impact-screen-care-use-guide</li>
</ul>''',
)

BUDGET_TIERS = dict(
    path="/racing/sim-racing-budget-tiers/",
    direct_answer=(
        "What did UK sim racing set-ups add up to in dated price bands?",
        "From Amazon UK prices already recorded on this site: a Grefinity wheel stand and Logitech G923 added up to £249.98 on 24 Nov 2026; a Playseat Challenge ActiFit and G923 added up to £341.54 the same day; a Next Level Racing GTLite Pro and MOZA R5 bundle added up to £668.00; a GT Omega PRIME Lite frame, INERTIA seat, Fanatec CSL DD and CSL Elite Pedals V2 added up to £1,069.78. A Philips 27 inch 1080p monitor fetched on 30 Nov 2026 was £79.00, and the PlayStation VR2 Horizon bundle that day was £543.99. Totals exclude a PC or console, games and delivery. They are snapshots, not a ranking.",
    ),
    title="Sim racing budget tiers (UK dated baskets)",
    short="Sim racing budget tiers",
    crumbs=RACE,
    type="article",
    description="UK sim racing hardware in dated price bands, from a £249.98 stand-and-wheel basket on 24 Nov 2026 up to listed cockpits, monitors and VR.",
    faq=[
        ("Do these totals include a computer or a console?", "No. They are hardware baskets for the rig, wheel, pedals or display named in each row. Games and delivery are also excluded."),
        ("Why is the monitor price dated 30 Nov 2026?", "The Philips 27M2N3200NF, the two ASUS TUF monitors and the PlayStation VR2 bundle were fetched on 30 Nov 2026. The rig and wheel baskets were checked on 24 Nov 2026. Mixed dates are labelled."),
        ("Is the Fanatec CSL DD a PlayStation set-up?", "No. Official Fanatec EU pages list that CSL DD (PC) as a PC base, with Xbox only when a licensed wheel is used, and not PlayStation. Platform notes are on the wheels page."),
    ],
    related=[
        ("/racing/budget-sim-racing-rigs/", "Budget rig baskets", "The same 24 Nov 2026 rig totals, with product cards."),
        ("/racing/wheels-by-budget/", "Wheels by budget", "Individual wheel and base prices."),
        ("/racing/wheel-stands-vs-cockpits/", "Wheel stands vs cockpits", "Which format those baskets sit in."),
        ("/racing/monitors-triple-screens-vr/", "Monitors, triples and VR", "Display options you can add to a basket."),
    ],
    body='''<p class="lede">These tiers group dated baskets already published on the [[link:/racing/budget-sim-racing-rigs/|budget rigs]] and [[link:/racing/wheels-by-budget/|wheels by budget]] pages, then show display add-ons fetched later. They are planning snapshots, not kits we have built.</p>
<h2>Rig and wheel baskets (24 Nov 2026)</h2>
<div class="tbl"><table>
<thead><tr><th>Band</th><th>Example parts</th><th>Sum</th></tr></thead>
<tbody>
<tr><td>Wheel stand and geared kit</td><td>[[buy:grefinity-wheel-stand|Grefinity stand]] ([[price:grefinity-wheel-stand]]) + [[buy:logitech-g923|Logitech G923]] ([[price:logitech-g923]]). You still need your own chair and a desk or the stand's tray for the wheel.</td><td>£249.98</td></tr>
<tr><td>Folding seat and geared kit</td><td>[[buy:playseat-challenge|Playseat Challenge ActiFit]] ([[price:playseat-challenge]]) + Logitech G923. Official Challenge FAQ: 136 x 54 x 96 cm, 9 kg, folds away.</td><td>£341.54</td></tr>
<tr><td>Foldable cockpit and direct-drive bundle</td><td>[[buy:nlr-gtlite-pro|Next Level Racing GTLite Pro]] ([[price:nlr-gtlite-pro]]) + [[buy:moza-r5-bundle|MOZA R5 bundle]] ([[price:moza-r5-bundle]]). Official MOZA pages list the R5 at 5.5 Nm, for PC.</td><td>£668.00</td></tr>
<tr><td>Frame, seat, PC direct drive and pedals</td><td>GT Omega PRIME Lite, INERTIA seat, [[buy:fanatec-csl-dd|Fanatec CSL DD]] and CSL Elite Pedals V2, as already summed on the budget rigs page. Official Fanatec EU pages: the listed CSL DD is a PC base.</td><td>£1,069.78</td></tr>
</tbody>
</table></div>
<p class="small">£249.98 is £49.99 + £199.99. £341.54 is £141.55 + £199.99. £668.00 is £279.00 + £389.00. The £1,069.78 basket is taken from the budget rigs page, which lists the four unit prices that add up to that total.</p>
<h2>Display add-ons (30 Nov 2026)</h2>
<p>These were fetched later, so do not add them to a 24 Nov 2026 basket and treat the result as a single-date total.</p>
<ul>
<li>[[buy:philips-27m2n3200nf|Philips 27M2N3200NF]] [[price:philips-27m2n3200nf]] — 27 inch, 1920 x 1080, 144 Hz, as listed.</li>
<li>[[buy:asus-vg279qe5a|ASUS TUF VG279QE5A]] [[price:asus-vg279qe5a]] — 27 inch, 1920 x 1080, 146 Hz overclock in the listing title.</li>
<li>[[buy:asus-vg27aqml5a|ASUS TUF VG27AQML5A]] [[price:asus-vg27aqml5a]] — 27 inch, 2560 x 1440, 300 Hz, as listed.</li>
<li>[[buy:nlr-elite-triple-stand|Next Level Racing Elite freestanding triple stand]] [[price:nlr-elite-triple-stand]] on 24 Nov 2026, officially for three monitors from 21 to 43 inches. Three monitors are not included in that price.</li>
<li>[[buy:psvr2-horizon-bundle|PlayStation VR2 Horizon bundle]] [[price:psvr2-horizon-bundle]]. Official PlayStation UK pages: OLED, 2000 x 2040 per eye, 90/120 Hz, about 110° field of view, PS5 required, not PS4, not for children under 12.</li>
</ul>
<p>Choose a format first with [[link:/racing/wheel-stands-vs-cockpits/|wheel stands vs cockpits]], then check floor space on [[link:/racing/sim-racing-room-size/|sim racing room size]] and displays on [[link:/racing/monitors-triple-screens-vr/|monitors, triples and VR]].</p>
<h2>Sources</h2><ul class="sources">
<li>Amazon UK listings checked on 24 Nov 2026 (rig and wheel baskets) and 30 Nov 2026 (Philips, ASUS and PlayStation VR2 listings).</li>
<li>Playseat Challenge ActiFit FAQ: https://www.playseat.com/en-us/pages/faq-challenge-actifit</li>
<li>PlayStation VR2 official UK product page: https://www.playstation.com/en-gb/ps-vr2/</li>
<li>Next Level Racing Elite Freestanding Triple Monitor Stand (NLR-E036) support page: https://support.nextlevelracing.com/hc/en-us/articles/13069802702351-Elite-Free-Standing-Triple-Monitor-Stand-Black-Edition-NLR-E036</li>
</ul>''',
)

ROUND6_PAGES = [THROW, SPACES, ENCLOSURE_VS, PUTTING_SIZES, MATS_CMP, NET_VS_SCREEN, BUDGET_TIERS]
