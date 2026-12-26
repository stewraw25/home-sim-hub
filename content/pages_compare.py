# Brand comparison hub and sub-pages (imported by content/pages.py)

COMP = [("Compare brands", "/compare/")]

SRC_COMPARE = '''<h2>Sources</h2><ul class="sources">
<li>Garmin R10 manual: https://www8.garmin.com/manuals/webhelp/GUID-E2BBF6BE-4276-436F-B697-59ABEFD61933/EN-US/GUID-88F65277-47D4-403D-8F79-719CAA256D6B.html</li>
<li>Garmin R50 manual (PDF): https://www8.garmin.com/manuals/webhelp/GUID-D31AA1A2-C026-46EB-9699-FA94F1E8AF0B/EN-US/Approach_R50_OM_EN-US.pdf</li>
<li>Rapsodo golf FAQ (MLM2PRO): https://rapsodo.com/pages/frequently-asked-golf-questions-faq</li>
<li>SkyTrak plan your space and ST MAX guide: https://www.skytrakgolf.com/pages/plan-your-space</li>
<li>Shop Indoor Golf (retailer) Square Golf Omni specs: https://shopindoorgolf.com/products/square-omni-launch-monitor</li>
<li>Shot Scope LM1 UK specifications: https://shotscope.com/uk/shop/products/golf-launch-monitors/lm1-launch-monitor/</li>
<li>Bushnell Golf Europe Launch Pro specifications: https://bushnellgolfeurope.com/product/launch-pro/</li>
<li>Uneekor UK EYE MINI LITE &amp; EYE MINI specifications: https://uneekor.com/en-gb/products/eye-mini-lite-standalone</li>
<li>Uneekor EYE MINI LITE manual (PDF): https://download.uneekor.com/docs/EYE_MINI_LITE_Manual.pdf</li>
<li>FlightScope Mevo and Mevo+ FAQ: https://flightscope.com/pages/faq</li>
<li>BenQ AH700ST &amp; TH671ST specs: https://www.benq.com/en-us/projector/golf/ah700st/spec.html</li>
<li>Optoma GT1080HDR specs: https://www.optomausa.com/product/gt1080hdr</li>
<li>Amazon UK listings checked on [[checked]] (direct Amazon UK links with no affiliate tag).</li>
</ul>'''

