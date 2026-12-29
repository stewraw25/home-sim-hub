# Overnight pass, 29 Dec 2026: flight simulator FAQ.
# Golf and racing already have FAQ pages. Flight questions were scattered,
# and the FAQ hub sent flight readers to the start-here list.
# Answers use official figures already cited on this site.
# No invented desk size, prices, tests or reviews.

FLIGHT = [("Flight sim", "/flight/")]

SRC_FLIGHT_FAQ = """<h2>Sources</h2><ul class="sources">
<li>Logitech G UK Flight Yoke System page, re-read 28 Dec 2026: https://www.logitechg.com/en-gb/shop/p/flight-simulator-yoke-system</li>
<li>Logitech Flight Yoke System technical specifications, re-read 28 Dec 2026: https://support.logi.com/hc/en-gb/articles/360023462873-Flight-Yoke-System-Technical-Specifications</li>
<li>Honeycomb Alpha Flight Controls: https://flyhoneycomb.com/products/alpha-flight-controls</li>
<li>Honeycomb Charlie Rudder Pedals: https://flyhoneycomb.com/products/charlie-rudder-pedals</li>
<li>Thrustmaster TCA Sidestick Airbus Edition: https://www.thrustmaster.com/en-us/products/tca-sidestick-airbus-edition/</li>
<li>Next Level Racing Flight Simulator (NLR-S018) support article: https://support.nextlevelracing.com/hc/en-us/articles/13705178363407-Next-Level-Racing-Flight-Simulator-NLR-S018</li>
<li>Microsoft Flight Simulator 2024 FAQ, official PC table, still shown 30 Nov 2026: https://flightsimulator.zendesk.com/hc/en-us/articles/12702272798364-Microsoft-Flight-Simulator-2024-FAQ</li>
<li>Official DCS World 2.9 download page, fetched 30 Nov 2026: https://www.digitalcombatsimulator.com/en/downloads/world/stable/</li>
</ul>"""


