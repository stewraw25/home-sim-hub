# Missing Round 7 pages already linked from hubs after a parallel edit:
# glossary hub, how monitors work, measuring checklist, power and ventilation,
# noise and neighbours, and winter practice. Official or already-cited figures only.

GOLF = [("Home golf", "/golf/")]
RACE = [("Sim racing", "/racing/")]

GLOSS_HUB = dict(
    path="/glossary/",
    direct_answer=(
        "Where are the technical terms on [[SITE_NAME]] defined?",
        "Golf launch monitor terms such as smash factor, carry and spin axis are on the golf glossary, taken from official SkyTrak, Shot Scope and Square Golf data lists. Sim racing terms such as direct drive, load cell, newton-metres and VESA are on the sim racing glossary, from official maker pages and the dated Amazon UK listings. Neither page is a test or a ranking.",
    ),
    title="Glossary: golf launch monitors and sim racing (UK)",
    short="Glossary",
    type="article",
    description="Official golf launch monitor and sim racing glossaries: smash factor, carry, spin axis, direct drive and load cell, from maker pages.",
    faq=[
        ("Where is smash factor defined?", "On the golf launch monitor glossary. SkyTrak's official ST MAX data list includes smash factor as ball speed divided by club-head speed."),
        ("Where is spin axis defined?", "On the golf glossary, using SkyTrak's official ST PRO technology wording: the tilt of the ball's rotation, which determines how much and in which direction the ball curves."),
        ("Where is a load cell defined?", "On the sim racing glossary, and in more detail on the load-cell pedals guide, using official Fanatec and Logitech wording."),
    ],
    related=[
        ("/golf/launch-monitor-glossary/", "Golf launch monitor glossary", "Smash factor, carry, spin axis and other official data terms."),
        ("/racing/sim-racing-glossary/", "Sim racing glossary", "Direct drive, load cell, newton-metres and VESA."),
        ("/golf/how-launch-monitors-work/", "How launch monitors work", "Radar and photometric systems, from makers' documents."),
        ("/faq/", "FAQ hub", "Short answers that link to the full guides."),
        ("/sitemap/", "HTML sitemap", "Every page, including both glossaries."),
    ],
    body='''<p class="lede">Two glossaries collect the technical words used on this site. The definitions follow official maker pages and dated listings. They are not test results, and they do not invent typical numbers.</p>
<div class="cards two">
<a class="card tile" href="[[BP]]/golf/launch-monitor-glossary/"><div><h3>Golf launch monitor glossary</h3><p>Ball speed, club speed, smash factor, carry, launch angle, spin axis and other terms from official data lists.</p></div><span class="tile-cta">Open golf terms &rarr;</span></a>
<a class="card tile" href="[[BP]]/racing/sim-racing-glossary/"><div><h3>Sim racing glossary</h3><p>Direct drive, belt drive, load cell, newton-metres, VESA and other listing terms from official pages.</p></div><span class="tile-cta">Open racing terms &rarr;</span></a>
</div>
<h2>Useful starting points</h2>
<ul>
<li>[[link:/golf/how-launch-monitors-work/|How launch monitors work]] explains radar and photometric systems before the terms list.</li>
<li>[[link:/golf/golf-balls-for-a-simulator/|Golf balls for a simulator]] covers official RPT, RCT and marked-ball notes that often sit next to spin terms.</li>
<li>[[link:/racing/load-cell-vs-potentiometer-pedals/|Load-cell pedals explained]] is the longer official-figure page behind the load-cell glossary entry.</li>
<li>Short answers are on the [[link:/faq/|FAQ hub]].</li>
</ul>''',
)