COMPARE_PAGE = dict(
    path="/compare/",
    direct_answer=("How do home golf launch monitor brands differ?", "Behind-the-ball radar units (Shot Scope LM1 £172.00, Garmin R10 £429.00, Rapsodo MLM2PRO £399.00, FlightScope Mevo+ £1,759) sit 1.4 to 2.7 m behind the tee and suit deeper garages or dual-handed play. Beside-the-ball camera units (Square Golf £649–£1,519.99, SkyTrak ST MAX £1,699.00, Uneekor EYE MINI LITE £1,699–£1,999, Bushnell Launch Pro £2,490, Garmin R50 £4,787.24) save roughly 2 m of room depth."),
    title="Compare Golf Simulator & Launch Monitor Brands (UK)",
    short="Compare brands",
    crumbs=[],
    type="article",
    js=True,
    description="Compare 8 golf launch monitor brands (Garmin, Rapsodo, SkyTrak, Bushnell, Uneekor, FlightScope, Square, Shot Scope) plus UK nets, mats and projectors.",
    h1="Compare home simulator brands side by side",
    hero=dict(
        variant="hero-compare",
        eyebrow="Brand-by-brand hub",
        lede="Compare tracking technology, placement, subscription rules and verified UK price bands across launch monitors, enclosures, hitting mats, projectors and sim racing hardware.",
        cta_primary=("Jump to launch monitor table", "#launch-monitor-matrix"),
        cta_secondary=("Check room sizes", "/golf/room-size-guide/"),
        stats=[("8", "launch monitor brands"), ("10", "net, mat & projector brands"), ("7", "sim racing brands")],
        svg="compare-hero",
    ),
    itemlist=[
        ("Garmin Approach launch monitors", "/golf/launch-monitors/#garmin-approach-r10"),
        ("Rapsodo MLM2PRO", "/golf/launch-monitors/#rapsodo-mlm2pro"),
        ("SkyTrak ST MAX", "/golf/launch-monitors/#skytrak-st-max"),
        ("Square Golf launch monitors", "/golf/launch-monitors/#square-golf-indoor"),
        ("Shot Scope LM1", "/golf/launch-monitors/#shot-scope-lm1"),
        ("SimSpace nets and enclosures", "/golf/simulators/#simspace-enclosure"),
        ("BenQ short-throw projectors", "/golf/simulators/#benq-ah700st"),
    ],
    faq=[
        ("Which launch monitor brands need the least room depth?", "Photometric camera units that sit beside the ball — including Garmin Approach R50, SkyTrak ST MAX, Square Golf, Bushnell Launch Pro, Foresight GC3 and Uneekor EYE MINI / EYE MINI LITE — do not need 1.8 to 2.7 m of open floor behind the golfer. You still need safe ball-to-screen distance and full swing clearance."),
        ("Which launch monitor brands have no mandatory subscription?", "Shot Scope LM1 uses the free Shot Scope mobile app with no subscription. Foresight GC3 (sold in the UK at £7,500) keeps ball and club data on the free Foresight+ tier, on official Foresight help updated 22 Oct 2026; courses and third-party software need a paid tier unless the account holds an eligible FSX licence. FlightScope Mevo+ includes bundled E6 courses and supports direct GSPro connection without a FlightScope subscription, though third-party sim software licences still apply separately."),
        ("Which launch monitors work without a gaming PC?", "Shot Scope LM1 has its own 3.5 inch screen and mobile app. Garmin Approach R50 has a built-in 10 inch touchscreen. Garmin R10, Rapsodo MLM2PRO and Uneekor EYE MINI support mobile or iPad apps (Uneekor EYE MINI LITE requires a wired Windows PC)."),
        ("Are Amazon product prices on this page live?", "No. Amazon UK prices shown here were checked on 24 Nov 2026 and change frequently. Always check Amazon UK or the maker's UK store for the current price before buying."),
        ("Do you test these simulator brands hands-on?", "No. We research every figure from makers' manuals, official UK product pages and Amazon UK listings, and we have not tested these products ourselves."),
    ],
    related=[
        ("/compare/radar-vs-camera-launch-monitors/", "Radar vs camera launch monitors", "How placement, room depth and left/right-handed bays differ by brand."),
        ("/compare/launch-monitor-subscriptions/", "Launch monitor subscriptions compared", "Free apps vs annual software memberships across 8 brands."),
        ("/golf/launch-monitors-under-1000/", "Launch monitors under £1,000", "Compare Shot Scope LM1, Garmin R10, Rapsodo MLM2PRO and Square Golf indoor."),
        ("/golf/budget-golf-simulator-builds/", "Budget golf simulator builds", "Example dated hardware baskets by price band."),
        ("/golf/golf-simulator-software/", "Software and subscriptions", "What is included, gated, or sold as a third-party licence."),
        ("/compare/golf-simulator-software-compatibility/", "Software compatibility", "Official GSPro, E6 CONNECT, Awesome Golf and TGC 2019 lists."),
        ("/golf/start-here/", "Home golf: start here", "A reading order from measuring the room to software."),
    ],
    body='''<p class="lede">Start by filtering the category you are pricing up. Launch monitor brands differ mostly on where the unit sits (behind the ball vs beside it), whether simulator play needs an annual subscription, and whether you need a gaming PC.</p>
<h2>Quick brand comparisons</h2>
<div class="cards three">
  <a class="card tile" href="[[BP]]/compare/radar-vs-camera-launch-monitors/"><div><span class="card-tag">Deep dive</span><h3>Radar vs camera brands</h3><p>Behind-the-ball depth vs beside-the-ball side clearance, plus dual-handed play.</p></div><span class="tile-cta">Compare placement &rarr;</span></a>
  <a class="card tile" href="[[BP]]/compare/launch-monitors-and-wheels/"><div><span class="card-tag">Sortable</span><h3>Launch monitors and wheels</h3><p>Filter listed monitors and wheels by price snapshot, placement, indoor or outdoor use, and platform.</p></div><span class="tile-cta">Open tables &rarr;</span></a>
  <a class="card tile" href="[[BP]]/compare/launch-monitor-subscriptions/"><div><span class="card-tag gold">Running costs</span><h3>Subscriptions &amp; software</h3><p>Which brands include free software vs annual fees for courses and GSPro.</p></div><span class="tile-cta">Compare software terms &rarr;</span></a>
  <a class="card tile" href="[[BP]]/compare/sim-racing-brands/"><div><span class="card-tag slate">Motorsport</span><h3>Sim racing brands</h3><p>Logitech, Thrustmaster, Fanatec, MOZA, Playseat, NLR and GT Omega compared.</p></div><span class="tile-cta">Compare racing brands &rarr;</span></a>
  <a class="card tile" href="[[BP]]/compare/nets-and-mats-brands/"><div><span class="card-tag">Nets and mats</span><h3>Net, enclosure and mat brands</h3><p>SimSpace, Hillman, FORZA, GoSports and stance mats compared by listed size.</p></div><span class="tile-cta">Compare nets and mats &rarr;</span></a>
  <a class="card tile" href="[[BP]]/golf/budget-golf-simulator-builds/"><div><span class="card-tag gold">Price bands</span><h3>Budget golf builds</h3><p>Example hardware baskets from a garden net to a garage bay, using dated Amazon prices.</p></div><span class="tile-cta">See baskets &rarr;</span></a>
  <a class="card tile" href="[[BP]]/golf/garmin-r10-vs-rapsodo-mlm2pro/"><div><span class="card-tag">Head to head</span><h3>Garmin R10 vs Rapsodo MLM2PRO</h3><p>Two behind-the-ball units under £400 compared on placement, depth and software.</p></div><span class="tile-cta">Compare the two &rarr;</span></a>
  <a class="card tile" href="[[BP]]/golf/garmin-approach-r10-vs-r50/"><div><span class="card-tag">Head to head</span><h3>Garmin R10 vs R50</h3><p>Official Garmin placement, screen and ball notes for the two Approach units.</p></div><span class="tile-cta">Compare the two &rarr;</span></a>
  <a class="card tile" href="[[BP]]/golf/how-to-choose-a-golf-launch-monitor/"><div><span class="card-tag">Decision order</span><h3>How to choose a launch monitor</h3><p>Measure official placement first, then software terms, then dated prices.</p></div><span class="tile-cta">Read the order &rarr;</span></a>
  <a class="card tile" href="[[BP]]/racing/logitech-g923-vs-thrustmaster-t300/"><div><span class="card-tag slate">Head to head</span><h3>G923 vs T300 RS GT</h3><p>Official drive-type wording and dated prices for the two wheel-and-pedal kits.</p></div><span class="tile-cta">Compare the two &rarr;</span></a>
  <a class="card tile" href="[[BP]]/racing/wheelbase-torque/"><div><span class="card-tag slate">Official figures</span><h3>Wheelbase torque</h3><p>Official newton-metre figures, with gaps called out where none was recorded.</p></div><span class="tile-cta">See official Nm &rarr;</span></a>
  </div>
<div class="filter-bar" role="group" aria-label="Filter brand categories" data-filter-group data-target="#brand-sections">
  <button type="button" class="filter-btn is-active" data-filter="all" aria-pressed="true">All brands</button>
  <button type="button" class="filter-btn" data-filter="lm" aria-pressed="false">Launch monitors (8)</button>
  <button type="button" class="filter-btn" data-filter="nets" aria-pressed="false">Nets &amp; enclosures (5)</button>
  <button type="button" class="filter-btn" data-filter="mats" aria-pressed="false">Hitting mats (3)</button>
  <button type="button" class="filter-btn" data-filter="proj" aria-pressed="false">Projectors (2)</button>
  <button type="button" class="filter-btn" data-filter="racing" aria-pressed="false">Sim racing (7)</button>
</div>

<div id="brand-sections">
<section data-cat="lm">
<h2 id="launch-monitor-matrix">Launch monitor &amp; simulator brands compared</h2>
<p>Every figure below comes from the maker's manual, official UK store page, or the Amazon UK listing checked on [[checked]] (Square Golf Omni room figure from retailer Shop Indoor Golf).</p>
<div class="tbl"><table>
<thead><tr>
  <th>Brand &amp; models</th>
  <th>Tracking tech</th>
  <th>Placement</th>
  <th>Subscription / software notes</th>
  <th>UK price band</th>
  <th>Where to check</th>
</tr></thead>
<tbody>
<tr>
  <td><strong>Shot Scope</strong><br><span class="small">LM1</span></td>
  <td><span class="badge badge-radar">Doppler radar</span></td>
  <td>Behind ball (~1.4–1.5 m)</td>
  <td><span class="badge badge-free">Free app</span> Shot Scope mobile app included; built-in 3.5" screen</td>
  <td>[[price:shot-scope-lm1]] (Amazon UK) / £179.99 RRP</td>
  <td>[[buy:shot-scope-lm1|Amazon UK]]</td>
</tr>
<tr>
  <td><strong>Garmin</strong><br><span class="small">Approach R10 / R50</span></td>
  <td><span class="badge badge-radar">R10: Radar</span><br><span class="badge badge-camera">R50: 3-camera</span></td>
  <td>R10: 1.8–2.4 m behind<br>R50: ~0.5 m beside tee</td>
  <td><span class="badge badge-sub">Subscription for sim</span> Virtual rounds require active Garmin Golf membership</td>
  <td>[[price:garmin-approach-r10]] (R10) to [[price:garmin-approach-r50]] (R50)</td>
  <td>[[buy:garmin-approach-r10|R10 Amazon]] &middot; [[buy:garmin-approach-r50|R50 Amazon]]</td>
</tr>
<tr>
  <td><strong>Rapsodo</strong><br><span class="small">MLM2PRO</span></td>
  <td><span class="badge badge-hybrid">Radar + 2 cameras</span></td>
  <td>7.5 ft behind ball; at least 8 ft to net; a little more than 15 ft total (official FAQ, 30 Nov 2026)</td>
  <td><span class="badge badge-sub">Membership</span> Simulation &amp; impact vision tiers via Rapsodo</td>
  <td>[[price:rapsodo-mlm2pro]] (Amazon UK)</td>
  <td>[[buy:rapsodo-mlm2pro|Amazon UK]]</td>
</tr>
<tr>
  <td><strong>Square Golf</strong><br><span class="small">Indoor / Omni</span></td>
  <td><span class="badge badge-camera">Camera</span></td>
  <td>Beside tee (~14–20 in for Omni, retailer figure)</td>
  <td><span class="badge badge-sub">Check bundle</span> Indoor simulation software included or per-round credits</td>
  <td>[[price:square-golf-indoor]] to [[price:square-golf-omni]]</td>
  <td>[[buy:square-golf-indoor|Indoor]] &middot; [[buy:square-golf-omni|Omni Amazon]]</td>
</tr>
<tr>
  <td><strong>SkyTrak</strong><br><span class="small">ST MAX</span></td>
  <td><span class="badge badge-camera">Photometric + radar</span></td>
  <td>Beside ball (official 12 ft width generally suggested; 17 ft comfortable room depth, re-read 30 Nov 2026)</td>
  <td><span class="badge badge-sub">Annual plan</span> Amazon listing includes 1-year software; renewal after year 1</td>
  <td>[[price:skytrak-st-max]] (Amazon UK)</td>
  <td>[[buy:skytrak-st-max|Amazon UK]]</td>
</tr>
<tr>
  <td><strong>Uneekor</strong><br><span class="small">EYE MINI LITE / EYE MINI</span></td>
  <td><span class="badge badge-camera">2-camera IR</span></td>
  <td>Beside ball (~40 cm / 16 in, parallel to target)</td>
  <td><span class="badge badge-sub">Tiered software</span> Player Package included; 3rd-party sim (GSPro) &amp; AI need paid tier</td>
  <td>£1,699–£1,999 (LITE) / £2,999 (EYE MINI, Uneekor UK)</td>
  <td>https://uneekor.com/en-gb/products/eye-mini-lite-standalone</td>
</tr>
<tr>
  <td><strong>FlightScope</strong><br><span class="small">Mevo Gen2 / Mevo+</span></td>
  <td><span class="badge badge-radar">3D Doppler radar</span></td>
  <td>7–9 ft behind tee (8–13 ft indoor ball flight)</td>
  <td><span class="badge badge-free">No FlightScope sub</span> E6 courses included on Mevo+; direct GSPro support</td>
  <td>~£1,199 (Gen2) to £1,759 (Mevo+, UK retailers)</td>
  <td>https://flightscope.com/products/mevo-plus</td>
</tr>
<tr>
  <td><strong>Bushnell / Foresight</strong><br><span class="small">Launch Pro / GC3</span></td>
  <td><span class="badge badge-camera">3-camera IR</span></td>
  <td>Beside ball (7" x 10" hitting zone)</td>
  <td>Launch Pro: Foresight+ sub for club data/sim (note: US region check every 45 days). GC3: free Foresight+ tier for ball and club data; paid Silver or Gold tiers for more (official help, 22 Oct 2026)</td>
  <td>£2,490 (Launch Pro EU) / £7,500 (GC3 UK)</td>
  <td>https://bushnellgolfeurope.com/product/launch-pro/</td>
</tr>
</tbody>
</table></div>

<h2>PC, screen &amp; ball requirements by brand</h2>
<div class="tbl"><table>
<thead><tr>
  <th>Brand &amp; model</th>
  <th>Built-in display</th>
  <th>PC required</th>
  <th>Special ball / stickers indoors</th>
  <th>Budget band (UK)</th>
</tr></thead>
<tbody>
<tr><td><strong>Shot Scope LM1</strong></td><td>Yes (3.5" colour)</td><td>No (phone app)</td><td>No special balls needed for ball/club speed</td><td>Under £500</td></tr>
<tr><td><strong>Garmin Approach R10</strong></td><td>No (LED indicator)</td><td>No (Garmin Golf app)</td><td>Works with standard balls; Titleist RCT option</td><td>Under £500</td></tr>
<tr><td><strong>Rapsodo MLM2PRO</strong></td><td>No (app device)</td><td>No (mobile/tablet)</td><td>Rapsodo RPT balls for spin metrics</td><td>Under £500</td></tr>
<tr><td><strong>Square Golf indoor / Omni</strong></td><td>Check listing</td><td>No / Windows &amp; mobile</td><td>Marked balls / club stickers per model</td><td>£500 – £2,000</td></tr>
<tr><td><strong>SkyTrak ST MAX</strong></td><td>No</td><td>PC / iPad / Mac</td><td>Official ST MAX guide: clean white ball; logo or marking facing the lens for spin</td><td>£500 – £2,000</td></tr>
<tr><td><strong>FlightScope Mevo+</strong></td><td>No</td><td>No (mobile/iPad or PC)</td><td>Metallic dot stickers or Titleist RCT balls for indoor spin</td><td>£500 – £2,000</td></tr>
<tr><td><strong>Uneekor EYE MINI LITE</strong></td><td>No (LED status)</td><td>Yes (Windows PC + Ethernet)</td><td>Standard balls (club stickers for club data)</td><td>£500 – £2,000</td></tr>
<tr><td><strong>Uneekor EYE MINI</strong></td><td>Yes (on-unit)</td><td>Optional (iOS VIEW Air or PC)</td><td>Standard balls (club stickers for club data)</td><td>£2,000+</td></tr>
<tr><td><strong>Bushnell Launch Pro</strong></td><td>Yes (3" x 2" LCD)</td><td>Optional (PC for Premier sim)</td><td>Standard balls (club markers for club data)</td><td>£2,000+</td></tr>
<tr><td><strong>Garmin Approach R50</strong></td><td>Yes (10" touchscreen)</td><td>No (standalone display)</td><td>Standard balls (club sticker for face-to-path)</td><td>£2,000+</td></tr>
<tr><td><strong>Foresight GC3</strong></td><td>Yes (on-unit LCD)</td><td>Optional (PC for Foresight Premier)</td><td>Standard balls (official GC3 page lists club data from three cameras)</td><td>£2,000+</td></tr>
</tbody>
</table></div>

<h2>Launch monitor brand profiles</h2>
<div class="filter-bar" role="group" aria-label="Filter launch monitor brands by setup" data-filter-group data-attr="data-lm" data-target="#lm-cards">
  <button type="button" class="filter-btn is-active" data-filter="all" aria-pressed="true">All 8 brands</button>
  <button type="button" class="filter-btn" data-filter="beside" aria-pressed="false">Beside ball (saves depth)</button>
  <button type="button" class="filter-btn" data-filter="behind" aria-pressed="false">Behind ball (radar)</button>
  <button type="button" class="filter-btn" data-filter="under1k" aria-pressed="false">Under £1,000 options</button>
  <button type="button" class="filter-btn" data-filter="nosub" aria-pressed="false">No mandatory sub option</button>
</div>
<div class="brand-grid" id="lm-cards">
  <div class="brand-card" data-lm="behind beside under1k">
    <div>
      <div class="brand-top"><h3>Garmin (R10 &amp; R50)</h3><span class="badge badge-hybrid">Radar &amp; Camera</span></div>
      <p class="small">Covers both entry-level portable radar and standalone touchscreen camera simulation.</p>
      <ul class="brand-specs">
        <li><strong>Approach R10 ([[price:garmin-approach-r10]]):</strong> IPX7 radar, 10h battery, 1.8–2.4 m behind tee. Amazon listing notes international version sold from abroad.</li>
        <li><strong>Approach R50 ([[price:garmin-approach-r50]]):</strong> 3-camera unit beside tee (~0.5 m) with built-in 10" colour touchscreen and 4h battery.</li>
        <li><strong>Software note:</strong> Virtual rounds require a Garmin Golf subscription.</li>
      </ul>
    </div>
    <div class="brand-foot">
      [[btn:garmin-approach-r10|R10 on Amazon]]
      <a class="btn-outline" href="[[BP]]/golf/garmin-r50-vs-skytrak-st-max/">R50 vs ST MAX</a>
    </div>
  </div>

  <div class="brand-card" data-lm="behind under1k">
    <div>
      <div class="brand-top"><h3>Rapsodo (MLM2PRO)</h3><span class="badge badge-hybrid">Dual Camera + Radar</span></div>
      <p class="small">Combines Doppler radar behind the golfer with dual optical cameras for shot &amp; impact video.</p>
      <ul class="brand-specs">
        <li><strong>MLM2PRO ([[price:rapsodo-mlm2pro]]):</strong> Sits 7.5 ft behind the ball, with at least 8 ft to the net, a little more than 15 ft total (official FAQ, 30 Nov 2026).</li>
        <li><strong>Key feature:</strong> Shot Vision and Impact Vision swing replay in the Rapsodo app.</li>
        <li><strong>Ceiling guidance:</strong> Rapsodo notes 9 ft may fit players around 5 ft 8 in and under; taller players may need 10–11 ft.</li>
      </ul>
    </div>
    <div class="brand-foot">
      [[btn:rapsodo-mlm2pro|MLM2PRO on Amazon]]
      <a class="btn-outline" href="[[BP]]/golf/launch-monitors-under-1000/">Under £1,000 guide</a>
    </div>
  </div>

  <div class="brand-card" data-lm="beside">
    <div>
      <div class="brand-top"><h3>SkyTrak (ST MAX)</h3><span class="badge badge-camera">Beside-Ball Photometric</span></div>
      <p class="small">Long-standing indoor simulator brand placing sensors beside the tee to save room depth.</p>
      <ul class="brand-specs">
        <li><strong>ST MAX ([[price:skytrak-st-max]]):</strong> Dual Doppler radar + photometric cameras; Amazon UK listing includes 1-year software and GOLFTEC speed training.</li>
        <li><strong>Space requirement:</strong> SkyTrak's official plan-your-space page, re-read 30 Nov 2026, generally suggests 12 ft of width and, from SkyTrak's experience, a 17 ft comfortable room depth. That official page no longer states a 10 x 10 ft minimum unobstructed area.</li>
        <li><strong>Left/right handers:</strong> Unit moves to the opposite side of the mat for left-handed golfers.</li>
      </ul>
    </div>
    <div class="brand-foot">
      [[btn:skytrak-st-max|ST MAX on Amazon]]
      <a class="btn-outline" href="[[BP]]/golf/garmin-r50-vs-skytrak-st-max/">Compare with R50</a>
    </div>
  </div>

  <div class="brand-card" data-lm="beside under1k">
    <div>
      <div class="brand-top"><h3>Square Golf (Indoor &amp; Omni)</h3><span class="badge badge-camera">Compact Camera</span></div>
      <p class="small">Dedicated indoor camera units priced between entry radar monitors and higher-end commercial units.</p>
      <ul class="brand-specs">
        <li><strong>Square Golf indoor ([[price:square-golf-indoor]]):</strong> Compact indoor unit under £700 when checked.</li>
        <li><strong>Square Golf Omni ([[price:square-golf-omni]]):</strong> Beside-the-golfer placement (~14–20 in from tee; retailer Shop Indoor Golf suggests 9 ft H x 10 ft W x 12 ft D).</li>
      </ul>
    </div>
    <div class="brand-foot">
      [[btn:square-golf-indoor|Square Indoor on Amazon]]
      [[buy:square-golf-omni|Omni on Amazon]]
    </div>
  </div>

  <div class="brand-card" data-lm="behind under1k nosub">
    <div>
      <div class="brand-top"><h3>Shot Scope (LM1)</h3><span class="badge badge-radar">Entry Doppler Radar</span></div>
      <p class="small">UK golf-tech brand offering a compact screen-equipped radar monitor with no app subscription.</p>
      <ul class="brand-specs">
        <li><strong>LM1 ([[price:shot-scope-lm1]]):</strong> K-band 24 GHz radar placed ~1.4–1.5 m (55 in) behind the ball; 300 g, ~5h USB-C battery, IPX3 rated.</li>
        <li><strong>Display &amp; data:</strong> 3.5" colour screen showing ball speed, club speed, smash factor, carry and total distance.</li>
        <li><strong>Software note:</strong> Free lifetime Shot Scope mobile app; built for range and net practice rather than full course simulation.</li>
      </ul>
    </div>
    <div class="brand-foot">
      [[btn:shot-scope-lm1|LM1 on Amazon]]
      <a class="btn-outline" href="[[BP]]/golf/launch-monitors-under-1000/">Under £1,000 guide</a>
    </div>
  </div>

  <div class="brand-card" data-lm="beside">
    <div>
      <div class="brand-top"><h3>Uneekor (EYE MINI &amp; LITE)</h3><span class="badge badge-camera">Dual IR Cameras</span></div>
      <p class="small">Known for high-speed impact video (Club Optix) and dimple-reading ball tracking without marked balls.</p>
      <ul class="brand-specs">
        <li><strong>EYE MINI LITE (£1,699–£1,999 Uneekor UK):</strong> Indoor-only wired unit (mains power + CAT-6 Ethernet to Windows PC); 19 data points; 12" x 8" hitting zone.</li>
        <li><strong>EYE MINI (£2,999 Uneekor UK):</strong> Portable version with 6–8h battery, on-unit display and iOS VIEW Air support.</li>
        <li><strong>Software note:</strong> Includes Player Package; GSPro / 3rd-party simulation and AI Trainer require a paid tier.</li>
      </ul>
    </div>
    <div class="brand-foot">
      <a class="btn-outline" href="https://uneekor.com/en-gb/products/eye-mini-lite-standalone" rel="noopener" target="_blank">Uneekor UK specs &rarr;</a>
    </div>
  </div>

  <div class="brand-card" data-lm="behind nosub">
    <div>
      <div class="brand-top"><h3>FlightScope (Mevo Gen2 &amp; Mevo+)</h3><span class="badge badge-radar">3D Doppler Radar</span></div>
      <p class="small">Radar systems placed behind the tee, suited to dual-handed bays because nothing sits beside the mat.</p>
      <ul class="brand-specs">
        <li><strong>Mevo+ (£1,759 UK retail) &amp; Gen2 (~£1,199):</strong> Placed 7–9 ft behind the tee with 8–13 ft indoor ball flight recommended.</li>
        <li><strong>Ball requirement:</strong> Uses metallic dot stickers or Titleist RCT balls indoors for spin measurement.</li>
        <li><strong>Software note:</strong> No mandatory FlightScope subscription; Mevo+ bundles E6 courses and integrates directly with GSPro.</li>
      </ul>
    </div>
    <div class="brand-foot">
      <a class="btn-outline" href="https://flightscope.com/products/mevo-plus" rel="noopener" target="_blank">FlightScope Mevo+ specs &rarr;</a>
    </div>
  </div>

  <div class="brand-card" data-lm="beside nosub">
    <div>
      <div class="brand-top"><h3>Bushnell &amp; Foresight (Launch Pro / GC3)</h3><span class="badge badge-camera">Triscopic 3-Camera</span></div>
      <p class="small">Sibling hardware platforms built on Foresight's three-camera infrared tracking beside the ball.</p>
      <ul class="brand-specs">
        <li><strong>Bushnell Launch Pro (£2,490 Bushnell Europe):</strong> Lower upfront hardware cost; club data and simulation require an annual Foresight+ membership. Check UK/EU vs US unit terms carefully (Bushnell notes US Launch Pro units require a US internet check every 45 days).</li>
        <li><strong>Foresight GC3 (£7,500 UK retail):</strong> Ball and club data on the free Foresight+ tier. Silver ($199 a year) or Gold ($599 a year, which adds third-party software access such as GSPro) for more, in US dollars, on official Foresight help updated 22 Oct 2026.</li>
      </ul>
    </div>
    <div class="brand-foot">
      <a class="btn-outline" href="https://bushnellgolfeurope.com/product/launch-pro/" rel="noopener" target="_blank">Bushnell Europe specs &rarr;</a>
    </div>
  </div>
</div>
</section>

<section data-cat="nets">
<h2>Nets, enclosures &amp; impact screen brands</h2>
<p>Checked on Amazon UK on [[checked]]. Always leave the net or screen maker's stated clearance behind the fabric so the wall is never struck.</p>
<div class="tbl"><table>
<thead><tr><th>Brand</th><th>Checked products</th><th>Sizes from listing</th><th>Price checked</th><th>Category</th></tr></thead>
<tbody>
<tr><td><strong>SimSpace</strong></td><td>Deluxe Driving Net / Simulator Enclosure / Impact Screen</td><td>Net 2.5 x 2.5 x 3.84 m; Screen 2.4 x 2.5 m</td><td>[[price:simspace-impact-screen]] – [[price:simspace-enclosure]]</td><td>Nets, bays &amp; screens</td></tr>
<tr><td><strong>Hillman PGM</strong></td><td>3m Practice Cage &amp; Net</td><td>3 m x 3 m cage</td><td>[[price:hillman-pgm-3m-cage]]</td><td>Full cage</td></tr>
<tr><td><strong>FORZA</strong></td><td>7ft x 7ft Pop-Up Golf Net</td><td>7 ft x 7 ft (approx. 2.1 x 2.1 m)</td><td>[[price:forza-7ft-net]]</td><td>Garden pop-up net</td></tr>
<tr><td><strong>GoSports</strong></td><td>Golf Simulator Impact Screen</td><td>See Amazon UK listing</td><td>[[price:gosports-impact-screen]]</td><td>Impact screen</td></tr>
<tr><td><strong>Amazon Basics</strong></td><td>Portable Golf Practice Net</td><td>2.44 m x 2.44 m</td><td>[[price:amazon-basics-golf-net]]</td><td>Portable practice net</td></tr>
</tbody>
</table></div>
<p>See full product cards in [[link:/golf/nets-and-mats/|Nets and mats]], [[link:/golf/golf-nets-for-the-garden/|Garden golf nets]], and [[link:/golf/simulators/|Home simulator bays]], or open the [[link:/compare/nets-and-mats-brands/|nets, enclosures and mats brand comparison]].</p>
</section>

<section data-cat="mats">
<h2>Hitting mat brands</h2>
<div class="tbl"><table>
<thead><tr><th>Brand</th><th>Model</th><th>Dimensions / note</th><th>Price checked</th><th>Amazon UK</th></tr></thead>
<tbody>
<tr><td><strong>Spurk</strong></td><td>Winter Strike Mat</td><td>Compact strike strip</td><td>[[price:spurk-winter-strike-mat]]</td><td>[[buy:spurk-winter-strike-mat|Check price]]</td></tr>
<tr><td><strong>COSTWAY</strong></td><td>Golf Hitting Mat</td><td>Multi-turf practice mat</td><td>[[price:costway-hitting-mat]]</td><td>[[buy:costway-hitting-mat|Check price]]</td></tr>
<tr><td><strong>GIRAFFYCO</strong></td><td>1.5 x 1.2 m Hitting Mat</td><td>1.5 m x 1.2 m stance + hitting area</td><td>[[price:giraffyco-hitting-mat]]</td><td>[[buy:giraffyco-hitting-mat|Check price]]</td></tr>
</tbody>
</table></div>
</section>

<section data-cat="proj">
<h2>Short-throw projector brands</h2>
<p>Short-throw projectors sit closer to the impact screen so the golfer does not cast a shadow across the image. Verify exact throw distance against your bay depth on each maker's throw calculator.</p>
<div class="tbl"><table>
<thead><tr><th>Brand &amp; model</th><th>Resolution &amp; light</th><th>Brightness</th><th>Throw ratio (maker)</th><th>Price checked</th><th>Amazon UK</th></tr></thead>
<tbody>
<tr><td><strong>BenQ TH671ST</strong></td><td>1080p Lamp</td><td>3,000 ANSI lm</td><td>0.69–0.83 (1.2x zoom)</td><td>[[price:benq-th671st]]</td><td>[[buy:benq-th671st|TH671ST]]</td></tr>
<tr><td><strong>Optoma GT1080HDR</strong></td><td>1080p Lamp</td><td>3,800 lm</td><td>0.49:1 (fixed lens)</td><td>[[price:optoma-gt1080hdr]]</td><td>[[buy:optoma-gt1080hdr|GT1080HDR]]</td></tr>
<tr><td><strong>BenQ AH700ST</strong></td><td>1080p Laser</td><td>4,000 ANSI lm</td><td>0.69–0.83 (1.2x zoom)</td><td>[[price:benq-ah700st]]</td><td>[[buy:benq-ah700st|AH700ST]]</td></tr>
</tbody>
</table></div>
<p>See our dedicated [[link:/golf/golf-simulator-projectors/|golf simulator projector throw guide]] for 2.4 m and 3.0 m screen placement distances.</p>
</section>

<section data-cat="racing">
<h2>Sim racing hardware brands</h2>
<p>Comparing the wheel base, pedal and cockpit brands listed across our [[link:/racing/|Sim racing guides]]:</p>
<div class="tbl"><table>
<thead><tr><th>Brand</th><th>Role</th><th>Checked models</th><th>Price band ([[checked]])</th><th>Guide</th></tr></thead>
<tbody>
<tr><td><strong>Logitech G</strong></td><td>Wheels, direct drive &amp; pedals</td><td>G923, G RS50, PRO Racing Pedals</td><td>[[price:logitech-g923]] – [[price:logitech-rs50]]</td><td>[[link:/racing/direct-drive-wheels/|Wheels &amp; pedals]]</td></tr>
<tr><td><strong>Thrustmaster</strong></td><td>Belt-driven wheel + 3-pedal set</td><td>T300 RS GT</td><td>[[price:thrustmaster-t300-rs-gt]]</td><td>[[link:/racing/direct-drive-wheels/|Wheels &amp; pedals]]</td></tr>
<tr><td><strong>Fanatec</strong></td><td>Direct drive bases &amp; pedals</td><td>CSL DD, GT DD Pro, CSL Elite Pedals V2</td><td>[[price:fanatec-csl-elite-pedals-v2]] – [[price:fanatec-gt-dd-pro]]</td><td>[[link:/racing/direct-drive-wheels/|Wheels &amp; pedals]]</td></tr>
<tr><td><strong>MOZA Racing</strong></td><td>Direct drive bundle</td><td>MOZA R5 bundle</td><td>[[price:moza-r5-bundle]]</td><td>[[link:/racing/direct-drive-wheels/|Wheels &amp; pedals]]</td></tr>
<tr><td><strong>Playseat</strong></td><td>Foldable &amp; tubular cockpits</td><td>Challenge ActiFit, Trophy Logitech G</td><td>[[price:playseat-challenge]] – [[price:playseat-trophy]]</td><td>[[link:/racing/cockpits-and-rigs/|Cockpits &amp; rigs]]</td></tr>
<tr><td><strong>Next Level Racing</strong></td><td>Cockpits &amp; monitor stands</td><td>GTLite Pro, F-GT, F-GT &amp; Elite monitor stands</td><td>[[price:nlr-f-gt-monitor-stand]] – [[price:nlr-f-gt]]</td><td>[[link:/racing/cockpits-and-rigs/|Cockpits &amp; rigs]]</td></tr>
<tr><td><strong>GT Omega</strong></td><td>Aluminium profile frame &amp; seat</td><td>PRIME Lite frame, INERTIA bucket seat</td><td>[[price:gt-omega-inertia-seat]] – [[price:gt-omega-prime-lite]]</td><td>[[link:/racing/cockpits-and-rigs/|Cockpits &amp; rigs]]</td></tr>
</tbody>
</table></div>
</section>
</div>
''' + SRC_COMPARE,
)

