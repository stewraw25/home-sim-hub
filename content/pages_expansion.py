# Expansion content for Home Sim Pro: buyer guides, interactive tools, and SEO updates
# Created 28 Dec 2026

GOLF = [("Home golf", "/golf/")]
COMPARE = [("Compare brands", "/compare/")]

# Sources referenced across multiple pages
SRC_GOLF_SPACE = '''<h2>Sources</h2><ul class="sources">
<li>SkyTrak, plan your space: <a href="https://www.skytrakgolf.com/pages/plan-your-space" rel="noopener" target="_blank">https://www.skytrakgolf.com/pages/plan-your-space</a></li>
<li>Rapsodo golf FAQ (MLM2PRO set-up and indoor space): <a href="https://rapsodo.com/pages/frequently-asked-golf-questions-faq" rel="noopener" target="_blank">https://rapsodo.com/pages/frequently-asked-golf-questions-faq</a></li>
<li>Rapsodo, recommended ceiling height for golf simulators: <a href="https://rapsodo.com/blogs/golf/recommended-ceiling-height-for-golf-simulator" rel="noopener" target="_blank">https://rapsodo.com/blogs/golf/recommended-ceiling-height-for-golf-simulator</a></li>
<li>Garmin Approach R10 owner's manual: <a href="https://www8.garmin.com/manuals/webhelp/GUID-E2BBF6BE-4276-436F-B697-59ABEFD61933/EN-US/GUID-88F65277-47D4-403D-8F79-719CAA256D6B.html" rel="noopener" target="_blank">https://www8.garmin.com/manuals/webhelp/GUID-E2BBF6BE-4276-436F-B697-59ABEFD61933/EN-US/GUID-88F65277-47D4-403D-8F79-719CAA256D6B.html</a></li>
<li>Garmin Approach R50 owner's manual (PDF): <a href="https://www8.garmin.com/manuals/webhelp/GUID-D31AA1A2-C026-46EB-9699-FA94F1E8AF0B/EN-US/Approach_R50_OM_EN-US.pdf" rel="noopener" target="_blank">https://www8.garmin.com/manuals/webhelp/GUID-D31AA1A2-C026-46EB-9699-FA94F1E8AF0B/EN-US/Approach_R50_OM_EN-US.pdf</a></li>
</ul>'''

SRC_PROJECTOR = '''<h2>Sources</h2><ul class="sources">
<li>BenQ TH671ST specifications: <a href="https://www.benq.com/en-uk/projector/home-cinema/th671st/specifications.html" rel="noopener" target="_blank">https://www.benq.com/en-uk/projector/home-cinema/th671st/specifications.html</a></li>
<li>BenQ AH700ST specifications: <a href="https://www.benq.com/en-uk/business-projector/gaming/ah700st/specifications.html" rel="noopener" target="_blank">https://www.benq.com/en-uk/business-projector/gaming/ah700st/specifications.html</a></li>
<li>Optoma GT1080HDR specifications: <a href="https://www.optoma.co.uk/product-details/gt1080hdr" rel="noopener" target="_blank">https://www.optoma.co.uk/product-details/gt1080hdr</a></li>
</ul>'''

