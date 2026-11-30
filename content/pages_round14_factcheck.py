# Round 14 fact-check pass (30 Nov 2026, Europe/London).
# Adds official-source sections to pages whose figures were re-read against
# the maker's own pages on 30 Nov 2026. Official figures only; no tests,
# no ratings, no invented prices. Prices stay in the published currency.

ADD_HTML = {
  "/golf/tgc-2019/": """<!-- r14-factcheck -->
<h2>Official computer requirements</h2>
<p>ProTee's official support article, The Golf Club 2019 Computer Requirements (dated 27 Sep 2024, read 30 Nov 2026), prints two tables:</p>
<div class="tbl"><table>
<thead><tr><th>Item</th><th>Official minimum</th><th>Official recommended</th></tr></thead>
<tbody>
<tr><td>Operating system</td><td>Windows 10 64-bit</td><td>Windows 11 64-bit</td></tr>
<tr><td>Processor</td><td>Intel Core i5-760 at 2.80 GHz or equivalent</td><td>Intel Core i7 at 3.20 GHz or equivalent, or better</td></tr>
<tr><td>Memory</td><td>4 GB</td><td>8 GB</td></tr>
<tr><td>Graphics</td><td>NVIDIA GTX 670 or equivalent</td><td>NVIDIA GTX 1060 or better; GTX 1080 or better for 4K</td></tr>
<tr><td>DirectX, storage, network</td><td>DirectX 11, 30 GB free, broadband</td><td>DirectX 11, 30 GB free, broadband</td></tr>
</tbody>
</table></div>
<p>The same official article warns that the game will not run in high resolution or high detail if the recommended requirements are not met. It is a Windows table, so plan for a Windows PC. We have not tested TGC 2019 on any computer.</p>
<p>The official ProTee section was re-read on 30 Nov 2026. It still lists the Garmin R10, SkyTrak, SkyTrak Plus / Original and FlightScope (Mevo+ and X3) setup guides cited above, plus a general setup guide, a network-play guide and upgrade terms.</p>
""",
  "/golf/e6-connect/": """<!-- r14-factcheck -->
<h2>Official manual list re-read, and official store prices</h2>
<p>Section 12 of the official E6 CONNECT manual was re-read on 30 Nov 2026. The supported-devices list was unchanged from the list above. The manual's set-up path is Settings, then Simulator, then Tracking System, then Configure Tracking System. Each device works differently, so the manual points you to your device's own documentation.</p>
<p>The official E6 Golf store, read 30 Nov 2026, offers annual subscriptions in two tiers: E6 Golf CORE at a regular $300 and E6 Golf PRO at a regular $600, in US dollars. Sale prices of $240 and $450 were also showing that day. The store asks you to pick your tracking system to add a licence, and lists tracking-system exceptions, so the price for your launch monitor may differ. We have not converted those figures to sterling.</p>
<p>The same official page compares two engines. E6 Golf 2026 is described as PC only. E6 CONNECT is described as PC and iOS, with 100+ mapped courses, extra paid courses sold separately, 16 mini games, and local and online play for up to 8 players. Those are official descriptions, not a test by us.</p>
""",
  "/golf/benq-ah700st/": """<!-- r14-factcheck -->
<h2>Official specifications re-read on 30 Nov 2026</h2>
<p>The official BenQ AH700ST specification page was re-read on 30 Nov 2026. The 0.69 to 0.83 throw ratio above still matches. Other official figures on that page:</p>
<div class="tbl"><table>
<thead><tr><th>Item</th><th>Official BenQ AH700ST figure</th></tr></thead>
<tbody>
<tr><td>Brightness</td><td>4,000 ANSI lumens</td></tr>
<tr><td>Resolution</td><td>1080p (1920 x 1080), 16:9</td></tr>
<tr><td>Light source</td><td>Laser, 20,000 hours</td></tr>
<tr><td>Zoom and keystone</td><td>1.2x zoom; 2D keystone, ±30 degrees vertical and horizontal</td></tr>
<tr><td>Projection offset</td><td>102.5% (full height)</td></tr>
<tr><td>Size and net weight</td><td>303.5 x 112.4 x 234.5 mm (W x H x D); 3.3 kg ±100 g</td></tr>
<tr><td>Operating temperature</td><td>0 to 40 °C</td></tr>
<tr><td>Typical power use (110 V)</td><td>192 W</td></tr>
</tbody>
</table></div>
<p>The official net weight is 3.3 kg. The Amazon UK listing gave 4.4 kg. We have not checked whether the listing figure includes packaging. Use the official net weight when you choose a ceiling mount, and check the mount maker's own load rating.</p>
<p>The official TH671ST page gives the same throw range with a lamp light source, 3,000 ANSI lumens and 2.7 kg. The two are compared on [[link:/compare/golf-simulator-projectors/|projectors compared]].</p>
""",
}