FLIGHT_FAQ = dict(
    path="/flight/faq/",
    direct_answer=(
        "What should you check before buying a UK home flight simulator?",
        "Measure the desk or the floor first, then choose a yoke, a sidestick or a separate stick and throttle, then decide whether you need rudder pedals. After that, read the official Microsoft Flight Simulator 2024, X-Plane 12 or DCS World requirements for the computer or console you already have. The questions below summarise the flight guides on this site. We have not tested the hardware or the simulators.",
    ),
    title="Home flight simulator FAQ (UK)",
    short="Flight FAQ",
    crumbs=FLIGHT,
    type="article",
    description="Answers to common UK home flight simulator questions: desk space, yokes and sticks, rudder pedals, official simulator requirements and dated store prices.",
    faq=[
        (
            "How much desk space does a home flight simulator need?",
            "We do not publish a minimum desk size. Makers publish the size of each control. The official Logitech UK Flight Yoke System page lists the yoke at 31 cm wide and 46.4 cm long. The official Logitech support specifications list 464 mm wide and 310 mm deep. Those official labels disagree, so compare both plan edges on the room fit checker. The official Honeycomb Alpha size is 273 mm wide and 410 mm deep, not including the mounting plate or clamp.",
        ),
        (
            "What is the difference between a yoke, a sidestick and HOTAS?",
            "A yoke is a control wheel that moves for pitch and roll. A sidestick is a short stick. HOTAS is a separate stick plus a separate throttle. Official examples and sizes are on the yokes, sticks and HOTAS page. We have not ranked the types.",
        ),
        (
            "Do you need dedicated rudder pedals?",
            "Only if you want a floor rudder unit, or if the controls you chose need one. The official Thrustmaster TCA Sidestick Airbus Edition page describes a lockable twist rudder. Official Honeycomb Charlie pedals are 498 mm wide, 457 mm deep and 210 mm high, and need floor under the desk.",
        ),
        (
            "How much floor space does a dedicated flight cockpit use?",
            "The official Next Level Racing NLR-S018 article lists 153 cm long, 99 cm wide and 122 cm high, a supported user height of 120 to 210 cm, and a packed box of 100 x 54 x 48 cm. That product size does not include a monitor stand. We do not publish a standard UK door width.",
        ),
        (
            "Does Microsoft Flight Simulator 2024 run on a Mac?",
            "The official FAQ and Xbox UK store pages we read list Windows, Xbox Series X|S and cloud play. They do not list macOS. X-Plane 12 official requirements do include macOS 12 or newer.",
        ),
        (
            "What official computer figures should you read first?",
            "Microsoft Flight Simulator 2024 official FAQ requirements, still shown on 30 Nov 2026, start at Windows 10 with DirectX 12, 16 GB RAM and 50 GB storage. X-Plane 12 official requirements start at 8 GB RAM, 25 GB disk space, and Windows, macOS or Linux. DCS World 2.9 official minimum figures are a separate table. Compare them on the simulator pages, then confirm the live official page.",
        ),
        (
            "Is there an official Microsoft Flight Simulator 2024 VR hardware table?",
            "We have not found a separate official 2024 VR hardware table. Official PC wording says the PC version supports many leading virtual reality headsets, and that VR settings are a PC-only category. Official Sim Update 5 wording, dated 30 April 2026, says PS VR2 arrived as a free update for PS5 owners of Microsoft Flight Simulator 2024. We do not invent a headset list or a VR-only computer figure.",
        ),
        (
            "Are official dollar prices converted to sterling?",
            "No. Official Honeycomb and X-Plane 12 prices stay in US dollars as published. Official Logitech UK and Xbox UK store prices stay in sterling. Dated figures are on the budget tiers page and the simulator comparison. Confirm the live store before you buy.",
        ),
        (
            "Do you sell flight controls on this site?",
            "No. This section cites official maker and store pages. Dated Amazon UK snapshots for selected controls were recorded on 30 Nov 2026, only where a public listing returned a featured price.",
        ),
        (
            "In what order should you plan a home flight simulator?",
            "Measure the desk or the floor, then choose controls, then decide on rudder pedals, then check the official simulator requirements. The tick-list version is the flight beginner set-up checklist.",
        ),
    ],
    related=[
        ("/flight/start-here/", "Flight: start here", "Every flight guide in a reading order."),
        ("/flight/beginner-setup-checklist/", "Beginner set-up checklist", "The first flight-sim order as a tick list."),
        ("/flight/room-fit-checker/", "Room fit checker", "Official sizes against a measured desk or floor."),
        ("/flight/msfs-2024-vs-x-plane-12/", "MSFS 2024 vs X-Plane 12", "Official requirements and dated store prices."),
        ("/faq/", "All FAQs", "Golf, racing and flight questions in one place."),
    ],
    body="""<p class="lede">These answers are short versions of the flight guides on this site. Official sizes were re-read on 28 Dec 2026 where the room-fit pages say so. Official simulator requirements and store prices were recorded on 30 Nov 2026. We have not tested the products.</p>
<ul>
<li>[[link:/flight/start-here/|Start here]] and the [[link:/flight/beginner-setup-checklist/|beginner set-up checklist]].</li>
<li>[[link:/flight/room-and-desk-setup/|Room and desk setup]], the [[link:/flight/room-fit-checker/|room fit checker]] and the [[link:/flight/cockpit-rig-footprint/|cockpit-rig footprint]].</li>
<li>[[link:/flight/yokes-vs-sticks-vs-hotas/|Yokes, sticks and HOTAS]], [[link:/flight/throttle-quadrants/|throttle quadrants]] and [[link:/flight/rudder-pedals/|rudder pedals]].</li>
<li>[[link:/flight/msfs-2024-vs-x-plane-12/|MSFS 2024 vs X-Plane 12]], [[link:/flight/msfs-2024-vr/|MSFS 2024 with VR]] and [[link:/flight/dcs-world-system-requirements/|DCS World requirements]].</li>
<li>[[link:/flight/monitors-vs-vr-vs-triple-screens/|Monitors, VR and triple screens]] and [[link:/flight/budget-tiers/|budget tiers]].</li>
</ul>
<p>A list of every flight page is on the [[link:/sitemap/|HTML sitemap]].</p>
""" + SRC_FLIGHT_FAQ,
)


