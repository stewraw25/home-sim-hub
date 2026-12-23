# 23 Dec 2026: guides for real UK search questions with no page yet.
# Official maker, platform and safety-charity wording only. No tests, no prices, no affiliate links.

GOLF = [("Home golf", "/golf/")]
RACING = [("Sim racing", "/racing/")]


def _page(path, q, a, title, short, crumbs, desc, faq, related, body):
    return dict(
        path=path, direct_answer=(q, a), title=title, short=short, crumbs=crumbs,
        type="article", description=desc, faq=faq, related=related, body=body,
    )


VR_SICKNESS = _page(
    "/racing/vr-motion-sickness-sim-racing/",
    "Why do I feel sick in VR sim racing, and what do the makers say to do?",
    "Sony's official PlayStation UK health warning says some people may experience motion sickness, nausea, disorientation, blurred vision or other discomfort while viewing virtual reality content, and that if you get any of these symptoms you should stop using the headset immediately and take it off. It recommends 15 minute breaks for every hour of play in general, and says that with VR content the length and frequency of breaks varies from person to person. The NHS explains motion sickness as the inner ear sending different signals to the brain from those the eyes are seeing. We have not tested headsets or comfort settings.",
    "VR motion sickness in sim racing: official advice (UK)",
    "VR motion sickness",
    RACING,
    "VR motion sickness in sim racing and flight sims: what Sony's official PlayStation health warning and the NHS say about stopping, breaks and when to ask a doctor.",
    [
        ("Should I push through VR sickness to get used to it?", "No. Sony's official PlayStation UK health warning says to stop using the VR headset immediately and remove it if you experience motion sickness, nausea, disorientation, blurred vision or other discomfort. The PSVR2 manual adds that if you feel discomfort after use, you should rest and avoid activities that need unimpaired vision, balance or coordination until symptoms have completely gone."),
        ("How often should I take breaks in VR?", "Sony's official wording is that it generally recommends 15 minute breaks for every hour of play, and that when viewing virtual reality content the length and frequency of breaks may vary from person to person, so take breaks long enough for any discomfort to go away."),
        ("Can children use a VR headset for sim racing?", "Sony's official PlayStation UK health warning says the VR headset is not for use by children under the age of 12. Check the official warning for the headset you own."),
        ("Would a monitor avoid VR sickness?", "A monitor or TV does not put a screen right in front of each eye, and it is the usual starting display on this site. We have not tested comfort. See sim racing monitors, triple screens and VR for the official display notes."),
    ],
    [
        ("/racing/monitors-triple-screens-vr/", "Monitors, triples and VR", "Official display options for a sim racing rig, including VR headsets."),
        ("/flight/monitors-vs-vr-vs-triple-screens/", "Flight sim displays", "Official Microsoft Flight Simulator wording for monitors and VR on PC."),
        ("/racing/sim-racing-seating-position/", "Seating position", "Official seating notes for a sim racing rig."),
        ("/racing/sim-racing-for-beginners/", "Sim racing for beginners", "The order to choose a wheel, mount and screen."),
    ],
    """
<p class="lede">Feeling sick, dizzy or headachy in a VR headset is a common reason people stop using VR for sim racing or flight sims. This page collects what the official PlayStation health warning and the NHS say, and does not add comfort tips that those sources do not give. We have not tested VR headsets.</p>
<h2>What Sony's official health warning says</h2>
<p>The official <a href="https://www.playstation.com/en-gb/legal/health-warning/">PlayStation UK health warning</a>, read 23 December 2026, includes a VR headset safety notice. It says:</p>
<ul>
<li>Before using, read the health and safety warnings in the VR headset instruction manual, and follow all instructions for setup and use.</li>
<li>The VR headset is not for use by children under the age of 12.</li>
<li>Review your surroundings and clear obstacles before use, and take steps to stop pets, children or other obstacles entering the area during use.</li>
<li>Some people may experience motion sickness, nausea, disorientation, blurred vision or other discomfort while viewing virtual reality content. If you experience any of these symptoms, stop using immediately and remove the VR headset.</li>
</ul>
<p>The same page says to stop use immediately if you get a headache, dizziness, nausea, fatigue, symptoms similar to motion sickness, or discomfort or pain in any part of the body while playing, and to seek medical attention if the condition persists. It also says to avoid prolonged use and, generally, to take 15 minute breaks for every hour of play, and to avoid playing when tired or needing sleep.</p>
<h2>What the PSVR2 manual adds</h2>
<p>The official PlayStation VR2 instruction manual, as reproduced on ManualsLib and read 23 December 2026, adds these points:</p>
<ul>
<li>Do not use PS VR2 if you are tired or need sleep, are dizzy, light-headed, nauseated or sick, are under the influence of alcohol or drugs, or have an impaired sense of motion or balance. Consult a doctor before use if you have a serious medical condition.</li>
<li>If you feel discomfort after use, rest and do not do anything that needs unimpaired vision, balance or coordination until the symptoms have completely gone.</li>
<li>It may take some time to become accustomed to images from PS VR2. During initial use, the manual recommends using the product for short periods.</li>
<li>With virtual reality content, the length and frequency of breaks may vary from person to person; take breaks long enough for discomfort to go away.</li>
</ul>
<h2>Why it happens, in NHS words</h2>
<p>The NHS page on <a href="https://www.nhs.uk/conditions/motion-sickness/">motion sickness</a> (page last reviewed 19 June 2023, read 23 December 2026) says motion sickness is caused by repeated movements when travelling, and that the inner ear sends different signals to the brain from those the eyes are seeing. Those confusing messages cause you to feel unwell. The NHS lists symptoms including dizziness, feeling sick, headache, feeling cold and going pale, and sweating. The NHS page is written about travel, not VR, but the makers' warnings use the same phrase, "similar symptoms to motion sickness".</p>
<h2>A simple plan for a first VR session</h2>
<p>This plan only applies the official wording above. It is not medical advice.</p>
<ol>
<li>Read the health and safety warnings for your own headset before the first session.</li>
<li>Clear the area around the rig, including cables, so you will not hit anything if you move.</li>
<li>Do not start a session if you are tired, dizzy, sick, or have been drinking.</li>
<li>Keep early sessions short, as the PSVR2 manual suggests for initial use.</li>
<li>Stop and take the headset off as soon as you feel sick, dizzy or headachy.</li>
<li>Rest afterwards, and do not drive until any symptoms have completely gone.</li>
<li>If symptoms persist, seek medical attention, as the PlayStation warning says.</li>
</ol>
<h2>If VR keeps making you unwell</h2>
<p>A monitor is the usual starting display for a sim racing rig, and triple screens are another option. See [[link:/racing/monitors-triple-screens-vr/|sim racing monitors, triple screens and VR]] and [[link:/flight/monitors-vs-vr-vs-triple-screens/|flight sim monitors, VR and triple screens]]. We do not claim one display type is more comfortable than another.</p>
<h2>Sources</h2>
<ul class="sources">
<li><a href="https://www.playstation.com/en-gb/legal/health-warning/">PlayStation UK, Important Health and Safety Information</a>, read 23 December 2026.</li>
<li><a href="https://www.manualslib.com/manual/3001422/Sony-Playstation-Vr2.html?page=4">Sony PlayStation VR2 instruction manual, Health and Safety (ManualsLib copy)</a>, read 23 December 2026.</li>
<li><a href="https://www.nhs.uk/conditions/motion-sickness/">NHS, Motion sickness</a>, page last reviewed 19 June 2023, read 23 December 2026.</li>
</ul>
""",
)