ADD_FAQ = {
  "/golf/tgc-2019/": [
    ("What computer does TGC 2019 need?", "ProTee's official requirements article, dated 27 Sep 2024, lists a minimum of Windows 10 64-bit, an Intel Core i5-760 or equivalent, 4 GB of memory, an NVIDIA GTX 670 or equivalent, DirectX 11 and 30 GB free. It recommends Windows 11, an Intel Core i7 at 3.20 GHz or better, 8 GB of memory and a GTX 1060 or better, or a GTX 1080 or better for 4K."),
  ],
  "/golf/e6-connect/": [
    ("What does E6 cost?", "The official E6 Golf store, read 30 Nov 2026, listed annual E6 Golf CORE at a regular $300 and E6 Golf PRO at a regular $600, in US dollars, with sale prices also showing that day. The licence is chosen per tracking system, so check the price for your launch monitor."),
  ],
  "/golf/benq-ah700st/": [
    ("How heavy is the AH700ST for a ceiling mount?", "The official BenQ specification page gives a net weight of 3.3 kg ±100 g. The Amazon UK listing gave 4.4 kg. Use the official figure and the mount maker's own load rating."),
  ],
}

ADD_SOURCES = {
  "/golf/tgc-2019/": ["ProTee official support, The Golf Club 2019 Computer Requirements (dated 27 Sep 2024, read 30 Nov 2026): https://csc.protee-united.com/hc/en-us/articles/360019033493-The-Golf-Club-2019-Computer-Requirements"],
  "/golf/e6-connect/": ["E6 Golf official store and engine comparison, read 30 Nov 2026: https://e6golf.com/"],
}

# Exact wording that the 30 Nov 2026 re-read made out of date.
FIXES = {
  "/golf/tgc-2019/": [],
  "/golf/e6-connect/": [
    ("We have not recorded a dated official E6 CONNECT subscription price.", "Official E6 Golf store prices, read 30 Nov 2026, are in US dollars below."),
    ("<p>We have not recorded a dated official E6 CONNECT subscription price, so we do not quote one. Official SkyTrak, Square credit, GSPro and Bushnell figures that we have dated are on [[link:/golf/golf-simulator-running-costs/|running costs]].</p>", "<p>Official E6 Golf store prices, read 30 Nov 2026, are in the section below, in US dollars. Official SkyTrak, Square credit, GSPro and Bushnell figures that we have dated are on [[link:/golf/golf-simulator-running-costs/|running costs]].</p>"),
  ],
}

FAQ_FIXES = {
  "/golf/e6-connect/": {
    "Have you recorded an official E6 CONNECT price?": "Yes, from 30 Nov 2026. The official E6 Golf store listed annual E6 Golf CORE at a regular $300 and E6 Golf PRO at a regular $600, in US dollars. We have not converted those to sterling.",
  },
}


def _insert_before_sources(body, html):
    marker = "<h2>Sources</h2>"
    if "<!-- r14-factcheck -->" in body:
        return body
    if marker in body:
        return body.replace(marker, html + marker, 1)
    return body + "\n" + html


def _add_sources(body, items):
    end = "</ul>"
    i = body.rfind('<ul class="sources">')
    if i < 0:
        return body
    j = body.find(end, i)
    extra = "".join(f"<li>{x}</li>\n" for x in items if x not in body)
    return body[:j] + extra + body[j:]


def apply_round14_factcheck(pages):
    by_path = {p["path"]: p for p in pages}
    for path in set(ADD_HTML) | set(FIXES) | set(ADD_SOURCES):
        if path not in by_path:
            raise SystemExit(f"apply_round14_factcheck missing page: {path}")
    for path, rows in FIXES.items():
        pg = by_path[path]
        for old, new in rows:
            hit = False
            if old in pg["body"]:
                pg["body"] = pg["body"].replace(old, new); hit = True
            q, a = pg["direct_answer"]
            if old in a:
                pg["direct_answer"] = (q, a.replace(old, new)); hit = True
            if not hit:
                raise SystemExit(f"round14 factcheck: text not found on {path}: {old[:70]}")
    for path, rows in FAQ_FIXES.items():
        pg = by_path[path]
        faq = list(pg.get("faq") or [])
        for i, (q, a) in enumerate(faq):
            if q in rows:
                faq[i] = (q, rows[q])
        pg["faq"] = faq
    for path, html in ADD_HTML.items():
        by_path[path]["body"] = _insert_before_sources(by_path[path]["body"], html)
    for path, items in ADD_SOURCES.items():
        by_path[path]["body"] = _add_sources(by_path[path]["body"], items)
    for path, rows in ADD_FAQ.items():
        pg = by_path[path]
        faq = list(pg.get("faq") or [])
        have = {q for q, _ in faq}
        faq += [(q, a) for q, a in rows if q not in have]
        pg["faq"] = faq