EXPANSION_PAGES = [
    # ========== TOOL 1: UK Garage & Room Size Fit Checker ==========
    {
        "path": "/golf/garage-room-fit-checker/",
        "title": "UK Garage & Room Size Fit Checker for Golf Simulators",
        "short": "Garage fit checker",
        "description": "Check if your UK garage or room fits a golf simulator. Enter dimensions and get a fit verdict with launch monitor advice.",
        "direct_answer": (
            "Can this checker tell me if a golf simulator fits my room?",
            "Enter the ceiling, width and depth you measured. The checker compares those numbers with official figures already cited on this site: SkyTrak says a 10 ft (3.05 m) ceiling typically offers ample clearance and many golfers say 9 ft (2.74 m) is enough, SkyTrak generally suggests 12 ft (3.66 m) of width, and Rapsodo's MLM2PRO FAQ gives a little more than 15 ft (about 4.57 m) total indoor depth for that radar unit. This site does not publish a standard UK garage size.",
        ),
        "crumbs": GOLF,
        "og": "golf",
        "faq": [
            ("Does this site publish a standard UK garage size?", "No. UK garages and rooms vary. Measure ceiling height from the hitting mat to the lowest track, beam or light, then width and depth. The preset buttons fill example numbers only."),
            ("Which official figures does the checker use?", "SkyTrak says a 10 ft (3.05 m) ceiling typically offers ample clearance and many golfers say 9 ft (2.74 m) is enough. SkyTrak generally suggests 12 ft (3.66 m) of width. Rapsodo's official MLM2PRO FAQ gives a little more than 15 ft (about 4.57 m) total indoor depth for that radar unit."),
            ("Can I fit a golf simulator in a small room?", "It depends on the ceiling height and depth. SkyTrak says 9 ft (2.74 m) may be enough for many golfers and 10 ft (3.05 m) typically offers ample clearance. A camera launch monitor beside the ball needs less depth than a radar unit behind it."),
            ("What is the minimum ceiling height for a golf simulator?", "SkyTrak's official page says a 10 ft (3.05 m) ceiling typically offers ample clearance and many golfers say 9 ft (2.74 m) is enough. Rapsodo says 9 ft may suit golfers about 5 ft 8 in and under, and taller golfers may need 10 or 11 ft."),
        ],
        "body": '''<p class="lede">Check whether your UK garage, spare room or garden room fits a home golf simulator. Enter your room dimensions, your handedness and golfer height, and see a fit verdict with a launch monitor type suggestion and a comparison with the listed impact-screen widths.</p>

<div class="callout">This tool uses official figures from SkyTrak, Rapsodo and Garmin manuals. It runs entirely in your browser. Nothing is sent to any server.</div>

<div class="room-tool" id="garage-fit-checker">
<h2>Enter your room dimensions</h2>
<p class="small">Measure the ceiling from the top of where your hitting mat will sit to the lowest beam, light fitting or garage door track. Width is wall to wall. Depth is from where the screen or net will hang to the back wall.</p>

<fieldset class="room-units">
  <legend>Units</legend>
  <label><input type="radio" name="gfc-units" value="m" checked> Metres</label>
  <label><input type="radio" name="gfc-units" value="ft"> Feet and inches</label>
</fieldset>

<div class="preset-row">
  <button type="button" class="preset-btn" data-gfc-preset="single">Example 2.40 × 2.40 × 4.90 m</button>
  <button type="button" class="preset-btn" data-gfc-preset="double">Example 2.70 × 5.50 × 5.50 m</button>
  <button type="button" class="preset-btn" data-gfc-preset="spare">Example 2.40 × 3.00 × 4.00 m</button>
  <button type="button" class="preset-btn" data-gfc-preset="garden">Example 2.50 × 4.00 × 5.00 m</button>
</div>
<p class="small">The preset buttons fill example numbers only. They are not official UK garage or room standards. Measure your actual space.</p>

<div class="room-inputs" data-gfc-panel="m">
  <div class="room-field"><label for="gfc-h">Ceiling height (m)</label><input id="gfc-h" type="number" step="0.05" min="1.5" max="6" value="2.40" inputmode="decimal"></div>
  <div class="room-field"><label for="gfc-w">Room width (m)</label><input id="gfc-w" type="number" step="0.1" min="1.5" max="12" value="2.40" inputmode="decimal"></div>
  <div class="room-field"><label for="gfc-d">Room depth (m)</label><input id="gfc-d" type="number" step="0.1" min="1.5" max="15" value="4.90" inputmode="decimal"></div>
</div>

<div class="room-inputs" data-gfc-panel="ft" hidden>
  <div class="room-field"><span>Ceiling height</span>
    <div class="room-ft-pair">
      <label for="gfc-h-ft">ft</label><input id="gfc-h-ft" type="number" step="1" min="0" max="20" value="7" inputmode="numeric">
      <label for="gfc-h-in">in</label><input id="gfc-h-in" type="number" step="1" min="0" max="11" value="10" inputmode="numeric">
    </div>
  </div>
  <div class="room-field"><span>Room width</span>
    <div class="room-ft-pair">
      <label for="gfc-w-ft">ft</label><input id="gfc-w-ft" type="number" step="1" min="0" max="40" value="7" inputmode="numeric">
      <label for="gfc-w-in">in</label><input id="gfc-w-in" type="number" step="1" min="0" max="11" value="10" inputmode="numeric">
    </div>
  </div>
  <div class="room-field"><span>Room depth</span>
    <div class="room-ft-pair">
      <label for="gfc-d-ft">ft</label><input id="gfc-d-ft" type="number" step="1" min="0" max="50" value="16" inputmode="numeric">
      <label for="gfc-d-in">in</label><input id="gfc-d-in" type="number" step="1" min="0" max="11" value="1" inputmode="numeric">
    </div>
  </div>
</div>

<div class="room-choices">
  <fieldset>
    <legend>Your handedness</legend>
    <label><input type="radio" name="gfc-hand" value="right" checked> Right-handed golfer</label>
    <label><input type="radio" name="gfc-hand" value="left"> Left-handed golfer</label>
    <label><input type="radio" name="gfc-hand" value="both"> Both left- and right-handed golfers will use this bay</label>
  </fieldset>
  <fieldset>
    <legend>Tallest golfer's height</legend>
    <label><input type="radio" name="gfc-height" value="under"> About 5 ft 8 in (1.73 m) or under</label>
    <label><input type="radio" name="gfc-height" value="over" checked> Taller than 5 ft 8 in (1.73 m)</label>
    <label><input type="radio" name="gfc-height" value="unknown"> Not sure</label>
  </fieldset>
  <fieldset>
    <legend>Launch monitor preference</legend>
    <label><input type="radio" name="gfc-monitor" value="either" checked> No preference / not sure</label>
    <label><input type="radio" name="gfc-monitor" value="radar"> Radar (sits behind the ball, e.g. Garmin R10, Rapsodo)</label>
    <label><input type="radio" name="gfc-monitor" value="camera"> Camera (sits beside the ball, e.g. SkyTrak, Garmin R50)</label>
  </fieldset>
</div>

<div id="gfc-results" class="room-results" role="status" aria-live="polite">
<p class="small">Enable JavaScript to see your fit verdict.</p>
</div>
</div>

<h2>What the results mean</h2>
<h3>Ceiling height verdict</h3>
<ul>
<li><strong>Green (fits):</strong> Meets SkyTrak's 10 ft (3.05 m) figure for typically ample clearance.</li>
<li><strong>Amber (may fit):</strong> Between 9 ft (2.74 m) and 10 ft (3.05 m). Many golfers say 9 ft is enough. Rapsodo notes taller golfers may need more.</li>
<li><strong>Red (too low):</strong> Under 9 ft (2.74 m). A full driver swing is likely to hit the ceiling.</li>
</ul>

<h3>Launch monitor recommendation</h3>
<ul>
<li><strong>Radar (behind the ball):</strong> Suggested when depth is at least 4.6 m (15 ft). Official Rapsodo indoor total is "a little more than 15 ft".</li>
<li><strong>Camera (beside the ball):</strong> Suggested for shorter rooms. Does not need space behind the golfer. Garmin R50 sits about 0.5 m to the side.</li>
</ul>

<h3>Listed impact-screen widths</h3>
<p>The checker compares your room width with the two impact screens listed on this site: SimSpace Deluxe at 2.4 m wide and the GoSports listing facts at 2.9 m wide. That is a listing comparison, not an official room standard. Work throw distance on the [[link:/golf/screen-and-throw-calculator/|screen and throw calculator]].</p>

<h2>Measure the room you have</h2>
<p>This site does not publish a standard UK garage, spare-room or garden-room size. Use the tape, then compare the numbers with the official maker figures above. Garage door tracks, spare-room windows and garden-room eaves all change the usable height.</p>

<p>Next steps: add up dated prices on the [[link:/golf/budget-builder/|budget builder]] or the [[link:/golf/first-year-cost-planner/|first-year cost planner]], or read the [[link:/golf/garage-golf-simulator/|garage golf simulator guide]].</p>
''' + SRC_GOLF_SPACE + '''
<p>See also [[link:/golf/room-size-guide/|Room size guide]] and [[link:/golf/golf-simulator-ceiling-height/|Ceiling height guide]].</p>''',
        "related": [
            ("/golf/golf-bay-calculator/", "Golf bay calculator", "The same official ceiling, width and depth figures."),
            ("/golf/screen-and-throw-calculator/", "Screen and throw calculator", "Listed screen sizes and official throw ratios."),
            ("/golf/budget-builder/", "Dated budget builder", "Add up dated hardware and official software prices."),
        ],
        "tool": True,
    },
    {
        "path": "/golf/budget-builder-uk/",
        "title": "UK golf simulator dated hardware costs",
        "short": "UK dated costs",
        "description": "Dated Amazon UK hardware prices for a home golf simulator, with links to the budget builder and first-year cost planner.",
        "direct_answer": (
            "What does this dated hardware page show?",
            "It lists dated Amazon UK hardware prices already recorded on this site. Each figure is a snapshot, with the date on the product card, not a live quote. Add the lines on the budget builder, or use the first-year cost planner if you also want official software kept in the currency each maker published. A computer, tablet, delivery and electrical work are left out.",
        ),
        "crumbs": GOLF,
        "og": "golf",
        "faq": [
            ("Are these live Amazon prices?", "No. Each figure is an Amazon UK snapshot already recorded on this site, with the date on the product card. Check the live listing before you buy."),
            ("Where can I add the lines up?", "Use the dated budget builder for one hardware basket, or the first-year cost planner if you also want official software kept in the currency each maker published."),
            ("Does this page include a computer or flooring price?", "No. Official GSPro wording is Windows 10 or 11. We have not dated a computer, tablet or extra flooring price on this site, so those lines are left out."),
            ("Do I need a projector on day one?", "No. A launch monitor, hitting mat and net are enough to see shot numbers. An impact screen and short-throw projector are only needed if you want a projected picture."),
        ],
        "body": '''<p class="lede">This page lists dated Amazon UK hardware already recorded on this site. It is a price table, not a live quote and not a second budget calculator. Add the lines on the [[link:/golf/budget-builder/|budget builder]] or the [[link:/golf/first-year-cost-planner/|first-year cost planner]].</p>
<div class="callout">Prices are snapshots. Software memberships stay on the running-costs and software pages, in the currency each maker published. Delivery, a computer or tablet, electrical work and any fee we have not dated are excluded.</div>
<h2>Launch monitors</h2>
<div class="tbl"><table>
<thead><tr><th scope="col">Unit</th><th scope="col">Placement already cited</th><th scope="col">Dated Amazon UK price</th></tr></thead>
<tbody>
<tr><td>[[buy:shot-scope-lm1|Shot Scope LM1]]</td><td>Behind the ball. Official Shot Scope placement is 1.4 to 1.5 m behind the ball.</td><td>[[price:shot-scope-lm1]]</td></tr>
<tr><td>[[buy:garmin-approach-r10|Garmin Approach R10]]</td><td>Behind the ball. Official manual: 1.8 to 2.4 m behind the tee, plus at least 2.4 m of ball flight.</td><td>[[price:garmin-approach-r10]]</td></tr>
<tr><td>[[buy:rapsodo-mlm2pro|Rapsodo MLM2PRO]]</td><td>Behind the ball. Official FAQ: a little more than 15 ft total indoor depth.</td><td>[[price:rapsodo-mlm2pro]]</td></tr>
<tr><td>[[buy:square-golf-indoor|Square Golf indoor]]</td><td>Beside the ball. Official HOME guidance is indoor only.</td><td>[[price:square-golf-indoor]]</td></tr>
<tr><td>[[buy:skytrak-st-max|SkyTrak ST MAX]]</td><td>Beside the ball. Official comfortable room depth is 17 ft from SkyTrak's experience.</td><td>[[price:skytrak-st-max]]</td></tr>
<tr><td>[[buy:bushnell-lpi|Bushnell Golf LPi]]</td><td>Beside the ball. Listing and official pages describe indoor simulation use.</td><td>[[price:bushnell-lpi]]</td></tr>
<tr><td>[[buy:garmin-approach-r50|Garmin Approach R50]]</td><td>Beside the ball. Official manual: about 0.5 m to the side, with a built-in screen.</td><td>[[price:garmin-approach-r50]]</td></tr>
</tbody>
</table></div>
<h2>Nets, enclosure and screens</h2>
<div class="tbl"><table>
<thead><tr><th scope="col">Item</th><th scope="col">Listed size or note</th><th scope="col">Dated Amazon UK price</th></tr></thead>
<tbody>
<tr><td>[[buy:amazon-basics-golf-net|Amazon Basics portable golf net]]</td><td>Listed 2.44 m x 2.44 m</td><td>[[price:amazon-basics-golf-net]]</td></tr>
<tr><td>[[buy:forza-7ft-net|FORZA 7ft x 7ft pop-up net]]</td><td>Listed 7 ft x 7 ft</td><td>[[price:forza-7ft-net]]</td></tr>
<tr><td>[[buy:simspace-deluxe-net|SimSpace Deluxe Home Driving Net]]</td><td>Listed 2.5 m x 2.5 m x 3.84 m</td><td>[[price:simspace-deluxe-net]]</td></tr>
<tr><td>[[buy:hillman-pgm-3m-cage|Hillman PGM 3m practice cage]]</td><td>Listed 3 m cage</td><td>[[price:hillman-pgm-3m-cage]]</td></tr>
<tr><td>[[buy:simspace-impact-screen|SimSpace Deluxe impact screen]]</td><td>Listed 2.4 x 2.5 m. Official SimSpace wall gap is 12 to 16 inches.</td><td>[[price:simspace-impact-screen]]</td></tr>
<tr><td>[[buy:gosports-impact-screen|GoSports impact screen]]</td><td>Listing facts: 2.9 m wide x 2.29 m high</td><td>[[price:gosports-impact-screen]]</td></tr>
<tr><td>[[buy:simspace-enclosure|SimSpace golf simulator enclosure]]</td><td>Amazon snapshot. Official SimSpace UK store price for SIM 2 was £1,349.99 on 30 Nov 2026, with an official frame of 3 x 2.5 x 1.5 m.</td><td>[[price:simspace-enclosure]]</td></tr>
</tbody>
</table></div>
<h2>Hitting mats</h2>
<div class="tbl"><table>
<thead><tr><th scope="col">Mat</th><th scope="col">Listed size</th><th scope="col">Dated Amazon UK price</th></tr></thead>
<tbody>
<tr><td>[[buy:spurk-winter-strike-mat|Spurk Winter Strike Mat]]</td><td>Listed 300 mm x 110 mm</td><td>[[price:spurk-winter-strike-mat]]</td></tr>
<tr><td>[[buy:costway-hitting-mat|COSTWAY golf hitting mat]]</td><td>Listed 152 x 92 cm on the size fact we recorded</td><td>[[price:costway-hitting-mat]]</td></tr>
<tr><td>[[buy:giraffyco-hitting-mat|GIRAFFYCO 1.5 x 1.2 m hitting mat]]</td><td>Listed 1.5 x 1.2 m</td><td>[[price:giraffyco-hitting-mat]]</td></tr>
</tbody>
</table></div>
<h2>Short-throw projectors</h2>
<div class="tbl"><table>
<thead><tr><th scope="col">Projector</th><th scope="col">Official throw already cited</th><th scope="col">Dated Amazon UK price</th></tr></thead>
<tbody>
<tr><td>[[buy:benq-th671st|BenQ TH671ST]]</td><td>0.69 to 0.83; 3,000 ANSI lumens</td><td>[[price:benq-th671st]]</td></tr>
<tr><td>[[buy:optoma-gt1080hdr|Optoma GT1080HDR]]</td><td>0.49:1 fixed; 3,800 lumens</td><td>[[price:optoma-gt1080hdr]]</td></tr>
<tr><td>[[buy:benq-ah700st|BenQ AH700ST]]</td><td>0.69 to 0.83; 4,000 ANSI lumens</td><td>[[price:benq-ah700st]]</td></tr>
</tbody>
</table></div>
<p>Work throw distance on the [[link:/golf/screen-and-throw-calculator/|screen and throw calculator]]. Measure the room first with the [[link:/golf/golf-bay-calculator/|golf bay calculator]].</p>
<h2>What this table leaves out</h2>
<ul>
<li>A computer or tablet. Official GSPro wording is Windows 10 or 11.</li>
<li>Extra flooring beyond a hitting mat. Official hitting-mat notes are on the flooring page. We have not dated a rubber-tile or turf price.</li>
<li>Software. Official GSPro, SkyTrak, Square Golf and Awesome Golf figures are on [[link:/golf/golf-simulator-running-costs/|running costs]].</li>
<li>Delivery, installation, and any new circuit. New sockets or a garage supply should be installed by a registered electrician.</li>
</ul>
<p>See also [[link:/golf/budget-golf-simulator-builds/|budget golf simulator builds]] and [[link:/golf/beginner-setup-checklist/|beginner set-up checklist]].</p>''',
        "related": [
            ("/golf/budget-builder/", "Dated budget builder", "Add up one hardware and software basket."),
            ("/golf/first-year-cost-planner/", "First-year cost planner", "Hardware in pounds, official software in the published currency."),
            ("/golf/budget-golf-simulator-builds/", "Budget builds", "Worked dated baskets by price band."),
        ],
    },
    {
        "path": "/golf/garage-golf-simulator-setups-uk/",
        "title": "Garage golf simulator setups UK: measure the garage you have",
        "short": "Garage setups UK",
        "description": "Plan a UK garage golf simulator from measured ceiling, width and depth, using official SkyTrak, Rapsodo and Garmin figures.",
        "crumbs": GOLF,
        "og": "golf",
        "faq": [
            ("Does this site publish a typical UK single or double garage size?", "No. UK garages vary. Measure ceiling height from the hitting mat to the lowest door track, beam or light, then width and depth. Compare those numbers with the official maker figures on this page."),
            ("What official ceiling figures should I compare with?", "SkyTrak says a 10 ft (3.05 m) ceiling typically offers ample clearance and many golfers say 9 ft (2.74 m) is enough. Rapsodo says 9 ft may suit golfers about 5 ft 8 in and under, and taller golfers may need 10 or 11 ft."),
            ("What if the measured ceiling is under 2.74 m?", "A full driver swing may hit the lowest obstruction. Options already used on this site are irons-only practice, a garden net where the sky is the ceiling, or accepting a shorter indoor swing. Always do a slow swing test."),
            ("Can I still park a car in a garage with a golf simulator?", "Only if you measure the remaining floor after the car is parked. That shared-garage check is on the shared garage guide. A full enclosure usually needs the garage floor for the bay."),
        ],
        "body": '''<p class="lede">A garage bay is planned from the garage you have, not from a typical UK size. This site does not publish a standard single or double garage measurement. Use the tape, then compare the numbers with official maker figures already cited here.</p>
<section class="aeo-answer" aria-label="Quick answer"><span class="aeo-label">Quick answer</span>
<h2>What size garage do you need for a golf simulator?</h2>
<p>Measure the finished internal height from the hitting mat to the lowest track, beam or light, then width and depth. SkyTrak says 10 ft (3.05 m) typically offers ample ceiling clearance and many golfers say 9 ft (2.74 m) is enough. SkyTrak generally suggests 12 ft (3.66 m) of width. Rapsodo's official MLM2PRO FAQ gives a little more than 15 ft (about 4.57 m) total indoor depth for that radar unit. If your measured garage is under those figures, a beside-the-ball camera unit or a net-only set-up may still be possible. A slow driver swing from the hitting spot is the check that matters.</p>
</section>
<h2>Measure before you compare</h2>
<ul>
<li><strong>Ceiling:</strong> Start on top of the hitting mat. Garage door tracks are often the lowest point, not the plaster ceiling.</li>
<li><strong>Width:</strong> Wall to wall at standing height. SkyTrak generally suggests 12 ft (3.66 m), plus 1 to 2 ft if left- and right-handed golfers share the bay.</li>
<li><strong>Depth, radar:</strong> Garmin R10 needs 1.8 to 2.4 m behind the tee plus at least 2.4 m of ball flight. Rapsodo's official indoor total is a little more than 15 ft.</li>
<li><strong>Depth, camera:</strong> Camera units sit beside the ball and do not need that space behind the golfer. SkyTrak's comfortable room depth is 17 ft (5.18 m) from their experience.</li>
</ul>
<p>Enter the measured numbers on the [[link:/golf/garage-room-fit-checker/|garage fit checker]] or the [[link:/golf/golf-bay-calculator/|golf bay calculator]].</p>
<h2>If the ceiling is the limit</h2>
<p>If the measured ceiling is under SkyTrak's 9 ft figure, a full driver swing may not be safe. Official Rapsodo notes say taller golfers may need more than 9 ft. Options already covered on this site:</p>
<ul>
<li>Irons and wedges only, after a slow swing test with those clubs.</li>
<li>A net-only set-up, with shot numbers on a phone, tablet or the unit's own screen.</li>
<li>A garden net, where the sky is the ceiling. See [[link:/golf/golf-nets-for-the-garden/|garden nets]].</li>
</ul>
<h2>If the width or depth is the limit</h2>
<p>Compare the measured width with SkyTrak's generally suggested 12 ft, and with the two impact screens listed on this site: SimSpace Deluxe at 2.4 m wide and GoSports listing facts at 2.9 m wide. Those screen widths are listing facts, not a garage standard. If depth is under Rapsodo's official indoor total, a beside-the-ball camera unit does not need the same space behind the golfer. See [[link:/compare/radar-vs-camera-small-uk-rooms/|radar vs camera for smaller rooms]].</p>
<h2>Garage-specific checks</h2>
<h3>Garage door tracks</h3>
<p>Measure to the lowest track, not to the highest point of the roof. The [[link:/golf/golf-simulator-ceiling-height/|ceiling height guide]] covers that measurement.</p>
<h3>Electrics</h3>
<p>If you only plug into an existing, sound socket, you may not need new wiring. Extra sockets, a new circuit, or a garage supply should be installed by a registered electrician. See [[link:/golf/garage-electrics-for-a-golf-simulator/|garage electrics]].</p>
<h3>Damp and temperature</h3>
<p>Official SkyTrak keep-dry notes and SimSpace screen-care guidance apply. See [[link:/golf/damp-garage-golf-simulator/|damp garages]] and [[link:/golf/golf-simulator-in-a-cold-garage/|cold garages]].</p>
<h3>Shared floor</h3>
<p>If a car still parks in the garage, measure the remaining floor. See [[link:/golf/golf-simulator-in-a-shared-garage/|shared garage]].</p>
''' + SRC_GOLF_SPACE + '''
<p>Use the [[link:/golf/garage-room-fit-checker/|garage fit checker]] with your own measurements. Dated hardware prices are on [[link:/golf/budget-builder-uk/|UK dated hardware costs]].</p>''',
        "related": [
            ("/golf/garage-room-fit-checker/", "Garage fit checker", "Enter the garage you measured."),
            ("/golf/garage-golf-simulator/", "Garage golf simulator", "Door tracks, damp and electrics."),
            ("/compare/radar-vs-camera-small-uk-rooms/", "Radar vs camera", "Which monitor type fits the measured depth."),
        ],
    },
    {
        "path": "/compare/radar-vs-camera-small-uk-rooms/",
        "title": "Radar vs camera launch monitors for smaller UK rooms",
        "short": "Radar vs camera (smaller rooms)",
        "description": "Compare official radar and camera launch monitor space figures for a measured UK room, without assuming a typical garage size.",
        "crumbs": COMPARE,
        "og": "compare",
        "faq": [
            ("What is the difference between radar and camera launch monitors?", "Radar launch monitors sit behind the ball. Camera launch monitors sit beside the ball. Camera units do not need the same official depth behind the golfer."),
            ("Which type fits a shorter measured room?", "A beside-the-ball camera unit does not need official radar depth behind the tee. Garmin R50 sits about 0.5 m to the side. Garmin R10 needs 1.8 to 2.4 m behind the tee plus at least 2.4 m of ball flight."),
            ("Can I use a radar launch monitor indoors?", "Yes, if the measured depth meets the maker's official indoor figure. Rapsodo's official FAQ says a little more than 15 ft (about 4.57 m) total indoor depth for the MLM2PRO."),
            ("Do camera launch monitors work outdoors?", "Some do, some do not. Official Square Golf HOME guidance is indoor only. Check the maker of the unit you are considering. Official SkyTrak ST MAX care notes still say not to let the unit get wet."),
        ],
        "body": '''<p class="lede">Radar and camera units need different official space. This page compares those published figures with the room you measured. It does not assume a typical UK garage, spare-room or garden-room size.</p>
<section class="aeo-answer" aria-label="Quick answer"><span class="aeo-label">Quick answer</span>
<h2>Radar or camera for a measured UK room?</h2>
<p>If the measured depth is under Rapsodo's official indoor total of a little more than 15 ft (about 4.57 m), a beside-the-ball camera unit does not need that space behind the golfer. Garmin R50 sits about 0.5 m to the side of the tee. Radar units need official depth behind the ball: Garmin R10 needs 1.8 to 2.4 m behind the tee plus at least 2.4 m of ball flight. Ceiling height is a separate check. SkyTrak says 10 ft (3.05 m) typically offers ample clearance and many golfers say 9 ft (2.74 m) is enough.</p>
</section>
<h2>Official space figures</h2>
<div class="tbl"><table>
<thead><tr><th scope="col">Unit or type</th><th scope="col">Official or cited placement</th><th scope="col">What that means for depth</th></tr></thead>
<tbody>
<tr><td>Garmin Approach R10</td><td>1.8 to 2.4 m behind the tee, plus at least 2.4 m of ball flight</td><td>Needs room behind the golfer and flight to the net or screen</td></tr>
<tr><td>Rapsodo MLM2PRO</td><td>Official FAQ: 7.5 ft behind the ball, at least 8 ft to the net, a little more than 15 ft total indoors</td><td>Radar indoor total already cited on this site</td></tr>
<tr><td>Shot Scope LM1</td><td>Official placement 1.4 to 1.5 m behind the ball</td><td>Still a behind-the-ball unit; measure flight to the catch as well</td></tr>
<tr><td>Garmin Approach R50</td><td>About 0.5 m to the side of the tee</td><td>Does not need radar depth behind the golfer</td></tr>
<tr><td>SkyTrak ST MAX</td><td>Beside the ball; comfortable room depth 17 ft (5.18 m) from SkyTrak's experience</td><td>Side placement, with SkyTrak's own comfortable-depth note</td></tr>
<tr><td>Square Golf indoor</td><td>Beside the ball; official HOME guidance is indoor only</td><td>Side placement; not an outdoor unit</td></tr>
</tbody>
</table></div>
<h2>How to decide from a tape measure</h2>
<ol>
<li>Measure depth from the net or screen wall to the back wall.</li>
<li>If that depth meets Rapsodo's official indoor total, either radar or camera can work on depth. Ceiling and width still apply.</li>
<li>If that depth is under the official radar total, a beside-the-ball camera unit does not need the same space behind the golfer.</li>
<li>Measure ceiling height from the hitting mat. Official SkyTrak and Rapsodo ceiling notes still apply to both types.</li>
<li>Measure width. SkyTrak generally suggests 12 ft (3.66 m). A camera unit also needs the maker's side clearance.</li>
</ol>
<p>Enter the same numbers on the [[link:/golf/golf-bay-calculator/|golf bay calculator]] or the [[link:/golf/garage-room-fit-checker/|garage fit checker]].</p>
''' + SRC_GOLF_SPACE + '''
<p>See also [[link:/compare/radar-vs-camera-launch-monitors/|radar vs camera]] and [[link:/golf/golf-simulator-small-rooms/|small rooms]].</p>''',
        "related": [
            ("/compare/radar-vs-camera-launch-monitors/", "Radar vs camera", "The full comparison of official placement."),
            ("/golf/garage-room-fit-checker/", "Garage fit checker", "Enter the room you measured."),
            ("/golf/golf-simulator-small-rooms/", "Small rooms", "Official depth and width when space is tight."),
        ],
    },
    {
        "path": "/compare/golf-simulator-projectors-uk/",
        "title": "Golf simulator projectors UK: throw, lumens and dated prices",
        "short": "Projectors UK",
        "description": "Compare the three short-throw golf projectors listed on this site: official throw, cited lumens, lamp or laser, and dated Amazon UK prices.",
        "crumbs": COMPARE,
        "og": "compare",
        "faq": [
            ("What throw ratio do the listed projectors use?", "Official throw is 0.69 to 0.83 for the BenQ TH671ST and AH700ST, and a fixed 0.49:1 for the Optoma GT1080HDR. Multiply image width by that ratio for lens-to-screen distance."),
            ("How many lumens do the listed projectors publish?", "Figures already cited on this site from official pages are 3,000 ANSI lumens for the TH671ST, 4,000 ANSI lumens for the AH700ST, and 3,800 lumens for the GT1080HDR. We have not measured brightness, and we do not publish a minimum lumen figure for every UK garage."),
            ("Lamp or laser on these three models?", "The TH671ST and GT1080HDR use lamps. Official lamp-life figures already cited are Normal 4,000 hours and SmartEco 10,000 hours for the TH671ST, and up to 15,000 hours in Eco+ for the GT1080HDR. The AH700ST uses a laser with an official 20,000-hour light-source life."),
            ("How far from a 2.4 m wide screen should they sit?", "Worked distances already on this site: BenQ TH671ST and AH700ST about 1.66 to 1.99 m, Optoma GT1080HDR about 1.18 m. Those are lens-to-image distances, not total room depth."),
        ],
        "body": '''<p class="lede">This page compares the three short-throw projectors already listed on this site. Official throw, cited lumens, lamp or laser life, and dated Amazon UK prices only. It is not a test and not a ranking.</p>
<section class="aeo-answer" aria-label="Quick answer"><span class="aeo-label">Quick answer</span>
<h2>Which listed projector throw fits a UK bay?</h2>
<p>For a 2.4 m wide 16:9 image, the BenQ TH671ST and laser AH700ST sit about 1.66 to 1.99 m from the screen (official throw 0.69 to 0.83). The Optoma GT1080HDR sits about 1.18 m away (official 0.49:1). Cited brightness is 3,000 ANSI lumens, 4,000 ANSI lumens and 3,800 lumens. Dated Amazon UK prices are on the product cards. Confirm the current listing before you buy.</p>
</section>
<h2>Official figures already cited on this site</h2>
<div class="tbl"><table>
<thead><tr><th scope="col">Model</th><th scope="col">Cited brightness</th><th scope="col">Official throw</th><th scope="col">Light source</th><th scope="col">Dated Amazon UK price</th></tr></thead>
<tbody>
<tr><td>[[buy:benq-th671st|BenQ TH671ST]]</td><td>3,000 ANSI lumens</td><td>0.69 to 0.83</td><td>Lamp. Official life: Normal 4,000 hours, ECO 10,000 hours, SmartEco 10,000 hours, LampSave 15,000 hours</td><td>[[price:benq-th671st]]</td></tr>
<tr><td>[[buy:benq-ah700st|BenQ AH700ST]]</td><td>4,000 ANSI lumens</td><td>0.69 to 0.83</td><td>Laser. Official light-source life 20,000 hours</td><td>[[price:benq-ah700st]]</td></tr>
<tr><td>[[buy:optoma-gt1080hdr|Optoma GT1080HDR]]</td><td>3,800 lumens</td><td>0.49:1 fixed</td><td>Lamp. Official life up to 4,000 hours (Bright), 12,000 (Dynamic), 10,000 (Eco), 15,000 (Eco+)</td><td>[[price:optoma-gt1080hdr]]</td></tr>
</tbody>
</table></div>
<p class="small">Prices are dated Amazon UK snapshots. Light-source life and throw are from official specification tables already cited on this site. We have not dated a replacement-lamp price.</p>
<h2>Throw distance for listed screen widths</h2>
<p>Throw distance = image width × official throw ratio. These are lens-to-screen distances.</p>
<div class="tbl"><table>
<thead><tr><th scope="col">Image width</th><th scope="col">BenQ 0.69</th><th scope="col">BenQ 0.83</th><th scope="col">Optoma 0.49:1</th></tr></thead>
<tbody>
<tr><td>2.0 m</td><td>1.38 m</td><td>1.66 m</td><td>0.98 m</td></tr>
<tr><td>2.4 m listed SimSpace width</td><td>1.66 m</td><td>1.99 m</td><td>1.18 m</td></tr>
<tr><td>2.9 m GoSports listing width</td><td>2.00 m</td><td>2.41 m</td><td>1.42 m</td></tr>
</tbody>
</table></div>
<p>Enter your room and a listed screen on the [[link:/golf/screen-and-throw-calculator/|screen and throw calculator]].</p>
<h2>Lamp or laser</h2>
<p>The two lamp models and the laser model differ on official light-source life, as in the table above. We have not dated a replacement-lamp price, a warm-up time, or a brightness-over-time test. Choose from the official figures and the dated listing, then confirm the current maker page.</p>
<h2>Brightness</h2>
<p>BenQ notes already cited on this site say 3,000 ANSI lumens on the TH671ST keeps the image visible with room lights on, and the AH700ST is listed at 4,000 ANSI lumens. Optoma's official page lists 3,800 lumens, measured in accordance with ISO 21118. We do not publish a garage lumen minimum beyond those cited figures. Room light, screen size and throw still matter. See [[link:/golf/golf-simulator-lighting-and-glare/|lighting and glare]].</p>
<h2>Mounting</h2>
<p>Ceiling or shelf placement is covered on [[link:/golf/golf-simulator-projector-placement/|projector placement]]. Check the maker's offset and mount notes before you drill. Throw distance does not replace hitting depth or the official gap behind the screen.</p>
''' + SRC_PROJECTOR + '''
<p>See also [[link:/golf/golf-simulator-projectors/|golf simulator projectors]] and [[link:/golf/projector-throw-ratio-and-room-depth/|throw ratio and room depth]].</p>''',
        "related": [
            ("/golf/golf-simulator-projectors/", "Golf simulator projectors", "The same three models, with product cards."),
            ("/golf/screen-and-throw-calculator/", "Screen and throw calculator", "Listed screen sizes and official throw ratios."),
            ("/golf/projector-throw-ratio-and-room-depth/", "Throw ratio guide", "Worked distances for 2.0 m, 2.4 m and 2.9 m images."),
        ],
    },
    {
        "path": "/golf/garden-room-golf-simulator-uk/",
        "title": "Garden room golf simulator planning UK",
        "short": "Garden room planning UK",
        "description": "Plan a UK garden-room golf bay from official space figures, England outbuilding limits and registered-electrician notes. Not legal advice.",
        "crumbs": GOLF,
        "og": "golf",
        "faq": [
            ("Do I need planning permission for a garden room golf simulator?", "There is no official Planning Portal rule written only for golf simulators. For a new outbuilding in England, the official Planning Portal outbuildings page, read 30 Nov 2026, says outbuildings are considered permitted development if every listed limit is met. This is not legal advice. Check with your local planning authority. Rules differ outside England."),
            ("What size garden room do official golf figures suggest?", "Use the same official figures as any indoor bay. SkyTrak says 10 ft (3.05 m) typically offers ample ceiling clearance and many golfers say 9 ft (2.74 m) is enough. SkyTrak generally suggests 12 ft (3.66 m) of width. Rapsodo's official indoor total is a little more than 15 ft for the MLM2PRO. Measure the finished internal room."),
            ("How much does a golf simulator garden room cost in the UK?", "This site has not dated a garden-room shell, electrical-install or insulation price. Dated simulator hardware is on the UK dated costs page and the budget builder. Ask suppliers and a registered electrician for current quotes."),
            ("Can I use a garden room golf simulator all year?", "Only if the building stays dry and within each maker's keep-dry and temperature notes. Official Square Golf HOME guidance is indoor only. Official SkyTrak notes say not to let the unit get wet and not to expose it to extreme temperatures."),
        ],
        "body": '''<p class="lede">A dry, enclosed garden room can be planned like any other indoor bay once it exists. This page uses official space figures, official England outbuilding limits already cited on this site, and registered-electrician notes. It does not invent a garden-room size, a build cost, or an insulation thickness.</p>
<section class="aeo-answer" aria-label="Quick answer"><span class="aeo-label">Quick answer</span>
<h2>What size garden room for a golf simulator in the UK?</h2>
<p>Measure the finished internal height from the hitting mat, then width and depth. SkyTrak says 10 ft (3.05 m) typically offers ample ceiling clearance and many golfers say 9 ft (2.74 m) is enough. SkyTrak generally suggests 12 ft (3.66 m) of width. Rapsodo's official MLM2PRO FAQ gives a little more than 15 ft total indoor depth for that radar unit. The official Planning Portal height limit is 2.5 metres if an outbuilding is within 2 metres of a boundary. That 2.5 metre figure is lower than SkyTrak's 9 ft note, so a building put up to that limit may not meet the maker's published ceiling figure.</p>
</section>
<h2>Official space figures</h2>
<div class="tbl"><table>
<thead><tr><th scope="col">Dimension</th><th scope="col">Official figure already cited</th><th scope="col">Source</th></tr></thead>
<tbody>
<tr><td>Ceiling</td><td>10 ft (3.05 m) typically ample; many golfers say 9 ft (2.74 m) is enough</td><td>SkyTrak plan your space</td></tr>
<tr><td>Width</td><td>Generally 12 ft (3.66 m); plus 1 to 2 ft if left- and right-handed golfers share the bay</td><td>SkyTrak plan your space</td></tr>
<tr><td>Depth, radar</td><td>A little more than 15 ft total indoors</td><td>Rapsodo MLM2PRO FAQ</td></tr>
<tr><td>Depth, camera</td><td>Beside the ball; SkyTrak comfortable room depth 17 ft from their experience</td><td>SkyTrak plan your space</td></tr>
</tbody>
</table></div>
<p>Enter the finished room on the [[link:/golf/garage-room-fit-checker/|room fit checker]].</p>
<h2>Planning permission in England</h2>
<p>The official Planning Portal page “Planning Permission — Outbuildings”, fetched on 30 Nov 2026, says outbuildings are considered permitted development, not needing planning permission, if every listed limit and condition is met. Official limits we can quote from that page include:</p>
<ul>
<li>No outbuilding on land forward of a wall forming the principal elevation.</li>
<li>Single storey, with a maximum eaves height of 2.5 metres and a maximum overall height of 4 metres with a dual pitched roof, or 3 metres for any other roof.</li>
<li>A maximum height of 2.5 metres if the building is within 2 metres of a boundary.</li>
<li>No more than half the area of land around the original house covered by additions or other buildings.</li>
<li>The allowances apply to houses, not to flats or maisonettes.</li>
<li>Any outbuilding within the curtilage of a listed building will require planning permission.</li>
</ul>
<p class="callout">This is a reading of official Planning Portal and GOV.UK pages already cited on the planning permission guide. It is not legal advice. Contact your local planning authority before you build. Rules differ in Scotland, Wales and Northern Ireland.</p>
<p>Full official wording is on [[link:/golf/golf-simulator-planning-permission/|planning permission for a UK garden golf bay]].</p>
<h2>Electrical installation</h2>
<p>If you need a new supply to a garden room, use a registered electrician. Electrical Safety First says outdoor leads should be outdoor-rated and weather-resistant. A trailing indoor lead is not a standing garden supply. In England and Wales, a new circuit or a new consumer unit is typically notifiable work. See [[link:/golf/garage-electrics-for-a-golf-simulator/|garage and garden electrics]]. If you want someone to look at a supply, the [[link:/contact/|contact page]] links to the existing Jobber request form.</p>
<h2>Keep-dry and indoor-only notes</h2>
<p>Official SkyTrak care notes say not to allow the unit to get wet and not to expose it to extreme temperatures. Official Square Golf HOME guidance is indoor only. A damp or unheated building can be the wrong place for a monitor or projector even if the swing fits. See [[link:/golf/golf-simulator-garden-room/|garden rooms and sheds]] and [[link:/golf/damp-garage-golf-simulator/|damp garages]].</p>
<p>We have not dated a garden-room insulation thickness, a heater price, or a shell price. Those are supplier and installer quotes, not figures on this site.</p>
<h2>Dated simulator hardware</h2>
<p>Once the room exists and is dry, dated Amazon UK hardware is on [[link:/golf/budget-builder-uk/|UK dated hardware costs]] and the [[link:/golf/budget-builder/|budget builder]]. Measure first.</p>
<h2>Sources</h2><ul class="sources">
<li>Planning Portal, Planning Permission — Outbuildings, fetched 30 Nov 2026: <a href="https://www.planningportal.co.uk/permission/common-projects/outbuildings/planning-permission" rel="noopener" target="_blank">https://www.planningportal.co.uk/permission/common-projects/outbuildings/planning-permission</a></li>
<li>GOV.UK, Permitted development rights for householders: technical guidance, fetched 30 Nov 2026: <a href="https://www.gov.uk/government/publications/permitted-development-rights-for-householders-technical-guidance/permitted-development-rights-for-householders-technical-guidance" rel="noopener" target="_blank">https://www.gov.uk/government/publications/permitted-development-rights-for-householders-technical-guidance/permitted-development-rights-for-householders-technical-guidance</a></li>
<li>Electrical Safety First, find a registered electrician: <a href="https://www.electricalsafetyfirst.org.uk/find-a-registered-electrician" rel="noopener" target="_blank">https://www.electricalsafetyfirst.org.uk/find-a-registered-electrician</a></li>
</ul>
''' + SRC_GOLF_SPACE + '''
<p>See also [[link:/golf/golf-simulator-garden-room/|garden room basics]].</p>''',
        "related": [
            ("/golf/golf-simulator-garden-room/", "Garden room basics", "Official indoor-only and keep-dry notes."),
            ("/golf/golf-simulator-planning-permission/", "Planning permission", "Official England outbuilding limits."),
            ("/golf/garage-room-fit-checker/", "Room fit checker", "Enter the finished internal room."),
        ],
    },
]