HOW_LM = dict(
    path="/golf/how-launch-monitors-work/",
    direct_answer=(
        "How do home golf launch monitors work?",
        "Two common methods are used on the units we list. Radar units, such as the Garmin Approach R10, sit behind the tee and track the ball (and often the club) in flight; official Garmin wording is that the R10 uses radar. Photometric or camera units, such as the SkyTrak ST MAX and the Garmin Approach R50, sit beside the ball and capture images at impact; official SkyTrak wording describes a photometric system that uses captured ball images, and Garmin describes the R50 as using three high-speed cameras. Each method has its own official placement and, in some cases, official ball notes. We have not tested accuracy.",
    ),
    title="How golf launch monitors work (UK)",
    short="How launch monitors work",
    crumbs=GOLF,
    type="article",
    description="How radar and photometric (camera) golf launch monitors work, described from official Garmin, SkyTrak, Rapsodo and Square Golf pages. No accuracy tests or invented stats.",
    faq=[
        ("Where does a radar unit sit?", "Behind the tee, aimed down the target line. Official Garmin Approach R10 placement is 6 to 8 ft (1.8 to 2.4 m) behind the tee, with at least 8 ft (2.4 m) from tee to net indoors."),
        ("Where does a camera unit sit?", "Beside the ball. Official SkyTrak ST MAX wording is that it sits beside the ball, with a hitting zone around a red laser dot. Square Golf's official UK Home page places the 15 x 15 cm hitting-area centre 42 cm in front and 23 cm to the right of the monitor."),
        ("Do the two types need the same golf ball?", "Not always. Official ball notes differ by model and are collected on the golf balls guide. We have not tested balls."),
    ],
    related=[
        ("/compare/radar-vs-camera-launch-monitors/", "Radar vs camera compared", "Room depth, lighting and dual-handed notes side by side."),
        ("/golf/golf-balls-for-a-simulator/", "Golf balls for a simulator", "Official RPT, RCT and marked-ball notes."),
        ("/golf/launch-monitor-glossary/", "Launch monitor glossary", "Smash factor, carry, spin axis and other terms."),
        ("/golf/launch-monitors/", "Launch monitors on Amazon UK", "The dated listings these methods refer to."),
        ("/glossary/", "Glossary hub", "Golf and sim racing terms together."),
    ],
    body='''<p class="lede">A launch monitor is a measuring device. Some of the units on this site use radar; others use high-speed cameras. The notes below come from official maker pages. They are not a test of accuracy, and they are not a ranking.</p>
<h2>Radar, behind the tee</h2>
<p>Radar units sit behind the golfer and watch the ball, and often the club, as they move away from the tee. Official Garmin wording is that the Approach R10 uses radar and that, indoors, total spin is measured if you use Titleist RCT balls, with spin axis calculated from launch direction and club path. Official Rapsodo MLM2PRO set-up is also behind the ball (the official golf FAQ, fetched 30 Nov 2026, gives 7.5 ft behind the ball, at least 8 ft to the net, and a little more than 15 ft in total). Those behind-the-ball distances are why a short room often rules a radar unit out before price does. See [[link:/compare/radar-vs-camera-launch-monitors/|radar vs camera]] and [[link:/golf/how-to-measure-a-golf-simulator-room/|how to measure a room]].</p>
<p>Rapsodo's official MLM2PRO FAQ says the unit works with any golf ball for ball speed, launch and carry, but a Titleist or Callaway RPT ball is required to show spin numbers, and foam or plastic balls are not captured. That is a different ball from Titleist RCT. Details are on [[link:/golf/golf-balls-for-a-simulator/|golf balls for a simulator]].</p>
<h2>Cameras, beside the ball</h2>
<p>Camera, or photometric, units sit beside the tee and photograph the ball at or just after impact. Official SkyTrak wording describes a photometric launch monitor that uses captured ball images to measure spin as well as ball speed, launch angle and side angle. The official ST MAX user guide asks for a clean, white ball on the red laser dot, with a logo or other marking facing the lens for spin results. Official Garmin wording describes the Approach R50 as using three high-speed cameras to track ball and club metrics, including spin rate and spin axis, indoors and outdoors.</p>
<p>Square Golf's official FAQ says its HOME monitor can use white or light-coloured commercial balls, with predicted spin, and that a dedicated ball or the supplied club sticker is used for spin data. Official placement for that HOME unit is already cited on the Square vs SkyTrak page: the 15 x 15 cm hitting-area centre 42 cm in front and 23 cm to the right of the monitor. SkyTrak's official ST MAX page still does not publish a side-distance figure, so we do not invent one.</p>
<h2>What this changes in a UK room</h2>
<ul>
<li>Ceiling height still applies to both types, because the swing does not get shorter. Official 9 to 10 ft+ figures are on the [[link:/golf/golf-simulator-ceiling-height/|ceiling height]] guide.</li>
<li>Radar needs official space behind the tee; a camera unit spends that depth on the hitting area and the net or screen instead.</li>
<li>Camera units often have official lighting notes (for example, Square Golf's troubleshooting FAQ says to avoid direct sunlight and other infrared light sources). Radar units have their own indoor ball notes, as above.</li>
<li>The numbers that appear after a shot are defined on the [[link:/golf/launch-monitor-glossary/|launch monitor glossary]]. Software terms that can sit behind a membership are on [[link:/golf/golf-simulator-software/|software]].</li>
</ul>
<p>Choose a type only after you have measured the room, using the [[link:/golf/planning-a-home-golf-simulator/|planning order]].</p>
<h2>Sources</h2><ul class="sources">
<li>Garmin, "3 key differences between Garmin Approach R50 and R10": https://www.garmin.com/en-US/blog/outdoor/3-key-differences-between-garmin-approach-r50-and-r10/</li>
<li>Garmin Approach R10 owner's manual, "Preparing for a Shot": https://www8.garmin.com/manuals/webhelp/GUID-E2BBF6BE-4276-436F-B697-59ABEFD61933/EN-US/GUID-88F65277-47D4-403D-8F79-719CAA256D6B.html</li>
<li>SkyTrak ST MAX user guide (PDF): https://resources.skytrakgolf.com/hubfs/ST%20MAX%20USER%20GUIDE.pdf</li>
<li>Rapsodo golf FAQ: https://rapsodo.com/pages/frequently-asked-golf-questions-faq</li>
<li>Square Golf, "Can I use regular golf balls?": https://squaregolf.zendesk.com/hc/en-gb/articles/5303322594079-Can-I-use-regular-golf-balls</li>
<li>Square Golf, Home Edition troubleshooting FAQ: https://squaregolf.com/pages/faq-ts-he</li>
<li>Titleist, RCT golf balls: https://www.titleist.com/rct</li>
</ul>''',
)

