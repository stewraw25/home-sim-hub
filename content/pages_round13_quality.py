# Round 13 quality pass: how-we-research, editorial policy, and
# sourced decision structure on the 15 strongest buyer-intent pages.
# Official or already-dated figures only. No blocked superlatives.

ABOUT = [("About", "/about/")]


def _page(path, q, a, title, short, crumbs, desc, faq, related, body, disclosure=False):
    d = dict(
        path=path,
        direct_answer=(q, a),
        title=title,
        short=short,
        crumbs=crumbs,
        type="article",
        description=desc,
        faq=faq,
        related=related,
        body=body,
    )
    if disclosure is False:
        d["disclosure"] = False
    return d


RESEARCH = _page(
    "/how-we-research/",
    "How does this site research products, and does it test them?",
    "We research figures from makers' official manuals and official product or store pages, and from dated Amazon UK listings. Every figure on a guide names its source, or points to a page that does. We have not tested, reviewed hands-on or owned the products we list. We do not publish star ratings, scores, or Review or AggregateRating schema. Prices are snapshots with a check date. Official store prices are kept in the currency the official page published, and are not mixed into one total with a different currency. Where two official pages disagree, we quote both and do not invent a third figure.",
    "How we research products on this site",
    "How we research",
    ABOUT,
    "How this UK home-simulator site researches official manuals, official store pages and dated Amazon UK listings. We do not test products, and we do not publish ratings.",
    [
        ("Do you test the products you list?", "No. We have not tested, reviewed hands-on or owned them. Official maker wording and dated public listings are the sources we use."),
        ("What happens if an official page changes?", "We re-read cited sources when we fact-check a page. If a figure has moved or a source URL no longer exists, we update or remove the figure and record the change on the updates page."),
        ("Do Amazon links currently earn a commission?", "The links go straight to Amazon UK with no affiliate tag, and the UK Associates account was closed on 30 Nov 2026, so those links do not currently earn a commission. The price you pay is the same."),
    ],
    [
        ("/editorial-policy/", "Editorial policy", "What we will and will not publish, including no testing claims."),
        ("/affiliate-disclosure/", "Affiliate disclosure", "How Amazon links on this site work now."),
        ("/updated/", "Updates", "The dated record of what changed."),
    ],
    """<p class="lede">This page is the full account of how [[SITE_NAME]] researches a figure before it goes on a guide. It is not a lab, and it is not a review site. We have not tested the products we list.</p>
<p class="last-reviewed">This page was last reviewed on 30 Nov 2026 (Europe/London). It will be reviewed again if an official source or the Associates position changes.</p>

<h2>What counts as a source</h2>
<p>We use three kinds of source, and we keep them separate:</p>
<ul>
<li>Official maker manuals, official FAQ or support articles, and official product pages.</li>
<li>Official maker or platform store prices, kept in the currency printed on that page, with the date we read it.</li>
<li>Amazon UK listings, shown as dated snapshots on product cards and in tables. A snapshot is not a live quote. Confirm the live listing before you buy.</li>
</ul>
<p>If we cannot find an official figure, we say so. We do not fill the gap with a guess, a forum claim, or a converted currency amount.</p>
<h2>What we do not claim</h2>
<ul>
<li>We do not say that we have tested, played, swung, driven or flown with a product, because we have not.</li>
<li>We do not publish star ratings, scores, or a ranked “verdict”. We do not use Review or AggregateRating schema.</li>
<li>We do not invent a combined room layout, a combined computer specification, or a coaching plan.</li>
<li>We do not treat one maker’s official figure as if it applied to a different model, including Home versus Omni for Square Golf, or a 2020 official table as if it were a 2024 table.</li>
</ul>
<h2>How we handle dates, units and disagreements</h2>
<p>Hardware prices on product cards show the date of that snapshot. The original site-wide Amazon UK check is 24 Nov 2026. Later successful checks show their own date. Official software or official store prices keep the date we read the official page.</p>
<p>When we convert metres to feet, or inches to metres, we use 1 m = 3.28084 ft, and we label that conversion as ours. Official pages are quoted in the units they print. If two official pages print the same object with different unit labels, as with the official Logitech Flight Yoke throttle clamp, we quote both and we do not use the disputed figure for planning.</p>
<p>If an official page later drops a figure we had cited, we remove or replace that figure and say the page was re-read. A fact-check of this kind, including a SkyTrak plan-your-space change and a Rapsodo FAQ URL that had started to 404, was recorded on 30 Nov 2026.</p>
<h2>How the site is paid for</h2>
<p>Amazon UK links go straight to Amazon UK with no affiliate tag. The UK Associates account was closed on 30 Nov 2026, so those links do not currently earn a commission. The price you pay is the same. The full wording is on the [[link:/affiliate-disclosure/|affiliate disclosure]]. The [[link:/editorial-policy/|editorial policy]] says how we choose what to include.</p>
<p>If a figure looks wrong, use the [[link:/contact/|contact page]]. Dated changes are listed on [[link:/updated/|what we updated]].</p>
""",
)


