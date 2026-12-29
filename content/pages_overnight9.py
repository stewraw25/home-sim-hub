# Overnight pass, 29 Dec 2026: quality fixes, then two beginner guides.
# Shared-room pages and golf garage damp/cold pages already exist.
# Racing had no shed or garden-room guide. Golf had no between-session
# winter storage guide. Official notes re-read 29 Dec 2026.
# No invented humidity, insulation thickness, shed size, prices, tests or reviews.

RACING = [("Sim racing", "/racing/")]
GOLF = [("Home golf", "/golf/")]

PLATE_PHRASES = (
    ", not including the mounting plate or metal clamp",
    ", not including the mounting plate or clamp",
    " not including the mounting plate or metal clamp",
    " not including the mounting plate or clamp",
    ", excluding the mounting plate and metal clamp",
    ", excluding plate and clamp",
    " excluding the mounting plate and metal clamp",
    " excluding plate and clamp",
)

PEDAL_BOX = (
    "the official UK PRO Racing Wheel page, re-read 29 Dec 2026, lists the box as "
    "the PRO wheel rim, PRO wheel base, table clamp, USB cable, power supply and "
    "user documentation. Pedals are not in that list"
)

PEDAL_REPLACEMENTS = (
    ("Official pages state pedals are sold separately", "The official UK box list, re-read 29 Dec 2026, does not include pedals"),
    ("Official Logitech G pages say pedals are sold separately", "The official UK box list, re-read 29 Dec 2026, does not include pedals"),
    ("official Logitech G pages say pedals are sold separately", "the official UK box list, re-read 29 Dec 2026, does not include pedals"),
    ("Official Logitech pages say pedals are sold separately", "The official UK box list, re-read 29 Dec 2026, does not include pedals"),
    ("Official pages say 11 Nm and that pedals are sold separately", "Official pages say 11 Nm, and the official UK box list, re-read 29 Dec 2026, does not include pedals"),
    ("Official pages say pedals are sold separately", "The official UK box list, re-read 29 Dec 2026, does not include pedals"),
    ("official pages say pedals are sold separately", "the official UK box list, re-read 29 Dec 2026, does not include pedals"),
    ("official pages saying pedals are sold separately", "the official UK box list, re-read 29 Dec 2026, not including pedals"),
    ("Pedals are sold separately on official Logitech G pages.", "The official UK box list, re-read 29 Dec 2026, does not include pedals."),
    ("Base and racing wheel kit; official pages say pedals are sold separately", "Base and racing wheel kit; the official UK box list, re-read 29 Dec 2026, does not include pedals"),
    ("Base and wheel kit, pedals sold separately", "Base and wheel kit; pedals are not in the official UK box list"),
    ("Official: 11 Nm; pedals sold separately", "Official: 11 Nm; pedals are not in the official UK box list"),
    ("Official 11 Nm; pedals sold separately", "Official 11 Nm; pedals are not in the official UK box list"),
    ("11 Nm (Logitech); pedals sold separately", "11 Nm (Logitech); pedals are not in the official UK box list"),
    ("base and wheel kit (pedals sold separately)", "base and wheel kit (pedals are not in the official UK box list)"),
    ("with pedals sold separately", "and pedals are not in the official UK box list re-read 29 Dec 2026"),
)


def _walk(value, fn):
    if isinstance(value, str):
        return fn(value)
    if isinstance(value, list):
        return [_walk(item, fn) for item in value]
    if isinstance(value, tuple):
        return tuple(_walk(item, fn) for item in value)
    if isinstance(value, dict):
        return {key: _walk(item, fn) for key, item in value.items()}
    return value


def _clean_claim(text):
    for phrase in PLATE_PHRASES:
        text = text.replace(phrase, "")
    for old, new in PEDAL_REPLACEMENTS:
        text = text.replace(old, new)
    return text


