# Overnight pass, 29 Dec 2026: flight glossary, after a quality review of
# the checklist and FAQ pages already on this branch.
# Golf and racing already have glossaries. The glossary hub named only those two.
# Definitions use official wording re-read on 29 Dec 2026.
# No invented sizes, prices, tests or reviews.

FLIGHT = [("Flight sim", "/flight/")]

SRC_FLIGHT_GLOSSARY = """<h2>Sources</h2><ul class="sources">
<li>Logitech G UK Flight Yoke System page, re-read 29 Dec 2026: https://www.logitechg.com/en-gb/shop/p/flight-simulator-yoke-system</li>
<li>Logitech Flight Yoke System technical specifications, re-read 29 Dec 2026: https://support.logi.com/hc/en-gb/articles/360023462873-Flight-Yoke-System-Technical-Specifications</li>
<li>Honeycomb Alpha Flight Controls, re-read 29 Dec 2026: https://flyhoneycomb.com/products/alpha-flight-controls</li>
<li>Honeycomb Charlie Rudder Pedals, re-read 29 Dec 2026: https://flyhoneycomb.com/products/charlie-rudder-pedals</li>
<li>Thrustmaster TCA Sidestick Airbus Edition, re-read 29 Dec 2026: https://www.thrustmaster.com/en-us/products/tca-sidestick-airbus-edition/</li>
<li>Next Level Racing Flight Simulator (NLR-S018) support article, re-read 29 Dec 2026: https://support.nextlevelracing.com/hc/en-us/articles/13705178363407-Next-Level-Racing-Flight-Simulator-NLR-S018</li>
<li>Microsoft Flight Simulator 2024 FAQ, re-read 29 Dec 2026: https://flightsimulator.zendesk.com/hc/en-us/articles/12702272798364-Microsoft-Flight-Simulator-2024-FAQ</li>
<li>X-Plane 12 system requirements, re-read 29 Dec 2026: https://www.x-plane.com/kb/x-plane-12-system-requirements/</li>
<li>Official DCS World 2.9 download page, re-read 29 Dec 2026: https://www.digitalcombatsimulator.com/en/downloads/world/stable/</li>
<li>Microsoft Flight Simulator 2024 Releases Sim Update 5, dated 30 April 2026: https://www.flightsimulator.com/microsoft-flight-simulator-2024-releases-sim-update-5/</li>
</ul>"""


