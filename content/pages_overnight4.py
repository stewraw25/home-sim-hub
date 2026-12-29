# Overnight pass, 29 Dec 2026: flight beginner set-up checklist and
# sitewide wording that still described the site as golf and racing only.
# Official figures already cited on this site. No invented desk size,
# prices, tests or reviews.

FLIGHT = [("Flight sim", "/flight/")]

SRC_FLIGHT_BEGINNER = """<h2>Sources</h2><ul class="sources">
<li>Next Level Racing Flight Simulator (NLR-S018) support article, re-read 29 Dec 2026: https://support.nextlevelracing.com/hc/en-us/articles/13705178363407-Next-Level-Racing-Flight-Simulator-NLR-S018</li>
<li>Logitech G UK Flight Yoke System page, re-read 29 Dec 2026: https://www.logitechg.com/en-gb/shop/p/flight-simulator-yoke-system</li>
<li>Logitech Flight Yoke System technical specifications, re-read 29 Dec 2026: https://support.logi.com/hc/en-gb/articles/360023462873-Flight-Yoke-System-Technical-Specifications</li>
<li>Honeycomb Alpha Flight Controls, re-read 29 Dec 2026: https://flyhoneycomb.com/products/alpha-flight-controls</li>
<li>Honeycomb Bravo Throttle Quadrant: https://flyhoneycomb.com/products/bravo-throttle-quadrant</li>
<li>Honeycomb Charlie Rudder Pedals, re-read 29 Dec 2026: https://flyhoneycomb.com/products/charlie-rudder-pedals</li>
<li>Thrustmaster TCA Sidestick Airbus Edition, re-read 29 Dec 2026: https://www.thrustmaster.com/en-us/products/tca-sidestick-airbus-edition/</li>
<li>Thrustmaster TCA Quadrant Airbus Edition official product page: https://www.thrustmaster.com/en-us/products/tca-quadrant-airbus-edition/</li>
<li>Thrustmaster official eshop, TCA Quadrant Airbus Edition (same three millimetre figures, width and height labels swapped): https://eshop.thrustmaster.com/en_us/tca-quadrant-airbus-edition.html</li>
<li>Microsoft Flight Simulator 2024 FAQ, official PC table, re-read 29 Dec 2026: https://flightsimulator.zendesk.com/hc/en-us/articles/12702272798364-Microsoft-Flight-Simulator-2024-FAQ</li>
<li>X-Plane 12 system requirements, re-read 29 Dec 2026: https://www.x-plane.com/kb/x-plane-12-system-requirements/</li>
<li>Official DCS World 2.9 download page, re-read 29 Dec 2026: https://www.digitalcombatsimulator.com/en/downloads/world/stable/</li>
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


FLIGHT_CHECKLIST = _page(
    "/flight/beginner-setup-checklist/",
    "What should a beginner check before buying a UK home flight simulator?",
    "Measure the desk or the floor first, then choose a yoke, a sidestick or a separate stick and throttle, then decide on rudder pedals. After that, read the official Microsoft Flight Simulator 2024, X-Plane 12 or DCS World requirements for the computer you already have, and keep official store prices in the currency each store published. Tick the steps on this page in your browser. The list uses official sizes already cited on this site. It is a planning order, not a flying lesson and not a product ranking.",
    "Beginner flight simulator set-up checklist (UK)",
    "Flight beginner checklist",
    FLIGHT,
    "A UK beginner checklist for a home flight simulator: measure the desk or floor, choose controls, then check official simulator requirements.",
    [
        ("Do I need a dedicated cockpit on day one?", "No. A desk layout uses the official control sizes on the room and desk setup page. A dedicated frame is a later choice. The official NLR-S018 size is 153 x 99 x 122 cm and does not include a monitor stand."),
        ("What should I measure first?", "The desk you will clamp or place the controls on, or the clear floor if you want a dedicated frame. Compare those figures on the flight sim room fit checker. Makers publish the size of each control. They do not, on the pages cited here, publish one minimum desk size."),
        ("Does ticking a box save to this site?", "No. Ticks stay in this browser only, so you can print the page or come back on the same device. Nothing is sent to us."),
        ("Where is the longer flight reading order?", "The reading order is on home flight sim: start here. This page is the tick-list version of that same order."),
    ],
    [
        ("/flight/start-here/", "Flight: start here", "The same order written as a reading list."),
        ("/flight/room-fit-checker/", "Room fit checker", "Official control sizes against a measured desk or floor."),
        ("/flight/msfs-2024-vs-x-plane-12/", "MSFS 2024 vs X-Plane 12", "Official requirements and dated store prices."),
        ("/tools/", "Planning tools", "Golf, racing and flight tools in one hub."),
    ],
    """<p class="lede">Use this as a first flight-sim tick list. Print it, or tick the boxes in this browser. The order matches the flight start-here page: measure the desk or the floor, then choose controls, then check the simulator you will actually run.</p>