POLICY = _page(
    "/editorial-policy/",
    "What will this site publish, and what will it not claim?",
    "This site publishes UK buying and room-sizing guides for home golf bays, sim racing rigs and home flight simulators, using official sources and dated public listings. It will not claim that we have tested a product. It will not publish star ratings, ranked verdicts, invented prices, invented room layouts, or coaching or medical advice. It will correct a cited figure when an official source changes, and it will record the change on the updates page. Amazon UK links go straight to Amazon UK with no affiliate tag, but the UK Associates account was closed on 30 Nov 2026, so those links do not currently earn a commission.",
    "Editorial policy for this site",
    "Editorial policy",
    ABOUT,
    "The editorial policy for this UK home-simulator site: official sources, dated prices, no testing claims, no ratings, and how corrections are recorded.",
    [
        ("Do you publish reviews?", "No. We publish sourced guides. We have not tested the products, and we do not give scores."),
        ("Will a closed Associates account change which products you list?", "No. We list products that are relevant to the guide and that we can source from an official page or a dated public listing. A commission does not currently apply."),
        ("How do you correct a mistake?", "We change the page, keep the official source in view, and add a dated note on the updates page. You can report a problem through the contact page."),
    ],
    [
        ("/how-we-research/", "How we research", "Official manuals, official stores and dated listings, in detail."),
        ("/affiliate-disclosure/", "Affiliate disclosure", "How Amazon links on this site work now."),
        ("/updated/", "Updates", "The dated record of corrections and additions."),
    ],
    """<p class="lede">This policy sets out what [[SITE_NAME]] will publish, and what it will not claim. It applies to every public page on this preview site.</p>
<p class="last-reviewed">This page was last reviewed on 30 Nov 2026 (Europe/London). It will be reviewed again if an official source or the Associates position changes.</p>

<h2>Purpose</h2>
<p>The site helps someone in the UK measure a room and compare official product figures before they buy home golf, sim racing or flight-sim equipment. It is a research guide, not a shop of our own, and not a test lab.</p>
<h2>No testing claims</h2>
<p>We have not tested, reviewed hands-on or owned the products we list. We will not write that a product felt a certain way, that a mat rolled like a green, or that a computer “ran well” in our hands. If we cannot cite an official page or a dated public listing for a figure, we leave the figure out.</p>
<h2>No ratings or ranked verdicts</h2>
<p>We do not publish star ratings, scores, or Review or AggregateRating schema. Comparison tables are decision tables: official placement, official size, official software terms, and dated prices. They are not a ranking. Words that over-claim a result are blocked at build time.</p>
<h2>Sources, prices and commissions</h2>
<p>Official manuals and official store pages come first. Amazon UK prices are snapshots with a date. Official store prices, when we can date them, stay in the printed currency and are not used to overwrite an unverified Amazon snapshot. The method is on [[link:/how-we-research/|how we research]].</p>
<p>Amazon UK links go straight to Amazon UK with no affiliate tag. The UK Associates account was closed on 30 Nov 2026, so those links do not currently earn a commission. That fact is also on the [[link:/affiliate-disclosure/|affiliate disclosure]]. It does not change which official figures we cite.</p>
<h2>What we will not publish</h2>
<ul>
<li>Invented prices, invented footprints, or a combined “one room, three sims” layout presented as official.</li>
<li>Coaching, a grip or stance model, or a claimed score improvement.</li>
<li>Medical advice. This site is about simulators.</li>
<li>A claim that a closed or paused affiliate programme is still paying.</li>
</ul>
<h2>Corrections</h2>
<p>If an official source changes, or if a cited URL starts to 404, we update or remove the figure and record it on the [[link:/updated/|updates]] page. If you spot a problem, use the [[link:/contact/|contact page]].</p>
<p>This preview remains hidden from search engines until a public domain is approved. Nothing on this policy changes that.</p>
""",
)

ROUND13_QUALITY_PAGES = [RESEARCH, POLICY]