SRC_SHED = """<h2>Sources</h2><ul class="sources">
<li>Logitech support, wheelbase ambient range 10°C to 40°C, re-read 29 Dec 2026: https://support.logi.com/hc/en-us/articles/8742449365143-What-happens-if-my-wheelbase-gets-too-hot</li>
<li>Playseat Challenge ActiFit FAQ, already cited on this site: https://www.playseat.com/en-us/pages/faq-challenge-actifit</li>
<li>Next Level Racing F-GT support page, already cited on this site: https://support.nextlevelracing.com/hc/en-us/articles/13018208861199-Next-Level-Racing-F-GT-Cockpit-NLR-S010</li>
<li>Electrical Safety First, garden electrical safety, re-read 29 Dec 2026: https://www.electricalsafetyfirst.org.uk/safety-advice/home-and-people/garden/</li>
<li>Electrical Safety First, extension leads, re-read 29 Dec 2026: https://www.electricalsafetyfirst.org.uk/safety-advice/home-and-people/house-maintenance/extension-leads-cable-reels-and-block-adaptors</li>
<li>Electrical Safety First, portable heaters, re-read 29 Dec 2026: https://www.electricalsafetyfirst.org.uk/safety-advice/products-and-appliances/heating-cooling/portable-heaters/</li>
</ul>"""

SRC_STORE = """<h2>Sources</h2><ul class="sources">
<li>SkyTrak ST MAX user guide, care instructions, re-read 29 Dec 2026: https://resources.skytrakgolf.com/hubfs/ST%20MAX%20USER%20GUIDE.pdf</li>
<li>SimSpace Golf, Impact Screen Care and Use Guide, 6 August 2024: https://simspacegolf.com/blogs/articles/simspace-golf-impact-screen-care-use-guide</li>
<li>Electrical Safety First, garden electrical safety, re-read 29 Dec 2026. Official wording says to store electric tools in a dry, safe place such as a shed or garage, and to check they have not been damaged or affected by water before use: https://www.electricalsafetyfirst.org.uk/safety-advice/home-and-people/garden/</li>
<li>Electrical Safety First, portable heaters, re-read 29 Dec 2026: https://www.electricalsafetyfirst.org.uk/safety-advice/products-and-appliances/heating-cooling/portable-heaters/</li>
</ul>"""