CHECKLIST = dict(
    path="/golf/room-measuring-checklist/",
    direct_answer=(
        "What should you measure before buying a UK golf simulator?",
        "Print or copy this list and fill it in at the hitting mat: ceiling height to the lowest obstruction, width at standing height, depth in parts (behind the tee, tee to net or screen, gap behind the catch, and projector throw as a separate sum). Then compare your figures with official SkyTrak, Rapsodo and Garmin numbers, and do a slow driver swing test. This is a checklist, not a standard UK room size.",
    ),
    howto=dict(
        name="Room measuring checklist for a UK golf simulator",
        steps=[
            ("Place the hitting mat", "Stand it where you will actually hit, so every later measurement starts from that spot."),
            ("Record ceiling height", "Measure from the top of the mat to the lowest track, beam, light or hatch."),
            ("Record width and depth", "Width at standing height, then depth in parts: behind the tee, tee to catch, gap behind the catch, and throw distance separately if you will project a picture."),
            ("Compare and swing-test", "Check official SkyTrak, Rapsodo and Garmin figures, then make a slow driver swing from the mat."),
        ],
    ),
    title="Golf simulator room measuring checklist (UK)",
    short="Room measuring checklist",
    crumbs=GOLF,
    type="article",
    description="A printable UK checklist for measuring a golf simulator room against official SkyTrak, Garmin and Rapsodo figures. No invented standard room size.",
    js=True,
    faq=[

        ("Is this a substitute for the room size guide?", "No. This is a pre-purchase list you can print. The room size guide has the interactive checker and the same official figures in more detail."),
        ("Should you measure from the floor?", "No. Measure ceiling height from the top of the hitting mat to the lowest obstruction. Mats add thickness."),
        ("Does projector throw replace a depth measurement?", "No. Throw distance is lens to image only. You still need the hitting area and the official gap behind the net or screen."),
    ],
    related=[
        ("/golf/how-to-measure-a-golf-simulator-room/", "How to measure a room", "The same official figures, written as a longer how-to."),
        ("/golf/room-size-guide/", "Room size guide", "Interactive checker and official height, width and depth figures."),
        ("/golf/golf-simulator-ceiling-height/", "Ceiling height", "Tracks, beams and lights."),
        ("/golf/planning-a-home-golf-simulator/", "Planning order", "Measure first, then choose a monitor type."),
        ("/golf/projector-throw-ratio-and-room-depth/", "Throw ratio and room depth", "Official short-throw distances, listed separately."),
    ],
    body='''<p class="lede">Use this as a pre-purchase list. Print the page, or copy the items into a notebook, and fill in the numbers at the hitting mat. The official SkyTrak, Rapsodo and Garmin figures are the same ones on the [[link:/golf/room-size-guide/|room size guide]] and [[link:/golf/how-to-measure-a-golf-simulator-room/|how to measure a room]]. We do not invent a standard UK garage or spare-room size.</p>
<p><button type="button" class="btn" id="print-checklist">Print this checklist</button></p>
<div class="printable-checklist">
<h2>Printable checklist</h2>
<ol class="checklist">
<li><strong>Hitting position.</strong> Mat placed where you will stand. Mat thickness noted if you have it (the listed GIRAFFYCO mat is 31 mm).</li>
<li><strong>Ceiling height.</strong> From the top of the mat to the lowest obstruction (track, opener, beam, light, hatch): _______ m. Official figures already cited: SkyTrak discusses 9 to 10 ft (2.74 to 3.05 m); Rapsodo discusses 9 ft for some golfers around 5 ft 8 in, and 10 to 11 ft for taller players.</li>
<li><strong>Width at the tee,</strong> at standing height: _______ m. SkyTrak's official plan-your-space page, re-read 30 Nov 2026, generally suggests 12 ft of width for a more spacious feel, plus 1 to 2 ft if the bay is shared by left- and right-handed golfers.</li>
<li><strong>Depth, in parts.</strong> Behind the tee (radar only): _______ m. Official Garmin Approach R10 is 6 to 8 ft (1.8 to 2.4 m). Tee to net or screen: _______ m (official R10 indoor minimum 8 ft / 2.4 m; official Rapsodo MLM2PRO indoor FAQ also uses 8 ft to the net). Gap behind the catch: _______ m, from the maker of the net, enclosure or screen. Projector throw, if used: _______ m, from official throw ratio times image width, not as a substitute for the bay depth.</li>
<li><strong>Slow driver swing test.</strong> Cleared / did not clear the lowest obstruction (circle one).</li>
<li><strong>Room type notes.</strong> Garage door, spare-room window, loft eaves, flat lease or neighbours: _______ . See [[link:/golf/garage-vs-spare-room-vs-loft/|garage vs spare room vs loft]] or [[link:/golf/golf-simulator-in-a-uk-flat/|a UK flat]].</li>
</ol>
</div>
<p>Take this list back to the [[link:/golf/planning-a-home-golf-simulator/|planning order]] before you choose a monitor type. Camera versus radar depth is explained on [[link:/golf/how-launch-monitors-work/|how launch monitors work]].</p>
<h2>Sources</h2><ul class="sources">
<li>SkyTrak, plan your space: https://www.skytrakgolf.com/pages/plan-your-space</li>
<li>Rapsodo, recommended ceiling height for golf simulators: https://rapsodo.com/blogs/golf/recommended-ceiling-height-for-golf-simulator</li>
<li>Rapsodo golf FAQ (MLM2PRO indoor space): https://rapsodo.com/pages/frequently-asked-golf-questions-faq</li>
<li>Garmin Approach R10 owner's manual, "Preparing for a Shot": https://www8.garmin.com/manuals/webhelp/GUID-E2BBF6BE-4276-436F-B697-59ABEFD61933/EN-US/GUID-88F65277-47D4-403D-8F79-719CAA256D6B.html</li>
</ul>''',
)

