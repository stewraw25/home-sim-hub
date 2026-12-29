# Overnight pass, 29 Dec 2026: racing beginner set-up checklist.
# Golf and flight already have tick lists. Racing has a narrative beginners
# guide, a seating checklist and a room-fit checker, but no first-rig tick list.
# Official and listed figures already cited on this site only.
# No invented prices, footprints, tests or reviews.

RACING = [("Sim racing", "/racing/")]

SRC_RACE_BEGINNER = """<h2>Sources</h2><ul class="sources">
<li>Playseat Challenge ActiFit FAQ, re-read 29 Dec 2026: https://www.playseat.com/en-us/pages/faq-challenge-actifit</li>
<li>Next Level Racing F-GT support page, re-read 29 Dec 2026: https://support.nextlevelracing.com/hc/en-us/articles/13018208861199-Next-Level-Racing-F-GT-Cockpit-NLR-S010</li>
<li>Fanatec official EU CSL DD QR2 page, re-read 29 Dec 2026: https://www.fanatec.com/eu/en/p/wheel-bases/csl_dd_qr2l_90_eu/csl-dd-qr2l-5-nm-eu</li>
<li>Logitech G UK PRO Racing Wheel page, re-read 29 Dec 2026. Listed box contents are the wheel rim, wheel base, table clamp, USB cable, power supply and user documentation: https://www.logitechg.com/en-gb/shop/p/pro-racing-wheel</li>
<li>Grefinity wheel stand size from the Amazon UK listing checked 24 Nov 2026, already cited on the room size guide.</li>
</ul>"""


def _page(path, q, a, title, short, crumbs, desc, faq, related, body, **extra):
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
    d.update(extra)
    return d


