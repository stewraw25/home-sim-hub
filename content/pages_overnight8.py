# Overnight pass, 29 Dec 2026: flight beginner guide and desk-versus-cockpit page.
# Golf and racing already have a beginners guide. Racing also has desk setup vs cockpit.
# Flight had a reading list, a checklist, a desk page and a cockpit-footprint page,
# but no beginner narrative and no page that compares those two layouts.
# Official figures re-read on 29 Dec 2026. No invented desk size, prices, tests or reviews.

FLIGHT = [("Flight sim", "/flight/")]

SRC_FLIGHT_BEGINNERS = """<h2>Sources</h2><ul class="sources">
<li>Logitech G UK Flight Yoke System page, re-read 29 Dec 2026: https://www.logitechg.com/en-gb/shop/p/flight-simulator-yoke-system</li>
<li>Logitech Flight Yoke System technical specifications, re-read 29 Dec 2026: https://support.logi.com/hc/en-gb/articles/360023462873-Flight-Yoke-System-Technical-Specifications</li>
<li>Honeycomb Alpha Flight Controls, re-read 29 Dec 2026: https://flyhoneycomb.com/products/alpha-flight-controls</li>
<li>Honeycomb Charlie Rudder Pedals, re-read 29 Dec 2026: https://flyhoneycomb.com/products/charlie-rudder-pedals</li>
<li>Thrustmaster TCA Sidestick Airbus Edition, re-read 29 Dec 2026: https://www.thrustmaster.com/en-us/products/tca-sidestick-airbus-edition/</li>
<li>Next Level Racing Flight Simulator (NLR-S018) support article, re-read 29 Dec 2026: https://support.nextlevelracing.com/hc/en-us/articles/13705178363407-Next-Level-Racing-Flight-Simulator-NLR-S018</li>
<li>Microsoft Flight Simulator 2024 FAQ, re-read 29 Dec 2026: https://flightsimulator.zendesk.com/hc/en-us/articles/12702272798364-Microsoft-Flight-Simulator-2024-FAQ</li>
<li>X-Plane 12 system requirements, re-read 29 Dec 2026: https://www.x-plane.com/kb/x-plane-12-system-requirements/</li>
<li>Official DCS World 2.9 download page, re-read 29 Dec 2026: https://www.digitalcombatsimulator.com/en/downloads/world/stable/</li>
</ul>"""

SRC_FLIGHT_DESK = """<h2>Sources</h2><ul class="sources">
<li>Logitech G UK Flight Yoke System page, re-read 29 Dec 2026. The yoke and throttle quadrant have mounting clamps, for the top of a desk or the front edge: https://www.logitechg.com/en-gb/shop/p/flight-simulator-yoke-system</li>
<li>Logitech Flight Yoke System technical specifications, re-read 29 Dec 2026: https://support.logi.com/hc/en-gb/articles/360023462873-Flight-Yoke-System-Technical-Specifications</li>
<li>Honeycomb Alpha Flight Controls, re-read 29 Dec 2026: https://flyhoneycomb.com/products/alpha-flight-controls</li>
<li>Honeycomb Charlie Rudder Pedals, re-read 29 Dec 2026: https://flyhoneycomb.com/products/charlie-rudder-pedals</li>
<li>Next Level Racing Flight Simulator (NLR-S018) support article, re-read 29 Dec 2026: https://support.nextlevelracing.com/hc/en-us/articles/13705178363407-Next-Level-Racing-Flight-Simulator-NLR-S018</li>
</ul>"""