POWER = dict(
    path="/golf/golf-simulator-power-and-ventilation/",
    direct_answer=(
        "What power and ventilation does a home golf simulator need?",
        "Plug into a sound, existing socket where you can, use the maker's own power supplies, and do not daisy-chain extension leads. New sockets, a new circuit, or a supply to a garage or garden room should be installed by a registered electrician working to BS 7671, as Electrical Safety First explains. Give projectors, monitors and a PC some clear air, and keep them off wet floors and walls. We do not invent a socket count, a wattage budget or a ventilation rate.",
    ),
    title="Golf simulator power and ventilation (UK)",
    short="Power and ventilation",
    crumbs=GOLF,
    type="article",
    description="UK guidance on sockets, leads and fresh air for a home golf simulator, with a registered electrician for any new circuit. No invented wattage figures.",
    faq=[
        ("Do you publish a wattage budget for a bay?", "No. We have not measured projector, PC or launch monitor demand, and we will not invent a total. Use the maker's stated supply for each device, and ask a registered electrician if you need new sockets or a new circuit."),
        ("Can you use an extension lead?", "For a short-term plug-in to a sound socket, many people do, but do not daisy-chain leads, and check the rating on the lead. Electrical Safety First guidance on leads and new circuits is summarised on the garage electrics page."),
        ("Is a garage automatically well ventilated?", "No. A closed, damp or unheated garage can be a poor place for electronics. Official SkyTrak ST MAX care notes say not to let the unit get wet and not to expose it to extreme temperatures. See the damp-garage guide."),
    ],
    related=[
        ("/golf/garage-electrics-for-a-golf-simulator/", "UK garage electrics", "Registered electricians, notifiable work and extension leads."),
        ("/golf/damp-garage-golf-simulator/", "Damp UK garages", "Official keep-dry notes, with no invented humidity figure."),
        ("/golf/golf-simulator-lighting-and-glare/", "Lighting and glare", "What light does to screens and camera units."),
        ("/golf/golf-simulator-garden-room/", "Garden rooms and sheds", "A separate building still needs a safe supply."),
        ("/racing/sim-racing-cable-management-and-power/", "Sim racing cables and power", "The same socket and lead caution around a rig."),
    ],
    body='''<p class="lede">A home bay usually needs power for a launch monitor, and may also need it for a projector, a PC or laptop, a router and lighting. This page is a planning checklist, not a wiring guide. We do not invent a socket count, a wattage total or an air-change rate.</p>
<h2>Power</h2>
<p>If you only plug into an existing, sound socket, you may not need new wiring. Extra sockets, a new circuit, or a supply to a garage or garden room should be installed by a registered electrician who works to BS 7671 and can issue a safety certificate. Electrical Safety First explains why, and hosts a postcode search for registered electricians. We do not name a firm. The longer official-guidance summary is on [[link:/golf/garage-electrics-for-a-golf-simulator/|UK garage electrics]].</p>
<ul>
<li>Use the power supply that came with each device.</li>
<li>Do not daisy-chain extension leads. If you use one lead, check its rating and keep it out of the swing and walkway.</li>
<li>Leave space to reach the switch and to unplug a projector or PC after a session, especially in a garage.</li>
<li>Fixed heaters, new lighting circuits and outdoor supplies are electrical work, not a trip to a plug-in accessory shop.</li>
</ul>
<h2>Ventilation and heat</h2>
<p>Projectors, computers and some launch monitors give off heat. Give them the clearance the official manual asks for, and do not box a projector into a sealed shelf. We have no official whole-room ventilation rate to cite, so we do not publish one.</p>
<p>In a UK garage, moisture is often the larger problem. Official SkyTrak ST MAX care notes say not to allow the unit to get wet and not to expose it to extreme temperatures. Keep electronics off wet floors and away from a sweating wall, and see [[link:/golf/damp-garage-golf-simulator/|damp UK garages]]. Lighting that also adds heat or glare is covered on [[link:/golf/golf-simulator-lighting-and-glare/|lighting and glare]].</p>
<p>Plan sockets after the layout is known, as the [[link:/golf/planning-a-home-golf-simulator/|planning order]] already says. The same lead and socket caution applies to a sim racing rig on [[link:/racing/sim-racing-cable-management-and-power/|cables and power]].</p>
<h2>Sources</h2><ul class="sources">
<li>Electrical Safety First guidance cited on the garage electrics page, including work to BS 7671 and a postcode search for registered electricians.</li>
<li>SkyTrak ST MAX user guide (PDF), keep-dry and temperature care notes: https://resources.skytrakgolf.com/hubfs/ST%20MAX%20USER%20GUIDE.pdf</li>
<li>Official projector and launch monitor manuals for the clearance around each device you use.</li>
</ul>''',
)