RACING_SHED = dict(
    path="/racing/sim-racing-in-a-shed-or-garden-room/",
    direct_answer=(
        "Can you put a sim racing rig in a UK shed or garden room?",
        "Only if the building is dry enough for the kit, the official footprint fits, and power is safe. Official Logitech wording, re-read 29 Dec 2026, is that a wheelbase should run between 10°C and 40°C ambient. Electrical Safety First says outdoor leads, reels and connectors should be suitable for outdoor use and weather-resistant, and that electric tools should be stored in a dry, safe place. We do not publish a shed size, a humidity figure or an insulation thickness. We have not tested a shed or a garden room.",
    ),
    title="Sim racing in a UK shed or garden room",
    short="Racing in a shed",
    crumbs=RACING,
    type="article",
    description="UK shed and garden-room checks for a sim racing rig: official Logitech 10°C to 40°C range, official footprints, and Electrical Safety First outdoor-lead notes.",
    faq=[
        (
            "Is a shed the same as a garage for a racing rig?",
            "The official footprint and the official Logitech ambient range still apply. A shed or garden room also needs a safe power route. Electrical Safety First says outdoor leads should be suitable for outdoor use. The garage notes are on [[link:/racing/sim-racing-in-a-garage/|sim racing in a garage]].",
        ),
        (
            "Do you publish a humidity or insulation figure?",
            "No. We have not found an official humidity target for the cockpits and wheel bases cited here, and we have not surveyed sheds. We do not invent either figure.",
        ),
        (
            "Where should the wheel and PC go between sessions?",
            "Electrical Safety First says to store electric tools in a dry, safe place and to check they have not been damaged or affected by water before use. If the shed is wet or freezing, take portable electronics back into the house. Read the manual for the model you own.",
        ),
    ],
    related=[
        ("/racing/sim-racing-in-a-garage/", "Sim racing in a garage", "Official temperature notes and cockpit weights."),
        ("/golf/golf-simulator-in-a-cold-garage/", "Cold garage in winter", "Official heater safety and the same Logitech range."),
        ("/golf/golf-simulator-garden-room/", "Golf in a garden room", "The golf version of an outbuilding bay."),
        ("/racing/sim-racing-for-beginners/", "Sim racing for beginners", "Platform, wheel, mount, then the floor."),
    ],
    body="""<p class="lede">A UK shed or garden room can hold a sim racing rig only if the official size fits and the building stays within the official notes for the hardware. Golf already has a garden-room guide. This page is the racing version. We have not surveyed sheds, and we do not invent a standard shed size, a humidity figure or an insulation thickness.</p>
<h2>Measure the building you have</h2>
<p>Use the same official footprints as any other room. The official Playseat Challenge ActiFit size is 136 x 54 x 96 cm and 9 kg. The official Next Level Racing F-GT size is 140 x 60 x 125 cm in GT mode or 170 x 60 x 100 cm in Formula mode, with a 130 kg maximum. Leave space to get in and out, and measure the doorway you actually have. Compare a floor on the [[link:/racing/room-fit-checker/|room fit checker]]. We do not publish a standard UK shed size.</p>
<h2>Cold, damp and storage</h2>
<p>Official Logitech support, re-read 29 Dec 2026, says that provided the wheelbase is run between 10°C and 40°C ambient, the active cooling system will increase in speed to keep components in a safe range. Outside that, or if the base still overheats, the same article describes reduced torque and then a shutdown. That is an ambient-temperature note. It is not a humidity figure.</p>
<p>We have not found a published humidity target for these cockpits or wheel bases, so we do not invent one. If the shed is damp, look for condensation, a wet floor or a musty seat before you leave electronics there. Insulation can change how cold a building feels, but we have not measured sheds and do not publish an insulation thickness or a U-value.</p>
<p>Electrical Safety First garden advice, re-read 29 Dec 2026, says to store electric tools in a dry, safe place such as a shed or garage, and to check they have not been damaged or affected by water before using them. That advice is written for electric tools. We use the same dry-storage check for a wheel base, pedals and a PC, and we still tell you to read the manual for the model you own. If the building is wet or freezing after a session, take portable electronics back into the house.</p>
<h2>Power and winter heat</h2>
<p>Electrical Safety First, re-read 29 Dec 2026, says outdoor extension leads, cable reels and connectors should be suitable for outdoor use, weather-resistant, and rated for the equipment. It also says not to plug one extension lead into another, and that extra sockets should be installed by a registered electrician. A trailing indoor lead is not a standing shed supply. See [[link:/golf/garage-electrics-for-a-golf-simulator/|UK garage electrics]].</p>
<p>If you heat the space, Electrical Safety First portable-heater advice, re-read 29 Dec 2026, says to keep combustible materials at least one metre from the heater, not to plug a heater into an extension lead, and never to leave a heater unattended or use it while asleep. The longer heater notes are on [[link:/golf/golf-simulator-in-a-cold-garage/|a cold garage in winter]].</p>
<p>Garage footprint and temperature notes stay on [[link:/racing/sim-racing-in-a-garage/|sim racing in a garage]]. Golf keep-dry notes for an outbuilding are on [[link:/golf/golf-simulator-garden-room/|golf simulators in a garden room or shed]].</p>
<p>If you want someone to look at a room plan, use the [[link:/contact/|contact page]]. That page links to the existing Jobber request form.</p>
""" + SRC_SHED,
)