RADAR_VS_CAMERA_PAGE = dict(
    path="/compare/radar-vs-camera-launch-monitors/",
    direct_answer=("Should you pick a radar or camera launch monitor for a UK room?", "Pick a beside-the-ball camera unit if your room is under a little more than 15 ft (about 4.57 m) deep, because it sits ~0.4 to 0.5 m beside the tee. That 15 ft figure is the official Rapsodo indoor total, fetched 30 Nov 2026. Pick a behind-the-ball radar unit if you have that official Rapsodo depth, or the Garmin R10 layout of up to about 4.8 m (1.8 to 2.4 m behind the tee plus at least 2.4 m of ball flight), or if you share the bay between left- and right-handed golfers without moving the monitor."),
    title="Radar vs camera golf launch monitors compared (UK)",
    short="Radar vs camera",
    crumbs=COMP,
    type="article",
    description="Radar vs photometric camera golf launch monitors compared for UK rooms: Garmin, Rapsodo, FlightScope, Shot Scope, SkyTrak, Uneekor, Square Golf and Bushnell.",
    faq=[
        ("Which launch monitor type works for both left- and right-handed players without moving the unit?", "Behind-the-ball radar units such as the Garmin Approach R10, Rapsodo MLM2PRO and FlightScope Mevo+ sit centred behind the golfer, so left- and right-handed players do not need to move the hardware between shots."),
        ("Why do camera launch monitors need less room depth?", "Photometric camera units sit 0.4 to 0.5 m beside the hitting zone instead of 1.8 to 2.7 m behind the golfer, saving roughly 2 m of floor depth."),
    ],
    related=[
        ("/compare/", "Compare all 8 brands", "Full matrix with UK prices, software notes and Amazon UK links."),
        ("/golf/room-size-guide/", "Interactive room size checker", "Enter your room height, width and depth to see what fits."),
        ("/compare/launch-monitor-subscriptions/", "Launch monitor subscriptions", "Compare ongoing software fees by brand."),
        ("/golf/how-launch-monitors-work/", "How launch monitors work", "Radar and photometric methods, from makers' documents."),
    ],
    body='''<p class="lede">Choosing a launch monitor brand starts with where the hardware sits. Behind-the-ball radar and beside-the-ball camera units place different demands on room depth, lighting and dual-handed setups.</p>
[[svg:radar-vs-camera]]
<h2>Side-by-side comparison</h2>
<div class="tbl"><table>
<thead><tr><th>Factor</th><th>Behind-the-ball radar</th><th>Beside-the-ball camera</th></tr></thead>
<tbody>
<tr><td>Example brands</td><td>Garmin R10, Rapsodo MLM2PRO, Shot Scope LM1, FlightScope Mevo+</td><td>Garmin R50, SkyTrak ST MAX, Square Golf, Uneekor EYE MINI / LITE, Bushnell Launch Pro, Foresight GC3</td></tr>
<tr><td>Unit placement</td><td>1.4 m to 2.7 m (5 to 9 ft) behind the ball</td><td>~0.4 m to 0.5 m to the side of the tee</td></tr>
<tr><td>Total indoor depth</td><td>Needs behind-tee space plus official ball-to-net distance (Rapsodo official FAQ, 30 Nov 2026: a little more than 15 ft / about 4.57 m+ total; Garmin R10: 1.8 to 2.4 m behind plus at least 2.4 m of flight)</td><td>Saves behind-golfer depth; still needs swing + ball-to-screen room</td></tr>
<tr><td>Left &amp; right-handed play</td><td>Unit stays put behind the hitting line</td><td>Unit must be moved across the mat unless using an overhead rig</td></tr>
<tr><td>Indoor spin measurement</td><td>Official Rapsodo MLM2PRO FAQ requires a Titleist or Callaway RPT ball to show spin numbers. FlightScope Mevo+ notes already cited on this site mention metallic dot stickers or Titleist RCT balls for indoor spin. RPT and RCT are different products.</td><td>Camera units such as SkyTrak ST MAX read a clean, white ball from official guidance; some have their own marked-ball or sticker notes, collected on the golf balls guide.</td></tr>
</tbody>
</table></div>
<h2>Checked Amazon UK models</h2>
<p>If you have 4.5 m+ of depth in a UK garage, behind-the-ball models keep entry costs lower: [[buy:shot-scope-lm1|Shot Scope LM1]] ([[price:shot-scope-lm1]]), [[buy:garmin-approach-r10|Garmin Approach R10]] ([[price:garmin-approach-r10]]) and [[buy:rapsodo-mlm2pro|Rapsodo MLM2PRO]] ([[price:rapsodo-mlm2pro]]).</p>
<p>In shorter spare rooms where behind-golfer depth is limited, beside-the-ball camera models include [[buy:square-golf-indoor|Square Golf indoor]] ([[price:square-golf-indoor]]), [[buy:square-golf-omni|Square Golf Omni]] ([[price:square-golf-omni]]), [[buy:skytrak-st-max|SkyTrak ST MAX]] ([[price:skytrak-st-max]]) and [[buy:garmin-approach-r50|Garmin Approach R50]] ([[price:garmin-approach-r50]]).</p>
''' + SRC_COMPARE,
)