COLD_GARAGE = _page(
    "/golf/golf-simulator-in-a-cold-garage/",
    "Can you use a golf simulator or sim racing rig in a cold UK garage in winter, and is it safe to heat it?",
    "Check the official temperature notes for your own equipment first. Official Logitech G support wording, already cited on this site, gives a wheelbase ambient range of 10°C to 40°C. Official SkyTrak ST MAX care notes say not to allow the unit to get wet and not to expose it to extreme temperatures, without a number. If you heat the space, Electrical Safety First says to keep combustible materials at least one metre from a portable heater, not to plug a heater into an extension lead, and never to leave a heater unattended or use it while asleep. We have not tested garages, heaters or equipment in the cold.",
    "Cold garage golf simulator: winter heater safety",
    "Cold garage in winter",
    GOLF,
    "Using a golf simulator or sim racing rig in a cold UK garage: official equipment temperature notes, damp checks, and Electrical Safety First portable heater safety.",
    [
        ("Is there an official minimum temperature for a launch monitor?", "Not in the notes we cite. Official SkyTrak ST MAX care notes say not to expose the unit to extreme temperatures, without giving a number. Official Logitech G support wording gives a 10°C to 40°C ambient range for its wheelbase. Check the manual for your own launch monitor, projector or PC."),
        ("Can I plug a heater into an extension lead in the garage?", "Electrical Safety First says to avoid powering a heater from an extension lead, as extension leads can easily be overloaded. Its portable heater advice also says all portable heaters must be fitted with a UK 3-pin plug."),
        ("How far should a heater be from nets, screens and mats?", "Electrical Safety First says to keep combustible materials, such as paper, furniture or curtains, at least one metre away from a portable heater. Treat impact screens, nets, mats and turf the same way, and follow the heater maker's own instructions."),
        ("What about a cold, damp garage?", "Cold and damp often come together in UK garages. See the damp garage page for official care notes on keeping equipment dry and off wet walls and floors."),
    ],
    [
        ("/golf/damp-garage-golf-simulator/", "Damp garage golf simulators", "Official care notes for moisture in a UK garage."),
        ("/golf/winter-golf-practice-at-home/", "Winter practice at home", "Official indoor-only and care notes for winter practice."),
        ("/golf/golf-simulator-power-and-ventilation/", "Power and ventilation", "Sockets, extension leads and a registered electrician."),
        ("/racing/sim-racing-in-a-garage/", "Sim racing in a garage", "Official Logitech ambient temperature range for the wheelbase."),
        ("/golf/garage-golf-simulator/", "Garage golf simulator", "Planning a bay in a UK garage."),
    ],
    """
<p class="lede">A garage or shed is a common UK place for a home golf bay or sim racing rig, and in winter it can be cold. This page puts official equipment temperature notes next to official portable heater safety advice. It is not a test, and it does not give a target temperature for a room.</p>
<h2>Check the official temperature notes for your equipment</h2>
<ul>
<li><strong>Sim racing wheelbase.</strong> Official Logitech G support wording, already cited on this site, says that provided the wheelbase is run between 10°C and 40°C (50 to 104°F) ambient, its cooling system keeps components in a safe range. See [[link:/racing/sim-racing-in-a-garage/|sim racing in a garage]].</li>
<li><strong>Launch monitor.</strong> Official SkyTrak ST MAX care notes, already cited on this site, say not to allow the unit to get wet and not to expose it to extreme temperatures. They do not publish a temperature number, so we do not give one.</li>
<li><strong>Other kit.</strong> Projectors, PCs, tablets and batteries can each have their own operating and storage ranges in the maker's manual. Read the manual for the model you own.</li>
</ul>
<p>A cold room can also bring condensation when warmer air meets cold surfaces. The [[link:/golf/damp-garage-golf-simulator/|damp garage page]] covers official care notes on moisture.</p>
<h2>Portable heater safety, from Electrical Safety First</h2>
<p><a href="https://www.electricalsafetyfirst.org.uk/safety-advice/products-and-appliances/heating-cooling/portable-heaters/">Electrical Safety First's portable heater advice</a>, read 23 December 2026, says:</p>
<ul>
<li>All portable heaters must be fitted with a UK 3-pin plug.</li>
<li>Avoid buying second-hand heaters, as they may not meet current safety standards.</li>
<li>Put the heater on a level surface, well away from anything that could knock it over.</li>
<li>Keep combustible materials, such as paper, furniture or curtains, at least one metre away.</li>
<li>Never dry clothes directly on or close to the heater.</li>
<li>Never leave the heater unattended while in use, or while you are asleep, and avoid powering it from an extension lead.</li>
<li>It is recommended not to use a portable heater overnight, and to use smoke alarms or heat detectors nearby.</li>
<li>Buy from a reputable retailer rather than a third-party online seller, and register the heater with the manufacturer.</li>
</ul>
<h2>Heater checklist for a golf bay or sim rig</h2>
<table>
<thead><tr><th>Check</th><th>Why</th></tr></thead>
<tbody>
<tr><td>Heater is outside the swing and the ball's path</td><td>A swung club or a struck ball could knock a heater over. Electrical Safety First says most portable heater fires are caused by basic mistakes such as knocking heaters over.</td></tr>
<tr><td>At least one metre from screens, nets, mats and turf</td><td>Electrical Safety First says to keep combustible materials at least one metre away.</td></tr>
<tr><td>Plugged straight into a socket, not an extension lead</td><td>Electrical Safety First says to avoid powering a heater from an extension lead.</td></tr>
<tr><td>Switched off when you leave</td><td>Electrical Safety First says never to leave a heater unattended while in use.</td></tr>
<tr><td>Garage supply checked if you add sockets</td><td>See [[link:/golf/golf-simulator-power-and-ventilation/|power and ventilation]] and [[link:/golf/garage-electrics-for-a-golf-simulator/|garage electrics]].</td></tr>
<tr><td>Equipment within its official temperature notes</td><td>Official Logitech range 10°C to 40°C for its wheelbase; SkyTrak says avoid extreme temperatures.</td></tr>
</tbody>
</table>
<p>Fuel-burning heaters, such as gas or paraffin heaters, are a different product with their own ventilation and carbon monoxide risks. This page only covers the portable electric heater advice above.</p>
<h2>Sources</h2>
<ul class="sources">
<li><a href="https://www.electricalsafetyfirst.org.uk/safety-advice/products-and-appliances/heating-cooling/portable-heaters/">Electrical Safety First, Portable heaters</a>, read 23 December 2026.</li>
<li><a href="https://support.logi.com/hc/en-us/articles/8742449365143-What-happens-if-my-wheelbase-gets-too-hot">Logitech G support, wheelbase temperature</a>, already cited on this site.</li>
<li><a href="https://resources.skytrakgolf.com/hubfs/ST%20MAX%20USER%20GUIDE.pdf">SkyTrak ST MAX user guide (PDF)</a>, already cited on this site.</li>
</ul>
""",
)