GOLF_STORE = dict(
    path="/golf/storing-golf-simulator-kit-in-winter/",
    direct_answer=(
        "Where should you store golf simulator kit in a UK winter?",
        "Keep electronics dry and away from extreme temperatures. Official SkyTrak ST MAX care notes, re-read 29 Dec 2026, say not to allow the unit to get wet and not to expose it to extreme temperatures, because hot or cold conditions may affect performance. Electrical Safety First says to store electric tools in a dry, safe place and to check they have not been affected by water before use. We do not publish a storage temperature or a humidity figure. We have not tested winter storage.",
    ),
    title="Storing golf simulator kit in winter (UK)",
    short="Winter kit storage",
    crumbs=GOLF,
    type="article",
    description="Where to keep a launch monitor, screen and mat between winter sessions, using official SkyTrak care notes and Electrical Safety First dry-storage advice.",
    faq=[
        (
            "Can a launch monitor stay in a cold garage overnight?",
            "Only if that model's official notes allow the conditions in that garage. Official SkyTrak ST MAX care notes say not to expose the unit to extreme temperatures and not to allow it to get wet. They do not publish a storage temperature, so we do not give one. If the garage is wet or freezing, take the monitor back into the house.",
        ),
        (
            "How should a wet impact screen be dried?",
            "SimSpace's official care guide, dated 6 August 2024, says not to air-dry a wet screen, because that can leave water stains, and to dry it with a fan or a hairdryer on a low heat setting. Follow the care notes for the screen you own if they differ.",
        ),
        (
            "Do you publish an insulation thickness for a shed?",
            "No. We have not surveyed sheds or garages, and we do not invent an insulation thickness, a U-value or a humidity target.",
        ),
    ],
    related=[
        ("/golf/damp-garage-golf-simulator/", "Damp UK garages", "Official keep-dry and screen-care notes."),
        ("/golf/golf-simulator-in-a-cold-garage/", "Cold garage in winter", "Official heater safety."),
        ("/golf/golf-simulator-maintenance-checklist/", "Maintenance checklist", "Screen, lens, mat and ball care."),
        ("/golf/winter-golf-practice-at-home/", "Winter practice at home", "Indoor practice when the weather is poor."),
    ],
    body="""<p class="lede">Winter storage is a different job from laying out the bay. This page is about where the launch monitor, screen and mat go between sessions in a garage or shed. Layout, damp and heater safety stay on the existing guides. We have not tested winter storage, and we do not invent a storage temperature, a humidity figure or an insulation thickness.</p>
<h2>Launch monitor</h2>
<p>Official SkyTrak ST MAX care notes, re-read 29 Dec 2026, say not to expose the unit to extreme temperatures, because hot or cold conditions may affect performance, and not to allow it to get wet. The same notes say to clean the lens with a clean, damp cotton cloth in a single wipe, without chemicals. Those notes are for the ST MAX. Read the manual for the monitor you own. If the garage or shed is wet or freezing, take the monitor back into the house rather than leaving it on a cold floor.</p>
<p>Electrical Safety First garden advice, re-read 29 Dec 2026, says to store electric tools in a dry, safe place such as a shed or garage, and to check they have not been damaged or affected by water before using them. That page is written for electric tools. We use the same dry-storage check for a launch monitor, projector and laptop, and we still tell you to follow the maker's own care page.</p>
<h2>Screen and mat</h2>
<p>SimSpace's official care guide, dated 6 August 2024, says to leave a 12 to 16 inch gap from any wall, and not to air-dry a wet screen because that can leave water stains. A damp wall is a reason to keep that gap. Let a wet mat dry with air on both sides. We do not publish a drying time. Longer screen notes are on [[link:/golf/impact-screen-care/|impact screen care]].</p>
<h2>What this page does not decide</h2>
<ul>
<li>We do not publish a humidity target. Damp-garage checks are on [[link:/golf/damp-garage-golf-simulator/|damp UK garages]].</li>
<li>We do not publish an insulation thickness or a U-value. A shed still has to be dry and within the official notes for the kit.</li>
<li>If you heat the room while you play, use the Electrical Safety First heater notes on [[link:/golf/golf-simulator-in-a-cold-garage/|a cold garage in winter]]. Do not leave a heater on to dry stored kit.</li>
</ul>
<p>The winter practice path is on [[link:/golf/winter-golf-practice-at-home/|winter golf practice at home]]. The care checklist is on [[link:/golf/golf-simulator-maintenance-checklist/|maintenance checklist]].</p>
<p>If you want someone to look at a room plan, use the [[link:/contact/|contact page]]. That page links to the existing Jobber request form.</p>
""" + SRC_STORE,
)