<p><button type="button" class="btn" id="print-flight-checklist">Print this checklist</button>
<button type="button" class="btn btn-outline" id="reset-flight-checklist">Clear ticks on this device</button></p>
<div class="room-tool printable-checklist" id="flight-beginner-checklist">
<h2>First flight-sim checklist</h2>
<ol class="tick-list">
<li><label><input type="checkbox" data-fbc="measure"> <span><strong>Measure the desk or the floor.</strong> A desk layout uses official control sizes. The official Logitech UK yoke page lists 31 cm wide and 46.4 cm long. The official Logitech support page lists 464 mm wide and 310 mm deep. Those labels disagree, so compare both plan edges. A dedicated frame uses the official NLR-S018 product size of 153 x 99 x 122 cm, which does not include a monitor stand. Compare a space you have already measured on the [[link:/flight/room-fit-checker/|room fit checker]].</span></label></li>
<li><label><input type="checkbox" data-fbc="controls"> <span><strong>Choose a control type.</strong> A yoke, a sidestick, or a separate stick and throttle are different layouts. Official Logitech, Honeycomb and Thrustmaster notes are on [[link:/flight/yokes-vs-sticks-vs-hotas/|yokes, sticks and HOTAS]].</span></label></li>
<li><label><input type="checkbox" data-fbc="throttle"> <span><strong>Check whether a throttle is included.</strong> Some sets include one. A separate quadrant has its own official size. See [[link:/flight/throttle-quadrants/|throttle quadrants]]. Official TCA Quadrant pages disagree on some dimension labels, so this list does not pick one label.</span></label></li>
<li><label><input type="checkbox" data-fbc="pedals"> <span><strong>Decide on rudder pedals.</strong> Official Honeycomb Charlie pedals are 498 x 457 mm. Plan floor space for them. The official Thrustmaster TCA Sidestick page lists a lockable twist rudder on that stick. See [[link:/flight/rudder-pedals/|rudder pedals]].</span></label></li>
<li><label><input type="checkbox" data-fbc="software"> <span><strong>Read the official simulator requirements</strong> for the computer or console you already have. Microsoft Flight Simulator 2024, X-Plane 12 and DCS World publish separate tables. Compare them on [[link:/flight/msfs-2024-vs-x-plane-12/|MSFS 2024 vs X-Plane 12]] and [[link:/flight/dcs-world-system-requirements/|DCS World requirements]].</span></label></li>
<li><label><input type="checkbox" data-fbc="display"> <span><strong>Choose a display from official wording.</strong> Multi-monitor, PC VR and PS VR2 notes are on [[link:/flight/monitors-vs-vr-vs-triple-screens/|monitors, VR and triple screens]]. This list does not invent a viewing distance or a screen spacing.</span></label></li>
<li><label><input type="checkbox" data-fbc="prices"> <span><strong>Read dated official store prices</strong> in the currency each store published. US dollar figures are not converted to sterling. See [[link:/flight/budget-tiers/|budget tiers]]. Confirm the live store page before you buy.</span></label></li>
<li><label><input type="checkbox" data-fbc="cockpit"> <span><strong>If you want a dedicated frame,</strong> check the official NLR-S018 user height of 120 to 210 cm and the packed box of 100 x 54 x 48 cm against a doorway you measured. See [[link:/flight/cockpit-rig-footprint/|cockpit-rig footprint]]. We do not publish a standard UK door width.</span></label></li>
</ol>
<p id="fbc-progress" class="room-measure-note" role="status" aria-live="polite">0 of 8 steps ticked on this device.</p>
</div>
<h2>What you can leave until later</h2>
<p>A second throttle, a dedicated cockpit, or VR can wait until the desk or floor and the computer are known. The order still starts with the space you can actually use.</p>
<p>If you want someone to look at a room plan, use the [[link:/contact/|contact page]]. That page links to the existing Jobber request form.</p>
""" + SRC_FLIGHT_BEGINNER,
    howto=dict(
        name="Beginner home flight simulator set-up checklist for a UK desk or floor",
        steps=[
            ("Measure the desk or the floor", "Record the desk you will use, or the clear floor for a dedicated frame, and compare those figures with official control sizes and the official NLR-S018 footprint."),
            ("Choose a control type", "Pick a yoke, a sidestick, or a separate stick and throttle from the official maker pages already cited on this site."),
            ("Check the throttle and the rudder", "Confirm whether a throttle is included, and whether you will use floor pedals or a stick that lists twist rudder."),
            ("Read the official simulator requirements", "Compare Microsoft Flight Simulator 2024, X-Plane 12 or DCS World tables with the computer or console you already have."),
            ("Choose a display and read dated prices", "Use official monitor and VR wording, and keep official store prices in the currency each store published."),
            ("Check a dedicated frame only if you want one", "The official NLR-S018 size is 153 x 99 x 122 cm. A packed box can be checked only against a doorway opening you measured."),
        ],
    ),
    tool=True,
)


def apply_overnight4(pages):
    """Name flight on sitewide pages and link the beginner checklist."""
    by = {p["path"]: p for p in pages}

    home = by.get("/")
    if home:
        home["title"] = "[[SITE_NAME]]: UK golf bays, sim racing and flight sims"
        home["description"] = (
            "UK guides to home golf simulators, sim racing rigs and flight sims, with official room sizes, dated prices and planning tools."
        )
        home["h1"] = "Plan a home golf bay, sim rig or flight set-up that fits your room"
        home["direct_answer"] = (
            "What does [[SITE_NAME]] cover?",
            "[[SITE_NAME]] compares 8 home golf launch monitor brands, UK room size requirements (2.74 m to 3.05 m+ ceilings), golf nets, mats, projectors, sim racing rigs and home flight simulators, using makers' manuals and dated Amazon UK listings (37 checked on [[checked]], plus 9 added on 30 Nov 2026).",
        )
        if home.get("hero"):
            home["hero"]["lede"] = (
                "[[SITE_NAME]] compares launch monitor brands, room dimensions, sim racing footprints and official flight-sim sizes using makers' own manuals and dated listings."
            )
        faq = []
        for q, a in home.get("faq") or []:
            if q == "What does this site cover?":
                a = (
                    "UK home golf bays, sim racing rigs and home flight simulators. The golf side compares launch monitor brands, room sizes from official manuals, nets, mats and projectors. "
                    "The racing side covers wheels, pedals, cockpits and stands. The flight side covers official control sizes, desk and cockpit space, and official simulator requirements. "
                    "Prices are Amazon UK figures checked on a stated date, with official store prices kept in the currency each store published."
                )
            faq.append((q, a))
        home["faq"] = faq

    search = by.get("/search/")
    if search:
        search["description"] = (
            "Search the UK home golf, sim racing and flight simulator guides on this site. Results are filtered in your browser from a small built-in index."
        )

    faq_hub = by.get("/faq/")
    if faq_hub and "/flight/start-here/" not in (faq_hub.get("body") or ""):
        faq_hub["description"] = (
            "UK home golf, sim racing and flight simulator FAQs from [[SITE_NAME]], with links to the full guides and official sources named there."
        )
        faq_hub["direct_answer"] = (
            faq_hub["direct_answer"][0],
            "Golf questions, including planning order, ceiling height, launch monitors, putting, safety and garage electrics, are on the golf FAQ. Sim racing questions, including drive types, console compatibility, floor space and displays, are on the racing FAQ. Flight questions start on home flight sim: start here, which links the official desk, control and simulator pages. The golf and racing FAQ pages include FAQPage structured data.",
        )
        faq_hub["body"] = faq_hub["body"].replace(
            "Short answers to the questions people ask when planning a UK home golf bay or a sim racing rig.",
            "Short answers to the questions people ask when planning a UK home golf bay, a sim racing rig or a home flight simulator.",
            1,
        )
        faq_hub["body"] = faq_hub["body"].replace(
            '<a class="card tile" href="[[BP]]/glossary/">',
            '<a class="card tile" href="[[BP]]/flight/start-here/"><div><h3>Flight sim: start here</h3><p>A reading order from desk or floor space to controls and official simulator requirements.</p></div><span class="tile-cta">Start with flight &rarr;</span></a>\n'
            '<a class="card tile" href="[[BP]]/glossary/">',
            1,
        )
        faq_hub["body"] = faq_hub["body"].replace(
            "Or browse [[link:/golf/|home golf]], [[link:/racing/|sim racing]],",
            "Or browse [[link:/golf/|home golf]], [[link:/racing/|sim racing]], [[link:/flight/|flight sim]],",
            1,
        )
        related = list(faq_hub.get("related") or [])
        if not any(item[0] == "/flight/start-here/" for item in related):
            related.insert(2, ("/flight/start-here/", "Flight: start here", "Desk space, controls and official simulator requirements."))
            faq_hub["related"] = related
        faq = list(faq_hub.get("faq") or [])
        if not any(q == "Where are the flight questions?" for q, _ in faq):
            faq.insert(2, ("Where are the flight questions?", "Start on [[link:/flight/start-here/|home flight sim: start here]]. Official desk sizes, controls and simulator requirements are linked from that reading order."))
            faq_hub["faq"] = faq

    missing = by.get("/404.html")
    if missing:
        missing["description"] = (
            "This page could not be found on [[SITE_NAME]]. Browse home golf bays, sim racing, flight simulators or brand comparisons."
        )
        missing["body"] = (
            "<p>That page couldn't be found. Try the [[link:/|home page]], [[link:/compare/|compare brands]], "
            "[[link:/golf/|home golf]], [[link:/racing/|sim racing]] or [[link:/flight/|flight sim]].</p>"
        )

    tools = by.get("/tools/")
    if tools and "/flight/beginner-setup-checklist/" not in (tools.get("body") or ""):
        tools["description"] = (
            "UK planning tools for a home golf bay, sim racing rig or flight-sim desk: room fit, throw, checklists and seating."
        )
        tools["direct_answer"] = (
            tools["direct_answer"][0],
            "This hub lists the interactive planning tools on [[SITE_NAME]]. Golf tools cover room fit, screen and projector throw, viewing distance, room darkness, dated costs, a beginner checklist and official projector fan ratings. Racing tools compare a measured floor with official footprints, and plan seat and pedal positions from official figures. Flight tools compare a measured desk or floor with official sizes, and give a beginner tick list for the same order. Each tool runs in the browser. Nothing is sent off the page. Figures are official maker numbers or dated snapshots, not tests.",
        )
        faq = []
        for q, a in tools.get("faq") or []:
            if q == "Where should a beginner start?":
                a = (
                    "Measure the space first. For a golf bay, use the beginner set-up checklist. "
                    "For a flight sim, use the flight beginner set-up checklist. "
                    "The reading orders are on home golf: start here and home flight sim: start here."
                )
            faq.append((q, a))
        tools["faq"] = faq
        needle = (
            '<a class="card tile" href="[[BP]]/flight/room-fit-checker/"><div><h3>Flight sim room fit checker</h3>'
            "<p>Compare a measured desk or floor with official control sizes and the official NLR-S018 footprint.</p>"
            '</div><span class="tile-cta">Open the flight checker &rarr;</span></a>\n'
        )
        insert = needle + (
            '<a class="card tile" href="[[BP]]/flight/beginner-setup-checklist/"><div><h3>Flight beginner set-up checklist</h3>'
            "<p>Measure the desk or floor, choose controls, then check official simulator requirements.</p>"
            '</div><span class="tile-cta">Open the checklist &rarr;</span></a>\n'
        )
        if needle in tools["body"]:
            tools["body"] = tools["body"].replace(needle, insert, 1)
        related = list(tools.get("related") or [])
        if not any(item[0] == "/flight/beginner-setup-checklist/" for item in related):
            related.append(("/flight/beginner-setup-checklist/", "Flight beginner set-up checklist", "A first flight-sim order you can tick off."))
            tools["related"] = related
        itemlist = list(tools.get("itemlist") or [])
        if not any(item[1] == "/flight/beginner-setup-checklist/" for item in itemlist):
            itemlist.append(("Flight beginner set-up checklist", "/flight/beginner-setup-checklist/"))
            tools["itemlist"] = itemlist

    hub = by.get("/flight/")
    if hub and "/flight/beginner-setup-checklist/" not in (hub.get("body") or ""):
        hub["description"] = (
            "UK home flight sim guides: official control sizes, a desk fit checker, a beginner checklist and MSFS 2024 requirements."
        )
        needle = '<a class="card tile" href="[[BP]]/flight/room-and-desk-setup/">'
        insert = (
            '<a class="card tile" href="[[BP]]/flight/beginner-setup-checklist/"><div><h3>Beginner set-up checklist</h3>'
            "<p>Measure the desk or floor, choose controls, then check official simulator requirements.</p>"
            '</div><span class="tile-cta">Open the checklist &rarr;</span></a>\n'
        )
        if needle in hub["body"]:
            hub["body"] = hub["body"].replace(needle, insert + needle, 1)
        related = list(hub.get("related") or [])
        if related and not any(item[0] == "/flight/beginner-setup-checklist/" for item in related):
            related[-1] = ("/flight/beginner-setup-checklist/", "Beginner set-up checklist", "The first flight-sim order as a tick list.")
            hub["related"] = related

    start = by.get("/flight/start-here/")
    if start and "/flight/beginner-setup-checklist/" not in (start.get("body") or ""):
        needle = "<li>[[link:/flight/room-and-desk-setup/|Room and desk setup]]"
        extra = (
            "<li>[[link:/flight/beginner-setup-checklist/|Beginner set-up checklist]] — The same first order as a tick list you can print.</li>\n"
            + needle
        )
        if needle in start["body"]:
            start["body"] = start["body"].replace(needle, extra, 1)

    fit = by.get("/flight/room-fit-checker/")
    if fit and "/flight/beginner-setup-checklist/" not in (fit.get("body") or ""):
        fit["body"] += (
            "<p>If you want the same first order as a tick list, use the "
            "[[link:/flight/beginner-setup-checklist/|flight beginner set-up checklist]].</p>"
        )
        related = list(fit.get("related") or [])
        if not any(item[0] == "/flight/beginner-setup-checklist/" for item in related):
            related.append(("/flight/beginner-setup-checklist/", "Beginner set-up checklist", "Measure, choose controls, then check official requirements."))
            fit["related"] = related


OVERNIGHT4_PAGES = [FLIGHT_CHECKLIST]
