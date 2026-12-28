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
        "crumbs": GOLF,
        "og": "golf",
        "faq": [
            ("What size is a typical UK single garage?", "A UK single garage is typically around 2.4 m (8 ft) wide and 4.9 m (16 ft) deep, though sizes vary. Many have ceiling heights around 2.4 m (8 ft) before any door tracks. These are general figures, not official standards. Measure your actual space."),
            ("What size is a typical UK double garage?", "A UK double garage is typically around 5.5 m (18 ft) wide and 5.5 m (18 ft) deep, with ceiling heights often around 2.4 to 2.7 m (8 to 9 ft). These are general figures. Actual dimensions vary by build year and style."),
            ("Can I fit a golf simulator in a small room?", "It depends on the ceiling height and depth. SkyTrak says 9 ft (2.74 m) may be enough for many golfers and 10 ft (3.05 m) typically offers ample clearance. A camera launch monitor beside the ball needs less depth than a radar unit behind it."),
            ("What is the minimum ceiling height for a golf simulator?", "SkyTrak's official page says a 10 ft (3.05 m) ceiling typically offers ample clearance and many golfers say 9 ft (2.74 m) is enough. Rapsodo says 9 ft may suit golfers about 5 ft 8 in and under, and taller golfers may need 10 or 11 ft."),
        ],
        "body": '''<p class="lede">Check whether your UK garage, spare room or garden room fits a home golf simulator. Enter your room dimensions, your handedness and golfer height, and see a clear fit verdict with recommended launch monitor type and screen size.</p>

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
  <button type="button" class="preset-btn" data-gfc-preset="single">UK single garage (est. 2.4 × 2.4 × 4.9 m)</button>
  <button type="button" class="preset-btn" data-gfc-preset="double">UK double garage (est. 2.7 × 5.5 × 5.5 m)</button>
  <button type="button" class="preset-btn" data-gfc-preset="spare">Spare room (est. 2.4 × 3.0 × 4.0 m)</button>
  <button type="button" class="preset-btn" data-gfc-preset="garden">Garden room (est. 2.5 × 4.0 × 5.0 m)</button>
</div>
<p class="small">Presets are estimates only. UK garages and rooms vary widely. Always measure your actual space.</p>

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

<h3>Recommended screen size</h3>
<p>The tool suggests a screen width based on your room width, leaving clearance for side netting and the golfer's stance. These are general suggestions, not official requirements. Check the screen manufacturer's installation guide.</p>

<h2>UK garage and room dimensions</h2>
<p>UK garages and rooms vary widely. The figures below are general estimates, not official standards.</p>
<div class="tbl"><table>
<thead><tr><th scope="col">Room type</th><th scope="col">Typical width</th><th scope="col">Typical depth</th><th scope="col">Typical ceiling</th><th scope="col">Notes</th></tr></thead>
<tbody>
<tr><td>UK single garage</td><td>2.4 m (8 ft)</td><td>4.9 m (16 ft)</td><td>2.1–2.4 m (7–8 ft)</td><td>Often tight on ceiling height. Measure below door tracks.</td></tr>
<tr><td>UK double garage</td><td>5.5 m (18 ft)</td><td>5.5 m (18 ft)</td><td>2.4–2.7 m (8–9 ft)</td><td>More space for a full bay, but ceiling can still be low.</td></tr>
<tr><td>Spare room</td><td>3.0 m (10 ft)</td><td>3.5–4.0 m (11–13 ft)</td><td>2.4 m (8 ft)</td><td>May suit a net and camera monitor without a projector.</td></tr>
<tr><td>Garden room</td><td>4.0–5.0 m (13–16 ft)</td><td>5.0–6.0 m (16–20 ft)</td><td>2.4–2.7 m (8–9 ft)</td><td>Purpose-built rooms can be designed for golf.</td></tr>
</tbody>
</table></div>

<p>Next steps: Use the [[link:/golf/budget-builder-uk/|UK budget builder]] to price your setup, or read the [[link:/golf/garage-golf-simulator-setups-uk/|garage simulator setups guide]] for single vs double garage advice.</p>
''' + SRC_GOLF_SPACE + '''
<p>See also [[link:/golf/room-size-guide/|Room size guide]] and [[link:/golf/golf-simulator-ceiling-height/|Ceiling height guide]].</p>''',
        "related": [
            ("/golf/garage-golf-simulator-setups-uk/", "Garage simulator setups UK", "Single vs double garage planning guide."),
            ("/golf/budget-builder-uk/", "UK budget builder", "Price your golf simulator setup."),
            ("/compare/radar-vs-camera-small-uk-rooms/", "Radar vs camera for small rooms", "Which launch monitor type suits your room."),
        ],
    },
    
    # ========== TOOL 2: UK Budget Builder ==========
    {
        "path": "/golf/budget-builder-uk/",
        "title": "Home Golf Simulator UK Budget Builder",
        "short": "UK budget builder",
        "description": "Build a realistic UK budget for a home golf simulator. Select launch monitor, enclosure, mat, projector, PC and flooring to see a price range and shopping checklist.",
        "crumbs": GOLF,
        "og": "golf",
        "faq": [
            ("How much does a basic home golf simulator cost in the UK?", "A basic setup with a launch monitor, practice net and hitting mat starts from around £600 to £1,000, based on dated Amazon UK prices. This excludes a projected image. Add a projector and impact screen for a full simulator experience, which can bring the total to £2,500 to £4,000."),
            ("What is the cheapest golf simulator setup UK?", "The most affordable option is a garden net with a budget launch monitor like the Shot Scope LM1 or Garmin Approach R10. This can cost under £700 based on dated Amazon UK prices. You get shot data but no projected courses."),
            ("Do I need a PC for a golf simulator?", "It depends on the launch monitor. Some like the Garmin R10 and R50 work with a phone or tablet. Others like the SkyTrak can connect to a PC for software like GSPro. Official GSPro requirements state Windows 10 or 11."),
            ("What flooring do I need for a golf simulator?", "A hitting mat is essential. Beyond that, rubber flooring or gym tiles can protect the floor and reduce fatigue. Costs vary from £50 for basic mats to £300+ for full room flooring."),
        ],
        "body": '''<p class="lede">Build a realistic UK budget for your home golf simulator. Select components in each category to see a total price range and a shopping checklist. All prices are dated Amazon UK snapshots or official prices, not live quotes.</p>

<div class="callout">This tool uses prices already dated on this site. It runs entirely in your browser. Nothing is sent to any server. Prices change, so check the current listing before you buy.</div>

<div class="room-tool" id="uk-budget-builder">
<h2>Select your components</h2>

<div id="ukbb-grid" class="budget-grid">
<!-- JavaScript renders the component selectors here -->
</div>

<div id="ukbb-results" class="room-results" role="status" aria-live="polite">
<p class="small">Enable JavaScript to build your budget.</p>
</div>

<script type="application/json" id="ukbb-data">{
  "categories": [
    {
      "id": "monitor",
      "label": "Launch monitor",
      "required": true,
      "options": [
        {"name": "Shot Scope LM1", "price_low": 199, "price_high": 249, "note": "Radar, behind ball. Free app.", "checked": "30 Nov 2026"},
        {"name": "Garmin Approach R10", "price_low": 399, "price_high": 449, "note": "Radar, behind ball. Garmin Golf app.", "checked": "30 Nov 2026"},
        {"name": "Rapsodo MLM2PRO", "price_low": 549, "price_high": 599, "note": "Radar, behind ball. Impact video.", "checked": "30 Nov 2026"},
        {"name": "Square Golf Home", "price_low": 599, "price_high": 699, "note": "Camera, beside ball. Indoor only.", "checked": "30 Nov 2026"},
        {"name": "SkyTrak ST MAX", "price_low": 1599, "price_high": 1799, "note": "Camera, beside ball. No subscription required.", "checked": "30 Nov 2026"},
        {"name": "Garmin Approach R50", "price_low": 4500, "price_high": 4900, "note": "Camera, beside ball. Built-in screen.", "checked": "30 Nov 2026"}
      ]
    },
    {
      "id": "enclosure",
      "label": "Enclosure / Net / Screen",
      "required": true,
      "options": [
        {"name": "Garden practice net (basic)", "price_low": 50, "price_high": 100, "note": "Outdoor use. No projection.", "checked": "24 Nov 2026"},
        {"name": "Framed practice cage (3m)", "price_low": 150, "price_high": 250, "note": "Indoor net. No projection.", "checked": "30 Nov 2026"},
        {"name": "SimSpace Deluxe Home Driving Net", "price_low": 190, "price_high": 230, "note": "Framed net with side returns.", "checked": "30 Nov 2026"},
        {"name": "Impact screen (fabric only)", "price_low": 100, "price_high": 200, "note": "Needs frame or wall mount.", "checked": "30 Nov 2026"},
        {"name": "SimSpace golf simulator enclosure", "price_low": 1200, "price_high": 1400, "note": "Full frame. Screen separate.", "checked": "24 Nov 2026"}
      ]
    },
    {
      "id": "mat",
      "label": "Hitting mat",
      "required": true,
      "options": [
        {"name": "Strike strip (small)", "price_low": 30, "price_high": 60, "note": "Swing path only. No stance.", "checked": "24 Nov 2026"},
        {"name": "Stance mat (1.5 × 1.2 m)", "price_low": 100, "price_high": 150, "note": "Full stance with ball tray.", "checked": "30 Nov 2026"},
        {"name": "Commercial-grade mat", "price_low": 250, "price_high": 400, "note": "Larger size, better feel.", "checked": "30 Nov 2026"}
      ]
    },
    {
      "id": "projector",
      "label": "Projector (optional)",
      "required": false,
      "options": [
        {"name": "None (net only setup)", "price_low": 0, "price_high": 0, "note": "No projected image.", "checked": "N/A"},
        {"name": "Budget short-throw (2500+ lumens)", "price_low": 300, "price_high": 500, "note": "May struggle in bright rooms.", "checked": "30 Nov 2026"},
        {"name": "BenQ TH671ST (3000 lumens)", "price_low": 650, "price_high": 800, "note": "Throw ratio 0.69–0.83:1. Lamp.", "checked": "30 Nov 2026"},
        {"name": "BenQ AH700ST (3600 lumens, laser)", "price_low": 1600, "price_high": 1850, "note": "Throw ratio 0.69–0.83:1. Laser.", "checked": "30 Nov 2026"},
        {"name": "Optoma GT1080HDR (3800 lumens)", "price_low": 650, "price_high": 850, "note": "Throw ratio 0.49:1. Lamp.", "checked": "30 Nov 2026"}
      ]
    },
    {
      "id": "computer",
      "label": "PC / Device (optional)",
      "required": false,
      "options": [
        {"name": "Use existing phone/tablet", "price_low": 0, "price_high": 0, "note": "Works with R10, R50, some others.", "checked": "N/A"},
        {"name": "Use existing PC", "price_low": 0, "price_high": 0, "note": "Check GSPro/E6 requirements.", "checked": "N/A"},
        {"name": "Budget gaming PC", "price_low": 500, "price_high": 800, "note": "Entry level for GSPro.", "checked": "Est."},
        {"name": "Mid-range gaming PC", "price_low": 900, "price_high": 1300, "note": "Smoother GSPro/E6 experience.", "checked": "Est."},
        {"name": "iPad (for compatible monitors)", "price_low": 350, "price_high": 600, "note": "For Garmin, some others.", "checked": "Est."}
      ]
    },
    {
      "id": "flooring",
      "label": "Flooring (optional)",
      "required": false,
      "options": [
        {"name": "None (use existing floor)", "price_low": 0, "price_high": 0, "note": "Concrete or carpet.", "checked": "N/A"},
        {"name": "Rubber gym tiles (basic area)", "price_low": 50, "price_high": 150, "note": "Around hitting area only.", "checked": "Est."},
        {"name": "Full room rubber flooring", "price_low": 200, "price_high": 400, "note": "Better cushioning and look.", "checked": "Est."},
        {"name": "Artificial turf / grass effect", "price_low": 150, "price_high": 350, "note": "Golf course appearance.", "checked": "Est."}
      ]
    }
  ]
}</script>
</div>

<h2>Budget tier summary (UK)</h2>
<div class="tbl"><table>
<thead><tr><th scope="col">Budget tier</th><th scope="col">Typical range</th><th scope="col">What you get</th><th scope="col">Suits</th></tr></thead>
<tbody>
<tr><td><strong>Entry level</strong></td><td>£600–£1,000</td><td>Budget radar monitor + net + mat</td><td>Outdoor practice, basic data</td></tr>
<tr><td><strong>Mid-range net</strong></td><td>£1,000–£2,000</td><td>Better monitor + framed net + quality mat</td><td>Indoor practice without projection</td></tr>
<tr><td><strong>Projected bay</strong></td><td>£2,500–£5,000</td><td>Camera monitor + enclosure + screen + projector + mat</td><td>Full simulator experience</td></tr>
<tr><td><strong>Full studio bay</strong></td><td>£5,000–£10,000+</td><td>High-end monitor + laser projector + full enclosure + PC</td><td>Complete studio setup</td></tr>
</tbody>
</table></div>

<h2>What is not included</h2>
<ul>
<li><strong>Delivery costs</strong> – vary by seller and item weight</li>
<li><strong>Software subscriptions</strong> – some monitors need paid memberships for course play</li>
<li><strong>Installation</strong> – professional fitting if needed</li>
<li><strong>Electrical work</strong> – new circuits should be installed by a registered electrician</li>
</ul>

<p>Use the [[link:/golf/garage-room-fit-checker/|garage fit checker]] to confirm your room dimensions first.</p>

<h2>Sources</h2><ul class="sources">
<li>Amazon UK listings for each item, checked on the date shown (site-wide check 24 Nov 2026, plus items added or rechecked on 30 Nov 2026).</li>
<li>PC price estimates are general UK market figures, not specific listings.</li>
</ul>
<p>See also [[link:/golf/budget-golf-simulator-builds/|Budget golf simulator builds]] and [[link:/golf/golf-simulator-software/|Software and subscriptions]].</p>''',
        "related": [
            ("/golf/garage-room-fit-checker/", "Garage fit checker", "Check if your room fits first."),
            ("/golf/budget-golf-simulator-builds/", "Budget builds", "Example baskets by price band."),
            ("/compare/golf-simulator-projectors-uk/", "Projectors guide", "Short-throw projector comparison."),
        ],
    },
    
    # ========== GUIDE 1: Garage Golf Simulator Setups UK ==========
    {
        "path": "/golf/garage-golf-simulator-setups-uk/",
        "title": "Garage Golf Simulator Setups UK: Single vs Double Garage Guide",
        "short": "Garage setups UK",
        "description": "Plan a golf simulator in a UK single or double garage. Compare space requirements, launch monitor options and realistic budget tiers for garage bays.",
        "crumbs": GOLF,
        "og": "golf",
        "faq": [
            ("Can I fit a golf simulator in a UK single garage?", "It depends on the ceiling height and depth. Many UK single garages have ceilings around 2.1–2.4 m (7–8 ft), which is below the 2.74 m (9 ft) figure often discussed. A camera launch monitor beside the ball may work if ceiling height is sufficient, but a radar unit needs more depth behind the golfer."),
            ("Is a double garage better for a golf simulator?", "A UK double garage typically offers more width (5–6 m) and sometimes higher ceilings, making it easier to fit a full enclosure with side netting. The extra space allows for both left- and right-handed golfers and a larger impact screen."),
            ("What if my garage ceiling is too low?", "If the ceiling is below 2.74 m (9 ft), a full driver swing may hit the ceiling. Options include irons-only practice, using a garden room instead, or accepting the limitation for chipping and putting practice."),
            ("Can I still park a car in a garage with a golf simulator?", "Some golfers use a foldable net that can be moved, but a full enclosure with projector typically needs the garage full-time. Consider whether the trade-off is worthwhile."),
        ],
        "body": '''<p class="lede">Planning a golf simulator in your UK garage? This guide compares single and double garages, explains space requirements using official figures, and suggests realistic setups for each.</p>

<section class="aeo-answer" aria-label="Quick answer"><span class="aeo-label">Quick answer</span>
<h2>What size garage do you need for a golf simulator?</h2>
<p>A UK single garage (typically 2.4 × 4.9 m with 2.1–2.4 m ceiling) is tight for a full simulator. The ceiling is often below the 2.74 m (9 ft) minimum many golfers need. A UK double garage (typically 5.5 × 5.5 m with 2.4–2.7 m ceiling) is more practical, with room for a full enclosure, side netting and either radar or camera launch monitors.</p>
</section>

<h2>UK garage dimensions compared</h2>
<p>UK garages vary, but here are typical ranges:</p>
<div class="tbl"><table>
<thead><tr><th scope="col">Garage type</th><th scope="col">Width</th><th scope="col">Depth</th><th scope="col">Ceiling height</th><th scope="col">Golf simulator verdict</th></tr></thead>
<tbody>
<tr><td><strong>UK single garage</strong></td><td>2.4–2.7 m (8–9 ft)</td><td>4.9–5.5 m (16–18 ft)</td><td>2.1–2.4 m (7–8 ft)</td><td>Tight. Ceiling often too low for full driver swing.</td></tr>
<tr><td><strong>UK double garage</strong></td><td>5.0–6.0 m (16–20 ft)</td><td>5.5–6.0 m (18–20 ft)</td><td>2.4–2.7 m (8–9 ft)</td><td>Better fit. May meet official 9 ft ceiling figure.</td></tr>
<tr><td><strong>Large/custom garage</strong></td><td>6.0+ m (20+ ft)</td><td>6.0+ m (20+ ft)</td><td>2.7–3.0 m (9–10 ft)</td><td>Good fit. Room for full bay with options.</td></tr>
</tbody>
</table></div>

<h2>Space requirements from official sources</h2>
<p>These figures come from manufacturer documentation:</p>
<ul>
<li><strong>Ceiling height:</strong> SkyTrak says 10 ft (3.05 m) typically offers ample clearance; many golfers say 9 ft (2.74 m) is enough. Rapsodo says 9 ft may suit golfers about 5 ft 8 in and under.</li>
<li><strong>Width:</strong> SkyTrak generally suggests 12 ft (3.66 m) for a more spacious feel, plus 1–2 ft if left- and right-handed golfers share the bay.</li>
<li><strong>Depth (radar):</strong> Rapsodo's official MLM2PRO FAQ says a little more than 15 ft (about 4.57 m) total indoor depth. Garmin R10 needs 1.8–2.4 m behind the tee plus at least 2.4 m of ball flight.</li>
<li><strong>Depth (camera):</strong> Camera units beside the ball do not need space behind the golfer. SkyTrak's comfortable room depth is 17 ft (5.18 m) from their experience.</li>
</ul>

<h2>Single garage setup options</h2>
<h3>Challenge: Low ceiling</h3>
<p>Most UK single garages have ceilings around 2.1–2.4 m (7–8 ft), which is below the 2.74 m (9 ft) figure. Options:</p>
<ul>
<li><strong>Irons and wedges only:</strong> Accept that full driver swings are not possible</li>
<li><strong>Net-only setup:</strong> No projector, use phone/tablet for data</li>
<li><strong>Chipping and putting focus:</strong> Practice short game indoors</li>
</ul>

<h3>Challenge: Limited width</h3>
<p>A single garage at 2.4 m wide is well under SkyTrak's 3.66 m suggestion. This limits screen size and may not leave room for safe swings.</p>

<h3>Suggested single garage setup (if ceiling permits)</h3>
<div class="tbl"><table>
<thead><tr><th scope="col">Component</th><th scope="col">Suggestion</th><th scope="col">Why</th></tr></thead>
<tbody>
<tr><td>Launch monitor</td><td>Camera type (SkyTrak, R50)</td><td>Does not need depth behind golfer</td></tr>
<tr><td>Net/screen</td><td>Compact net or small screen</td><td>Limited width</td></tr>
<tr><td>Projector</td><td>Optional or skip</td><td>Small screen limits benefit</td></tr>
<tr><td>Budget</td><td>£1,000–£2,500</td><td>Keep it simple if space is tight</td></tr>
</tbody>
</table></div>

<h2>Double garage setup options</h2>
<h3>Advantages</h3>
<ul>
<li><strong>Width:</strong> 5+ m allows full enclosure with side netting</li>
<li><strong>Ceiling:</strong> More likely to meet 9 ft (2.74 m) figure</li>
<li><strong>Depth:</strong> Room for radar monitor behind golfer</li>
<li><strong>Screen size:</strong> Can fit 3 m+ wide screen</li>
</ul>

<h3>Suggested double garage setup</h3>
<div class="tbl"><table>
<thead><tr><th scope="col">Component</th><th scope="col">Suggestion</th><th scope="col">Why</th></tr></thead>
<tbody>
<tr><td>Launch monitor</td><td>Either radar or camera</td><td>Depth usually sufficient for both</td></tr>
<tr><td>Enclosure</td><td>Full enclosure (e.g. SimSpace)</td><td>Width allows proper setup</td></tr>
<tr><td>Screen</td><td>2.5–3 m wide impact screen</td><td>Fits with clearance</td></tr>
<tr><td>Projector</td><td>Short-throw (BenQ TH671ST or similar)</td><td>Good brightness for garage</td></tr>
<tr><td>Budget</td><td>£3,000–£6,000</td><td>Full simulator experience</td></tr>
</tbody>
</table></div>

<h2>Garage-specific considerations</h2>
<h3>Garage door tracks</h3>
<p>Measure ceiling height from the hitting mat position to the lowest point, which is often the garage door track, not the ceiling itself.</p>

<h3>Electrics</h3>
<p>UK garages may need additional sockets. Any new circuits should be installed by a registered electrician. See [[link:/golf/garage-electrics-for-a-golf-simulator/|garage electrics guide]].</p>

<h3>Damp and temperature</h3>
<p>UK garages can be damp and cold. SkyTrak's keep-dry notes and SimSpace screen-care guidance apply. See [[link:/golf/damp-garage-golf-simulator/|damp garage guide]] and [[link:/golf/golf-simulator-in-a-cold-garage/|cold garage guide]].</p>

<h3>Lighting</h3>
<p>Camera launch monitors need adequate lighting. Avoid direct sunlight on the ball and sensor area.</p>

''' + SRC_GOLF_SPACE + '''
<p>Use the [[link:/golf/garage-room-fit-checker/|garage fit checker]] to check your specific dimensions.</p>''',
        "related": [
            ("/golf/garage-room-fit-checker/", "Garage fit checker", "Check if your garage dimensions work."),
            ("/golf/garage-golf-simulator/", "Garage golf simulator", "Step-by-step garage setup guide."),
            ("/compare/radar-vs-camera-small-uk-rooms/", "Radar vs camera", "Which monitor type for your space."),
        ],
    },
    
    # ========== GUIDE 2: Radar vs Camera Launch Monitors for Small UK Rooms ==========
    {
        "path": "/compare/radar-vs-camera-small-uk-rooms/",
        "title": "Radar vs Camera Launch Monitors for Small UK Rooms",
        "short": "Radar vs camera (small rooms)",
        "description": "Compare radar and camera golf launch monitors for small UK rooms. See official space requirements and which type fits garages, spare rooms and garden rooms.",
        "crumbs": COMPARE,
        "og": "compare",
        "faq": [
            ("What is the difference between radar and camera launch monitors?", "Radar launch monitors sit behind the ball and use Doppler radar to track ball and club movement. Camera (photometric) launch monitors sit beside the ball and use high-speed cameras to capture impact. Camera units need less depth behind the golfer."),
            ("Which launch monitor type is better for a small room?", "Camera launch monitors are generally better for small rooms because they do not need space behind the golfer. Garmin R50 sits about 0.5 m to the side of the tee. Radar units like the Garmin R10 need 1.8–2.4 m behind the tee."),
            ("Can I use a radar launch monitor indoors?", "Yes, if the room is deep enough. Rapsodo's official FAQ says a little more than 15 ft (about 4.57 m) total indoor depth for the MLM2PRO. Garmin R10 needs 1.8–2.4 m behind the tee plus at least 2.4 m of ball flight."),
            ("Do camera launch monitors work outdoors?", "Some do, some do not. Square Golf Home is indoor only. SkyTrak ST MAX works outdoors. Garmin R50 is designed for indoor use with its built-in screen. Check the manufacturer's official guidance."),
        ],
        "body": '''<p class="lede">Choosing between a radar and camera launch monitor for a small UK room? This guide compares official space requirements to help you decide which type fits your garage, spare room or garden room.</p>

<section class="aeo-answer" aria-label="Quick answer"><span class="aeo-label">Quick answer</span>
<h2>Radar or camera for a small UK room?</h2>
<p>For small UK rooms under 4.5 m (15 ft) deep, a camera launch monitor beside the ball is usually the better fit. Radar units need space behind the golfer: Rapsodo's official total is "a little more than 15 ft" (about 4.57 m). Camera units like the Garmin R50 (about 0.5 m to the side) and SkyTrak do not need that depth behind you.</p>
</section>

<h2>Space requirements compared</h2>
<div class="tbl"><table>
<thead><tr><th scope="col">Monitor type</th><th scope="col">Position</th><th scope="col">Depth requirement</th><th scope="col">Width requirement</th><th scope="col">Suits</th></tr></thead>
<tbody>
<tr><td><strong>Radar (behind ball)</strong></td><td>1.8–2.4 m behind tee</td><td>4.5–5+ m total</td><td>Standard swing width</td><td>Double garages, larger rooms</td></tr>
<tr><td><strong>Camera (beside ball)</strong></td><td>0.4–0.5 m beside tee</td><td>3.5–4+ m total</td><td>Needs side clearance</td><td>Single garages, spare rooms</td></tr>
</tbody>
</table></div>

<h2>Radar launch monitors</h2>
<h3>How they work</h3>
<p>Radar units sit behind the golfer and use Doppler radar to track the ball from impact through flight. They need enough depth for the unit behind the tee plus ball flight to the net or screen.</p>

<h3>Official space figures</h3>
<ul>
<li><strong>Garmin Approach R10:</strong> 1.8–2.4 m (6–8 ft) behind the tee, plus at least 2.4 m (8 ft) of ball flight to the net</li>
<li><strong>Rapsodo MLM2PRO:</strong> Official FAQ says 7.5 ft behind the ball, at least 8 ft to the net, "a little more than 15 ft" total indoors</li>
<li><strong>Shot Scope LM1:</strong> Behind-the-ball radar, similar space needs</li>
<li><strong>FlightScope Mevo:</strong> Behind-the-ball radar</li>
</ul>

<h3>Pros and cons for small rooms</h3>
<div class="tbl"><table>
<thead><tr><th scope="col">Pros</th><th scope="col">Cons</th></tr></thead>
<tbody>
<tr><td>Often lower cost (Garmin R10, Shot Scope LM1)</td><td>Needs depth behind golfer</td></tr>
<tr><td>Works outdoors (most models)</td><td>May not fit UK single garages</td></tr>
<tr><td>Good ball flight tracking</td><td>Minimum depth around 4.5 m</td></tr>
</tbody>
</table></div>

<h2>Camera (photometric) launch monitors</h2>
<h3>How they work</h3>
<p>Camera units sit beside the ball (or above, for overhead models) and use high-speed cameras to capture the ball and club at impact. They measure spin directly from ball markings.</p>

<h3>Official space figures</h3>
<ul>
<li><strong>Garmin Approach R50:</strong> About 0.5 m (1.5 ft) to the side of the tee</li>
<li><strong>SkyTrak ST MAX:</strong> Beside the ball, with 17 ft (5.18 m) comfortable room depth from SkyTrak's experience</li>
<li><strong>Square Golf Home:</strong> Beside the ball, indoor only</li>
<li><strong>Bushnell LPi:</strong> Beside the ball</li>
<li><strong>Uneekor EYE MINI:</strong> Overhead-mounted camera</li>
</ul>

<h3>Pros and cons for small rooms</h3>
<div class="tbl"><table>
<thead><tr><th scope="col">Pros</th><th scope="col">Cons</th></tr></thead>
<tbody>
<tr><td>Does not need depth behind golfer</td><td>Often higher cost</td></tr>
<tr><td>Works in shorter rooms</td><td>Some models indoor only</td></tr>
<tr><td>Direct spin measurement</td><td>Needs side clearance for unit</td></tr>
</tbody>
</table></div>

<h2>Room-by-room recommendations</h2>

<h3>UK single garage (2.4 × 4.9 m typical)</h3>
<p><strong>Recommendation:</strong> Camera beside ball (if ceiling height permits)</p>
<p>Depth of 4.9 m may be just enough for radar, but tight. Camera avoids this constraint. Main issue is often ceiling height (2.1–2.4 m typical).</p>

<h3>UK double garage (5.5 × 5.5 m typical)</h3>
<p><strong>Recommendation:</strong> Either type works</p>
<p>Depth of 5.5 m exceeds both radar and camera requirements. Choose based on budget and features.</p>

<h3>Spare room (3 × 4 m typical)</h3>
<p><strong>Recommendation:</strong> Camera beside ball</p>
<p>Depth of 4 m is below the 4.57 m radar total. Camera is the safer choice.</p>

<h3>Garden room (4 × 5 m typical)</h3>
<p><strong>Recommendation:</strong> Either type, depending on exact dimensions</p>
<p>Measure carefully. Purpose-built garden rooms for golf can be designed for either type.</p>

<h2>Decision flowchart</h2>
<ol>
<li><strong>Measure your room depth</strong> from net/screen position to back wall</li>
<li><strong>If depth is 4.6 m (15 ft) or more:</strong> Either radar or camera can work on depth</li>
<li><strong>If depth is 3.5–4.5 m (11–15 ft):</strong> Camera beside ball is the safer choice</li>
<li><strong>If depth is under 3.5 m (11 ft):</strong> Very tight for any simulator setup</li>
<li><strong>Check ceiling height:</strong> This is often the limiting factor in UK spaces</li>
</ol>

''' + SRC_GOLF_SPACE + '''
<p>See also [[link:/compare/radar-vs-camera-launch-monitors/|Radar vs camera (full guide)]] and [[link:/golf/garage-room-fit-checker/|Garage fit checker]].</p>''',
        "related": [
            ("/compare/radar-vs-camera-launch-monitors/", "Radar vs camera (full)", "Complete comparison of all models."),
            ("/golf/garage-room-fit-checker/", "Garage fit checker", "Check your specific room."),
            ("/golf/golf-simulator-small-rooms/", "Small room guide", "Planning for limited space."),
        ],
    },
    
    # ========== GUIDE 3: Golf Simulator Projectors UK ==========
    {
        "path": "/compare/golf-simulator-projectors-uk/",
        "title": "Golf Simulator Projectors UK: Short-Throw & Brightness Guide",
        "short": "Projectors UK",
        "description": "Compare short-throw golf simulator projectors for UK home bays. Official throw ratios, brightness, lamp vs laser, and Amazon UK prices for BenQ, Optoma and alternatives.",
        "crumbs": COMPARE,
        "og": "compare",
        "faq": [
            ("What throw ratio do I need for a golf simulator?", "A short throw ratio under 1.0 lets you project a large image from close to the screen. Optoma GT1080HDR has 0.49:1 (very short throw). BenQ TH671ST and AH700ST have 0.69–0.83:1. Lower numbers mean shorter distance for the same image size."),
            ("How many lumens for a golf simulator projector?", "2500–3000 lumens is a minimum for most garages. 3500+ lumens is better if the room has ambient light. The Optoma GT1080HDR has 3800 lumens. BenQ AH700ST has 3600 lumens."),
            ("Lamp or laser projector for golf simulator?", "Laser projectors (like BenQ AH700ST) have longer life (20,000+ hours), no warm-up time, and consistent brightness. Lamp projectors (like BenQ TH671ST, Optoma GT1080HDR) cost less upfront but lamps need replacing after 4,000–10,000 hours."),
            ("How far from the screen should a golf simulator projector be?", "Multiply the screen width by the throw ratio. For a 2.4 m wide screen: Optoma GT1080HDR at 0.49:1 = 1.18 m; BenQ TH671ST at 0.69:1 = 1.66 m. These are lens-to-screen distances, not total room depth."),
        ],
        "body": '''<p class="lede">Choosing a projector for your UK home golf simulator? This guide compares short-throw projectors with official specifications, throw distance calculations and dated Amazon UK prices.</p>

<section class="aeo-answer" aria-label="Quick answer"><span class="aeo-label">Quick answer</span>
<h2>Which projector for a UK golf simulator?</h2>
<p>For most UK garage bays, the BenQ TH671ST (3000 lumens, 0.69–0.83:1 throw, around £700–800) or Optoma GT1080HDR (3800 lumens, 0.49:1 throw, around £700–850) are popular choices. For studio setups, the BenQ AH700ST laser projector (3600 lumens, 0.69–0.83:1, around £1,700–1,850) offers longer life and no lamp replacement.</p>
</section>

<h2>Short-throw projectors compared</h2>
<div class="tbl"><table>
<thead><tr><th scope="col">Model</th><th scope="col">Lumens</th><th scope="col">Throw ratio</th><th scope="col">Light source</th><th scope="col">Life (hours)</th><th scope="col">Amazon UK (dated)</th></tr></thead>
<tbody>
<tr><td><strong>BenQ TH671ST</strong></td><td>3000</td><td>0.69–0.83:1</td><td>Lamp</td><td>4000 (normal), 10000 (SmartEco)</td><td>£738.99 (30 Nov 2026)</td></tr>
<tr><td><strong>BenQ AH700ST</strong></td><td>3600</td><td>0.69–0.83:1</td><td>Laser</td><td>20000+</td><td>£1,749.00 (30 Nov 2026)</td></tr>
<tr><td><strong>Optoma GT1080HDR</strong></td><td>3800</td><td>0.49:1</td><td>Lamp</td><td>4000 (bright), 15000 (Eco+)</td><td>£699.00 (30 Nov 2026)</td></tr>
</tbody>
</table></div>
<p class="small">Prices are dated Amazon UK snapshots, not live quotes. Light source life is from official specifications.</p>

<h2>Throw distance calculations</h2>
<p>Throw distance = screen width × throw ratio. These are lens-to-screen distances.</p>

<h3>For a 2.0 m (6.6 ft) wide screen</h3>
<div class="tbl"><table>
<thead><tr><th scope="col">Projector</th><th scope="col">Min distance</th><th scope="col">Max distance</th></tr></thead>
<tbody>
<tr><td>BenQ TH671ST/AH700ST (0.69–0.83:1)</td><td>1.38 m</td><td>1.66 m</td></tr>
<tr><td>Optoma GT1080HDR (0.49:1)</td><td>0.98 m</td><td>0.98 m (fixed)</td></tr>
</tbody>
</table></div>

<h3>For a 2.4 m (7.9 ft) wide screen</h3>
<div class="tbl"><table>
<thead><tr><th scope="col">Projector</th><th scope="col">Min distance</th><th scope="col">Max distance</th></tr></thead>
<tbody>
<tr><td>BenQ TH671ST/AH700ST (0.69–0.83:1)</td><td>1.66 m</td><td>1.99 m</td></tr>
<tr><td>Optoma GT1080HDR (0.49:1)</td><td>1.18 m</td><td>1.18 m (fixed)</td></tr>
</tbody>
</table></div>

<h3>For a 2.9 m (9.5 ft) wide screen</h3>
<div class="tbl"><table>
<thead><tr><th scope="col">Projector</th><th scope="col">Min distance</th><th scope="col">Max distance</th></tr></thead>
<tbody>
<tr><td>BenQ TH671ST/AH700ST (0.69–0.83:1)</td><td>2.00 m</td><td>2.41 m</td></tr>
<tr><td>Optoma GT1080HDR (0.49:1)</td><td>1.42 m</td><td>1.42 m (fixed)</td></tr>
</tbody>
</table></div>

<h2>Lamp vs laser: what to consider</h2>
<div class="tbl"><table>
<thead><tr><th scope="col">Factor</th><th scope="col">Lamp projector</th><th scope="col">Laser projector</th></tr></thead>
<tbody>
<tr><td><strong>Upfront cost</strong></td><td>Lower (£700–850)</td><td>Higher (£1,700+)</td></tr>
<tr><td><strong>Running cost</strong></td><td>Lamp replacement (£100–200 every few years)</td><td>None for 20,000+ hours</td></tr>
<tr><td><strong>Warm-up time</strong></td><td>30–60 seconds</td><td>Instant on</td></tr>
<tr><td><strong>Brightness over time</strong></td><td>Gradually dims</td><td>Maintains brightness longer</td></tr>
<tr><td><strong>Suits</strong></td><td>Budget-conscious, occasional use</td><td>Heavy use, studio setups</td></tr>
</tbody>
</table></div>

<h2>Brightness: how many lumens?</h2>
<ul>
<li><strong>2500 lumens:</strong> Minimum for a dark room</li>
<li><strong>3000 lumens:</strong> Good for most UK garages with controlled lighting</li>
<li><strong>3500+ lumens:</strong> Better for rooms with ambient light or larger screens</li>
</ul>
<p>The Optoma GT1080HDR at 3800 lumens is the brightest of the three. This matters if your garage has windows or if you cannot fully control the lighting.</p>

<h2>Mounting and placement</h2>
<ul>
<li><strong>Ceiling mount:</strong> Most common. Projects down onto the screen. Keeps projector out of the swing path.</li>
<li><strong>Floor/low mount:</strong> Some setups use a low shelf. Check the projector supports vertical keystone correction.</li>
<li><strong>Distance from screen:</strong> Use the throw calculations above. Leave a little extra for adjustment.</li>
</ul>

<h2>Which projector to choose?</h2>

<h3>Good value: Optoma GT1080HDR</h3>
<p>The shortest throw ratio (0.49:1) means it can be placed closer to the screen, saving space in tight UK garages. Bright at 3800 lumens. Good for rooms where projector placement is constrained.</p>

<h3>Popular choice: BenQ TH671ST</h3>
<p>Well-established in the golf simulator community. 3000 lumens is adequate for most garages. 0.69–0.83:1 throw ratio gives flexibility in placement.</p>

<h3>Laser option: BenQ AH700ST</h3>
<p>Laser light source means no lamp replacement for 20,000+ hours. Same throw ratio as the TH671ST. Worth considering for heavy use or if you want to avoid lamp costs.</p>

''' + SRC_PROJECTOR + '''
<p>See also [[link:/golf/golf-simulator-projector-placement/|Projector placement guide]] and [[link:/golf/projector-throw-ratio-and-room-depth/|Throw ratio and room depth]].</p>''',
        "related": [
            ("/golf/golf-simulator-projector-placement/", "Projector placement", "Where to mount your projector."),
            ("/golf/projector-throw-ratio-and-room-depth/", "Throw ratio guide", "Calculate your throw distance."),
            ("/golf/budget-builder-uk/", "UK budget builder", "Price your complete setup."),
        ],
    },
    
    # ========== GUIDE 4: Garden Room Golf Simulator Planning UK ==========
    {
        "path": "/golf/garden-room-golf-simulator-uk/",
        "title": "Garden Room Golf Simulator Planning & Build Guide UK",
        "short": "Garden room guide UK",
        "description": "Plan and build a golf simulator in a UK garden room. Covers size requirements, planning permission, electrical installation, insulation and year-round use.",
        "crumbs": GOLF,
        "og": "golf",
        "faq": [
            ("Do I need planning permission for a garden room golf simulator?", "In England, many garden buildings fall under permitted development (Class E) if they meet certain conditions: single storey, max height limits (2.5 m within 2 m of boundary, 4 m with dual pitch, 3 m otherwise), max 50% garden coverage. However, using it as a dwelling or for business may require permission. This is not legal advice—check with your local planning authority."),
            ("What size garden room do I need for a golf simulator?", "Based on official space figures: aim for at least 3 m (10 ft) ceiling height, 4 m (13 ft) width and 5 m (16 ft) depth. Larger is better. These dimensions allow for a full swing, enclosure with side netting, and either radar or camera launch monitors."),
            ("How much does a golf simulator garden room cost UK?", "Costs vary widely. A basic insulated garden room shell (4 × 5 m) can cost £15,000–£25,000. Add electrical installation (£500–£2,000), insulation upgrades, flooring and the simulator equipment (£3,000–£10,000+). Total can range from £20,000 to £50,000+."),
            ("Can I use a garden room golf simulator all year?", "With proper insulation, heating and electrical installation, yes. Consider: insulation (100 mm+ floor, walls, roof), heating (electric radiator, fan heater, underfloor), damp-proofing, and ventilation. Official SkyTrak keep-dry notes apply."),
        ],
        "body": '''<p class="lede">Planning a dedicated golf simulator in a UK garden room? This guide covers size requirements, planning rules, electrical installation, insulation and what you need for year-round use.</p>

<section class="aeo-answer" aria-label="Quick answer"><span class="aeo-label">Quick answer</span>
<h2>What size garden room for a golf simulator UK?</h2>
<p>Aim for at least 3 m (10 ft) internal ceiling height to clear a driver swing, 4 m (13 ft) internal width for the golfer plus enclosure, and 5 m (16 ft) internal depth for ball flight and standing room. A 4 × 5 m (13 × 16 ft) garden room with 3 m ceiling is a good starting point. Larger allows more comfort and flexibility with launch monitor type.</p>
</section>

<h2>Garden room size requirements</h2>
<p>These minimum sizes are based on official space figures from launch monitor manufacturers:</p>

<div class="tbl"><table>
<thead><tr><th scope="col">Dimension</th><th scope="col">Minimum</th><th scope="col">Recommended</th><th scope="col">Why</th></tr></thead>
<tbody>
<tr><td><strong>Ceiling height</strong></td><td>2.74 m (9 ft)</td><td>3.0 m+ (10 ft+)</td><td>SkyTrak: 10 ft typically ample, 9 ft works for many</td></tr>
<tr><td><strong>Width</strong></td><td>3.66 m (12 ft)</td><td>4.0 m+ (13 ft+)</td><td>SkyTrak generally suggests 12 ft; more for left/right handed</td></tr>
<tr><td><strong>Depth</strong></td><td>4.57 m (15 ft)</td><td>5.0 m+ (16 ft+)</td><td>Rapsodo says "little more than 15 ft" for radar indoors</td></tr>
</tbody>
</table></div>

<h2>Planning permission in England</h2>
<p>Many garden buildings fall under permitted development rights (Class E of the GPDO), meaning no planning application is needed if they meet these conditions:</p>
<ul>
<li>Single storey only</li>
<li>No sleeping accommodation</li>
<li>Maximum height 2.5 m if within 2 m of boundary</li>
<li>Maximum height 4 m (dual pitched roof) or 3 m (other) elsewhere</li>
<li>Maximum 50% garden coverage (combined with other outbuildings)</li>
<li>Not in front of the principal elevation</li>
<li>Not on designated land (conservation area, AONB, etc.) without further restrictions</li>
</ul>
<p class="callout"><strong>Note:</strong> This is general information from the Planning Portal and GOV.UK, not legal advice. Contact your local planning authority before building. Rules differ in Scotland, Wales and Northern Ireland.</p>

<h3>Height constraint issue</h3>
<p>The 2.5 m height limit within 2 m of a boundary is a problem for golf simulators, which typically need 2.74–3.05 m internal ceiling height. Options:</p>
<ul>
<li>Position the garden room more than 2 m from all boundaries (allowing 4 m external height)</li>
<li>Apply for planning permission if closer to boundary</li>
<li>Accept a lower ceiling and limit to irons/wedges</li>
</ul>

<h2>Electrical installation</h2>
<p>A garden room golf simulator needs:</p>
<ul>
<li><strong>Adequate sockets:</strong> For projector, launch monitor, PC, lighting, heating</li>
<li><strong>Dedicated circuit:</strong> Recommended for the simulator equipment</li>
<li><strong>Outdoor-rated supply:</strong> From house to garden room (armoured cable or conduit)</li>
<li><strong>Consumer unit:</strong> May need a separate unit in the garden room</li>
</ul>
<p class="callout"><strong>Important:</strong> Electrical work in a garden building may be notifiable under Part P of the Building Regulations. Use a registered electrician (NICEIC, NAPIT, etc.) who can self-certify the work.</p>

<h2>Insulation for year-round use</h2>
<p>To use the garden room in UK winter:</p>
<div class="tbl"><table>
<thead><tr><th scope="col">Area</th><th scope="col">Recommended</th><th scope="col">Notes</th></tr></thead>
<tbody>
<tr><td>Floor</td><td>100 mm+ insulation</td><td>Prevents cold from ground</td></tr>
<tr><td>Walls</td><td>100 mm+ insulation</td><td>Mineral wool or PIR boards</td></tr>
<tr><td>Roof</td><td>100 mm+ insulation</td><td>Warm roof construction preferred</td></tr>
<tr><td>Windows/doors</td><td>Double or triple glazed</td><td>Avoid large south-facing glass (overheating)</td></tr>
</tbody>
</table></div>

<h2>Heating options</h2>
<ul>
<li><strong>Electric panel heater:</strong> Simple, effective for insulated rooms</li>
<li><strong>Electric fan heater:</strong> Quick warm-up, noisier</li>
<li><strong>Underfloor heating:</strong> Comfortable, works well under rubber flooring</li>
<li><strong>Air source heat pump:</strong> Efficient but higher install cost</li>
</ul>
<p>Official Logitech temperature guidance for sim racing equipment is 10°C to 40°C. Similar caution applies to golf electronics—avoid very cold starts or extreme heat.</p>

<h2>Damp and ventilation</h2>
<p>UK garden rooms can suffer from condensation. Consider:</p>
<ul>
<li>Breathable construction or proper vapour barriers</li>
<li>Mechanical ventilation (extract fan or MVHR)</li>
<li>Dehumidifier for damp periods</li>
<li>Keeping the room heated to prevent cold surfaces</li>
</ul>
<p>SkyTrak's keep-dry notes and SimSpace screen-care guidance apply—see [[link:/golf/damp-garage-golf-simulator/|damp garage guide]].</p>

<h2>Example garden room golf simulator layout</h2>
<p>For a 4 m × 5 m (internal) garden room with 3 m ceiling:</p>
<ul>
<li><strong>Screen/net:</strong> 2.5–3 m wide, mounted on the far wall</li>
<li><strong>Hitting position:</strong> 1.5 m from screen, leaving 3.5 m behind for golfer + radar unit (if used)</li>
<li><strong>Projector:</strong> Ceiling mounted, 1.5–2 m from screen (depending on model)</li>
<li><strong>Launch monitor:</strong> Either radar (1.8–2.4 m behind ball) or camera (beside ball)</li>
<li><strong>Flooring:</strong> Rubber tiles or artificial turf</li>
</ul>

<h2>Estimated costs (UK)</h2>
<div class="tbl"><table>
<thead><tr><th scope="col">Item</th><th scope="col">Budget range</th><th scope="col">Notes</th></tr></thead>
<tbody>
<tr><td>Garden room shell (4 × 5 m, insulated)</td><td>£15,000–£25,000</td><td>Varies by supplier and spec</td></tr>
<tr><td>Electrical installation</td><td>£500–£2,000</td><td>Depends on distance and complexity</td></tr>
<tr><td>Flooring</td><td>£200–£500</td><td>Rubber tiles or similar</td></tr>
<tr><td>Heating</td><td>£100–£500</td><td>Electric heater or panel</td></tr>
<tr><td>Golf simulator equipment</td><td>£3,000–£10,000+</td><td>See [[link:/golf/budget-builder-uk/|UK budget builder]]</td></tr>
<tr><td><strong>Total</strong></td><td><strong>£20,000–£40,000+</strong></td><td>Wide range depending on spec</td></tr>
</tbody>
</table></div>
<p class="small">These are general estimates. Actual costs depend on many factors.</p>

<h2>Sources</h2><ul class="sources">
<li>Planning Portal, outbuildings: <a href="https://www.planningportal.co.uk/permission/common-projects/outbuildings" rel="noopener" target="_blank">https://www.planningportal.co.uk/permission/common-projects/outbuildings</a></li>
<li>GOV.UK, planning permission: <a href="https://www.gov.uk/planning-permission-england-wales" rel="noopener" target="_blank">https://www.gov.uk/planning-permission-england-wales</a></li>
''' + SRC_GOLF_SPACE[SRC_GOLF_SPACE.find('<li>'):] + '''

<p>See also [[link:/golf/golf-simulator-garden-room/|Garden room basics]] and [[link:/golf/golf-simulator-planning-permission/|Planning permission guide]].</p>''',
        "related": [
            ("/golf/golf-simulator-garden-room/", "Garden room basics", "Basic garden room planning."),
            ("/golf/golf-simulator-planning-permission/", "Planning permission", "England Class E limits."),
            ("/golf/garage-room-fit-checker/", "Room fit checker", "Check your dimensions."),
        ],
    },
]