NOISE = dict(
    path="/golf/golf-simulator-noise-and-neighbours/",
    direct_answer=(
        "How do you think about golf simulator noise and neighbours in the UK?",
        "We have not measured how loud a home bay is, and we do not invent a decibel figure or a legal limit. A mat, a net or screen, a projector and a launch monitor can still be heard through a party wall or floor, especially in a flat or a mid-terrace house. Agree hours with neighbours, check your lease or building rules if you have them, and treat late-night full-swing practice as a courtesy issue. Safety gaps and rebound are on the separate safety page.",
    ),
    title="Golf simulator noise and neighbours (UK)",
    short="Noise and neighbours",
    crumbs=GOLF,
    type="article",
    description="Courtesy and building-rule notes for a UK home golf bay, without invented decibel figures or legal limits. Safety and rebound stay on the existing safety page.",
    faq=[
        ("Have you measured how loud a golf simulator is?", "No. We have not measured sound or vibration, and we will not invent a decibel figure."),
        ("Is there a legal UK noise limit on this page?", "No. We do not interpret statutory noise limits or a lease for you. If you live in a flat or a managed building, read those rules and get advice if they are unclear."),
        ("Is putting quieter than a full swing?", "Often it is, but we have not measured it. Official putting modes and the dated putting mats we have listed are on the putting pages, still without a noise figure."),
    ],
    related=[
        ("/golf/golf-simulator-safety-and-neighbours/", "Safety and neighbours", "Rebound, padded frames, lighting and courtesy, also without a noise figure."),
        ("/golf/golf-simulator-in-a-uk-flat/", "Golf simulator in a UK flat", "Lease, tenancy and official space figures."),
        ("/golf/putting-at-home/", "Putting at home", "A separate practice path, still unmeasured for noise."),
        ("/golf/golf-simulator-small-rooms/", "Small rooms", "When a spare room is tight on height or depth."),
        ("/golf/damp-garage-golf-simulator/", "Damp UK garages", "A garage can also be close to neighbours."),
    ],
    body='''<p class="lede">A home bay makes more than one kind of sound: the club into the mat, the ball into a net or screen, a projector fan, and sometimes a voice in a game. We have not measured any of those, and this page does not invent a decibel figure or a legal limit. It is about courtesy and the building's own rules.</p>
<h2>What we will not claim</h2>
<p>We do not know how much sound travels through your party wall, ceiling or floor. A rubber mat on a joisted floor in a mid-terrace house is not the same as a mat on a garage slab. Anyone quoting a single "quiet enough" number is guessing. If you need a measured figure, that is a job for a specialist, not for this site.</p>
<p>We also do not interpret statutory nuisance rules or a lease. If you rent, or you live in a leasehold flat, read the agreement and the building handbook before you hit full shots, and get advice if the wording is unclear. That planning step is also on [[link:/golf/golf-simulator-in-a-uk-flat/|a golf simulator in a UK flat]].</p>
<h2>Courtesy that does not need a meter</h2>
<ul>
<li>Agree hours with neighbours, especially if you share a wall or a floor, rather than assuming a net makes the room silent.</li>
<li>Start with a few shots at a reasonable hour and ask how it sounded, instead of beginning with a late evening session.</li>
<li>Putting and short-game practice are often easier to live with than a driver session, but that is a courtesy observation, not a measurement. See [[link:/golf/putting-at-home/|putting at home]].</li>
<li>Close garage doors and windows if the bay is in an attached garage, both for courtesy and to keep a ball inside the room.</li>
</ul>
<p>Stopping the ball safely is a separate issue from noise. Official gaps, padded frames and lighting are on [[link:/golf/golf-simulator-safety-and-neighbours/|safety and neighbours]], which also does not publish a sound level. Measure the room first with the [[link:/golf/room-measuring-checklist/|room measuring checklist]], then plan the kit with the [[link:/golf/planning-a-home-golf-simulator/|planning order]].</p>
<h2>Sources</h2><ul class="sources">
<li>No sound-level tests were carried out for this page. Building and neighbour rules come from your own lease, tenancy or handbook.</li>
<li>Safety, rebound and lighting notes remain on the safety and neighbours guide, from makers' published manuals cited there.</li>
</ul>''',
)