def apply_overnight9(pages):
    """Correct unsupported overnight claims and link the two new guides."""
    for page in pages:
        cleaned = _walk(page, _clean_claim)
        page.clear()
        page.update(cleaned)

    by = {p["path"]: p for p in pages}

    racing = by.get("/racing/")
    if racing and "/racing/sim-racing-in-a-shed-or-garden-room/" not in (racing.get("body") or ""):
        needle = '<a class="card tile" href="[[BP]]/racing/sim-racing-in-a-garage/">'
        insert = (
            needle
            + '<div><h3>Sim racing in a garage</h3><p>Official Logitech temperature notes and cockpit weights. No invented humidity figure.</p></div>'
            + '<span class="tile-cta">Read the garage guide &rarr;</span></a>\n'
            + '<a class="card tile" href="[[BP]]/racing/sim-racing-in-a-shed-or-garden-room/"><div><h3>Sim racing in a shed or garden room</h3>'
            + "<p>Official temperature, footprint and outdoor-lead notes. No invented shed size.</p>"
            + '</div><span class="tile-cta">Read the shed notes &rarr;</span></a>'
        )
        # The garage tile is one line in the source. Insert the new tile after that line.
        marker = 'href="[[BP]]/racing/sim-racing-in-a-garage/"'
        idx = (racing.get("body") or "").find(marker)
        if idx != -1:
            end = racing["body"].find("</a>", idx)
            if end != -1:
                end += len("</a>")
                racing["body"] = (
                    racing["body"][:end]
                    + '\n<a class="card tile" href="[[BP]]/racing/sim-racing-in-a-shed-or-garden-room/"><div><h3>Sim racing in a shed or garden room</h3>'
                    + "<p>Official temperature, footprint and outdoor-lead notes. No invented shed size.</p>"
                    + '</div><span class="tile-cta">Read the shed notes &rarr;</span></a>'
                    + racing["body"][end:]
                )

    golf = by.get("/golf/")
    if golf and "/golf/storing-golf-simulator-kit-in-winter/" not in (golf.get("body") or ""):
        marker = 'href="[[BP]]/golf/damp-garage-golf-simulator/"'
        idx = (golf.get("body") or "").find(marker)
        if idx != -1:
            end = golf["body"].find("</a>", idx)
            if end != -1:
                end += len("</a>")
                golf["body"] = (
                    golf["body"][:end]
                    + '\n<a class="card tile" href="[[BP]]/golf/storing-golf-simulator-kit-in-winter/"><div><h3>Winter kit storage</h3>'
                    + "<p>Official keep-dry notes for a monitor, screen and mat between sessions.</p>"
                    + '</div><span class="tile-cta">Read storage notes &rarr;</span></a>'
                    + golf["body"][end:]
                )

    start_r = by.get("/racing/start-here/")
    if start_r and "/racing/sim-racing-in-a-shed-or-garden-room/" not in (start_r.get("body") or ""):
        needle = "<li>[[link:/racing/sim-racing-in-a-garage/|Sim racing in a garage]] — Official temperature notes and cockpit weights.</li>"
        extra = needle + "\n<li>[[link:/racing/sim-racing-in-a-shed-or-garden-room/|Shed or garden room]] — Official temperature, footprint and outdoor-lead notes.</li>"
        if needle in start_r["body"]:
            start_r["body"] = start_r["body"].replace(needle, extra, 1)

    start_g = by.get("/golf/start-here/")
    if start_g and "/golf/storing-golf-simulator-kit-in-winter/" not in (start_g.get("body") or ""):
        start_g["body"] = start_g["body"].replace(
            "<li>[[link:/golf/damp-garage-golf-simulator/|Damp UK garages]] — Official keep-dry notes, no invented humidity figure.</li>",
            "<li>[[link:/golf/damp-garage-golf-simulator/|Damp UK garages]] — Official keep-dry notes, no invented humidity figure.</li>\n"
            "<li>[[link:/golf/storing-golf-simulator-kit-in-winter/|Winter kit storage]] — Official keep-dry notes between sessions.</li>",
            1,
        )

    for path, sentence in (
        (
            "/racing/sim-racing-in-a-garage/",
            "<p>A shed or garden room has the same official footprint and temperature checks, plus outdoor-lead notes, on [[link:/racing/sim-racing-in-a-shed-or-garden-room/|sim racing in a shed or garden room]].</p>",
        ),
        (
            "/racing/sim-racing-for-beginners/",
            "<p>If the rig will live in a shed or garden room, read [[link:/racing/sim-racing-in-a-shed-or-garden-room/|sim racing in a shed or garden room]] before you leave electronics there.</p>",
        ),
        (
            "/golf/damp-garage-golf-simulator/",
            "<p>Where to put the monitor, screen and mat between sessions is on [[link:/golf/storing-golf-simulator-kit-in-winter/|storing golf simulator kit in winter]].</p>",
        ),
        (
            "/golf/winter-golf-practice-at-home/",
            "<p>Between-session storage, using the same official keep-dry notes, is on [[link:/golf/storing-golf-simulator-kit-in-winter/|storing golf simulator kit in winter]].</p>",
        ),
        (
            "/golf/golf-simulator-garden-room/",
            "<p>Between-session storage for a launch monitor, screen and mat is on [[link:/golf/storing-golf-simulator-kit-in-winter/|storing golf simulator kit in winter]].</p>",
        ),
        (
            "/golf/golf-simulator-for-beginners/",
            "<p>If the kit will stay in a garage or shed between sessions, read [[link:/golf/storing-golf-simulator-kit-in-winter/|storing golf simulator kit in winter]].</p>",
        ),
    ):
        page = by.get(path)
        if page and sentence not in (page.get("body") or ""):
            page["body"] = (page.get("body") or "") + sentence

    updated = by.get("/updated/")
    if updated and "29 Dec 2026" not in (updated.get("body") or ""):
        updated["body"] = updated["body"].replace(
            "<h2>28 Dec 2026</h2>",
            "<h2>29 Dec 2026</h2>\n<ul>\n"
            "<li>Added beginner checklists for flight and racing, a flight FAQ, a flight glossary, a flight beginner guide and a flight desk-versus-cockpit page. Named flight in sitewide metadata.</li>\n"
            "<li>Added a racing guide for a UK shed or garden room, and a golf guide for storing kit between winter sessions. Shared-room pages and the golf damp, cold and garden-room guides already existed.</li>\n"
            "<li>Corrected Honeycomb size notes that said the official pages exclude the mounting plate or clamp, and Logitech G PRO notes that said official pages use the phrase pedals sold separately. The official pages re-read on 29 Dec 2026 do not print those claims. The UK PRO box list does not include pedals.</li>\n"
            "<li>Planning calculators now refuse blank, zero, negative and out-of-range measurements. Search says when nothing matches. Pages with no interactive tool no longer download the calculator script.</li>\n"
            "<li>Page titles are kept to 60 characters and meta descriptions to 160 characters. The garage fit checker and the dated UK hardware page now open with a short answer.</li>\n"
            "</ul>\n"
            "<h2>28 Dec 2026</h2>",
            1,
        )

    faq_r = by.get("/racing/faq/")
    if faq_r and "/racing/sim-racing-in-a-shed-or-garden-room/" not in (faq_r.get("body") or ""):
        faq_r["body"] = faq_r["body"].replace(
            "[[link:/racing/sim-racing-in-a-garage/|sim racing in a garage]]",
            "[[link:/racing/sim-racing-in-a-garage/|sim racing in a garage]], or [[link:/racing/sim-racing-in-a-shed-or-garden-room/|a shed or garden room]]",
            1,
        )


OVERNIGHT9_PAGES = [RACING_SHED, GOLF_STORE]