MAINTENANCE = _page(
    "/golf/golf-simulator-maintenance-checklist/",
    "How do you look after a home golf simulator, and what should a maintenance checklist include?",
    "Follow each maker's own care notes. SimSpace's official Impact Screen Care and Use Guide (dated 6 August 2024), already cited on this site, says to leave 12 to 16 inches from any wall, use new unmarked balls and clean clubs, stand at least 10 to 12 feet away, clean the screen with a carpet shampooer or a reliable cleaner, and dry it with a fan or a hairdryer on low heat rather than air-drying. Official SkyTrak ST MAX care notes say not to allow the unit to get wet and not to expose it to extreme temperatures, and to clean the lens with a clean, damp cotton cloth and no chemicals. We have not tested wear rates.",
    "Golf simulator maintenance checklist (UK)",
    "Maintenance checklist",
    GOLF,
    "A home golf simulator maintenance checklist from official maker care notes: impact screen, launch monitor lens, mats, hitting strips, balls and cables.",
    [
        ("How often should I replace a golf simulator impact screen?", "SimSpace says its screens show wear over time, depending on use and the player's skill, and sells replacement screens for its enclosure sizes. It does not give a fixed replacement interval, so we do not give one. Check the screen for thin patches or holes."),
        ("How should I clean a launch monitor lens?", "The official SkyTrak ST MAX user guide says to clean the lens with a clean, damp cotton cloth and no chemicals. Use the care notes for your own model."),
        ("Can I let a wet impact screen air-dry?", "SimSpace's official care guide says to dry the screen with a fan or a hairdryer on low heat rather than air-drying, which can leave water stains."),
        ("Do worn hitting strips matter?", "A worn hitting strip changes the surface you strike from. See the hitting strip replacements page for the official notes already cited on this site."),
    ],
    [
        ("/golf/impact-screen-care/", "Impact screen care", "SimSpace official screen care and replacement notes."),
        ("/golf/hitting-strip-replacements/", "Hitting strip replacements", "When and how hitting strips are replaced."),
        ("/golf/golf-balls-for-a-simulator/", "Golf balls for a simulator", "Official ball notes by launch monitor."),
        ("/golf/damp-garage-golf-simulator/", "Damp garage", "Keeping equipment dry in a UK garage."),
        ("/golf/golf-simulator-power-and-ventilation/", "Power and ventilation", "Sockets, leads and airflow."),
    ],
    """
<p class="lede">A home golf simulator has a few parts that wear or get dirty: the impact screen, the mat and hitting strip, the balls, and the launch monitor lens. This checklist gathers official maker care notes already used on this site, with links to the detailed pages. We have not tested wear rates or cleaning products.</p>
<h2>Impact screen</h2>
<p>SimSpace's official Impact Screen Care and Use Guide (dated 6 August 2024), quoted on the [[link:/golf/impact-screen-care/|impact screen care]] page, says to unpack the screen promptly, hang the impact face inward, leave 12 to 16 inches from any wall, shield the edges, use new unmarked balls and clean clubs, stand at least 10 to 12 feet away, clean with a carpet shampooer or a reliable cleaner, and dry with a fan or a hairdryer on low heat rather than air-drying. SimSpace says wrinkles can ease over a few days to a few weeks, and stubborn creases may be ironed on a very low setting on the back of the screen. Follow the care notes for your own screen if they differ.</p>
<h2>Launch monitor</h2>
<ul>
<li>Official SkyTrak ST MAX care notes say not to allow the unit to get wet and not to expose it to extreme temperatures.</li>
<li>The same official guide says to clean the lens with a clean, damp cotton cloth and no chemicals.</li>
<li>Keep firmware and app updates current, and check the maker's support page if readings change after an update.</li>
</ul>
<h2>Mats, hitting strips and balls</h2>
<ul>
<li>Check the hitting strip for worn or flattened areas. See [[link:/golf/hitting-strip-replacements/|hitting strip replacements]].</li>
<li>Keep balls clean. The official SkyTrak ST MAX user guide says to place a clean, white golf ball on the red laser dot. See [[link:/golf/golf-balls-for-a-simulator/|golf balls for a simulator]] for the official ball notes by launch monitor.</li>
<li>SimSpace asks for new unmarked balls and clean clubs, which helps protect the screen.</li>
</ul>
<h2>Room, power and cables</h2>
<ul>
<li>Look for damp patches or condensation on cold walls and floors, especially in a garage. See [[link:/golf/damp-garage-golf-simulator/|damp UK garages]].</li>
<li>Check cables and plugs for damage, and do not daisy-chain extension leads. See [[link:/golf/golf-simulator-power-and-ventilation/|power and ventilation]].</li>
<li>Check enclosure frames and padding are secure, and that side netting is still attached.</li>
</ul>
<h2>Checklist</h2>
<table>
<thead><tr><th>Part</th><th>Look for</th><th>Official note</th></tr></thead>
<tbody>
<tr><td>Impact screen</td><td>Thin patches, holes, marks, creases</td><td>SimSpace: clean with a carpet shampooer or reliable cleaner; dry with a fan or hairdryer on low heat</td></tr>
<tr><td>Screen gap</td><td>Screen too close to the wall</td><td>SimSpace: 12 to 16 inches from any wall</td></tr>
<tr><td>Launch monitor lens</td><td>Dust or marks</td><td>SkyTrak ST MAX: clean, damp cotton cloth, no chemicals</td></tr>
<tr><td>Launch monitor storage</td><td>Damp or very cold spot</td><td>SkyTrak ST MAX: do not allow it to get wet or expose it to extreme temperatures</td></tr>
<tr><td>Hitting strip</td><td>Worn or flattened turf</td><td>See hitting strip replacements</td></tr>
<tr><td>Balls</td><td>Dirt or heavy marks</td><td>SkyTrak ST MAX: clean, white ball; SimSpace: new unmarked balls</td></tr>
<tr><td>Cables and plugs</td><td>Damage, loose connections</td><td>See power and ventilation</td></tr>
</tbody>
</table>
<p>We do not give a fixed timetable, because the makers we cite do not publish one. Check more often if the bay is used heavily or is in a garage.</p>
<h2>Sources</h2>
<ul class="sources">
<li>SimSpace, Impact Screen Care and Use Guide, dated 6 August 2024, already cited on this site.</li>
<li><a href="https://resources.skytrakgolf.com/hubfs/ST%20MAX%20USER%20GUIDE.pdf">SkyTrak ST MAX user guide (PDF)</a>, already cited on this site.</li>
</ul>
""",
)