MONEY_HTML = {
  "/golf/how-to-choose-a-golf-launch-monitor/": "<!-- r13-money -->\n<h2>Decision table, from official figures</h2>\n<p>This table is not a ranking. It groups official placement and official software notes so you can compare them with a tape measure and a software page.</p>\n<div class=\"table-scroll\"><table>\n<thead><tr><th scope=\"col\">Official type</th><th scope=\"col\">Official placement already cited</th><th scope=\"col\">Software or extras already cited</th><th scope=\"col\">Dated Amazon UK snapshot on this site</th></tr></thead>\n<tbody>\n<tr><td>Radar behind the tee (Garmin Approach R10, Rapsodo MLM2PRO, Shot Scope LM1)</td><td>Garmin official help: 6 to 8 ft (1.8 to 2.4 m) behind the tee and at least 8 ft (2.4 m) of indoor ball flight. Official Rapsodo golf FAQ, read 30 Nov 2026: 7.5 ft behind the ball, at least 8 ft to the net, a little more than 15 ft total. Shot Scope official: 1.4 to 1.5 m behind the ball.</td><td>GSPro official FAQ: Windows 10 or 11, not macOS. Shot Scope is not named on the official GSPro supported list we cited. Home Tee Hero putting wording on the official 17 October 2025 Garmin blog applies to the Approach R50, not the R10.</td><td>See each product card. Snapshots are not live quotes.</td></tr>\n<tr><td>Camera beside the ball (Square Golf Home, SkyTrak ST MAX, Garmin Approach R50)</td><td>Official Square Golf UK Home: centre of a 15 x 15 cm hitting area 42 cm in front of the monitor and 23 cm to the right, indoor, little or no sunlight. Official Garmin R50 manual: about 1.5 ft (0.5 m) to the side, with HDMI. SkyTrak official plan-your-space, re-read 30 Nov 2026: 12 ft of width generally suggested, plus 1 to 2 ft if left- and right-handed golfers share the bay, and a 17 ft comfortable room depth from SkyTrak's experience.</td><td>Official Square FAQ: no monthly or annual subscription for basic practice, including the driving range; course simulation uses credits, with 1,000 welcome credits included. Official UK credit prices, read 30 Nov 2026, ran from £2.99 for 100 to £19.99 for 1,000. Do not assume Home figures for Square Golf Omni.</td><td>See each product card. The official Square UK store also listed the Home unit at £699.99 and as sold out on 30 Nov 2026, labelled separately from Amazon.</td></tr>\n</tbody>\n</table></div>\n<h2>Who each option fits, from official figures</h2>\n<ul>\n<li>A behind-the-ball radar unit fits a room that still has that model's official depth behind the tee and official ball flight to the net or screen, after door swings and any parked car are measured.</li>\n<li>A beside-the-ball camera unit fits a room that can place the unit at the official side offset, with the official lighting or sunlight limits, and with swing width at standing height.</li>\n<li>A unit that needs a marked or RPT ball for spin numbers only fits if you will use the official ball the maker names.</li>\n</ul>\n<h2>Pitfalls we can source</h2>\n<ul>\n<li>The official SkyTrak plan-your-space page, re-read 30 Nov 2026, no longer states a 10 x 10 ft minimum unobstructed area. Use the current official wording, not an older quotation of that page.</li>\n<li>The Rapsodo URL https://rapsodo.com/pages/frequently-asked-questions returned 404 when re-opened on 30 Nov 2026. The live golf FAQ with the 7.5 ft, 8 ft and 15 ft figures is https://rapsodo.com/pages/frequently-asked-golf-questions-faq</li>\n<li>Official Square Golf Home placement is not official Omni placement. Official Garmin R50 putting and HDMI wording is not official R10 wording.</li>\n</ul>\n",
  "/golf/golf-simulators-under-1000/": "<!-- r13-money -->\n<h2>Decision table, from official figures and dated snapshots</h2>\n<p>Each row is a dated hardware basket already on this page, not a verdict. Totals still exclude a computer or tablet, delivery, and any licence we have not dated.</p>\n<div class=\"table-scroll\"><table>\n<thead><tr><th scope=\"col\">Basket already on this page</th><th scope=\"col\">Official placement the room still has to meet</th><th scope=\"col\">What the dated total does not include</th></tr></thead>\n<tbody>\n<tr><td>Garden or garage net plus a behind-the-ball monitor (Shot Scope LM1 or Garmin Approach R10)</td><td>The official behind-the-ball distance for that monitor, plus official net clearance. Shot Scope official: 1.4 to 1.5 m. Garmin official help: 1.8 to 2.4 m behind the tee and at least 2.4 m of ball flight.</td><td>A projector, an enclosure, a computer, and official software fees that are not in the dated basket.</td></tr>\n<tr><td>Indoor net plus Square Golf Home</td><td>Official Square Golf UK Home placement and the official indoor, little or no sunlight wording. Home figures must not be used for Omni.</td><td>The same exclusions. Official Square course credits, dated 30 Nov 2026 on the official UK pricing page, are extra if you use course simulation.</td></tr>\n</tbody>\n</table></div>\n<h2>Who each option fits, from official figures</h2>\n<ul>\n<li>A net-and-radar basket fits a space that already has official radar depth, including a garden net used as the official ball-flight catch.</li>\n<li>A net-and-camera basket fits a space that can place the camera unit at the official offset, with the official lighting limits, even if official radar depth is missing.</li>\n<li>None of these baskets is a full projected bay. A projector and an impact screen have their own official throw and wall-gap figures, on the projector and screen guides.</li>\n</ul>\n<h2>Pitfalls we can source</h2>\n<ul>\n<li>A dated Amazon UK snapshot is not a live quote, and a later official store price is not used to overwrite an unverified Amazon figure.</li>\n<li>GSPro official FAQ wording is Windows 10 or 11 only, not macOS, and a GTX 3060 is the printed graphics example. A computer that can run it is not in these baskets.</li>\n</ul>\n",
  "/golf/golf-simulators-under-2500/": "<!-- r13-money -->\n<h2>Decision table, from official figures and dated snapshots</h2>\n<p>This table is a decision aid for the dated baskets already on this page. It is not a ranking, and the dated totals still exclude a computer or tablet.</p>\n<div class=\"table-scroll\"><table>\n<thead><tr><th scope=\"col\">What the dated basket is for</th><th scope=\"col\">Official room check</th><th scope=\"col\">Official software or store note</th></tr></thead>\n<tbody>\n<tr><td>A projected bay that still has to sit under £2,500 as a dated hardware sum</td><td>Official short-throw distances for the listed projector and screen width, plus official screen or enclosure wall gap. Official SimSpace care guide, 6 August 2024: 12 to 16 inches from the screen to any wall, and 10 to 12 ft standing distance.</td><td>Official GSPro FAQ: Windows 10 or 11, not macOS. Official software store prices stay in the currency the official page published.</td></tr>\n<tr><td>A higher-priced camera monitor in a shorter room, still as a dated sum</td><td>Official side placement and official lighting limits for that model, plus SkyTrak's official 17 ft comfortable room depth from SkyTrak's experience if you are planning a full enclosure (plan-your-space page, re-read 30 Nov 2026).</td><td>An official software year printed on an Amazon listing is a snapshot of that listing, not a contract we have read beyond that page.</td></tr>\n</tbody>\n</table></div>\n<h2>Who each option fits, from official figures</h2>\n<ul>\n<li>A projected basket fits only if the official throw ratio, official standing distance and official wall gap still fit after you measure the remaining floor.</li>\n<li>A net-only basket from the under-£1,000 page still fits if you do not have official depth for a screen and a projector.</li>\n</ul>\n<h2>Pitfalls we can source</h2>\n<ul>\n<li>Official Optoma UK sterling prices were not found for the GT1080HDR on 30 Nov 2026, so that unit keeps its Amazon UK snapshot only.</li>\n<li>The official SimSpace UK collection price for SIM 2 was £1,349.99 on 30 Nov 2026, with an official depth of 1.5 m. The Amazon two-figure frame size matches official width and height only. Official SIM 5 dimensions on that UK collection page disagreed with the US collection page, so they were not used.</li>\n</ul>\n",
  "/golf/garmin-approach-r10-vs-r50/": "<!-- r13-money -->\n<h2>Decision table, from official Garmin wording</h2>\n<p>Official manuals and the official Garmin blog dated 17 October 2025 are the sources. This is not a ranking and not a test.</p>\n<div class=\"table-scroll\"><table>\n<thead><tr><th scope=\"col\">Official point</th><th scope=\"col\">Approach R10</th><th scope=\"col\">Approach R50</th></tr></thead>\n<tbody>\n<tr><td>Official placement</td><td>Official Garmin help: 6 to 8 ft (1.8 to 2.4 m) behind the tee and at least 8 ft (2.4 m) of indoor ball flight.</td><td>Official R50 manual: about 1.5 ft (0.5 m) to the side of the tee.</td></tr>\n<tr><td>Official screen and output</td><td>The official 17 October 2025 Garmin blog describes phone-clip swing recording with stats overlaid, not a built-in monitor on the radar unit itself.</td><td>The same official blog describes a 10 inch colour touchscreen. The official manual documents HDMI.</td></tr>\n<tr><td>Official putting wording</td><td>We do not claim putting for the R10.</td><td>Official Home Tee Hero putting wording on that blog applies to the R50.</td></tr>\n</tbody>\n</table></div>\n<h2>Who each option fits, from official figures</h2>\n<ul>\n<li>The R10 fits a room that still has official 1.8 to 2.4 m behind the tee plus at least 2.4 m of ball flight, and a phone or tablet if you want the official clip-and-overlay wording.</li>\n<li>The R50 fits a room that can place the unit at the official 0.5 m side offset, and a setup that can use the official HDMI output or the official built-in screen.</li>\n</ul>\n<h2>Pitfalls we can source</h2>\n<ul>\n<li>Do not turn official R50 impact-video wording into a claim that the R10 has the same built-in cameras, or official R10 phone-clip wording into a claim that the radar unit itself is a swing camera.</li>\n<li>Placement figures sit in the official manuals, not only in the marketing blog. We cite both.</li>\n</ul>\n",
  "/golf/square-golf-vs-skytrak-st-max/": "<!-- r13-money -->\n<h2>Decision table, from official pages</h2>\n<p>Official Square Golf UK Home wording and official SkyTrak plan-your-space wording, re-read 30 Nov 2026, plus dated store and Amazon snapshots. Home figures are not Omni figures. This is not a ranking.</p>\n<div class=\"table-scroll\"><table>\n<thead><tr><th scope=\"col\">Official point</th><th scope=\"col\">Square Golf Home</th><th scope=\"col\">SkyTrak ST MAX</th></tr></thead>\n<tbody>\n<tr><td>Official placement</td><td>Centre of a 15 x 15 cm hitting area 42 cm in front of the monitor and 23 cm to the right, on flat ground at ball height. Official FAQ: indoor only, little or no sunlight, front of the monitor not facing sunlight.</td><td>Beside the ball. Official plan-your-space, re-read 30 Nov 2026: 12 ft of width generally suggested, plus 1 to 2 ft if left- and right-handed golfers share the bay, and a 17 ft comfortable room depth from SkyTrak's experience. Official ST MAX user guide: a clean white ball on the red laser dot, with a logo or marking facing the lens for spin.</td></tr>\n<tr><td>Official software terms already dated</td><td>Official FAQ: no monthly or annual subscription for basic practice, including the driving range. Course simulation uses credits, with 1,000 welcome credits included. Official UK credits, 30 Nov 2026: £2.99 for 100 to £19.99 for 1,000.</td><td>The Amazon UK listing we dated included one year of software as printed on that listing. That is a snapshot of the listing, not a separate contract we have read.</td></tr>\n<tr><td>Dated prices</td><td>Amazon UK indoor snapshot on the product card. Official UK store price was £699.99 on 30 Nov 2026, and the official store showed the unit as sold out that day.</td><td>Amazon UK snapshot on the product card.</td></tr>\n</tbody>\n</table></div>\n<h2>Who each option fits, from official figures</h2>\n<ul>\n<li>Square Golf Home fits an indoor room that can keep little or no sunlight on the official hitting zone, and that can place the 15 x 15 cm area at the official 42 cm / 23 cm offset.</li>\n<li>The ST MAX fits a room that can meet the current official plan-your-space wording, including width at standing height if left- and right-handed golfers will share the bay, and the official marked-ball note for spin.</li>\n</ul>\n<h2>Pitfalls we can source</h2>\n<ul>\n<li>Official Square Home placement must not be used for Square Golf Omni.</li>\n<li>The official SkyTrak page no longer states a 10 x 10 ft minimum unobstructed area. Use the 30 Nov 2026 wording.</li>\n</ul>\n",
  "/golf/golf-mats-compared/": "<!-- r13-money -->\n<h2>Decision table, from official sizes and dated listings</h2>\n<p>We compare printed sizes and dated prices. We have not tested turf feel, joint impact or how a mat plays, so those claims are not here.</p>\n<div class=\"table-scroll\"><table>\n<thead><tr><th scope=\"col\">Mat already listed on this site</th><th scope=\"col\">Official or listing size already cited</th><th scope=\"col\">Notes we can source</th></tr></thead>\n<tbody>\n<tr><td>SKLZ launch mat already cited</td><td>Official SKLZ size: 9 feet by 16.25 inches, with alignment guides at 3, 5 and 7 feet.</td><td>Use the official length when you measure the remaining floor. This is not a full stance mat in official wording; it is the official alignment length.</td></tr>\n<tr><td>COSTWAY hitting mat already listed</td><td>The Amazon UK listing B0CNPY8TXY is a 5 x 3 ft / 5 x 4 ft variation page, with conflicting centimetre figures on that listing.</td><td>The official COSTWAY UK store lists more than one hitting mat. On 30 Nov 2026 we did not date a substitute official SKU as if it were this listing. The Amazon snapshot was left unchanged.</td></tr>\n</tbody>\n</table></div>\n<h2>Who each option fits, from official figures</h2>\n<ul>\n<li>The official SKLZ length fits a floor that can take 9 feet of mat in the swing line, plus the official alignment marks you actually want to use.</li>\n<li>A variation listing with conflicting centimetre figures does not give a single official size we can treat as settled. Measure the mat you would actually be sent, or wait for a consistent official size.</li>\n</ul>\n<h2>Pitfalls we can source</h2>\n<ul>\n<li>A maker's retail store may list a different SKU at a different price. We do not map that price onto an Amazon ASIN without a confirmed match.</li>\n<li>We do not invent a roll or a bounce figure, because we have not tested the mats.</li>\n</ul>\n",
  "/golf/budget-golf-simulator-builds/": "<!-- r13-money -->\n<h2>Decision table, from official figures and dated snapshots</h2>\n<p>The dated builds already on this page are hardware sums, not recommended packages. Each still has to meet official placement for the monitor, net or screen, and projector in that row.</p>\n<div class=\"table-scroll\"><table>\n<thead><tr><th scope=\"col\">Build type already dated</th><th scope=\"col\">Official constraint that still applies</th><th scope=\"col\">Left out of the dated sum</th></tr></thead>\n<tbody>\n<tr><td>Net and monitor, no projector</td><td>Official behind-the-ball or beside-the-ball placement for the chosen monitor, plus official net clearance.</td><td>Computer or tablet, delivery, and software fees not dated in that row.</td></tr>\n<tr><td>Projected enclosure or screen bay</td><td>Official throw for the listed projector, official standing distance, and official wall gap. Official SimSpace care guide, 6 August 2024: 10 to 12 ft standing and 12 to 16 in from the wall.</td><td>The same exclusions, plus any electrical work, which is for a qualified electrician.</td></tr>\n</tbody>\n</table></div>\n<h2>Who each option fits, from official figures</h2>\n<ul>\n<li>A net build fits when official radar depth, or official camera offset and lighting, can be met without official projector throw depth.</li>\n<li>A projected build fits when official throw, standing distance and wall gap still fit on the remaining floor, including after a car is parked if the bay is a garage.</li>\n</ul>\n<h2>Pitfalls we can source</h2>\n<ul>\n<li>You can add a dated total yourself on the [[link:/golf/budget-builder/|budget builder]]. That tool also excludes a computer or tablet.</li>\n<li>Official store prices and Amazon snapshots are dated separately and are not mixed to create a lower total.</li>\n</ul>\n",
  "/golf/golf-net-vs-impact-screen/": "<!-- r13-money -->\n<h2>Decision table, from official figures</h2>\n<p>A practice net and an impact screen are for different official layouts. This table is not a verdict on picture quality, which we have not tested.</p>\n<div class=\"table-scroll\"><table>\n<thead><tr><th scope=\"col\">Catch already discussed on this site</th><th scope=\"col\">Official figures already cited</th><th scope=\"col\">What else the official layout needs</th></tr></thead>\n<tbody>\n<tr><td>Practice or garden net</td><td>The official ball-flight distance of the launch monitor you actually use, plus the net maker's clearance. Official Rapsodo golf FAQ, read 30 Nov 2026: at least 8 ft to the net. Official Garmin R10 help: at least 8 ft (2.4 m) of indoor ball flight.</td><td>A projector is not required for shot numbers alone. A pop-up garden net is not a substitute for an enclosure if you want a projected picture.</td></tr>\n<tr><td>Impact screen in an enclosure or open bay</td><td>Official SimSpace care guide, 6 August 2024: 12 to 16 inches from the screen to any wall, and 10 to 12 ft standing distance. Official short-throw distances stay with each projector page.</td><td>A short-throw projector whose official throw still fits, plus the official software the monitor can use.</td></tr>\n</tbody>\n</table></div>\n<h2>Who each option fits, from official figures</h2>\n<ul>\n<li>A net fits a room or garden that can meet official monitor-to-net distance, including outdoor swing room for a garden net, without official projector depth.</li>\n<li>An impact screen fits a room that can meet official standing distance and official wall gap, and that can place a listed short-throw projector at its official throw for the chosen screen width.</li>\n</ul>\n<h2>Pitfalls we can source</h2>\n<ul>\n<li>Official SimSpace gap figures are for SimSpace screens. If the maker of the screen you actually use publishes a different clearance, follow that.</li>\n<li>Amazon Basics is sold by Amazon, so there is no separate official brand store. A same-ASIN corePrice for that net was still not verified on 30 Nov 2026, so the snapshot was not re-dated.</li>\n</ul>\n",
  "/compare/radar-vs-camera-launch-monitors/": "<!-- r13-money -->\n<h2>Decision table, from official placement</h2>\n<p>The difference that matters for a UK room is official placement, not a score. We have not tested accuracy.</p>\n<div class=\"table-scroll\"><table>\n<thead><tr><th scope=\"col\">Official type</th><th scope=\"col\">Where the official page puts the unit</th><th scope=\"col\">Indoor depth already cited</th></tr></thead>\n<tbody>\n<tr><td>Radar behind the tee</td><td>Garmin official help, Approach R10: 6 to 8 ft (1.8 to 2.4 m) behind the tee. Official Rapsodo golf FAQ, 30 Nov 2026: 7.5 ft behind the ball. Shot Scope official: 1.4 to 1.5 m behind the ball.</td><td>Garmin: at least 8 ft (2.4 m) of ball flight. Rapsodo: at least 8 ft to the net and a little more than 15 ft total.</td></tr>\n<tr><td>Camera beside the ball</td><td>Official Garmin R50 manual: about 1.5 ft (0.5 m) to the side. Official Square Golf Home: 23 cm to the right and 42 cm in front in a 15 x 15 cm zone. SkyTrak ST MAX sits beside the ball on official plan-your-space wording.</td><td>SkyTrak official plan-your-space, re-read 30 Nov 2026: a 17 ft comfortable room depth from SkyTrak's experience, for a spacious setting, not a behind-the-tee radar distance.</td></tr>\n</tbody>\n</table></div>\n<h2>Who each option fits, from official figures</h2>\n<ul>\n<li>Radar fits when official depth behind the golfer still remains after furniture, a door swing or a parked car is measured.</li>\n<li>Camera fits when official side width, official lighting or sunlight limits, and swing clearance at standing height can be met, even if official radar depth is missing.</li>\n</ul>\n<h2>Pitfalls we can source</h2>\n<ul>\n<li>Official lighting and sunlight limits on camera units, including Square Golf Home, are part of the official fit, not an optional extra.</li>\n<li>Some official spin numbers need a marked or RPT ball. If the official page names a ball, that is part of the setup, not a hint we can ignore.</li>\n</ul>\n",
  "/racing/wheels-by-budget/": "<!-- r13-money -->\n<h2>Decision table, from official torque and dated prices</h2>\n<p>Official newton-metre figures and dated Amazon UK snapshots already on this page. This is not a feel test and not a ranking.</p>\n<div class=\"table-scroll\"><table>\n<thead><tr><th scope=\"col\">Official drive wording already cited</th><th scope=\"col\">Official torque already cited</th><th scope=\"col\">How to read the dated price</th></tr></thead>\n<tbody>\n<tr><td>Belt or gear kits already listed, including the Logitech G923 and Thrustmaster T300 RS GT</td><td>Use only the official figure printed for that exact model. We do not invent a newton-metre number where the official page does not publish one.</td><td>Logitech G923 Amazon UK snapshot was re-dated on 30 Nov 2026 at £199.99, in stock that day. Other kits keep the date on their product card.</td></tr>\n<tr><td>Direct-drive bases already listed, including Fanatec CSL DD and MOZA R5</td><td>Official Fanatec wording already cited: 5 Nm, or 8 Nm with Boost. Official MOZA R5 product page already cited: 5.5 Nm. A MOZA FAQ page that does not print 5.5 Nm is not the source for that figure.</td><td>Dated Amazon or official store figures stay on each card. They are snapshots, not live quotes.</td></tr>\n</tbody>\n</table></div>\n<h2>Who each option fits, from official figures</h2>\n<ul>\n<li>A kit with official pedals and a printed official drive type fits if you want one official package and the official footprint of the stand or cockpit you will put it on.</li>\n<li>A direct-drive base with an official 5 Nm, 5.5 Nm or 8 Nm Boost figure fits if you already have, or will add, official-compatible pedals and a mount that meets the official size for that base.</li>\n</ul>\n<h2>Pitfalls we can source</h2>\n<ul>\n<li>Official Boost or peak figures are not the same as a continuous figure if the official page lists both. We quote the official label, not a converted one.</li>\n<li>Official store prices for a cockpit or seat may differ from an Amazon snapshot on the same day. Both can be dated; they are not merged.</li>\n</ul>\n",
  "/racing/logitech-g923-vs-thrustmaster-t300/": "<!-- r13-money -->\n<h2>Decision table, from official wording and dated snapshots</h2>\n<p>Official drive-type wording and dated Amazon UK prices already on this page. We have not tested force feedback, and this is not a ranking.</p>\n<div class=\"table-scroll\"><table>\n<thead><tr><th scope=\"col\">Official point</th><th scope=\"col\">Logitech G923</th><th scope=\"col\">Thrustmaster T300 RS GT</th></tr></thead>\n<tbody>\n<tr><td>Official drive type already cited</td><td>Official Logitech wording already used on this site for this kit. We do not add a newton-metre figure the official page does not print.</td><td>Official Thrustmaster wording already used on this site for this kit. We do not add a newton-metre figure the official page does not print.</td></tr>\n<tr><td>Dated Amazon UK snapshot</td><td>Re-dated 30 Nov 2026 at £199.99, in stock that day.</td><td>The date and figure printed on the product card on this page. A same-day official Thrustmaster store fetch that did not return a usable UK page is not used as a price.</td></tr>\n</tbody>\n</table></div>\n<h2>Who each option fits, from official figures</h2>\n<ul>\n<li>Either kit fits a table, wheel stand or cockpit that can take the official clamp or bolt pattern already cited for that model, plus official pedal space.</li>\n<li>If official torque in newton-metres is the figure you want to compare, use the direct-drive pages, where those official figures are printed.</li>\n</ul>\n<h2>Pitfalls we can source</h2>\n<ul>\n<li>Official Logitech and Thrustmaster product pages can be short or blocked on a fetch. If we could not re-open a page on 30 Nov 2026, we left the already-cited official wording in place and logged that the source was not re-confirmed that day.</li>\n<li>A cockpit or seat official store price is a separate dated figure, not part of these kit snapshots.</li>\n</ul>\n",
  "/racing/direct-drive-vs-belt/": "<!-- r13-money -->\n<h2>Decision table, from official drive wording</h2>\n<p>Official pages describe the drive type and, where printed, a newton-metre figure. We have not tested feel, and we do not rank the two types.</p>\n<div class=\"table-scroll\"><table>\n<thead><tr><th scope=\"col\">Official type</th><th scope=\"col\">Official figures already cited</th><th scope=\"col\">What we do not add</th></tr></thead>\n<tbody>\n<tr><td>Belt or gear kits already listed</td><td>The official drive-type wording for that exact kit, plus the dated Amazon UK snapshot on its card.</td><td>A newton-metre number the official page does not print, or a claim about smoothness from a test we have not done.</td></tr>\n<tr><td>Direct-drive bases already listed</td><td>Official Fanatec CSL DD: 5 Nm, or 8 Nm with Boost. Official MOZA R5 product page: 5.5 Nm.</td><td>A comparison score, or a Boost figure applied to a base the official page does not list with Boost.</td></tr>\n</tbody>\n</table></div>\n<h2>Who each option fits, from official figures</h2>\n<ul>\n<li>A complete official kit fits if you want official pedals and a wheel in one dated package, and you accept the official drive type printed for that kit.</li>\n<li>A direct-drive base fits if you will use official-compatible wheels and pedals, and a mount that meets the official size, at the official torque the maker prints.</li>\n</ul>\n<h2>Pitfalls we can source</h2>\n<ul>\n<li>An official FAQ that does not print the torque figure is the wrong citation for that figure. The official product page is the source for the MOZA R5 5.5 Nm already cited.</li>\n<li>Official peak, Boost and holding figures are different official labels if the maker prints more than one.</li>\n</ul>\n",
  "/racing/wheel-stands-vs-cockpits/": "<!-- r13-money -->\n<h2>Decision table, from official footprints and dated prices</h2>\n<p>Official sizes already cited, plus official store prices dated 30 Nov 2026 where we could confirm them. This is not a rigidity test.</p>\n<div class=\"table-scroll\"><table>\n<thead><tr><th scope=\"col\">Support already listed</th><th scope=\"col\">Official size already cited</th><th scope=\"col\">Dated price notes, 30 Nov 2026</th></tr></thead>\n<tbody>\n<tr><td>Playseat Challenge ActiFit</td><td>Official Playseat FAQ and official UK store: 136 x 54 x 96 cm, 9 kg. Official recommended driver length 120 to 220 cm and official recommended driver weight 20 to 120 kg.</td><td>Official Playseat UK store £199, stock unknown on that page. The Amazon UK snapshot was left unchanged because a same-ASIN corePrice was not verified.</td></tr>\n<tr><td>Playseat Trophy Logitech</td><td>Official Playseat UK store: 140 x 58 x 100 cm, 16 kg, official MPN G.00320.</td><td>Official Playseat UK store £549, stock unknown on that page. The Amazon UK snapshot was left unchanged for the same reason.</td></tr>\n<tr><td>GT Omega INERTIA seat</td><td>Official GT Omega UK tech specs: 60 x 90 x 54 cm (width x height x length).</td><td>Official GT Omega UK store: £269.95 list, £229.95 sale, sold out on 30 Nov 2026. The Amazon UK snapshot was left unchanged.</td></tr>\n<tr><td>Folding wheel stand already listed</td><td>The official or listing size already cited on its product card.</td><td>The Grefinity wheel stand Amazon UK snapshot was re-dated 30 Nov 2026 at £49.99, in stock that day.</td></tr>\n</tbody>\n</table></div>\n<h2>Who each option fits, from official figures</h2>\n<ul>\n<li>A folding seat with official 136 x 54 cm floor size and official 120 to 220 cm driver length fits a room that can take that footprint when open, and a driver in that official length and weight range.</li>\n<li>A fixed cockpit or bucket seat fits when official length, width and, for a GT or Formula model, official position sizes still fit, including the official Next Level Racing F-GT GT and Formula footprints already cited.</li>\n</ul>\n<h2>Pitfalls we can source</h2>\n<ul>\n<li>Official store prices and Amazon snapshots on the same day can differ, as with Playseat Challenge £199 official versus the unchanged Amazon snapshot. They are two dated figures, not one.</li>\n<li>A sold-out official store listing, as with the GT Omega INERTIA seat on 30 Nov 2026, is an availability fact, not a reason to invent a replacement product.</li>\n</ul>\n",
  "/racing/sim-racing-budget-tiers/": "<!-- r13-money -->\n<h2>Decision table, from official figures and dated snapshots</h2>\n<p>The dated tiers already on this page are hardware sums. They are not official bundles and not a ranking.</p>\n<div class=\"table-scroll\"><table>\n<thead><tr><th scope=\"col\">Dated tier already on this page</th><th scope=\"col\">Official constraint that still applies</th><th scope=\"col\">Left out of the dated sum</th></tr></thead>\n<tbody>\n<tr><td>Wheel-and-stand or folding-seat basket</td><td>Official pedal and wheel-base space, plus official seat or stand size, including official Playseat Challenge 136 x 54 x 96 cm and official driver length 120 to 220 cm.</td><td>A computer, a monitor or VR headset, delivery, and games not dated in that row.</td></tr>\n<tr><td>Direct-drive and cockpit basket</td><td>Official torque for the printed base, official cockpit length and width, and official GT or Formula position sizes where a cockpit has both.</td><td>The same exclusions. Official store seat prices dated 30 Nov 2026 are listed separately and are not used to overwrite an Amazon snapshot.</td></tr>\n</tbody>\n</table></div>\n<h2>Who each option fits, from official figures</h2>\n<ul>\n<li>A folding-seat tier fits if official driver length and official open footprint can be met, and if the official wheel kit clamp or bolt pattern still works on that seat.</li>\n<li>A cockpit tier fits if official length in the chosen official position still fits the remaining floor, including in a spare room or garage already measured for other hobbies.</li>\n</ul>\n<h2>Pitfalls we can source</h2>\n<ul>\n<li>Do not add a flight desk and a golf bay into the same official racing total. Official footprints are checked one at a time on the [[link:/compare/one-room-three-sims/|one room, three sims]] guide.</li>\n<li>Official Logitech or Thrustmaster pages that did not re-open cleanly on 30 Nov 2026 were not used to change already-cited official wording.</li>\n</ul>\n",
  "/flight/budget-tiers/": "<!-- r13-money -->\n<h2>Decision table, from official store prices and official sizes</h2>\n<p>Official store prices stay in the currency each official page published. We do not add a dollar official price and a sterling official price into one total. This is not a ranking.</p>\n<div class=\"table-scroll\"><table>\n<thead><tr><th scope=\"col\">Official hardware already cited</th><th scope=\"col\">Official size already cited</th><th scope=\"col\">Official store price already dated</th></tr></thead>\n<tbody>\n<tr><td>Honeycomb Bravo throttle quadrant</td><td>Official size already cited: 273 x 382 x 198 mm, excluding plate and clamp.</td><td>Official store price already dated on this page, including the official $299.99 figure where that official page is the source. It stays in US dollars.</td></tr>\n<tr><td>Honeycomb Alpha yoke and Charlie rudder pedals already cited</td><td>Official Alpha 273 x 410 x 208 mm excluding plate and clamp. Official Charlie 498 x 457 x 210 mm.</td><td>The official store figure and date already printed on this page, in that official currency.</td></tr>\n<tr><td>Logitech Flight Yoke already cited</td><td>Official yoke 31 cm wide and 46.4 cm long, with an included 17.5 x 17.5 cm throttle. Where official pages disagree on the throttle clamp unit, we quote both and do not use the disputed figure for planning.</td><td>The official or dated listing figure already on this page, in its printed currency.</td></tr>\n</tbody>\n</table></div>\n<h2>Who each option fits, from official figures</h2>\n<ul>\n<li>A yoke-and-throttle desk fits if official yoke width plus official throttle width, plus a keyboard, still fit the desk you actually have. We do not invent a standard desk size.</li>\n<li>Rudder pedals fit if official width and depth, including official Charlie 498 x 457 mm, still fit under that desk.</li>\n</ul>\n<h2>Pitfalls we can source</h2>\n<ul>\n<li>Official Microsoft Flight Simulator 2024 PC wording is Windows 10 with DirectX 12 and a constant internet connection. Official X-Plane 12 wording includes Windows, macOS 12 or later, and Ubuntu. A hardware total on this page does not include a computer that meets those official tables.</li>\n<li>An older official Microsoft VR table (22 December 2020, updated 13 July 2023, DirectX 11, 150 GB) is not used as 2024 official requirements.</li>\n</ul>\n"
}