SUBSCRIPTIONS_PAGE = dict(
    path="/compare/launch-monitor-subscriptions/",
    direct_answer=("Which golf launch monitors have no mandatory subscription?", "Shot Scope LM1 (£172.00) includes its mobile app free for life, FlightScope Mevo+ (£1,759) bundles E6 courses with direct GSPro support and no FlightScope fee, and Foresight GC3 (£7,500) keeps ball and club data on the free Foresight+ tier, on official Foresight help updated 22 Oct 2026; courses and third-party software need a paid tier unless the account holds an eligible FSX licence. Garmin, Rapsodo, SkyTrak, Uneekor and Bushnell Launch Pro require paid memberships for full course simulation or third-party links."),
    title="Golf launch monitor subscriptions & software compared (UK)",
    short="Subscriptions compared",
    crumbs=COMP,
    type="article",
    description="Which golf launch monitor brands require an annual subscription in the UK: Shot Scope, Garmin, Rapsodo, SkyTrak, Uneekor, FlightScope and Bushnell/Foresight.",
    faq=[
        ("Which launch monitors work out of the box with no ongoing fee?", "Shot Scope LM1 includes the Shot Scope mobile app free for life. FlightScope Mevo+ charges no FlightScope subscription and bundles E6 courses. Foresight GC3 (£7,500 UK retail) keeps ball and club data on the free Foresight+ tier, on official Foresight help updated 22 Oct 2026; courses and third-party software need a paid tier unless the account holds an eligible FSX licence."),
        ("Does GSPro require a brand subscription as well?", "It depends on the brand. FlightScope Mevo+ supports direct GSPro connection without a FlightScope fee, whereas Uneekor EYE MINI / LITE and Bushnell Launch Pro require an active paid software tier from the hardware maker in addition to a GSPro licence."),
    ],
    related=[
        ("/compare/", "Compare all 8 brands", "Full hardware, placement and UK price matrix."),
        ("/compare/radar-vs-camera-launch-monitors/", "Radar vs camera brands", "Compare room depth and dual-handed setup."),
        ("/golf/launch-monitors-under-1000/", "Launch monitors under £1,000", "Compare budget units and what software comes included."),
        ("/golf/golf-simulator-software/", "Software and subscriptions guide", "How maker apps, memberships and GSPro or E6 fit together."),
    ],
    body='''<p class="lede">Upfront hardware price is only part of the cost of a home golf simulator. Several brands gate virtual courses, club data or third-party simulator access behind annual subscriptions.</p>
<h2>Software &amp; subscription rules by brand</h2>
<div class="tbl"><table>
<thead><tr><th>Brand &amp; model</th><th>Included out of the box</th><th>What requires a paid subscription</th><th>Source</th></tr></thead>
<tbody>
<tr><td><strong>Shot Scope LM1</strong> ([[price:shot-scope-lm1]])</td><td>On-unit 3.5" screen + free Shot Scope mobile app</td><td>No subscription required (range/net data only, not course sim)</td><td>Shot Scope UK product page</td></tr>
<tr><td><strong>FlightScope Mevo+</strong> (£1,759 UK retail)</td><td>FS Golf app + bundled E6 courses; direct GSPro link</td><td>No FlightScope hardware fee (3rd-party GSPro licence separate)</td><td>FlightScope / UK retail docs</td></tr>
<tr><td><strong>Foresight GC3</strong> (£7,500 UK retail)</td><td>Ball &amp; club data on the free Foresight+ tier</td><td>Silver $199 or Gold $599 a year (US dollars) for more; Course Pass needs Silver or higher; an eligible FSX licence includes Silver and Course Pass</td><td>Official Foresight help, updated 22 Oct 2026 (UK retail figure undated)</td></tr>
<tr><td><strong>Garmin R10 / R50</strong> ([[price:garmin-approach-r10]] / [[price:garmin-approach-r50]])</td><td>Shot metrics &amp; practice range</td><td>Garmin Golf membership required for virtual rounds</td><td>Amazon UK listings</td></tr>
<tr><td><strong>Rapsodo MLM2PRO</strong> ([[price:rapsodo-mlm2pro]])</td><td>Core launch monitor session data</td><td>Rapsodo membership for full simulation &amp; replay tiers</td><td>Rapsodo FAQ</td></tr>
<tr><td><strong>SkyTrak ST MAX</strong> ([[price:skytrak-st-max]])</td><td>Amazon UK listing includes 1-year software</td><td>Annual renewal required after year 1 for sim packages</td><td>Amazon UK listing</td></tr>
<tr><td><strong>Uneekor EYE MINI / LITE</strong> (£1,699–£2,999 UK)</td><td>Player Package (range &amp; core data)</td><td>Paid Uneekor tier required for 3rd-party sim (GSPro) &amp; AI Trainer</td><td>Uneekor UK product pages</td></tr>
<tr><td><strong>Bushnell Launch Pro</strong> (£2,490 Europe)</td><td>Ball data + 30-day trial</td><td>Foresight+ Silver/Gold membership required for club data &amp; simulation</td><td>Bushnell Golf Europe</td></tr>
</tbody>
</table></div>
<h2>Before you commit</h2>
<ul>
<li>Check whether the software needs a Windows gaming PC (for example, Uneekor EYE MINI LITE requires a Windows PC and Ethernet cable) or runs on a tablet or built-in screen.</li>
<li>Check regional terms: Bushnell notes that US-spec Launch Pro units require a US internet connection every 45 days, so UK buyers should check UK/EU sourcing.</li>
<li>Verify current annual subscription pricing directly on the maker's UK page before ordering hardware.</li>
</ul>
''' + SRC_COMPARE,
)