RACE_CHECKLIST = _page(
    "/racing/beginner-setup-checklist/",
    "What should a beginner check before buying a UK sim racing rig?",
    "Confirm the platform first, then choose a wheel that officially supports that exact SKU, then check whether pedals are included, then choose a mount and measure the floor. A TV you already own is enough to start. Tick the steps on this page in your browser. The list uses official footprints and platform notes already cited on this site. It is a planning order, not a driving lesson and not a product ranking.",
    "Beginner sim racing set-up checklist (UK)",
    "Racing beginner checklist",
    RACING,
    "A UK beginner checklist for a home sim racing rig: confirm the platform, choose a wheel and mount, then measure the floor.",
    [
        ("Should I buy the cockpit first?", "Usually not. Confirm the platform and the wheel SKU first, then choose a mount. Official Playseat and Next Level Racing footprints are on the room size guide."),
        ("What floor sizes does this list use?", "The Grefinity wheel stand listing is 57.4 x 48 cm. The official Playseat Challenge ActiFit size is 136 cm long and 54 cm wide. The official Next Level Racing F-GT size is 140 cm long and 60 cm wide in GT mode, or 170 cm long and 60 cm wide in Formula mode. You still need space to get in and out."),
        ("Does ticking a box save to this site?", "No. Ticks stay in this browser only, so you can print the page or come back on the same device. Nothing is sent to us."),
        ("Where is the longer racing reading order?", "The narrative path is on sim racing for beginners, and the full reading order is on sim racing: start here. This page is the tick-list version of that first order."),
    ],
    [
        ("/racing/sim-racing-for-beginners/", "Sim racing for beginners", "The same order written as a short guide."),
        ("/racing/planning-a-sim-racing-setup/", "Planning order", "Platform, then wheel, then mount."),
        ("/racing/room-fit-checker/", "Room fit checker", "Official footprints against a measured floor."),
        ("/tools/", "Planning tools", "Golf, racing and flight tools in one hub."),
    ],
    """<p class="lede">Use this as a first-rig tick list. Print it, or tick the boxes in this browser. The order matches the planning guide: platform, then wheel, then pedals, then mount, then the floor.</p>
<p><button type="button" class="btn" id="print-racing-checklist">Print this checklist</button>
<button type="button" class="btn btn-outline" id="reset-racing-checklist">Clear ticks on this device</button></p>
<div class="room-tool printable-checklist" id="racing-beginner-checklist">
<h2>First-rig checklist</h2>
<ol class="tick-list">
<li><label><input type="checkbox" data-rbc="platform"> <span><strong>Confirm the platform.</strong> PC, PS5 and Xbox are not interchangeable. Check the exact SKU on [[link:/racing/sim-racing-wheels-ps5-xbox-pc/|wheels for PS5, Xbox and PC]].</span></label></li>
<li><label><input type="checkbox" data-rbc="wheel"> <span><strong>Choose a wheel that officially supports that SKU.</strong> Fanatec's official EU page says the CSL DD cannot be upgraded for PlayStation. Drive types are on [[link:/racing/direct-drive-vs-belt/|direct drive vs belt]].</span></label></li>
<li><label><input type="checkbox" data-rbc="pedals"> <span><strong>Check whether pedals are in the box.</strong> Some listed kits include pedals. The official Logitech UK PRO Racing Wheel page, re-read 29 Dec 2026, lists the box as the wheel rim, wheel base, table clamp, USB cable, power supply and user documentation. Pedals are not in that list. See [[link:/racing/pedals/|pedals]].</span></label></li>
<li><label><input type="checkbox" data-rbc="mount"> <span><strong>Choose a mount.</strong> A desk clamp, wheel stand, folding seat or fixed cockpit changes both comfort and floor space. Compare them on [[link:/racing/desk-setup-vs-cockpit/|desk setup vs cockpit]].</span></label></li>
<li><label><input type="checkbox" data-rbc="floor"> <span><strong>Measure the floor.</strong> Listed Grefinity stand 57.4 x 48 cm. Official Playseat Challenge ActiFit 136 cm long and 54 cm wide. Official F-GT 140 cm long and 60 cm wide in GT mode, or 170 cm long and 60 cm wide in Formula mode. Compare a floor you measured on the [[link:/racing/room-fit-checker/|room fit checker]].</span></label></li>
<li><label><input type="checkbox" data-rbc="display"> <span><strong>Choose a display after the mount.</strong> A TV you already own is enough to start. Triple screens or VR change the footprint. See [[link:/racing/monitors-triple-screens-vr/|monitors, triples and VR]].</span></label></li>
<li><label><input type="checkbox" data-rbc="seat"> <span><strong>Set the seat after the mount is decided.</strong> Sit so you can press each pedal fully. This list does not publish a seating angle. Use the [[link:/racing/seating-and-pedal-planner/|seating and pedal planner]].</span></label></li>
<li><label><input type="checkbox" data-rbc="room"> <span><strong>Check the doorway, power and neighbours.</strong> Measure a doorway you actually have. We do not publish a standard UK door width. See [[link:/racing/sim-racing-room-size/|room size]], [[link:/racing/sim-racing-cable-management-and-power/|cables and power]] and [[link:/racing/sim-racing-noise-and-neighbours/|noise and neighbours]].</span></label></li>
</ol>
<p id="rbc-progress" class="room-measure-note" role="status" aria-live="polite">0 of 8 steps ticked on this device.</p>
</div>
<h2>What you can leave until later</h2>
<p>A direct drive base, a fixed cockpit, triple screens or a shifter can wait until the platform, the mount and the floor are known. Dated hardware totals, if you want them after those decisions, are on [[link:/racing/budget-sim-racing-rigs/|budget sim racing rigs]].</p>
<p>If you want someone to look at a room plan, use the [[link:/contact/|contact page]]. That page links to the existing Jobber request form.</p>
""" + SRC_RACE_BEGINNER,
    howto=dict(
        name="Beginner sim racing set-up checklist for a UK home rig",
        steps=[
            ("Confirm the platform", "Check PC, PS5 or Xbox support for the exact wheel SKU, not just the brand name."),
            ("Choose a wheel and check the pedals", "Pick a wheel that officially supports that platform, then confirm whether pedals are included."),
            ("Choose a mount and measure the floor", "Compare a desk, stand, folding seat or fixed cockpit with the listed and official footprints already cited on this site."),
            ("Choose a display and set the seat", "A TV you already own is enough to start. Set the seat after the mount is decided."),
            ("Check the doorway, power and neighbours", "Measure the doorway you have, plan sockets and cable slack, and read the neighbour notes. No standard UK door width is published here."),
        ],
    ),
    tool=True,
)