FLIGHT_GLOSSARY = dict(
    path="/flight/glossary/",
    direct_answer=(
        "What do home flight simulator terms such as yoke, sidestick and HOTAS mean?",
        "A yoke is a control wheel. The official Logitech UK Flight Yoke System is a yoke and a throttle quadrant. A sidestick is a short stick; the official Thrustmaster TCA Sidestick Airbus Edition uses stick rotation for a lockable twist rudder. HOTAS, on this site, means a stick and a throttle that mount as separate controls. These are definitions from official maker and simulator pages, not results from our tests.",
    ),
    title="Home flight simulator glossary (UK)",
    short="Flight glossary",
    crumbs=FLIGHT,
    type="article",
    description="Plain-English flight simulator terms: yoke, sidestick, HOTAS, twist rudder, rudder pedals and official simulator names, from maker pages.",
    faq=[
        (
            "What is the difference between a yoke and a sidestick?",
            "A yoke is a control wheel. A sidestick is a short stick. Official examples are on [[link:/flight/yokes-vs-sticks-vs-hotas/|yokes, sticks and HOTAS]].",
        ),
        (
            "What does twist rudder mean?",
            "On the official Thrustmaster TCA Sidestick Airbus Edition page, the rudder is used by rotating the sidestick handle, and that rudder function includes a locking system.",
        ),
        (
            "Does this glossary rank the controls?",
            "No. It defines the words used on the flight guides. It is not a test and not a buying rank.",
        ),
    ],
    related=[
        ("/flight/yokes-vs-sticks-vs-hotas/", "Yokes, sticks and HOTAS", "Official examples of the three control layouts."),
        ("/flight/faq/", "Flight sim FAQ", "Short answers that use these terms."),
        ("/glossary/", "Glossary hub", "Golf, racing and flight term lists."),
        ("/flight/start-here/", "Flight: start here", "The reading order for the flight guides."),
    ],
    body="""<p class="lede">Flight listings use a short set of control and simulator words. The definitions below follow official maker and simulator pages re-read on 29 Dec 2026. They are not test results, and they are not a buying rank.</p>
<div class="tbl"><table>
<thead><tr><th scope="col">Term</th><th scope="col">What it means on this site</th></tr></thead>
<tbody>
<tr><td>Yoke</td><td>A control wheel. The official Logitech UK Flight Yoke System is a yoke and a throttle quadrant. The official Honeycomb Alpha is a yoke with a switch panel.</td></tr>
<tr><td>Throttle quadrant</td><td>A separate throttle unit. The official Logitech UK Flight Yoke System includes one. The official UK page lists that included quadrant at 9 cm high, 17.5 cm wide and 17.5 cm long.</td></tr>
<tr><td>Sidestick</td><td>A short stick. The official Thrustmaster TCA Sidestick Airbus Edition page describes a stick inspired by the Airbus sidestick, with a throttle in the base and a lockable twist rudder.</td></tr>
<tr><td>HOTAS</td><td>A stick and a throttle that mount as separate controls. The official Next Level Racing NLR-S018 article lists a HOTAS plate separately from the yoke plate and the throttle plate.</td></tr>
<tr><td>Twist rudder</td><td>Rudder input by rotating a stick handle. The official TCA Sidestick page describes a lockable twist rudder.</td></tr>
<tr><td>Rudder pedals</td><td>Floor pedals for rudder and, on the official Honeycomb Charlie page, independent left and right toe brakes. Official Charlie size is 498 mm wide, 457 mm deep and 210 mm high.</td></tr>
<tr><td>Desk clamp</td><td>A mount that holds a control on a desk. The official Logitech UK yoke page says the yoke and the throttle quadrant both have mounting clamps.</td></tr>
<tr><td>NLR-S018</td><td>The Next Level Racing Flight Simulator cockpit. The official support article lists 153 cm long, 99 cm wide and 122 cm high, and a supported user height of 120 to 210 cm.</td></tr>
<tr><td>Microsoft Flight Simulator 2024</td><td>The official FAQ lists the launch platforms as Windows PC, Xbox Series X|S and Xbox Cloud Gaming. The same FAQ does not list macOS.</td></tr>
<tr><td>X-Plane 12</td><td>Official requirements list Windows 10 or 11 64-bit, macOS 12.00 (Monterey) or newer, and Linux, with Ubuntu 24.04 named as the recommended LTS.</td></tr>
<tr><td>DCS World 2.9</td><td>The official download page describes a free-to-play download and publishes its own minimum, recommended and VR system tables.</td></tr>
<tr><td>PS VR2</td><td>Official Sim Update 5 wording, dated 30 April 2026, says PS VR2 arrived as a free update for all PS5 owners of Microsoft Flight Simulator 2024.</td></tr>
</tbody>
</table></div>
<p>Longer notes are on [[link:/flight/yokes-vs-sticks-vs-hotas/|yokes, sticks and HOTAS]], [[link:/flight/rudder-pedals/|rudder pedals]] and [[link:/flight/msfs-2024-vs-x-plane-12/|MSFS 2024 vs X-Plane 12]]. Short answers are on the [[link:/flight/faq/|flight FAQ]].</p>
""" + SRC_FLIGHT_GLOSSARY,
)