FLIGHT_BEGINNERS = dict(
    path="/flight/flight-simulator-for-beginners/",
    direct_answer=(
        "What does a beginner need for a UK home flight simulator?",
        "Measure the desk or the floor first, then choose a yoke, a sidestick or a separate stick and throttle, then decide whether you need rudder pedals. After that, check the official requirements for the simulator you will run on the computer or console you already have. A dedicated cockpit is optional. The official Next Level Racing NLR-S018 size is 153 cm long, 99 cm wide and 122 cm high. We have not tested the hardware or the simulators.",
    ),
    title="Home flight simulator for beginners (UK)",
    short="Flight for beginners",
    crumbs=FLIGHT,
    type="article",
    description="A UK beginner path to a home flight simulator: measure the desk or floor, choose controls, then check official MSFS 2024, X-Plane 12 or DCS requirements.",
    faq=[
        (
            "Do I need a dedicated cockpit to start?",
            "No. The official Logitech UK Flight Yoke System page describes mounting clamps for the top of a desk or the front edge. A dedicated frame is a later choice. See [[link:/flight/desk-setup-vs-cockpit/|desk setup vs cockpit]].",
        ),
        (
            "Which simulator should a beginner check first?",
            "The one that runs on the computer or console you already have. Official Microsoft Flight Simulator 2024 wording lists Windows PC, Xbox Series X|S and Xbox Cloud Gaming. Official X-Plane 12 requirements list Windows, macOS 12.00 or newer, and Linux. DCS World 2.9 publishes a separate Windows table.",
        ),
        (
            "Does this page rank yokes or simulators?",
            "No. It is a planning order that uses official sizes and official requirement pages. It is not a test and not a buying rank.",
        ),
    ],
    related=[
        ("/flight/beginner-setup-checklist/", "Beginner set-up checklist", "The same first order as a tick list."),
        ("/flight/desk-setup-vs-cockpit/", "Desk setup vs cockpit", "Official desk-control sizes beside the NLR-S018 footprint."),
        ("/flight/start-here/", "Flight: start here", "The reading order for every flight guide."),
        ("/flight/faq/", "Flight sim FAQ", "Short answers on desk space, controls and requirements."),
    ],
    body="""<p class="lede">A beginner does not need a dedicated cockpit to start. Measure the desk or the floor, choose one control layout, then check the official simulator requirements for the machine you already have. The tick-list version of this order is the [[link:/flight/beginner-setup-checklist/|beginner set-up checklist]].</p>
<h2>1. Measure the desk or the floor</h2>
<p>We do not publish a minimum desk size. Makers publish the size of each control. The official Logitech UK Flight Yoke System page, re-read 29 Dec 2026, lists the yoke at 31 cm wide and 46.4 cm long. The official Logitech support specifications, re-read the same day, list 464 mm wide and 310 mm deep. Those official labels disagree, so compare both plan edges on the [[link:/flight/room-fit-checker/|room fit checker]]. The official Honeycomb Alpha page lists 273 mm wide and 410 mm deep. Desk sizes and the clamp notes are on [[link:/flight/room-and-desk-setup/|room and desk setup]].</p>
<h2>2. Choose one control layout</h2>
<p>A yoke is a control wheel. A sidestick is a short stick. HOTAS, on this site, means a separate stick plus a separate throttle. Official examples are on [[link:/flight/yokes-vs-sticks-vs-hotas/|yokes, sticks and HOTAS]]. Some sets include a throttle. A separate quadrant has its own official size, on [[link:/flight/throttle-quadrants/|throttle quadrants]].</p>
<h2>3. Decide on rudder pedals</h2>
<p>Official Honeycomb Charlie pedals, re-read 29 Dec 2026, are 498 mm wide, 457 mm deep and 210 mm high. Plan floor space for them. The official Thrustmaster TCA Sidestick Airbus Edition page describes a lockable twist rudder on that stick, and lists the platform as PC. That page's compatible-games list, as re-read today, names Microsoft Flight Simulator 2020 and does not name Microsoft Flight Simulator 2024, so this page does not add 2024 support for that stick. See [[link:/flight/rudder-pedals/|rudder pedals]].</p>
<h2>4. Check the simulator you will actually run</h2>
<p>The official Microsoft Flight Simulator 2024 FAQ, re-read 29 Dec 2026, lists the launch platforms as Windows PC, Xbox Series X|S and Xbox Cloud Gaming. The same FAQ's PC minimum row lists Windows 10 with the latest update, DirectX 12, 16 GB RAM and 50 GB storage. It does not list macOS. Official X-Plane 12 requirements, re-read the same day, list Windows 10 or 11 64-bit, macOS 12.00 (Monterey) or newer, and Linux, with 8 GB RAM and 25 GB disk space as the minimum. Official DCS World 2.9 minimum figures, re-read the same day, are a separate Windows table: 64-bit Windows 10, 16 GB RAM and 250 GB free disk space. Compare the tables on [[link:/flight/msfs-2024-vs-x-plane-12/|MSFS 2024 vs X-Plane 12]] and [[link:/flight/dcs-world-system-requirements/|DCS World requirements]], then confirm the live official page.</p>
<h2>5. Choose a display from official wording</h2>
<p>Official multi-monitor, PC VR and PS VR2 notes are on [[link:/flight/monitors-vs-vr-vs-triple-screens/|monitors, VR and triple screens]]. This page does not invent a viewing distance or a screen spacing. A screen you already own is enough to start if the computer or console meets the official simulator requirements.</p>
<h2>6. What you can leave until later</h2>
<p>A second throttle, a dedicated cockpit, or VR can wait until the desk or floor and the computer are known. If you later want a dedicated frame, the official NLR-S018 article lists 153 cm long, 99 cm wide and 122 cm high, a supported user height of 120 to 210 cm, and a packed box of 100 x 54 x 48 cm. That product size does not include a monitor stand. Compare the desk path with that frame on [[link:/flight/desk-setup-vs-cockpit/|desk setup vs cockpit]]. Dated official store prices stay on [[link:/flight/budget-tiers/|budget tiers]], in the currency each store published.</p>
<p>If you want someone to look at a room plan, use the [[link:/contact/|contact page]]. That page links to the existing Jobber request form.</p>
""" + SRC_FLIGHT_BEGINNERS,
)