def apply_overnight6(pages):
    """Link the flight FAQ from the FAQ hub, flight hub and related pages."""
    by = {p["path"]: p for p in pages}

    faq_hub = by.get("/faq/")
    if faq_hub and "/flight/faq/" not in (faq_hub.get("body") or ""):
        faq_hub["body"] = faq_hub["body"].replace(
            '<a class="card tile" href="[[BP]]/flight/start-here/"><div><h3>Flight sim: start here</h3><p>A reading order from desk or floor space to controls and official simulator requirements.</p></div><span class="tile-cta">Start with flight &rarr;</span></a>',
            '<a class="card tile" href="[[BP]]/flight/faq/"><div><h3>Flight sim FAQ</h3><p>Desk space, yokes and sticks, rudder pedals, and official simulator requirements.</p></div><span class="tile-cta">Read flight questions &rarr;</span></a>',
            1,
        )
        faq = []
        for q, a in faq_hub.get("faq") or []:
            if q == "Where are the flight questions?":
                a = "On the [[link:/flight/faq/|flight FAQ]], covering desk space, controls, rudder pedals and official simulator requirements."
            faq.append((q, a))
        faq_hub["faq"] = faq
        related = []
        for item in faq_hub.get("related") or []:
            if item[0] == "/flight/start-here/":
                related.append(("/flight/faq/", "Flight FAQ", "Desk space, controls and official simulator requirements."))
            else:
                related.append(item)
        faq_hub["related"] = related
        direct = faq_hub.get("direct_answer")
        if direct and "home flight sim: start here" in direct[1]:
            faq_hub["direct_answer"] = (
                direct[0],
                direct[1].replace(
                    "Flight questions start on home flight sim: start here, which links the official desk, control and simulator pages.",
                    "Flight questions, including desk space, controls, rudder pedals and official simulator requirements, are on the flight FAQ.",
                ),
            )

    hub = by.get("/flight/")
    if hub and "/flight/faq/" not in (hub.get("body") or ""):
        needle = '<a class="card tile" href="[[BP]]/flight/beginner-setup-checklist/">'
        insert = (
            '<a class="card tile" href="[[BP]]/flight/faq/"><div><h3>Flight sim FAQ</h3>'
            "<p>Short answers on desk space, controls, pedals and official simulator requirements.</p>"
            '</div><span class="tile-cta">Read flight questions &rarr;</span></a>\n'
        )
        if needle in hub["body"]:
            hub["body"] = hub["body"].replace(needle, insert + needle, 1)
        related = list(hub.get("related") or [])
        if related and not any(item[0] == "/flight/faq/" for item in related):
            related[-1] = ("/flight/faq/", "Flight sim FAQ", "Short answers linked to the full flight guides.")
            hub["related"] = related

    start = by.get("/flight/start-here/")
    if start and "/flight/faq/" not in (start.get("body") or ""):
        needle = "<li>[[link:/flight/beginner-setup-checklist/|Beginner set-up checklist]]"
        extra = (
            "<li>[[link:/flight/faq/|Flight sim FAQ]] — Short answers on desk space, controls and official simulator requirements.</li>\n"
            + needle
        )
        if needle in start["body"]:
            start["body"] = start["body"].replace(needle, extra, 1)

    glossary = by.get("/glossary/")
    if glossary and "/flight/faq/" not in (glossary.get("body") or ""):
        glossary["body"] = glossary["body"].replace(
            "<li>Short answers are on the [[link:/faq/|FAQ hub]].</li>",
            "<li>Short answers are on the [[link:/faq/|FAQ hub]], including the [[link:/flight/faq/|flight FAQ]].</li>",
            1,
        )

    checklist = by.get("/flight/beginner-setup-checklist/")
    if checklist and "/flight/faq/" not in (checklist.get("body") or ""):
        checklist["body"] += (
            "<p>Short answers to the same questions are on the "
            "[[link:/flight/faq/|flight sim FAQ]].</p>"
        )


OVERNIGHT6_PAGES = [FLIGHT_FAQ]