MONEY_FAQ = {
  "/golf/how-to-choose-a-golf-launch-monitor/": [
    [
      "Should you start with the dated price or the official placement?",
      "Start with official placement and official software terms, then use the dated price as a snapshot. A unit that does not meet official depth or official lighting in your room is not a fit, whatever the snapshot says."
    ],
    [
      "Do you test these monitors?",
      "No. The method is on the how-we-research page. Official manuals and dated listings are the sources."
    ]
  ],
  "/golf/golf-simulators-under-1000/": [
    [
      "Is a dated basket under £1,000 a complete simulator?",
      "No. The dated sums on this page exclude a computer or tablet, delivery, a projector unless a row names one, and official software fees that are not in that row."
    ]
  ],
  "/golf/golf-simulators-under-2500/": [
    [
      "Can you use an official store price and an Amazon snapshot in the same dated total?",
      "No. We date them separately and we do not overwrite an unverified Amazon snapshot with an official store figure."
    ]
  ],
  "/golf/garmin-approach-r10-vs-r50/": [
    [
      "Does official R50 putting wording apply to the R10?",
      "No. Official Home Tee Hero putting wording on the 17 October 2025 Garmin blog applies to the Approach R50. We do not claim putting for the R10."
    ]
  ],
  "/golf/square-golf-vs-skytrak-st-max/": [
    [
      "Was Square Golf Home in stock on the official UK store when you dated the official price?",
      "The official UK store price was £699.99 on 30 Nov 2026, and the official store showed the unit as sold out that day. The Amazon UK snapshot is a separate dated figure."
    ]
  ],
  "/golf/golf-mats-compared/": [
    [
      "Why is there no official COSTWAY UK price next to the Amazon mat?",
      "The official COSTWAY UK store lists more than one hitting mat, and we could not confirm that any official SKU was the same as Amazon listing B0CNPY8TXY. We did not date a substitute."
    ]
  ],
  "/golf/budget-golf-simulator-builds/": [
    [
      "Where can you add up a dated total yourself?",
      "On the budget builder page. It still excludes a computer or tablet, delivery, and any licence we have not dated."
    ]
  ],
  "/golf/golf-net-vs-impact-screen/": [
    [
      "Is a garden net enough for a projected picture?",
      "No. A pop-up garden net is not a substitute for an enclosure if you want a projected picture. Official standing distance and official wall gap apply to a screen bay."
    ]
  ],
  "/compare/radar-vs-camera-launch-monitors/": [
    [
      "Which official depth should you use for SkyTrak now?",
      "The official plan-your-space page, re-read 30 Nov 2026, says that from SkyTrak's experience a 17 ft room depth offers a comfortable and spacious setting. That official page no longer states a 10 x 10 ft minimum unobstructed area."
    ]
  ],
  "/racing/wheels-by-budget/": [
    [
      "Where does the official MOZA R5 5.5 Nm figure come from?",
      "The official MOZA R5 product page already cited on this site. A MOZA FAQ that does not print 5.5 Nm is not the source for that figure."
    ]
  ],
  "/racing/logitech-g923-vs-thrustmaster-t300/": [
    [
      "Did the G923 Amazon UK price change when you re-checked it?",
      "The Amazon UK snapshot was re-dated on 30 Nov 2026 at £199.99, in stock that day. Confirm the live listing before you buy."
    ]
  ],
  "/racing/direct-drive-vs-belt/": [
    [
      "Do you publish a feel comparison of direct drive and belt drive?",
      "No. We have not tested the bases. We only quote official drive type and official torque figures where the official page prints them."
    ]
  ],
  "/racing/wheel-stands-vs-cockpits/": [
    [
      "Why is the official Playseat Challenge price different from the Amazon snapshot?",
      "The official Playseat UK store price was £199 on 30 Nov 2026. The Amazon UK snapshot was left unchanged because a same-ASIN corePrice was not verified. They are two dated figures."
    ]
  ],
  "/racing/sim-racing-budget-tiers/": [
    [
      "Do these dated tiers include a computer or a game?",
      "No. A computer, a monitor or VR headset, delivery, and games not dated in that row stay outside the sum."
    ]
  ],
  "/flight/budget-tiers/": [
    [
      "Why are some official flight prices in dollars?",
      "Because that is the currency the official store page published. We do not convert it into sterling to make a combined UK total."
    ]
  ]
}