SIM_RACING_COMPARE_PAGE = dict(
    path="/compare/sim-racing-brands/",
    direct_answer=("Which sim racing brand fits PS5 vs PC and small UK rooms?", "Logitech G923 (£199.99), Thrustmaster T300 RS GT (£296.99), Logitech G RS50 (£499.99) and Fanatec GT DD Pro (£504.95) list PlayStation and PC support, while Fanatec CSL DD (£264.99) is PC-only. For small rooms, Playseat Challenge ActiFit folds to 136 x 54 x 96 cm (9 kg)."),
    title="Compare sim racing brands: wheels, pedals & cockpits (UK)",
    short="Sim racing brands",
    crumbs=COMP,
    type="article",
    description="Compare UK sim racing brands: Logitech G, Thrustmaster, Fanatec, MOZA, Playseat, Next Level Racing and GT Omega wheels, pedals and cockpits.",
    faq=[
        ("Which sim racing wheel brands work on PS5 as well as PC?", "Among our checked Amazon UK listings, the Logitech G923 (PS5/PC), Thrustmaster T300 RS GT (PS5/PS4/PC), Logitech G RS50 (PS5/PC) and Fanatec Gran Turismo DD Pro (PC/PS5/PS4) list PlayStation compatibility. The Fanatec CSL DD listing is PC."),
        ("Which cockpit brands offer foldable storage for smaller UK rooms?", "Playseat offers the Challenge ActiFit (136 x 54 x 96 cm, 9 kg) and Next Level Racing offers the GTLite Pro, both built to fold away between sessions."),
        ("What official torque figures do you cite for direct drive?", "Fanatec lists 5 Nm peak on the CSL DD, or 8 Nm with the optional Boost Kit 180. MOZA lists 5.5 Nm on the R5. Logitech lists up to 8 Nm peak on the RS50 and 11 Nm on the PRO Racing Wheel. These are maker figures, not our measurements."),
        ("Did you list a higher-torque Logitech wheel?", "Yes. On 30 Nov 2026 we fetched the Logitech G PRO Racing Wheel PS5/PC kit at £728.97. Official pages say 11 Nm and that pedals are sold separately. The listing said it is usually dispatched within 3 to 7 months."),
    ],
    related=[
        ("/compare/", "Main brand comparison hub", "Compare golf launch monitors, enclosures, mats, projectors and racing gear."),
        ("/racing/direct-drive-wheels/", "Wheels and pedals guide", "Full Amazon UK product cards for every checked wheel base and pedal set."),
        ("/racing/cockpits-and-rigs/", "Cockpits and rigs guide", "Full specs for foldable seats, tubular frames, profile rigs and monitor stands."),
        ("/racing/pedals/", "Pedals guide", "Standalone sets and bundles that already include pedals."),
        ("/racing/wheel-stands-vs-cockpits/", "Wheel stands vs cockpits", "Footprints for a stand, a folding seat and a fixed cockpit."),
        ("/racing/budget-sim-racing-rigs/", "Budget sim racing baskets", "Example dated hardware totals by price band."),
        ("/racing/fanatec-csl-dd-vs-moza-r5-vs-logitech-g-pro/", "CSL DD vs R5 vs G PRO", "Official peak torque and platforms for three direct drive options."),
        ("/racing/next-level-racing-vs-playseat/", "Next Level Racing vs Playseat", "Official footprints for folding and fixed cockpits."),
    ],
    body='''<p class="lede">Sim racing hardware splits into wheel bases &amp; pedals (Logitech G, Thrustmaster, Fanatec, MOZA) and mounting frames or cockpits (Grefinity, Playseat, Next Level Racing, GT Omega). Every price and platform note below comes from Amazon UK listings checked on [[checked]] and the makers' support pages.</p>
<h2>Wheel base &amp; pedal brands</h2>
<div class="tbl"><table>
<thead><tr><th>Brand</th><th>Checked models</th><th>Drive type (listing)</th><th>Platforms (listing title)</th><th>Price band ([[checked]])</th></tr></thead>
<tbody>
<tr><td><strong>Logitech G</strong></td><td>G923 / G RS50 / G PRO Racing Wheel / PRO Racing Pedals</td><td>Geared (G923) and direct drive (RS50 official 8 Nm peak; G PRO official 11 Nm)</td><td>G923 and RS50 listings: PS5, PC. G PRO kit fetched 30 Nov 2026: PS5/PC (listing also mentions PS4)</td><td>[[price:logitech-g923]] – [[price:logitech-g-pro-wheel]] (G PRO on 30 Nov 2026)</td></tr>
<tr><td><strong>Thrustmaster</strong></td><td>T300 RS GT</td><td>Wheel &amp; 3-pedal set (belt)</td><td>PS5, PS4, PC</td><td>[[price:thrustmaster-t300-rs-gt]]</td></tr>
<tr><td><strong>Fanatec</strong></td><td>CSL DD / GT DD Pro / CSL Elite Pedals V2</td><td>Direct drive bases &amp; load-cell pedals</td><td>CSL DD: PC; GT DD Pro: PC, PS5, PS4</td><td>[[price:fanatec-csl-elite-pedals-v2]] – [[price:fanatec-gt-dd-pro]]</td></tr>
<tr><td><strong>MOZA Racing</strong></td><td>MOZA R5 bundle</td><td>Direct drive base with pedals</td><td>See Amazon UK listing</td><td>[[price:moza-r5-bundle]]</td></tr>
</tbody>
</table></div>
<h2>Cockpit, stand &amp; seat brands</h2>
<div class="tbl"><table>
<thead><tr><th>Brand</th><th>Checked models</th><th>Format</th><th>Key maker dimension / note</th><th>Price band ([[checked]])</th></tr></thead>
<tbody>
<tr><td><strong>Grefinity</strong></td><td>Height-adjustable wheel stand</td><td>Wheel stand (no seat)</td><td>57.4 x 48 x 80 cm; 10.1 kg</td><td>[[price:grefinity-wheel-stand]]</td></tr>
<tr><td><strong>Playseat</strong></td><td>Challenge ActiFit / Trophy Logitech G</td><td>Foldable seat &amp; full cockpit</td><td>Challenge: 136 x 54 x 96 cm; 9 kg</td><td>[[price:playseat-challenge]] – [[price:playseat-trophy]]</td></tr>
<tr><td><strong>Next Level Racing</strong></td><td>GTLite Pro / F-GT / Monitor stands</td><td>Foldable, dual-position &amp; monitor stands</td><td>F-GT GT: 140 x 60 x 125 cm; Formula: 170 x 60 x 100 cm (130 kg max)</td><td>[[price:nlr-f-gt-monitor-stand]] – [[price:nlr-f-gt]]</td></tr>
<tr><td><strong>GT Omega</strong></td><td>PRIME Lite frame / INERTIA bucket seat</td><td>Aluminium profile frame (no seat) + seat</td><td>Frame and seat sold separately</td><td>[[price:gt-omega-inertia-seat]] – [[price:gt-omega-prime-lite]]</td></tr>
</tbody>
</table></div>
<h2>Direct drive torque, as the makers publish it</h2>
<p>These are official peak figures, not tests from us, and they are not always quoted on the same basis. See [[link:/racing/fanatec-csl-dd-vs-moza-r5-vs-logitech-g-pro/|Fanatec CSL DD vs MOZA R5 vs Logitech G PRO]] for package contents and platforms.</p>
<div class="tbl"><table>
<thead><tr><th>Checked product</th><th>Official peak torque</th><th>Package on the listing we recorded</th></tr></thead>
<tbody>
<tr><td>[[buy:fanatec-csl-dd|Fanatec CSL DD]]</td><td>5 Nm, or 8 Nm with the optional Boost Kit 180 (Fanatec EU page)</td><td>Wheel base only, [[price:fanatec-csl-dd]] on 24 Nov 2026</td></tr>
<tr><td>[[buy:moza-r5-bundle|MOZA R5 bundle]]</td><td>5.5 Nm (official R5 specifications)</td><td>Bundle with wheel and pedals, [[price:moza-r5-bundle]] on 24 Nov 2026, official platform PC</td></tr>
<tr><td>[[buy:logitech-rs50|Logitech G RS50]]</td><td>Up to 8 Nm peak (official RS50 System page)</td><td>Base and wheel, [[price:logitech-rs50]] on 24 Nov 2026, listing titled PS5/PC</td></tr>
<tr><td>[[buy:logitech-g-pro-wheel|Logitech G PRO Racing Wheel]]</td><td>11 Nm (official PRO Racing Wheel page)</td><td>Base and wheel kit, pedals sold separately, [[price:logitech-g-pro-wheel]] on 30 Nov 2026, usually 3 to 7 months dispatch</td></tr>
</tbody>
</table></div>
<h2>Cockpit footprints in brief</h2>
<p>Playseat's official Challenge ActiFit FAQ lists 136 x 54 x 96 cm and 9 kg. Next Level Racing's official F-GT support page lists 140 x 60 x 125 cm in GT mode or 170 x 60 x 100 cm in Formula mode, with a 130 kg maximum. A fuller side-by-side is on [[link:/racing/next-level-racing-vs-playseat/|Next Level Racing vs Playseat]].</p>
<h2>Before you mix brands</h2>
<ul>
<li>Confirm console compatibility before buying: PlayStation licensing sits inside the wheel base, while PC setups can mix USB pedal sets across brands. The Fanatec CSL DD official page rules PlayStation out.</li>
<li>If choosing a direct drive wheel base, check the cockpit maker's mounting template and torque guidance first.</li>
<li>A display is separate. On 30 Nov 2026 we fetched three 27 inch monitors and a PlayStation VR2 bundle; see [[link:/racing/monitors-triple-screens-vr/|monitors, triples and VR]].</li>
</ul>
<h2>Sources</h2><ul class="sources">
<li>Playseat Challenge ActiFit FAQ: https://www.playseat.com/en-us/pages/faq-challenge-actifit</li>
<li>Next Level Racing F-GT support page: https://support.nextlevelracing.com/hc/en-us/articles/13018208861199-Next-Level-Racing-F-GT-Cockpit-NLR-S010</li>
<li>Amazon UK listings checked on [[checked]] (direct Amazon UK links with no affiliate tag).</li>
</ul>''',
)