def apply_overnight7(pages):
    """Link the flight glossary from the glossary hub and flight pages."""
    by = {p["path"]: p for p in pages}

    hub = by.get("/glossary/")
    if hub and "/flight/glossary/" not in (hub.get("body") or ""):
        hub["title"] = "Glossary: golf, sim racing and flight (UK)"
        hub["description"] = (
            "Official golf, sim racing and flight glossaries: smash factor, load cell, yoke, sidestick and HOTAS, from maker pages."
        )
        hub["direct_answer"] = (
            hub["direct_answer"][0],
            "Golf launch monitor terms such as smash factor, carry and spin axis are on the golf glossary. Sim racing terms such as direct drive, load cell and newton-metres are on the sim racing glossary. Flight terms such as yoke, sidestick, HOTAS and twist rudder are on the flight glossary. None of these pages is a test or a ranking.",
        )
        hub["body"] = hub["body"].replace(
            "Two glossaries collect the technical words used on this site.",
            "Three glossaries collect the technical words used on this site.",
            1,
        )
        hub["body"] = hub["body"].replace(
            '<div class="cards two">',
            '<div class="cards three">',
            1,
        )
        hub["body"] = hub["body"].replace(
            '<a class="card tile" href="[[BP]]/racing/sim-racing-glossary/"><div><h3>Sim racing glossary</h3><p>Direct drive, belt drive, load cell, newton-metres, VESA and other listing terms from official pages.</p></div><span class="tile-cta">Open racing terms &rarr;</span></a>',
            '<a class="card tile" href="[[BP]]/racing/sim-racing-glossary/"><div><h3>Sim racing glossary</h3><p>Direct drive, belt drive, load cell, newton-metres, VESA and other listing terms from official pages.</p></div><span class="tile-cta">Open racing terms &rarr;</span></a>\n'
            '<a class="card tile" href="[[BP]]/flight/glossary/"><div><h3>Flight simulator glossary</h3><p>Yoke, sidestick, HOTAS, twist rudder and official simulator names from maker pages.</p></div><span class="tile-cta">Open flight terms &rarr;</span></a>',
            1,
        )
        hub["body"] = hub["body"].replace(
            "<li>Short answers are on the [[link:/faq/|FAQ hub]], including the [[link:/flight/faq/|flight FAQ]].</li>",
            "<li>Flight control words are on the [[link:/flight/glossary/|flight glossary]].</li>\n"
            "<li>Short answers are on the [[link:/faq/|FAQ hub]], including the [[link:/flight/faq/|flight FAQ]].</li>",
            1,
        )
        related = list(hub.get("related") or [])
        if not any(item[0] == "/flight/glossary/" for item in related):
            related.insert(2, ("/flight/glossary/", "Flight simulator glossary", "Yoke, sidestick, HOTAS and twist rudder."))
            hub["related"] = related
        faq = list(hub.get("faq") or [])
        if not any(q == "Where is a yoke defined?" for q, _ in faq):
            faq.append(("Where is a yoke defined?", "On the flight glossary. The official Logitech UK Flight Yoke System is a yoke and a throttle quadrant."))
            hub["faq"] = faq

    flight = by.get("/flight/")
    if flight and "/flight/glossary/" not in (flight.get("body") or ""):
        needle = '<a class="card tile" href="[[BP]]/flight/faq/">'
        insert = (
            '<a class="card tile" href="[[BP]]/flight/glossary/"><div><h3>Flight glossary</h3>'
            "<p>Yoke, sidestick, HOTAS, twist rudder and official simulator names.</p>"
            '</div><span class="tile-cta">Open flight terms &rarr;</span></a>\n'
        )
        if needle in flight["body"]:
            flight["body"] = flight["body"].replace(needle, insert + needle, 1)
        related = list(flight.get("related") or [])
        if not any(item[0] == "/flight/glossary/" for item in related):
            related.append(("/flight/glossary/", "Flight glossary", "Yoke, sidestick, HOTAS and twist rudder."))
            flight["related"] = related

    start = by.get("/flight/start-here/")
    if start and "/flight/glossary/" not in (start.get("body") or ""):
        needle = "<li>[[link:/flight/faq/|Flight sim FAQ]]"
        extra = (
            "<li>[[link:/flight/glossary/|Flight glossary]] — Yoke, sidestick, HOTAS, twist rudder and official simulator names.</li>\n"
            + needle
        )
        if needle in start["body"]:
            start["body"] = start["body"].replace(needle, extra, 1)

    faq = by.get("/flight/faq/")
    if faq and "/flight/glossary/" not in (faq.get("body") or ""):
        faq["body"] = faq["body"].replace(
            "<li>[[link:/flight/yokes-vs-sticks-vs-hotas/|Yokes, sticks and HOTAS]],",
            "<li>[[link:/flight/glossary/|Flight glossary]], [[link:/flight/yokes-vs-sticks-vs-hotas/|yokes, sticks and HOTAS]],",
            1,
        )


OVERNIGHT7_PAGES = [FLIGHT_GLOSSARY]