FLIGHT_DESK = dict(
    path="/flight/desk-setup-vs-cockpit/",
    direct_answer=(
        "Should you start a home flight simulator at a desk or in a dedicated cockpit?",
        "A desk layout uses the official size of each control and does not have one published minimum desk size. The official Logitech UK yoke page lists mounting clamps for the top of a desk or the front edge. A dedicated frame has a published floor size: the official Next Level Racing NLR-S018 article lists 153 cm long, 99 cm wide and 122 cm high, 49.5 kg, and a supported user height of 120 to 210 cm. That product size does not include a monitor stand. We have not tested either layout.",
    ),
    title="Flight sim desk setup vs cockpit (UK)",
    short="Desk vs cockpit",
    crumbs=FLIGHT,
    type="article",
    description="Desk flight controls and a dedicated cockpit compared with official Logitech, Honeycomb and Next Level Racing NLR-S018 sizes. No invented desk minimum.",
    faq=[
        (
            "Is there an official minimum desk size?",
            "No. The maker pages cited here publish the size of each control, not a required desk. Compare a desk you have measured on the [[link:/flight/room-fit-checker/|room fit checker]].",
        ),
        (
            "What official floor size does the dedicated cockpit use?",
            "The official NLR-S018 article lists 153 cm long, 99 cm wide and 122 cm high. The packed box is 100 x 54 x 48 cm. We do not publish a standard UK door width.",
        ),
        (
            "Does the cockpit size include a monitor stand?",
            "No. The official product size is the cockpit. A separate monitor stand is not included in that figure.",
        ),
    ],
    related=[
        ("/flight/room-and-desk-setup/", "Room and desk setup", "Official control sizes for a desk plan."),
        ("/flight/cockpit-rig-footprint/", "Cockpit-rig footprint", "Official NLR-S018 floor size and packed box."),
        ("/flight/flight-simulator-for-beginners/", "Flight for beginners", "The first planning order."),
        ("/racing/desk-setup-vs-cockpit/", "Racing desk vs cockpit", "The same question for a sim racing rig."),
    ],
    body="""<p class="lede">The choice is between controls on a desk you already have and a dedicated flight frame with its own seat. The figures below are official maker sizes, re-read on 29 Dec 2026. They are not a ranking, and we have not fitted either layout.</p>
<h2>Two layouts</h2>
<div class="cards two">
<div class="card"><h3>Desk, with clamps</h3>
<p><strong>What the official pages publish.</strong> Official Logitech UK yoke page: the yoke and throttle quadrant have mounting clamps, for the top of a desk or the front edge. Official UK yoke size: 31 cm wide and 46.4 cm long. Official support size: 464 mm wide and 310 mm deep. Official Honeycomb Alpha size: 273 mm wide and 410 mm deep. Official Honeycomb Charlie pedals: 498 mm wide, 457 mm deep and 210 mm high.</p>
<p><strong>What they do not publish.</strong> No minimum desk width or depth. The Logitech UK and support pages disagree on which yoke edge is the width, so compare both plan edges.</p>
</div>
<div class="card"><h3>Dedicated cockpit</h3>
<p><strong>What the official pages publish.</strong> Official Next Level Racing NLR-S018 article: 153 cm long, 99 cm wide and 122 cm high, product weight 49.5 kg, supported user height 120 to 210 cm, supported maximum weight 150 kg, packed box 100 x 54 x 48 cm. The same article says the cockpit frees users from a typical desk setup.</p>
<p><strong>What they do not publish.</strong> The product size does not include a monitor stand. We do not publish a standard UK door width, so measure the doorway you have against the packed box.</p>
</div>
</div>
<h2>When the desk path is the one to measure first</h2>
<p>A desk layout keeps the room available for other use, because the official Logitech page describes clamps rather than a permanent frame. Measure the desktop, the clamp edge, and the floor under the desk if you add Charlie pedals. The longer desk notes are on [[link:/flight/room-and-desk-setup/|room and desk setup]].</p>
<h2>When the dedicated frame is the one to measure first</h2>
<p>A dedicated frame needs the official floor size plus space to get in and out. The official supported user height is 120 to 210 cm. Check that range against the person who will use the seat. The longer footprint notes are on [[link:/flight/cockpit-rig-footprint/|cockpit-rig footprint]]. Compare a floor you have measured on the [[link:/flight/room-fit-checker/|room fit checker]].</p>
<p>The beginner order, including controls and official simulator requirements, is on [[link:/flight/flight-simulator-for-beginners/|flight simulator for beginners]].</p>
""" + SRC_FLIGHT_DESK,
)