WINTER = dict(
    path="/golf/winter-golf-practice-at-home/",
    direct_answer=(
        "How can you practise golf at home in a UK winter?",
        "Use a dry indoor space that already meets official height and depth figures, or a garden net only when the weather and the monitor's official indoor or outdoor rating allow it. Dated options already on this site include garden nets, hitting mats, putting mats fetched on 30 Nov 2026, and the four-week January planning guide. Official SkyTrak ST MAX care notes say not to let the unit get wet and not to expose it to extreme temperatures. We have not tested winter sessions.",
    ),
    title="Winter golf practice at home (UK)",
    short="Winter practice at home",
    crumbs=GOLF,
    type="article",
    description="UK winter golf practice at home: indoor nets, official keep-dry notes, dated putting mats and the January planning path. No invented weather or performance claims.",
    faq=[
        ("Can you use every launch monitor in a cold garden?", "No. Some units are listed for indoor use only, including official Square Golf HOME guidance already cited on the garden-room page. Official SkyTrak ST MAX care notes also say not to let the unit get wet and not to expose it to extreme temperatures."),
        ("What dated practice kit have you listed?", "Garden nets and hitting mats at 24 Nov 2026 prices, and three putting mats fetched on 30 Nov 2026. Those snapshots are on the garden-net, hitting-mat and putting-green-size pages."),
        ("Is January a good month to buy everything at once?", "The January set-up plan treats January as a planning month: measure first, then choose a monitor type, then add up dated hardware. It is not a call to rush on New Year's Day."),
    ],
    related=[
        ("/golf/january-golf-simulator-setup/", "January set-up plan", "A four-week planning order for a UK bay."),
        ("/golf/golf-nets-for-the-garden/", "Garden nets", "Dated pop-up nets and cages."),
        ("/golf/putting-at-home/", "Putting at home", "Official putting modes and dated mats."),
        ("/golf/damp-garage-golf-simulator/", "Damp UK garages", "Condensation and official keep-dry notes."),
        ("/golf/golf-simulator-garden-room/", "Garden rooms and sheds", "Indoor-only monitors and a dry enclosed bay."),
    ],
    body='''<p class="lede">Winter is when a UK home set-up earns its keep, but cold, wet and dark rooms change the plan. This page points to official care notes and to dated kit already listed on this site. It is not a test of winter practice, and it does not invent a performance benefit.</p>
<h2>Keep the equipment dry and within its rating</h2>
<p>Official SkyTrak ST MAX care notes say not to allow the unit to get wet and not to expose it to extreme temperatures. Official Square Golf HOME guidance, already cited on the [[link:/golf/golf-simulator-garden-room/|garden room]] page, is for indoor use. A damp garage or an unheated shed can therefore be the wrong place for a monitor or a projector even if the swing fits. See [[link:/golf/damp-garage-golf-simulator/|damp UK garages]] and [[link:/golf/golf-simulator-power-and-ventilation/|power and ventilation]].</p>
<p>A garden net is still a valid outdoor option when the weather is dry and the monitor is officially allowed outdoors, with the usual safety gap behind the net. Dated garden-net listings are on [[link:/golf/golf-nets-for-the-garden/|golf nets for the garden]]. Bring portable electronics back indoors after a session if the air is wet or freezing.</p>
<h2>Indoor paths that already have dated kit</h2>
<ul>
<li>A net, mat and launch monitor in a dry room, planned with the [[link:/golf/planning-a-home-golf-simulator/|planning order]] and measured with the [[link:/golf/room-measuring-checklist/|room measuring checklist]].</li>
<li>Putting, using official SkyTrak and Square Golf putting notes and the three Amazon UK putting mats we fetched on 30 Nov 2026, on [[link:/golf/putting-at-home/|putting at home]] and [[link:/golf/putting-green-sizes/|putting green sizes]].</li>
<li>A four-week January sequence that starts with measuring, not with a New Year's Day order, on [[link:/golf/january-golf-simulator-setup/|January set-up plan]].</li>
</ul>
<p>Lighting is poorer in winter, which can matter for camera units and projectors; see [[link:/golf/golf-simulator-lighting-and-glare/|lighting and glare]]. If you share a wall with neighbours and start practising in the evenings, read [[link:/golf/golf-simulator-noise-and-neighbours/|noise and neighbours]] before you assume a mat is quiet enough.</p>
<p>Beginners can follow the same winter path without buying a projected bay first: [[link:/golf/golf-simulator-for-beginners/|golf simulator for beginners]].</p>
<h2>Sources</h2><ul class="sources">
<li>SkyTrak ST MAX user guide (PDF), keep-dry and temperature care notes: https://resources.skytrakgolf.com/hubfs/ST%20MAX%20USER%20GUIDE.pdf</li>
<li>Square Golf official indoor HOME guidance, already cited on the garden-room page.</li>
<li>Amazon UK net, mat and putting-mat snapshots already dated on their own pages (24 or 30 Nov 2026).</li>
</ul>''',
)

ROUND7_MORE_PAGES = [GLOSS_HUB, HOW_LM, CHECKLIST, POWER, NOISE, WINTER]