NETS_MATS_COMPARE_PAGE = dict(
    path="/compare/nets-and-mats-brands/",
    direct_answer=("What net and hitting mat sizes are listed on Amazon UK?", "Practice nets range from 7 ft x 7 ft (FORZA £59.49) and 2.44 x 2.44 m (Amazon Basics £46.74) up to 2.5 x 2.5 x 3.84 m (SimSpace £209.99) and 3 x 3 m steel cages (Hillman PGM £251.99), while full-stance hitting mats such as GIRAFFYCO measure 1.5 x 1.2 m (£122.99)."),
    title="Golf net, enclosure and hitting mat brands compared (UK)",
    short="Nets & mats brands",
    crumbs=COMP,
    type="article",
    description="Compare UK golf practice net, enclosure, impact screen and hitting mat brands: SimSpace, Hillman PGM, FORZA, GoSports, Amazon Basics, GIRAFFYCO, COSTWAY and Spurk.",
    faq=[
        ("What is the difference between a practice net and a simulator enclosure?", "A practice net such as FORZA or Amazon Basics catches the ball for driving-range style sessions. A simulator enclosure such as the SimSpace golf simulator enclosure includes side netting, frame padding and an impact screen built to take a projected image."),
        ("Which hitting mat size gives room to stand on the same surface?", "The GIRAFFYCO mat listed on Amazon UK measures 1.5 x 1.2 m so you can stand and hit on one mat, whereas compact strips like the Spurk Winter Strike Mat only sit under the ball."),
        ("Do you list putting mats as well as hitting mats?", "Yes. On 30 Nov 2026 we fetched SKLZ, Me and My Golf and Wellputt putting mats. They are for a rolling putt, not a full swing. Lengths and prices are on this page and on the putting-at-home guide."),
        ("Can a pop-up net replace an enclosure?", "Not if you want a projected impact screen. A pop-up net catches balls for practice. An enclosure holds a screen and usually adds side netting for mishits. Choose from the intended use, then check the listed dimensions against your room."),
    ],
    related=[
        ("/compare/", "Main brand comparison hub", "Compare all golf launch monitors, enclosures, mats, projectors and racing gear."),
        ("/golf/nets-and-mats/", "Nets & mats buying guide", "Full Amazon UK product cards and sizes for every net and mat."),
        ("/golf/simulators/", "Home simulator bays", "Enclosures, impact screens and short-throw projectors."),
        ("/golf/putting-at-home/", "Putting at home", "Software putting modes and the three putting mats we fetched."),
    ],
    body='''<p class="lede">Whether you are setting up a pop-up garden net or a full garage bay with a projected screen, sizing and durability vary widely across brands. Every dimension and price below was checked on Amazon UK on [[checked]].</p>
<h2>Practice net, cage &amp; enclosure brands</h2>
<div class="tbl"><table>
<thead><tr><th>Brand</th><th>Checked models</th><th>Listed dimensions</th><th>Use case</th><th>Price band ([[checked]])</th></tr></thead>
<tbody>
<tr><td><strong>SimSpace</strong></td><td>Deluxe Driving Net / Impact Screen / Simulator Enclosure</td><td>Net 2.5 x 2.5 x 3.84 m; Screen 2.4 x 2.5 m</td><td>Garden net through to full indoor bay</td><td>[[price:simspace-impact-screen]] – [[price:simspace-enclosure]]</td></tr>
<tr><td><strong>Hillman PGM</strong></td><td>3m Practice Cage &amp; Net</td><td>3 m x 3 m</td><td>Full steel-framed garden or bay cage</td><td>[[price:hillman-pgm-3m-cage]]</td></tr>
<tr><td><strong>FORZA</strong></td><td>7ft x 7ft Pop-Up Golf Net</td><td>7 ft x 7 ft (~2.1 x 2.1 m)</td><td>Compact pack-away garden practice</td><td>[[price:forza-7ft-net]]</td></tr>
<tr><td><strong>Amazon Basics</strong></td><td>Portable Golf Practice Net</td><td>2.44 m x 2.44 m</td><td>Portable garden or garage net</td><td>[[price:amazon-basics-golf-net]]</td></tr>
<tr><td><strong>GoSports</strong></td><td>Golf Simulator Impact Screen</td><td>See Amazon UK listing</td><td>Replacement or DIY bay projection screen</td><td>[[price:gosports-impact-screen]]</td></tr>
</tbody>
</table></div>
<h2>Hitting mat brands</h2>
<div class="tbl"><table>
<thead><tr><th>Brand</th><th>Model</th><th>Listed footprint</th><th>Setup note</th><th>Price checked</th></tr></thead>
<tbody>
<tr><td><strong>GIRAFFYCO</strong></td><td>1.5 x 1.2 m hitting mat</td><td>1.5 m x 1.2 m</td><td>Large enough to stand and hit on the same mat</td><td>[[price:giraffyco-hitting-mat]]</td></tr>
<tr><td><strong>COSTWAY</strong></td><td>Golf hitting mat</td><td>Multi-turf practice mat</td><td>Compact indoor or garden hitting surface</td><td>[[price:costway-hitting-mat]]</td></tr>
<tr><td><strong>Spurk</strong></td><td>Winter Strike Mat</td><td>Compact strike strip</td><td>Portable fairway/winter strike mat</td><td>[[price:spurk-winter-strike-mat]]</td></tr>
</tbody>
</table></div>
<h2>Putting mats are a different product</h2>
<p>The hitting mats above are for full swings. On 30 Nov 2026 we also fetched three Amazon UK putting mats, which need a long, clear floor and should stay out of the full-swing area. Official or listing lengths: SKLZ Accelerator Pro 9 feet by 16.25 inches (official SKLZ page); Me and My Golf Breaking Ball 11 ft by 2.2 ft (listing); Wellputt 4 m by 50 cm (listing). Prices on that day were [[price:sklz-accelerator-pro]], [[price:me-and-my-golf-breaking-ball]] and [[price:wellputt-4m]]. See [[link:/golf/putting-at-home/|putting at home]] for the cards and software putting modes.</p>
<div class="tbl"><table>
<thead><tr><th>Brand</th><th>Model we fetched</th><th>Length</th><th>Price on 30 Nov 2026</th></tr></thead>
<tbody>
<tr><td><strong>SKLZ</strong></td><td>Accelerator Pro</td><td>Official: 9 ft x 16.25 in, guides at 3, 5 and 7 ft, ball return</td><td>[[price:sklz-accelerator-pro]]</td></tr>
<tr><td><strong>Me and My Golf</strong></td><td>Breaking Ball putting mat (11 ft)</td><td>Listing: 11 ft x 2.2 ft, with three breaking balls</td><td>[[price:me-and-my-golf-breaking-ball]]</td></tr>
<tr><td><strong>Wellputt</strong></td><td>4 m / 13 ft putting mat</td><td>Listing: 400 cm x 50 cm</td><td>[[price:wellputt-4m]]</td></tr>
</tbody>
</table></div>
<h2>How to tell a practice net from an enclosure</h2>
<p>A pop-up net such as FORZA or Amazon Basics is for stopping the ball on the range-style shots you already hit. It does not, on the listings we recorded, include a projection screen. An enclosure such as the SimSpace simulator enclosure is a framed bay with side netting and an impact screen meant to take a projected image. If you only want to hit balls, a net and a hitting mat can be enough. If you want to project courses, plan the enclosure, screen and a short-throw projector together, and still leave the maker's stated space behind the screen.</p>
<p>Measure width and depth before you choose a 3 m cage. The Hillman PGM listing is 3 x 3 m, which is a large share of a single UK garage. The FORZA 7 ft net and the Amazon Basics 2.44 m net pack down smaller, but they still need clearance behind and to the sides so a mishit does not hit a wall, a window or a person.</p>
<h2>Safety &amp; clearance checks</h2>
<ul>
<li>Leave the maker's stated free space behind any net or impact screen so balls cannot rebound off or strike a wall behind the fabric.</li>
<li>Garmin's launch monitor manuals note that enclosure frames should be padded to reduce ricochet, and that radar units placed behind a mat should sit level with or above the hitting surface.</li>
<li>A putting mat is not a hitting mat. Do not treat the SKLZ, Wellputt or Me and My Golf surfaces as places to take a full swing.</li>
<li>If the net stands on a patio or lawn, check the ground is even so the frame does not lean, and bring it in when the wind or rain is too much for the listing's intended use.</li>
</ul>
<h2>Sources</h2><ul class="sources">
<li>Garmin Approach R10 owner's manual: https://www8.garmin.com/manuals/webhelp/GUID-E2BBF6BE-4276-436F-B697-59ABEFD61933/EN-US/GUID-88F65277-47D4-403D-8F79-719CAA256D6B.html</li>
<li>Amazon UK listings checked on [[checked]] (direct Amazon UK links with no affiliate tag).</li>
</ul>''',
)

COMPARE_PAGES = [COMPARE_PAGE, RADAR_VS_CAMERA_PAGE, SUBSCRIPTIONS_PAGE, SIM_RACING_COMPARE_PAGE, NETS_MATS_COMPARE_PAGE]