def apply_overnight5(pages):
    """Link the racing beginner checklist from hubs and related racing guides."""
    by = {p["path"]: p for p in pages}

    tools = by.get("/tools/")
    if tools and "/racing/beginner-setup-checklist/" not in (tools.get("body") or ""):
        faq = []
        for q, a in tools.get("faq") or []:
            if q == "Where should a beginner start?":
                a = (
                    "Measure the space first. For a golf bay, use the beginner set-up checklist. "
                    "For a sim racing rig, use the racing beginner set-up checklist. "
                    "For a flight sim, use the flight beginner set-up checklist. "
                    "The reading orders are on home golf: start here, sim racing: start here and home flight sim: start here."
                )
            faq.append((q, a))
        tools["faq"] = faq
        needle = (
            '<a class="card tile" href="[[BP]]/racing/room-fit-checker/"><div><h3>Sim racing room fit checker</h3>'
            "<p>Compare a measured floor with official Playseat and Next Level Racing footprints already cited on this site.</p>"
            '</div><span class="tile-cta">Open the racing checker &rarr;</span></a>\n'
        )
        insert = needle + (
            '<a class="card tile" href="[[BP]]/racing/beginner-setup-checklist/"><div><h3>Racing beginner set-up checklist</h3>'
            "<p>Confirm the platform, choose a wheel and mount, then measure the floor.</p>"
            '</div><span class="tile-cta">Open the checklist &rarr;</span></a>\n'
        )
        if needle in tools["body"]:
            tools["body"] = tools["body"].replace(needle, insert, 1)
        related = list(tools.get("related") or [])
        if not any(item[0] == "/racing/beginner-setup-checklist/" for item in related):
            related.append(("/racing/beginner-setup-checklist/", "Racing beginner set-up checklist", "A first-rig order you can tick off."))
            tools["related"] = related
        itemlist = list(tools.get("itemlist") or [])
        if not any(item[1] == "/racing/beginner-setup-checklist/" for item in itemlist):
            itemlist.append(("Racing beginner set-up checklist", "/racing/beginner-setup-checklist/"))
            tools["itemlist"] = itemlist

    hub = by.get("/racing/")
    if hub and "/racing/beginner-setup-checklist/" not in (hub.get("body") or ""):
        hub["description"] = (
            "UK guides to a home sim racing set-up: wheel bases, pedals, cockpits, a beginner checklist and dated Amazon UK prices."
        )
        needle = '<a class="card tile" href="[[BP]]/racing/room-fit-checker/">'
        insert = (
            '<a class="card tile" href="[[BP]]/racing/beginner-setup-checklist/"><div><h3>Beginner set-up checklist</h3>'
            "<p>Confirm the platform, choose a wheel and mount, then measure the floor.</p>"
            '</div><span class="tile-cta">Open the checklist &rarr;</span></a>\n'
        )
        if needle in hub["body"]:
            hub["body"] = hub["body"].replace(needle, insert + needle, 1)
        related = list(hub.get("related") or [])
        if related and not any(item[0] == "/racing/beginner-setup-checklist/" for item in related):
            related[-1] = ("/racing/beginner-setup-checklist/", "Beginner set-up checklist", "The first-rig order as a tick list.")
            hub["related"] = related

    start = by.get("/racing/start-here/")
    if start and "/racing/beginner-setup-checklist/" not in (start.get("body") or ""):
        needle = "<li>[[link:/racing/sim-racing-for-beginners/|Sim racing for beginners]]"
        extra = (
            "<li>[[link:/racing/beginner-setup-checklist/|Beginner set-up checklist]] — The same first order as a tick list you can print.</li>\n"
            + needle
        )
        if needle in start["body"]:
            start["body"] = start["body"].replace(needle, extra, 1)

    beginner = by.get("/racing/sim-racing-for-beginners/")
    if beginner and "/racing/beginner-setup-checklist/" not in (beginner.get("body") or ""):
        beginner["body"] += (
            "<p>If you want that same first order as a tick list, use the "
            "[[link:/racing/beginner-setup-checklist/|racing beginner set-up checklist]].</p>"
        )
        related = list(beginner.get("related") or [])
        if not any(item[0] == "/racing/beginner-setup-checklist/" for item in related):
            related.append(("/racing/beginner-setup-checklist/", "Beginner set-up checklist", "Platform, wheel, mount and floor as a tick list."))
            beginner["related"] = related

    plan = by.get("/racing/planning-a-sim-racing-setup/")
    if plan and "/racing/beginner-setup-checklist/" not in (plan.get("body") or ""):
        plan["body"] += (
            "<p>The tick-list version of this order is the "
            "[[link:/racing/beginner-setup-checklist/|racing beginner set-up checklist]].</p>"
        )

    fit = by.get("/racing/room-fit-checker/")
    if fit and "/racing/beginner-setup-checklist/" not in (fit.get("body") or ""):
        fit["body"] += (
            "<p>If you are still choosing the platform and the mount, use the "
            "[[link:/racing/beginner-setup-checklist/|racing beginner set-up checklist]] before you treat a footprint as a shopping list.</p>"
        )


OVERNIGHT5_PAGES = [RACE_CHECKLIST]