DEC23_PAGES = [VR_SICKNESS, COLD_GARAGE, MAINTENANCE]


def _insert_before_sources(body, html):
    body = body or ""
    marker = "<h2>Sources</h2>"
    if html.strip() in body:
        return body
    if marker in body:
        return body.replace(marker, html + "\n" + marker, 1)
    return body + html


def _add_related(page, rows):
    rel = page.setdefault("related", [])
    have = {r[0] for r in rel}
    for r in rows:
        if r[0] not in have:
            rel.append(r)
            have.add(r[0])


def apply_dec23_links(pages):
    """Link the 23 Dec 2026 guides from related pages."""
    by = {p["path"]: p for p in pages}
    extras = {
        "/racing/monitors-triple-screens-vr/": (
            "<p>If VR makes you feel sick or dizzy, the official PlayStation health warning and NHS wording are on [[link:/racing/vr-motion-sickness-sim-racing/|VR motion sickness in sim racing]].</p>",
            [("/racing/vr-motion-sickness-sim-racing/", "VR motion sickness", "Official Sony health warning and NHS wording on VR sickness and breaks.")],
        ),
        "/flight/monitors-vs-vr-vs-triple-screens/": (
            "<p>Official VR health warning wording on motion sickness and breaks is on [[link:/racing/vr-motion-sickness-sim-racing/|VR motion sickness in sim racing]].</p>",
            [("/racing/vr-motion-sickness-sim-racing/", "VR motion sickness", "Official Sony health warning and NHS wording on VR sickness and breaks.")],
        ),
        "/golf/damp-garage-golf-simulator/": (
            "<p>For cold winter garages, official equipment temperature notes and Electrical Safety First portable heater safety are on [[link:/golf/golf-simulator-in-a-cold-garage/|golf simulator in a cold garage]].</p>",
            [("/golf/golf-simulator-in-a-cold-garage/", "Cold garage in winter", "Official temperature notes and portable heater safety.")],
        ),
        "/golf/winter-golf-practice-at-home/": (
            "<p>Cold garages, official temperature notes and heater safety are covered on [[link:/golf/golf-simulator-in-a-cold-garage/|golf simulator in a cold garage]].</p>",
            [("/golf/golf-simulator-in-a-cold-garage/", "Cold garage in winter", "Official temperature notes and portable heater safety.")],
        ),
        "/racing/sim-racing-in-a-garage/": (
            "<p>Winter heating and portable heater safety for a garage rig are on [[link:/golf/golf-simulator-in-a-cold-garage/|golf simulator in a cold garage]], which also repeats the official Logitech ambient range.</p>",
            [("/golf/golf-simulator-in-a-cold-garage/", "Cold garage in winter", "Official temperature notes and portable heater safety.")],
        ),
        "/golf/impact-screen-care/": (
            "<p>A checklist that puts screen care next to launch monitor, mat and cable checks is on [[link:/golf/golf-simulator-maintenance-checklist/|golf simulator maintenance checklist]].</p>",
            [("/golf/golf-simulator-maintenance-checklist/", "Maintenance checklist", "Official care notes for screens, monitors, mats and cables in one checklist.")],
        ),
        "/golf/hitting-strip-replacements/": (
            "<p>Hitting strip checks sit alongside screen and monitor care on [[link:/golf/golf-simulator-maintenance-checklist/|golf simulator maintenance checklist]].</p>",
            [("/golf/golf-simulator-maintenance-checklist/", "Maintenance checklist", "Official care notes for screens, monitors, mats and cables in one checklist.")],
        ),
    }
    for path, (html, rel) in extras.items():
        page = by.get(path)
        if not page:
            continue
        if html:
            page["body"] = _insert_before_sources(page.get("body") or "", html)
        _add_related(page, rel)