def _insert_before_sources(body, html):
    marker = "<h2>Sources</h2>"
    if html in body:
        return body
    if marker in body:
        return body.replace(marker, html + "\n" + marker, 1)
    return body + "\n" + html


def _add_related(page, rows):
    related = list(page.get("related") or [])
    have = {r[0] for r in related}
    for row in rows:
        if row[0] not in have and row[0] != page.get("path"):
            related.append(row)
            have.add(row[0])
    page["related"] = related


def _add_faq(page, rows):
    faq = list(page.get("faq") or [])
    have = {q for q, _ in faq}
    for q, a in rows:
        if q not in have:
            faq.append((q, a))
            have.add(q)
    page["faq"] = faq


RESEARCH_RELATED = [
    ("/how-we-research/", "How we research", "Official manuals, official stores and dated listings."),
    ("/editorial-policy/", "Editorial policy", "No testing claims, no ratings, and how corrections are recorded."),
]


def apply_round13_quality(pages):
    by_path = {p["path"]: p for p in pages}
    missing = [path for path in MONEY_HTML if path not in by_path]
    if missing:
        raise SystemExit(f"apply_round13_quality missing pages: {missing}")
    for path, html in MONEY_HTML.items():
        page = by_path[path]
        page["body"] = _insert_before_sources(page["body"], html)
        _add_faq(page, MONEY_FAQ.get(path, []))
        _add_related(page, RESEARCH_RELATED)
    for path in (
        "/about/",
        "/affiliate-disclosure/",
        "/faq/",
        "/golf/start-here/",
        "/racing/start-here/",
        "/flight/start-here/",
    ):
        if path in by_path:
            _add_related(by_path[path], RESEARCH_RELATED)
    about = by_path.get("/about/")
    if about and "[[link:/how-we-research/|how we research]]" not in about["body"]:
        about["body"] = about["body"].replace(
            "<h2>How we research</h2>",
            "<h2>How we research</h2>\n<p>The full method is on [[link:/how-we-research/|how we research]]. The [[link:/editorial-policy/|editorial policy]] says what we will not claim.</p>",
            1,
        )