def apply_overnight8(pages):
    """Link the beginner guide and the desk-versus-cockpit page."""
    by = {p["path"]: p for p in pages}

    sitemap = by.get("/sitemap/")
    if sitemap:
        sitemap["description"] = (
            "An HTML sitemap of every [[SITE_NAME]] page, grouped into home golf, comparisons, sim racing, flight sim and about, for this UK site."
        )

    flight = by.get("/flight/")
    if flight and "/flight/flight-simulator-for-beginners/" not in (flight.get("body") or ""):
        needle = '<a class="card tile" href="[[BP]]/flight/beginner-setup-checklist/">'
        insert = (
            '<a class="card tile" href="[[BP]]/flight/flight-simulator-for-beginners/"><div><h3>Flight simulator for beginners</h3>'
            "<p>Measure the desk or floor, choose controls, then check official simulator requirements.</p>"
            '</div><span class="tile-cta">Start as a beginner &rarr;</span></a>\n'
            '<a class="card tile" href="[[BP]]/flight/desk-setup-vs-cockpit/"><div><h3>Desk setup vs cockpit</h3>'
            "<p>Official desk-control sizes beside the NLR-S018 footprint.</p>"
            '</div><span class="tile-cta">Compare layouts &rarr;</span></a>\n'
        )
        if needle in flight["body"]:
            flight["body"] = flight["body"].replace(needle, insert + needle, 1)
        related = list(flight.get("related") or [])
        if not any(item[0] == "/flight/flight-simulator-for-beginners/" for item in related):
            related.append(("/flight/flight-simulator-for-beginners/", "Flight for beginners", "The first planning order."))
            flight["related"] = related

    start = by.get("/flight/start-here/")
    if start and "/flight/flight-simulator-for-beginners/" not in (start.get("body") or ""):
        needle = "<li>[[link:/flight/faq/|Flight sim FAQ]]"
        extra = (
            "<li>[[link:/flight/flight-simulator-for-beginners/|Flight simulator for beginners]] — What to measure and check before buying.</li>\n"
            "<li>[[link:/flight/desk-setup-vs-cockpit/|Desk setup vs cockpit]] — Official desk-control sizes beside the NLR-S018 footprint.</li>\n"
            + needle
        )
        if needle in start["body"]:
            start["body"] = start["body"].replace(needle, extra, 1)

    faq = by.get("/flight/faq/")
    if faq and "/flight/flight-simulator-for-beginners/" not in (faq.get("body") or ""):
        faq["body"] = faq["body"].replace(
            "<li>[[link:/flight/start-here/|Start here]] and the [[link:/flight/beginner-setup-checklist/|beginner set-up checklist]].</li>",
            "<li>[[link:/flight/start-here/|Start here]], [[link:/flight/flight-simulator-for-beginners/|flight simulator for beginners]] and the [[link:/flight/beginner-setup-checklist/|beginner set-up checklist]].</li>",
            1,
        )
        faq["body"] = faq["body"].replace(
            "<li>[[link:/flight/room-and-desk-setup/|Room and desk setup]], the [[link:/flight/room-fit-checker/|room fit checker]] and the [[link:/flight/cockpit-rig-footprint/|cockpit-rig footprint]].</li>",
            "<li>[[link:/flight/room-and-desk-setup/|Room and desk setup]], [[link:/flight/desk-setup-vs-cockpit/|desk setup vs cockpit]], the [[link:/flight/room-fit-checker/|room fit checker]] and the [[link:/flight/cockpit-rig-footprint/|cockpit-rig footprint]].</li>",
            1,
        )

    checklist = by.get("/flight/beginner-setup-checklist/")
    if checklist and "/flight/desk-setup-vs-cockpit/" not in (checklist.get("body") or ""):
        checklist["body"] += (
            "<p>Compare a desk layout with a dedicated frame on "
            "[[link:/flight/desk-setup-vs-cockpit/|desk setup vs cockpit]]. "
            "The longer beginner path is on "
            "[[link:/flight/flight-simulator-for-beginners/|flight simulator for beginners]].</p>"
        )

    desk = by.get("/flight/room-and-desk-setup/")
    if desk and "/flight/desk-setup-vs-cockpit/" not in (desk.get("body") or ""):
        desk["body"] += (
            "<p>The desk path and the dedicated frame are compared on "
            "[[link:/flight/desk-setup-vs-cockpit/|desk setup vs cockpit]].</p>"
        )

    cockpit = by.get("/flight/cockpit-rig-footprint/")
    if cockpit and "/flight/desk-setup-vs-cockpit/" not in (cockpit.get("body") or ""):
        cockpit["body"] += (
            "<p>The dedicated frame and the desk path are compared on "
            "[[link:/flight/desk-setup-vs-cockpit/|desk setup vs cockpit]].</p>"
        )


OVERNIGHT8_PAGES = [FLIGHT_BEGINNERS, FLIGHT_DESK]
