# Round 16: UK buyer and setup gap pages from public keyword themes.
# Official-source figures only, dated 30 Nov 2026. No blocked superlatives.

GOLF = [("Home golf", "/golf/")]


def _page(path, q, a, title, short, crumbs, desc, faq, related, body):
    return dict(
        path=path, direct_answer=(q, a), title=title, short=short, crumbs=crumbs,
        type="article", description=desc, faq=faq, related=related, body=body,
    )


PLANNING = _page(
    "/golf/golf-simulator-planning-permission/",
    "Do you need planning permission for a UK garden room or shed used as a golf simulator?",
    "There is no official Planning Portal rule written only for golf simulators. For a new outbuilding in England, the official Planning Portal outbuildings page, read 30 Nov 2026, says outbuildings are considered permitted development, not needing planning permission, if every listed limit and condition is met. Those official limits include: not forward of a wall forming the principal elevation; single storey; maximum eaves height of 2.5 metres; maximum overall height of four metres with a dual pitched roof, or three metres for any other roof; and a maximum height of 2.5 metres if the building is within two metres of a boundary. The same official page says the allowances apply to houses, not to flats or maisonettes, and that any outbuilding within the curtilage of a listed building will require planning permission. This page is a reading of those official sources, not legal advice. Check with your local planning authority before you build.",
    "Planning permission for a UK garden golf bay (England)",
    "Planning permission",
    GOLF,
    "Official Planning Portal and GOV.UK Class E limits for a garden room or shed used as a home golf bay in England. Not legal advice.",
    [
        ("Does this official guidance apply outside England?", "The official Planning Portal page we fetched is the England service, and the official GOV.UK householder technical guidance (updated 10 September 2019) states that it applies to England. We have not quoted the current outbuilding rules for Wales, Scotland or Northern Ireland on this page. Ask the local planning authority for the nation you are in."),
        ("If a new garden room is permitted development, will official golf ceiling figures still fit?", "Not automatically. The official Planning Portal height limit is 2.5 metres if the outbuilding is within two metres of a boundary. Official SkyTrak ceiling wording already cited on this site discusses 9 ft (2.74 m) and 10 ft (3.05 m). 2.5 metres is lower than that 9 ft figure, so a building put up to the 2.5-metre limit may not meet the maker's published ceiling figure. Measure the finished internal height under the lowest beam or light, from the hitting mat, before you treat the room as a driver bay."),
        ("Are planning permission and building regulations the same thing?", "No. The official Planning Portal lists planning permission and building regulations as separate outbuildings topics. We have not quoted official building-regulations limits here, because the dedicated official building-regulations page did not load when we fetched it on 30 Nov 2026. Ask the local authority, or a suitably registered professional, about building regulations."),
        ("What if rights have been removed, or the house is a flat?", "The official Planning Portal page says the permitted development allowances described there apply to houses and not to flats and maisonettes, or to some houses created through change-of-use permitted development, and that a planning condition, Article 4 Direction or other restriction can limit those rights. In those cases the official route is to contact the local planning authority before work starts."),
    ],
    [
        ("/golf/golf-simulator-garden-room/", "Garden room or shed", "Official indoor-only and electrical notes for a garden bay, now with a separate planning page."),
        ("/golf/golf-simulator-ceiling-height/", "Ceiling height", "Official maker ceiling figures to compare with official outbuilding height limits."),
        ("/golf/room-size-guide/", "Room size guide", "Official width, depth and height figures once the building exists."),
        ("/golf/garage-electrics-for-a-golf-simulator/", "Garage and garden electrics", "Official Electrical Safety First notes and a registered electrician."),
        ("/golf/planning-a-home-golf-simulator/", "Planning a home bay", "The measuring order, after you know whether a new building is even allowed."),
    ],
    """
<p class="lede">A new garden room or a converted shed is a common UK path for a home golf bay. The official planning rules we can quote are not written for golf simulators as a special use. They are the outbuilding rules for houses in England. This page only repeats those official limits, then sets them next to official launch-monitor ceiling figures already used on this site. It is not legal advice, and it is not a decision on your property.</p>
<h2>What the official Planning Portal says about outbuildings</h2>
<p>The official Planning Portal page “Planning Permission — Outbuildings”, fetched on 30 Nov 2026, says outbuildings are considered to be permitted development, not needing planning permission, subject to the limits and conditions on that page. All of those limits must be met. The official limits we can quote from that page are:</p>
<ul>
<li>No outbuilding on land forward of a wall forming the principal elevation.</li>
<li>Outbuildings and garages to be single storey, with a maximum eaves height of 2.5 metres and a maximum overall height of four metres with a dual pitched roof, or three metres for any other roof.</li>
<li>A maximum height of 2.5 metres in the case of a building, enclosure or container within two metres of a boundary of the curtilage of the dwellinghouse.</li>
<li>No verandas, balconies or raised platforms (a platform must not exceed 0.3 metres in height).</li>
<li>No more than half the area of land around the “original house” would be covered by additions or other buildings. The official page defines “original house” as the house as it was first built, or as it stood on 1 July 1948 if it was built before that date, including work by a previous owner.</li>
<li>In National Parks, the Broads, Areas of Outstanding Natural Beauty and World Heritage Sites, the maximum area to be covered by buildings, enclosures, containers and pools more than 20 metres from the house is limited to 10 square metres.</li>
<li>On designated land, buildings, enclosures, containers and pools at the side of properties will require planning permission. The official page says designated land includes national parks and the Broads, Areas of Outstanding Natural Beauty, conservation areas and World Heritage Sites.</li>
<li>Within the curtilage of listed buildings, any outbuilding will require planning permission.</li>
</ul>
<p>The same official page says those permitted development allowances apply to houses and not to flats and maisonettes, nor to some converted houses or houses created through the permitted development rights for changes of use (the official page lists Schedule 2, Part 3, Classes G, M, MA, N, P, PA and Q) or for new dwellinghouses (Schedule 2, Part 20). It also says a planning condition, Article 4 Direction or other restriction can limit permitted development rights.</p>
<h2>The official Class E wording behind those limits</h2>
<p>The official GOV.UK householder technical guidance, updated 10 September 2019 and marked as applying to England, describes Class E as permitted development rights within the curtilage of a house for a building or enclosure required for a purpose incidental to the enjoyment of the dwellinghouse. It says buildings attached to the house are not permitted under Class E, and that a purpose incidental to a house would not cover normal residential uses such as separate self-contained accommodation or the use of an outbuilding for primary living accommodation such as a bedroom, bathroom or kitchen. The technical guidance points readers who are new to the subject to the official planning practice guidance “When is permission required?”.</p>
<p>The official Class E limits are also set out in the Town and Country Planning (General Permitted Development) (England) Order 2015, Schedule 2, Part 1, Class E, on legislation.gov.uk, fetched on the same day. That official text includes the 50 per cent curtilage limit, the ban on siting forward of the principal elevation, the single-storey limit, the height limits of 4 metres (dual-pitched roof), 2.5 metres within 2 metres of the boundary, or 3 metres in any other case, and an eaves limit of 2.5 metres, plus the listed-building and raised-platform restrictions. If the Planning Portal summary and the statutory text ever seem to differ for your case, follow the current official text and the local planning authority, not this page.</p>
<h2>Why the official height limits matter for a golf bay</h2>
<p>Official SkyTrak ceiling wording already cited on this site, re-read 30 Nov 2026, discusses 9 ft (2.74 m) and 10 ft (3.05 m). Official Rapsodo wording already cited on this site says 9 ft may suit golfers around 5 ft 8 in, while taller players may need more. The official Planning Portal 2.5-metre cap for an outbuilding within two metres of a boundary is lower than that 9 ft figure. A garden building that stays inside the official permitted-development height envelope can therefore still be too low for the maker figures we quote for a driver. Measure the finished internal height from the hitting surface to the lowest point over the swing, then use the [[link:/golf/golf-simulator-ceiling-height/|ceiling height guide]] and the [[link:/golf/room-size-guide/|room size guide]].</p>
<p>A dry, enclosed garden room is still planned like any other indoor bay once it exists. Official indoor-only, sunlight and electrical notes for that path are on [[link:/golf/golf-simulator-garden-room/|garden rooms and sheds]]. Outdoor power should follow official Electrical Safety First wording already used on the [[link:/golf/garage-electrics-for-a-golf-simulator/|electrics]] page, and a new supply should be fitted by a registered electrician.</p>
<h2>What this page does not decide</h2>
<p>We do not say whether a golf simulator is a purpose incidental to the enjoyment of a house, and we do not apply the official limits to a named address, a listed building, a conservation area or a flat. We also do not quote fees, application forms, or the official building-regulations limits for outbuildings, because that dedicated official Planning Portal page returned no usable content when we fetched it on 30 Nov 2026. If you are unsure, contact your local planning authority before work starts, and read the current official pages linked in the sources, not a summary on this site.</p>
<h2>Sources</h2>
<ul class="sources">
<li>Planning Portal, Planning Permission — Outbuildings, fetched 30 Nov 2026: https://www.planningportal.co.uk/permission/common-projects/outbuildings/planning-permission</li>
<li>GOV.UK, Permitted development rights for householders: technical guidance, updated 10 September 2019, applies to England, fetched 30 Nov 2026: https://www.gov.uk/government/publications/permitted-development-rights-for-householders-technical-guidance/permitted-development-rights-for-householders-technical-guidance</li>
<li>GOV.UK, When is permission required?, fetched 30 Nov 2026: https://www.gov.uk/guidance/when-is-permission-required</li>
<li>The Town and Country Planning (General Permitted Development) (England) Order 2015, Schedule 2, Part 1, Class E, fetched 30 Nov 2026: https://www.legislation.gov.uk/uksi/2015/596/schedule/2/part/1/crossheading/class-e-buildings-etc-incidental-to-the-enjoyment-of-a-dwellinghouse</li>
<li>Official SkyTrak and Rapsodo ceiling figures already cited on this site, re-read 30 Nov 2026, on [[link:/golf/golf-simulator-ceiling-height/|ceiling height]] and the [[link:/golf/room-size-guide/|room size guide]].</li>
</ul>
""",
)


TVPROJ = _page(
    "/golf/tv-or-projector-for-a-golf-simulator/",
    "Can you run a home golf simulator on a TV or tablet instead of a projector?",
    "Yes, for some official software and devices, a TV or a tablet can be the display. Official Awesome Golf downloads wording, read 30 Nov 2026 (app version 3.13.1), says one licence covers Windows, macOS, iOS, Android and ChromeOS, and it describes casting by HDMI from Windows, AirPlay or HDMI from macOS and iOS, and Chromecast, Google TV or a USB-C to HDMI adapter from Android. Official Garmin wording already cited on this site is that Home Tee Hero on the Approach R10 runs through the Garmin Golf app on a phone or tablet, and that the Approach R50's built-in 10 inch colour touchscreen can serve as the simulator by itself, with a further official option to connect a monitor or projector to the HDMI output. Official GSPro wording, re-read 30 Nov 2026, is that GSPro requires a Windows 10 or Windows 11 PC; it is not a TV or iPad app. A TV used with GSPro would be a display plugged into that PC. Hitting into a net and watching a screen to the side is a different layout from projecting onto the surface you hit into; official impact-screen distances are on a separate page.",
    "TV, tablet or projector for a UK home golf simulator",
    "TV or projector",
    GOLF,
    "Official Awesome Golf, Garmin and GSPro wording on using a TV, tablet, built-in screen or projector in a UK home bay. Not a review or a test.",
    [
        ("Does Awesome Golf need a gaming PC or a projector?", "Not according to the official pages we fetched. Official Awesome Golf Windows help wording already cited on this site, updated 26 Nov 2026, says there is no need for a gaming PC. The official downloads page, read 30 Nov 2026, lists HDMI to a TV or projector on Windows, and AirPlay or HDMI on a Mac or iPhone or iPad. Official Windows minimum figures on that page are Windows 10 or later, an 11th-generation Intel Core i5 or a comparable AMD or ARM processor, 4 GB of memory, integrated graphics and 4 GB of free storage."),
        ("Can GSPro run on an iPad or a smart TV app?", "Official GSPro wording, re-read 30 Nov 2026, is that GSPro requires a Windows PC (Windows 10 or Windows 11) and is not available for macOS or iOS. We have not found an official GSPro smart-TV app. You can still send the Windows PC image to a TV or a projector through that computer's own display output; that is a PC display, not an official TV edition of GSPro."),
        ("Does the Garmin Approach R50 need a separate computer or projector?", "Official Garmin wording already cited on this site is that the built-in 10 inch colour touchscreen can serve as the simulator by itself, and that you can also connect a monitor or projector to the HDMI output. Home Tee Hero on the Approach R10 is official through the Garmin Golf app on a phone or tablet, not through that built-in R50 screen."),
    ],
    [
        ("/golf/golf-simulator-computer-and-devices/", "Computers and devices", "Official GSPro Windows wording next to official phone, tablet and built-in screens."),
        ("/golf/awesome-golf/", "Awesome Golf", "Official platforms, UK prices and computer figures."),
        ("/golf/gspro/", "GSPro", "Official Windows 10 or 11 requirements, kept separate from tablet apps."),
        ("/golf/golf-simulator-projector-placement/", "Projector placement", "Official short-throw distances when you do use a projector."),
        ("/golf/garmin-approach-r10-vs-r50/", "Garmin R10 vs R50", "Official Home Tee Hero, HDMI and touchscreen notes side by side."),
        ("/golf/impact-screen-distance-and-bounce-back/", "Screen distance and bounce-back", "Official SimSpace wall-gap and standing-distance figures if you project onto a screen."),
    ],
    """
<p class="lede">A projector on an impact screen is only one official display path. Some official apps run on a phone or tablet, or on a built-in screen, and some official pages describe HDMI or AirPlay to a TV. The device follows the software. The figures below are from official pages, fetched or re-read on 30 Nov 2026. We have not tested a TV, a tablet or a projector in a bay.</p>
<h2>Official Awesome Golf display and device wording</h2>
<p>The official Awesome Golf downloads page, fetched 30 Nov 2026, lists app version 3.13.1 and says your licence and launch monitor will work across all five platforms: Windows, macOS, iOS, Android and ChromeOS, with one licence. Official casting wording on that page is:</p>
<ul>
<li>Windows: plug into a TV or projector with HDMI, or extend your display. Official minimum: Windows 10 or later, an 11th-generation Intel Core i5 or a comparable AMD or ARM processor, 4 GB of memory, integrated graphics and 4 GB of free storage. Official recommended figures on the same page are Windows 11, a 3.0 GHz quad-core Intel Core i5 or AMD Ryzen 5 (or a comparable AMD or ARM processor), 8 GB of memory, a dedicated GPU (NVIDIA GTX 1650 / AMD RX 5500 or higher) and 8 GB of free SSD storage.</li>
<li>macOS: AirPlay to an Apple TV or AirPlay-ready TV, or connect with HDMI. Official minimum: macOS 11 or later, Apple silicon (M1), 8 GB of memory. Official recommended: the latest macOS, Apple M2 or later, 16 GB of memory. The same official page says Apple silicon Macs only, and that Intel Macs are not supported.</li>
<li>iOS: AirPlay to an Apple TV or AirPlay-ready TV, or a Lightning or USB-C to HDMI adapter, on the iPhone or iPad you already have. Official minimum: iOS / iPadOS 13 or later, iPhone 6s or iPad (5th generation). Official recommended: iOS / iPadOS 17 or later, iPhone 13 or iPad Air (M1) and later.</li>
<li>Android: cast to a Chromecast or Google TV, or use a USB-C to HDMI adapter if the device supports it.</li>
</ul>
<p>Official Awesome Golf Windows help wording already cited on this site, updated 26 Nov 2026, says there is no need for a gaming PC. Dated official UK licence prices stay on the [[link:/golf/awesome-golf/|Awesome Golf]] page.</p>
<h2>Official GSPro wording: a Windows PC, not a TV app</h2>
<p>Official GSPro FAQ wording, re-read 30 Nov 2026, is that GSPro requires a Windows PC (Windows 10 or Windows 11). Official recommended minimum hardware for 1080p play on the same page is 10 GB free space, a GTX 3060, 16 GB of memory, a stable internet connection, and an Ethernet port and/or Bluetooth depending on the launch monitor. Official GSPro wording already cited on this site is that GSPro is not available for macOS or iOS. A living-room TV can still show the Windows desktop if you connect the PC to that TV; that does not turn GSPro into an official smart-TV or iPad product. Full official computer notes are on [[link:/golf/golf-simulator-computer-and-devices/|computers and devices]] and [[link:/golf/gspro/|GSPro]].</p>
<h2>Official Garmin screens: a tablet, a built-in display, or HDMI</h2>
<p>Official Garmin wording already cited on this site is that Home Tee Hero on the Approach R10 runs through the Garmin Golf app on a phone or tablet. Official Garmin wording for the Approach R50 is that the built-in 10 inch colour touchscreen can serve as the simulator by itself, and that you can also connect a monitor or projector to the HDMI output. Those official notes are gathered on [[link:/golf/garmin-approach-r10-vs-r50/|Garmin R10 vs R50]]. We have not tested either layout.</p>
<h2>A TV beside a net is not the same layout as a projected impact screen</h2>
<p>If you hit into a net and watch a TV or a tablet to the side, official net and ball-flight distances still apply. Official Rapsodo golf FAQ wording, re-read 30 Nov 2026, is at least 8 ft from the ball to the net and 7.5 ft behind the ball for the device, a little more than 15 ft in total indoors. Official Garmin Approach R10 placement already cited on this site is 1.8 to 2.4 m (6 to 8 ft) behind the tee, with at least 2.4 m (8 ft) of ball flight to the net indoors. If you instead project onto the surface you hit into, official SimSpace wall-gap and standing-distance figures are on [[link:/golf/impact-screen-distance-and-bounce-back/|impact screen distance and bounce-back]], and official throw-ratio figures are on [[link:/golf/projector-throw-ratio-and-room-depth/|throw ratio and room depth]]. We do not tell you which display is more enjoyable. We only report what official pages say the software or device can connect to.</p>
<h2>Sources</h2>
<ul class="sources">
<li>Awesome Golf official downloads page, app version 3.13.1, fetched 30 Nov 2026: https://www.awesome-golf.com/en/downloads</li>
<li>Official Awesome Golf Windows help wording already cited on this site, updated 26 Nov 2026, on [[link:/golf/awesome-golf/|Awesome Golf]] and [[link:/golf/golf-simulator-computer-and-devices/|computers and devices]].</li>
<li>GSPro official FAQ, fetched 30 Nov 2026: https://gsprogolf.com/faq</li>
<li>Official Garmin Approach R10 and R50 Home Tee Hero, touchscreen and HDMI wording already cited on this site, including the official Garmin blog dated 17 October 2025, on [[link:/golf/garmin-approach-r10-vs-r50/|Garmin R10 vs R50]].</li>
<li>Rapsodo official golf FAQ, re-read 30 Nov 2026: https://rapsodo.com/pages/frequently-asked-golf-questions-faq</li>
</ul>
""",
)


INTERNET = _page(
    "/golf/golf-simulator-internet-and-online-play/",
    "Does a home golf simulator need an internet connection, and what official online-play wording exists?",
    "It depends on the official software or app, and on which feature you want. Official GSPro FAQ wording, read 30 Nov 2026, lists a stable internet connection in the recommended minimum hardware for 1080p play, and the official GSPro homepage wording on the same day says you can play with up to 8 players local or online. Official Square Golf FAQ wording, also read 30 Nov 2026, says an internet connection is required for certain functions, such as account login, software updates and online services, while practice features, including the Driving Range, can be used without an internet connection; the same official FAQ asks you to keep a stable internet connection when using golf course simulation or online features. Official Rapsodo golf FAQ wording says shots sync to the cloud during the session if the phone or tablet has an active internet connection (Wi-Fi or cellular), and that if you do not have an active connection, shots begin syncing once the device is back online, with the app left open. We have not tested any of these modes, and we do not invent an official offline mode where a maker has not published one.",
    "Internet and online play for a UK home golf simulator",
    "Internet and online play",
    GOLF,
    "Official GSPro, Square Golf and Rapsodo wording on internet connections, cloud sync and online play in a UK home bay. Not a speed test.",
    [
        ("Can GSPro be used with no internet at all?", "Official GSPro wording we fetched on 30 Nov 2026 lists a stable internet connection in the recommended minimum hardware for 1080p play, and it also mentions online dependencies when explaining why the lifetime add-on ended. The official homepage wording says you can play with up to 8 players local or online. We have not found a sentence on that official FAQ that describes a fully offline mode, so we do not claim one."),
        ("Can Square Golf be used without an internet connection?", "Official Square Golf FAQ wording, read 30 Nov 2026, is that an internet connection is required for certain functions, such as account login, software updates and online services, and that practice features, including the Driving Range, can be used without an internet connection. The same official FAQ asks you to keep a stable internet connection when using golf course simulation or online features."),
        ("Do Rapsodo shots save if the phone has no signal in the garage?", "Official Rapsodo golf FAQ wording, read 30 Nov 2026, is that if the mobile phone or tablet has an active internet connection (Wi-Fi or cellular), shots will sync to the cloud during the session, and that if you do not have an active internet connection, shots will begin syncing once the phone or tablet connects to the internet, with the MLM2PRO app left open during the sync."),
        ("What internet speed does official wording require?", "We have not found a published megabit-per-second figure on the official GSPro, Square Golf or Rapsodo pages we fetched on 30 Nov 2026. We therefore do not invent a speed. Official GSPro wording is a stable internet connection. Official Square Golf wording is a stable internet connection for golf course simulation or online features."),
    ],
    [
        ("/golf/gspro/", "GSPro", "Official Windows requirements, including the stable-internet line."),
        ("/golf/square-golf/", "Square Golf", "Official indoor and outdoor editions, with the same official internet FAQ."),
        ("/golf/golf-simulator-software/", "Simulator software", "Official software hubs, subscription notes and compatibility."),
        ("/golf/launch-monitor-ethernet-or-wifi/", "Ethernet or Wi-Fi", "Official wired and wireless connection notes for the launch monitor itself."),
        ("/golf/golf-simulator-computer-and-devices/", "Computers and devices", "Official PC, phone and tablet wording that sits next to these connection notes."),
        ("/golf/golf-simulator-running-costs/", "Running costs", "Dated software and membership prices, kept separate from internet-service bills."),
    ],
    """
<p class="lede">A home bay often sits in a garage or garden room where the Wi-Fi is weaker than in the house. Official pages do not all say the same thing about internet. Some list a stable connection as part of the computer requirement. Some split practice, which can be used offline, from account login, updates and course play. The wording below is from official pages fetched on 30 Nov 2026. We have not measured a connection, and we do not publish an invented speed.</p>
<h2>Official GSPro internet and online-play wording</h2>
<p>The official GSPro FAQ, fetched 30 Nov 2026, answers “What are the minimum and recommended system requirements?” with: GSPro requires a Windows PC (Windows 10 or Windows 11). Official recommended minimum hardware for 1080p play on that page includes 10 GB free space, a GTX 3060, 16 GB of memory, a stable internet connection, and an Ethernet port and/or Bluetooth depending on the launch monitor. The official GSPro site, fetched the same day, also states that you can play with up to 8 players local or online in stroke, scramble, Stableford, match play and alternate shot, and other official formats listed on that page. When explaining why the lifetime add-on ended, the official FAQ mentions course-building tools, user-created courses, online dependencies, launch-monitor updates and new features. We quote that official reason; we do not turn it into a claim that every shot needs the internet, or that every shot works offline.</p>
<h2>Official Square Golf internet wording</h2>
<p>The official Square Golf FAQ, fetched 30 Nov 2026, includes the question “Can I use Square Golf without an internet connection?”. The official answer is that an internet connection is required for certain functions, such as account login, software updates and online services, and that practice features, including the Driving Range, can be used without an internet connection. The same official answer asks you to keep a stable internet connection when using golf course simulation or online features. Official Square Golf course play still uses the credit-based system already described on [[link:/golf/square-golf/|Square Golf]]; this page does not change those official credit notes.</p>
<h2>Official Rapsodo cloud-sync wording</h2>
<p>The official Rapsodo golf FAQ, fetched 30 Nov 2026, says that if your mobile phone or tablet has an active internet connection (Wi-Fi or cellular), shots will sync to the cloud during the session. If you do not have an active internet connection, shots will begin syncing once your phone or tablet connects to the internet, and the MLM2PRO app must stay open during the sync process. That official wording is about shot storage and sync, not about a published megabit-per-second requirement.</p>
<h2>What we have not found, so we do not invent</h2>
<p>We have not quoted an official megabit-per-second figure for GSPro, Square Golf or Rapsodo, because the official pages we fetched do not publish one. We have also not quoted an official Awesome Golf or E6 CONNECT offline-mode sentence on this page, because we did not find a clear official internet requirement on the Awesome Golf downloads page or a clear official player-count sentence on the E6 Golf homepage we fetched on the same day. If a later official page publishes a speed or an offline mode, it can be added with a date. Connection type for the launch monitor itself (Ethernet, Wi-Fi or Bluetooth) is on [[link:/golf/launch-monitor-ethernet-or-wifi/|Ethernet or Wi-Fi]].</p>
<h2>Sources</h2>
<ul class="sources">
<li>GSPro official FAQ, fetched 30 Nov 2026: https://gsprogolf.com/faq</li>
<li>GSPro official site, fetched 30 Nov 2026: https://gsprogolf.com/</li>
<li>Square Golf official FAQ, fetched 30 Nov 2026: https://squaregolf.com/pages/faq-gq</li>
<li>Rapsodo official golf FAQ, fetched 30 Nov 2026: https://rapsodo.com/pages/frequently-asked-golf-questions-faq</li>
</ul>
""",
)


BOUNCE = _page(
    "/golf/impact-screen-distance-and-bounce-back/",
    "How far should a golf impact screen sit from the wall, and what official figures exist for bounce-back?",
    "Official SimSpace figures, read 30 Nov 2026, cover both the gap behind the screen and the distance you stand in front of it. The official SimSpace article “How Far Should Your Golf Impact Screen Be from the Wall?”, dated 16 January 2025, advises a minimum of 30 cm from the wall for a fully secured screen attached to a frame on all sides, and a minimum of 50 cm from the wall for a hanging screen attached only at the top. The official SimSpace care and use guide, fetched the same day, also says to install the screen at a distance of 12–16 inches from any wall, and, to reduce ball bounce-back, to stand at least 10–12 feet away from the screen. Those official figures are for SimSpace screens. Follow the maker of the screen you actually use if they publish a different clearance. We have not tested bounce-back.",
    "Golf impact screen distance and bounce-back (official figures)",
    "Screen distance and bounce-back",
    GOLF,
    "Official SimSpace wall-gap and standing-distance figures for a UK impact-screen bay, including the 16 January 2025 article. Not a bounce-back test.",
    [
        ("Why do two official SimSpace pages give slightly different wall gaps?", "The official 16 January 2025 article splits the gap by how the screen is installed: a minimum of 30 cm for a fully secured, frame-attached screen, and a minimum of 50 cm for a hanging screen attached only at the top. The official care and use guide, fetched 30 Nov 2026, says to install the screen 12–16 inches from any wall (about 30–41 cm). We quote both official pages, with their dates, and we do not merge them into a single invented number. Use the figure that matches how your screen is hung, and the current official page for the product you own."),
        ("How far should you stand from a SimSpace impact screen?", "The official SimSpace care and use guide, fetched 30 Nov 2026, says to stand at least 10–12 feet away from the screen to reduce ball bounce-back. That official standing distance is in front of the screen and is separate from the official gap behind it."),
        ("Do these official figures apply to every impact screen brand?", "No. They are official SimSpace figures for SimSpace screens. If your screen maker publishes a different wall gap or standing distance, follow that official page. We do not invent a generic bounce-back distance for other brands."),
    ],
    [
        ("/golf/impact-screen-care/", "Impact screen care", "The same official SimSpace 12–16 inch and 10–12 ft figures, plus official cleaning notes."),
        ("/golf/golf-simulator-impact-screens/", "Impact screens", "Dated screen sizes and how width changes projector distance."),
        ("/golf/golf-net-vs-impact-screen/", "Net vs impact screen", "When a net is the tighter-room path, kept next to official screen clearances."),
        ("/golf/golf-simulator-enclosures/", "Enclosures", "Official enclosure and side-protection pages that sit around the screen."),
        ("/golf/golf-simulator-safety-and-neighbours/", "Safety and neighbours", "Official indoor-only and neighbour notes, alongside official bounce-back distances."),
        ("/golf/tv-or-projector-for-a-golf-simulator/", "TV or projector", "Official display options if you are still choosing between a net-and-TV layout and a screen."),
    ],
    """
<p class="lede">Two distances matter on an impact-screen bay: the gap between the screen and the wall behind it, and how far you stand in front of it. Official SimSpace pages publish both. They are not the same measurement, and two official SimSpace pages describe the wall gap in slightly different ways. We quote both, with the dates we fetched them, and we do not invent a single merged figure. We have not measured bounce-back ourselves.</p>
<h2>Official SimSpace wall gap, by how the screen is installed</h2>
<p>The official SimSpace article “How Far Should Your Golf Impact Screen Be from the Wall?”, dated 16 January 2025 and fetched on 30 Nov 2026, says the gap depends on how the screen is installed:</p>
<ul>
<li>Fully secured screens, attached to a frame on all sides: the official article advises a minimum distance of 30 cm from the wall, so the screen has space to absorb impact without the ball rebounding excessively.</li>
<li>Hanging screens, attached only at the top and left to hang freely: the official article recommends a minimum distance of 50 cm from the wall, so there is space for the ball to slow down and to reduce the risk of damage.</li>
</ul>
<p>The same official article says that if the screen is too close to the wall, the ball may bounce back unpredictably or cause unnecessary damage. That is official SimSpace wording for SimSpace screens, not a test by us.</p>
<h2>Official SimSpace care-guide figures, fetched the same day</h2>
<p>The official SimSpace impact-screen care and use guide, fetched 30 Nov 2026, also tells you to install the screen at a distance of 12–16 inches from any wall to prevent damage. 12–16 inches is about 30–41 cm. The same official care guide says, for safety and to reduce ball bounce-back, to stand at least 10–12 feet away from the screen. It also says a more tensioned screen will result in greater bounce-back but reduced wear, while a looser screen will decrease bounce-back but may wear faster, and that the bottom of the screen should sit near the floor, with edges shielded from direct hits. We repeat that official tension wording without turning it into a setting or a rating.</p>
<p>Those official care-guide notes are already used on [[link:/golf/impact-screen-care/|impact screen care]]. This page exists so the wall-gap and standing-distance figures can be found in one place, including the later official article that splits 30 cm and 50 cm by install type.</p>
<h2>How this sits next to official hitting distances</h2>
<p>The official standing distance of at least 10–12 feet from a SimSpace screen is a bounce-back figure. It is not a replacement for official launch-monitor placement. Official Rapsodo golf FAQ wording, re-read 30 Nov 2026, is at least 8 ft from the ball to the net, plus 7.5 ft behind the ball for the device, a little more than 15 ft in total indoors. Official Garmin Approach R10 wording already cited on this site asks for at least 2.4 m (8 ft) of ball flight to the net indoors. If your screen maker and your launch-monitor maker publish different front-of-screen distances, use the larger official figure unless the maker of the product you own tells you otherwise in a current official guide.</p>
<p>A practice net is a different path, with different official clearances, on [[link:/golf/golf-net-vs-impact-screen/|net versus impact screen]] and [[link:/golf/golf-nets-for-the-garden/|garden nets]]. Side protection remains on [[link:/golf/side-netting-and-enclosure-padding/|side netting and padding]].</p>
<h2>Sources</h2>
<ul class="sources">
<li>SimSpace official article, How Far Should Your Golf Impact Screen Be from the Wall?, dated 16 January 2025, fetched 30 Nov 2026: https://simspacegolf.com/blogs/articles/how-far-should-your-golf-impact-screen-be-from-the-wall</li>
<li>SimSpace official Impact Screen Care &amp; Use Guide, fetched 30 Nov 2026: https://simspacegolf.com/blogs/articles/simspace-golf-impact-screen-care-use-guide</li>
<li>Rapsodo official golf FAQ, re-read 30 Nov 2026: https://rapsodo.com/pages/frequently-asked-golf-questions-faq</li>
<li>Official Garmin Approach R10 ball-flight distance already cited on this site, on [[link:/golf/garmin-approach-r10/|Garmin Approach R10]].</li>
</ul>
""",
)


ETHERNET = _page(
    "/golf/launch-monitor-ethernet-or-wifi/",
    "Should a golf launch monitor use Ethernet or Wi-Fi, on official maker pages?",
    "Official wording is specific to each model, and we do not invent a single rule for every unit. Official Uneekor EYE MINI LITE specifications, read 30 Nov 2026, list “PC Required Yes” and “Ethernet Yes”, and the official box contents include an Ethernet to USB-A adapter and an Ethernet LAN CAT-6 cable; the same official page says the device can only be used indoors. Official GSPro FAQ wording, read the same day, lists an Ethernet port and/or Bluetooth depending on the launch monitor in the recommended minimum hardware for 1080p play, next to a stable internet connection. Official Foresight GC3 wording already cited on this site lists Wi-Fi, Ethernet, USB-C and Bluetooth among the official connections. Official Rapsodo golf FAQ wording describes the phone or tablet's internet connection as Wi-Fi or cellular for cloud sync, and official MLM2XPRO wording mentions a Wi-Fi connection status on the small screen. Follow the current official guide for the unit you own.",
    "Ethernet or Wi-Fi for a golf launch monitor (official notes)",
    "Ethernet or Wi-Fi",
    GOLF,
    "Official Uneekor, GSPro, Foresight and Rapsodo connection wording for Ethernet, Wi-Fi and Bluetooth in a UK home bay. Not a network test.",
    [
        ("Does the Uneekor EYE MINI LITE need Ethernet and a PC?", "Official Uneekor EYE MINI LITE specifications, fetched 30 Nov 2026, list “PC Required Yes” and “Ethernet Yes”. The official box contents include an 8.5 ft power cable and adapter, an Ethernet to USB-A adapter and an Ethernet LAN CAT-6 cable. The same official page says the device can only be used indoors. Official recommended system requirements on that page start at Windows 11 Home or Pro (latest version) and an Intel Core i7 (12th generation or later) or an AMD equivalent; we quote that official table and have not tested a PC."),
        ("What does official GSPro wording say about Ethernet?", "The official GSPro FAQ, fetched 30 Nov 2026, lists “Ethernet port and/or BT depending on Launch Monitor” in the recommended minimum hardware for 1080p play, alongside a stable internet connection. That official line is about the PC's ports matching the launch monitor, not a claim that every GSPro device must be wired."),
        ("Is Wi-Fi officially enough for a Rapsodo unit?", "Official Rapsodo golf FAQ wording, fetched 30 Nov 2026, talks about the phone or tablet's internet connection as Wi-Fi or cellular when shots sync to the cloud. Official MLM2XPRO wording on the same FAQ mentions a Wi-Fi connection status on the small screen on top of the device. We have not found an official Rapsodo sentence that requires an Ethernet port for the MLM2PRO, so we do not invent one."),
    ],
    [
        ("/golf/uneekor/", "Uneekor", "Official EYE MINI LITE Ethernet, PC and indoor-only specifications."),
        ("/golf/foresight-gc3/", "Foresight GC3", "Official Wi-Fi, Ethernet, USB-C and Bluetooth connections already cited."),
        ("/golf/gspro/", "GSPro", "Official Windows requirements, including the Ethernet or Bluetooth line."),
        ("/golf/golf-simulator-internet-and-online-play/", "Internet and online play", "Official internet and cloud-sync wording, kept separate from the cable type."),
        ("/golf/launch-monitor-setup-and-alignment/", "Setup and alignment", "Official placement distances, after the connection type is clear."),
        ("/golf/golf-simulator-computer-and-devices/", "Computers and devices", "Official PC and device pages that these connections plug into."),
    ],
    """
<p class="lede">A launch monitor may talk to a PC, a phone, a tablet or a built-in screen, and official pages describe more than one kind of connection. Ethernet, Wi-Fi and Bluetooth are not interchangeable official requirements. This page only quotes the official connection wording we could re-read on 30 Nov 2026. It is not a network test, and it is not a ranking of wired versus wireless reliability.</p>
<h2>Official Uneekor EYE MINI LITE: PC and Ethernet</h2>
<p>The official Uneekor EYE MINI LITE product page, fetched 30 Nov 2026, lists these specifications: PC required, yes; Ethernet, yes; a hitting zone of 12 in by 8 in; and space-requirement wording that the device can only be used indoors, with enough space to swing a driver safely. Official box contents on the same page include an 8.5 ft power cable and adapter, an Ethernet to USB-A adapter, and an Ethernet LAN CAT-6 cable. Official recommended system requirements on that page include Windows 11 Home or Pro (latest version) and an Intel Core i7 (12th generation or later) or an AMD Ryzen equivalent. We quote the official table; we have not tested a computer against it. Dated official UK prices stay on the [[link:/golf/uneekor/|Uneekor]] hub.</p>
<h2>Official GSPro wording: Ethernet, Bluetooth, or both, depending on the monitor</h2>
<p>The official GSPro FAQ, fetched 30 Nov 2026, lists “Ethernet port and/or BT depending on Launch Monitor” in the recommended minimum hardware for 1080p play. The same official list includes a stable internet connection, which is about the PC's path to the software service, not about the cable to the launch monitor. Those two official lines should not be collapsed into one invented requirement. Official internet wording is gathered on [[link:/golf/golf-simulator-internet-and-online-play/|internet and online play]]. Official supported-monitor notes stay on [[link:/golf/gspro/|GSPro]].</p>
<h2>Official Foresight and Rapsodo connection notes</h2>
<p>Official Foresight GC3 wording already cited on this site, from the official GC3 specification table, lists Wi-Fi, Ethernet, USB-C and Bluetooth among the unit's connections, together with a 7 x 10 in hitting zone. Official details stay on [[link:/golf/foresight-gc3/|Foresight GC3]]. Official Rapsodo golf FAQ wording, fetched 30 Nov 2026, describes shot sync over the phone or tablet's internet connection as Wi-Fi or cellular, and official MLM2XPRO wording on the same FAQ mentions a Wi-Fi connection and battery status on the small screen on top of the device. We have not found an official Ethernet requirement for the MLM2PRO on that FAQ, so we do not add one.</p>
<p>If your garage Wi-Fi is weak, that may affect official cloud-sync features on a phone or tablet, which is a different issue from a camera unit that officially lists Ethernet. Run a cable only where the official guide for your unit asks for one, and treat power and trailing leads in a garage as an electrical job on [[link:/golf/garage-electrics-for-a-golf-simulator/|garage electrics]].</p>
<h2>Sources</h2>
<ul class="sources">
<li>Uneekor official EYE MINI LITE product page, fetched 30 Nov 2026: https://uneekor.com/en-gb/products/eye-mini-lite-standalone</li>
<li>GSPro official FAQ, fetched 30 Nov 2026: https://gsprogolf.com/faq</li>
<li>Official Foresight GC3 specification table already cited on this site, on [[link:/golf/foresight-gc3/|Foresight GC3]].</li>
<li>Rapsodo official golf FAQ, fetched 30 Nov 2026: https://rapsodo.com/pages/frequently-asked-golf-questions-faq</li>
</ul>
""",
)


OUTDOOR = _page(
    "/golf/indoor-or-outdoor-launch-monitors/",
    "Which golf launch monitors are officially indoor-only, and which official pages allow outdoor use?",
    "Official wording differs by model, and an official indoor-only unit should not be treated as an outdoor practice monitor. Official Square Golf FAQ wording, read 30 Nov 2026, is that the HOME Edition is designed for indoor use only and is not recommended for outdoor operation, while the OMNI Edition supports both indoor and outdoor use; the same official FAQ says to avoid strong direct sunlight entering the OMNI cameras. Official Uneekor EYE MINI LITE wording on the official product page, read the same day, is that the device can only be used indoors. Official Rapsodo golf FAQ wording says the device can be used indoors and outdoors: choose Net (“Indoors or Outdoors”) when you hit into a net, or Range (“Outdoors (full ball flight)”) when you watch the full flight, with spin shown only in Net with an RPT ball. Official Garmin wording already cited on this site, from the official 17 October 2025 Garmin blog, says the Approach R50 can measure total spin and spin axis indoors and outdoors. Official Bushnell LPi wording already cited on this site describes that model as indoor-only. We have not tested any unit outdoors.",
    "Indoor or outdoor golf launch monitors (official maker wording, UK)",
    "Indoor or outdoor use",
    GOLF,
    "Official Square, Uneekor, Rapsodo, Garmin and Bushnell wording on indoor-only and outdoor use for a UK garden or garage bay. Not a weather test.",
    [
        ("Can the Square Golf HOME Edition be used in the garden?", "Official Square Golf FAQ wording, fetched 30 Nov 2026, is that the HOME Edition is designed for indoor use only and is not recommended for outdoor operation. The same official FAQ says the OMNI Edition supports both indoor and outdoor use, and that when you use the OMNI outdoors you should avoid placing the device where strong direct sunlight enters the camera lenses."),
        ("Can a Rapsodo MLM2PRO be used outdoors?", "Official Rapsodo golf FAQ wording, fetched 30 Nov 2026, is yes. In Session Setup, choose Net (“Indoors or Outdoors”) when you hit into a net, or Range (“Outdoors (full ball flight)”) when you watch the full flight. The same official FAQ says spin is shown only in Net with an RPT ball. Official indoor space figures on that page remain at least 8 ft from the ball to the net and 7.5 ft behind the ball for the device."),
        ("Is an official outdoor unit a substitute for a dry indoor bay?", "No. Official outdoor-use wording is about whether that model may be used outside at all. Official SkyTrak care notes already cited on this site still say not to allow the unit to get wet and not to expose it to extreme temperatures. Official Electrical Safety First wording already used on this site still applies to outdoor leads. A pop-up net in the garden is planned on [[link:/golf/golf-nets-for-the-garden/|garden nets]], and a dry enclosed garden room is planned on [[link:/golf/golf-simulator-garden-room/|garden rooms and sheds]]."),
    ],
    [
        ("/golf/golf-nets-for-the-garden/", "Garden nets", "Dated net sizes for outdoor practice, next to these official indoor-only notes."),
        ("/golf/golf-simulator-garden-room/", "Garden room or shed", "Official indoor-only and electrical notes for an enclosed garden building."),
        ("/golf/square-golf/", "Square Golf", "Official HOME and OMNI differences, including the indoor and outdoor split."),
        ("/golf/rapsodo-mlm2pro/", "Rapsodo MLM2PRO", "Official indoor distances and the same official indoor-and-outdoor FAQ."),
        ("/golf/uneekor/", "Uneekor", "Official EYE MINI LITE indoor-only specification."),
        ("/golf/golf-simulator-planning-permission/", "Planning permission", "Official England outbuilding limits if you are building a garden room instead of practising on the lawn."),
    ],
    """
<p class="lede">“Can I put a golf simulator outdoors?” is a different question from “which official pages allow this launch monitor outside?”. A garden net can be the practice path when the weather is dry. An official indoor-only camera unit still has to stay inside. The wording below is from official maker pages fetched or re-read on 30 Nov 2026. We have not tested a unit in a garden, and we do not invent weather limits that a maker has not published.</p>
<h2>Official indoor-only wording</h2>
<p>Official Square Golf FAQ wording, fetched 30 Nov 2026, is that the HOME Edition is designed exclusively for indoor use, is designed for indoor use only, and is not recommended for outdoor operation. Official Square Golf HOME UK product-page wording already cited on this site also asks you to keep the unit out of direct sunlight. Official Uneekor EYE MINI LITE wording, fetched the same day, is: “This device can only be used indoors.” Official Bushnell LPi wording already cited on this site describes the LPi as indoor-only, and is not the official wording for the outdoor Launch Pro model. If a unit is officially indoor-only, a garden session is the wrong place for it, even if the swing would fit.</p>
<h2>Official pages that allow outdoor use, with the official limits attached</h2>
<p>Official Square Golf FAQ wording says the OMNI Edition supports both indoor and outdoor use, has a built-in display, and, when used outdoors, should not be placed where strong direct sunlight enters the camera lenses, because that may affect measurement performance. Official Rapsodo golf FAQ wording, fetched 30 Nov 2026, answers “Can I use the device indoors and outdoors?” with yes. Official Session Setup wording on that FAQ is Net (“Indoors or Outdoors”) when you hit into a net, or Range (“Outdoors (full ball flight)”) when you watch the full flight, and spin is shown only in Net with an RPT ball. Official Garmin wording already cited on this site, from the official Garmin blog dated 17 October 2025, says the Approach R50 can measure total spin and spin axis indoors and outdoors and can be used with any type of golf ball, while indoor radar spin measurement on the Approach R10 uses Titleist RCT balls. Those official Garmin notes are on [[link:/golf/garmin-approach-r10-vs-r50/|Garmin R10 vs R50]].</p>
<h2>Official care and electrical notes still apply outside</h2>
<p>Official SkyTrak ST MAX care notes already cited on this site say not to allow the unit to get wet and not to expose it to extreme temperatures. Official Electrical Safety First wording already used on this site is that outdoor extension leads, reels and connectors should be suitable for outdoor use and weather-resistant; a new supply to a garden room should be planned with a [[link:/golf/garage-electrics-for-a-golf-simulator/|registered electrician]]. Bring portable electronics back indoors after a session if the air is wet or freezing, in line with those official care notes, rather than leaving an official outdoor-capable unit out in the weather overnight unless the official guide for that unit says otherwise.</p>
<p>A pop-up net or cage, a hitting mat and a portable launch monitor that is officially allowed outdoors are the usual garden path; checked net sizes are on [[link:/golf/golf-nets-for-the-garden/|garden nets]]. A dry, enclosed garden room is a different path, planned like any other indoor bay, on [[link:/golf/golf-simulator-garden-room/|garden rooms and sheds]], with official England outbuilding limits on [[link:/golf/golf-simulator-planning-permission/|planning permission]].</p>
<h2>Sources</h2>
<ul class="sources">
<li>Square Golf official FAQ, fetched 30 Nov 2026: https://squaregolf.com/pages/faq-gq</li>
<li>Uneekor official EYE MINI LITE product page, fetched 30 Nov 2026: https://uneekor.com/en-gb/products/eye-mini-lite-standalone</li>
<li>Rapsodo official golf FAQ, fetched 30 Nov 2026: https://rapsodo.com/pages/frequently-asked-golf-questions-faq</li>
<li>Official Garmin blog, 17 October 2025, already cited on this site: https://www.garmin.com/en-US/blog/outdoor/3-key-differences-between-garmin-approach-r50-and-r10/</li>
<li>Official Bushnell LPi indoor-only wording already cited on this site, on [[link:/golf/bushnell-lpi-vs-garmin-r50/|Bushnell LPi vs Garmin R50]].</li>
<li>Official SkyTrak ST MAX care notes already cited on this site, on [[link:/golf/golf-simulator-garden-room/|garden rooms and sheds]].</li>
</ul>
""",
)


ROUND16_PAGES = [PLANNING, TVPROJ, INTERNET, BOUNCE, ETHERNET, OUTDOOR]


def _insert_before_sources(body, html):
    body = body or ""
    marker = "<h2>Sources</h2>"
    if html.strip() in body:
        return body
    if marker in body:
        return body.replace(marker, html + "\n" + marker, 1)
    return body + html


def _add_related(page, rows):
    rel = list(page.get("related") or [])
    have = {r[0] for r in rel}
    for row in rows:
        if row[0] not in have and row[0] != page.get("path"):
            rel.append(row)
            have.add(row[0])
    page["related"] = rel


def apply_round16_links(pages):
    """Add hub tiles, inbound paragraphs and related links for Round 16 pages."""
    by = {p["path"]: p for p in pages}

    golf = by.get("/golf/")
    if golf and "/golf/golf-simulator-planning-permission/" not in (golf.get("body") or ""):
        needle = (
            '<a class="card tile" href="[[BP]]/golf/golf-simulator-in-a-conservatory/">'
            "<div><h3>Conservatory bay</h3>"
            "<p>Official sunlight and indoor-only notes for a glass room, plus the same official space figures.</p></div>"
            '<span class="tile-cta">Read conservatory notes &rarr;</span></a>'
        )
        extra = needle + """
<a class="card tile" href="[[BP]]/golf/golf-simulator-planning-permission/"><div><h3>Planning permission</h3><p>Official England outbuilding limits for a garden room or shed, next to official ceiling figures. Not legal advice.</p></div><span class="tile-cta">Read official limits &rarr;</span></a>
<a class="card tile" href="[[BP]]/golf/tv-or-projector-for-a-golf-simulator/"><div><h3>TV or projector</h3><p>Official Awesome Golf, Garmin and GSPro wording on a TV, tablet, built-in screen or projector.</p></div><span class="tile-cta">Read display notes &rarr;</span></a>
<a class="card tile" href="[[BP]]/golf/golf-simulator-internet-and-online-play/"><div><h3>Internet and online play</h3><p>Official GSPro, Square Golf and Rapsodo wording on connections, cloud sync and online play.</p></div><span class="tile-cta">Read official internet notes &rarr;</span></a>
<a class="card tile" href="[[BP]]/golf/impact-screen-distance-and-bounce-back/"><div><h3>Screen distance and bounce-back</h3><p>Official SimSpace wall-gap and standing-distance figures, including the 16 January 2025 article.</p></div><span class="tile-cta">Read official distances &rarr;</span></a>
<a class="card tile" href="[[BP]]/golf/launch-monitor-ethernet-or-wifi/"><div><h3>Ethernet or Wi-Fi</h3><p>Official Uneekor, GSPro, Foresight and Rapsodo connection wording, kept model by model.</p></div><span class="tile-cta">Read official connections &rarr;</span></a>
<a class="card tile" href="[[BP]]/golf/indoor-or-outdoor-launch-monitors/"><div><h3>Indoor or outdoor use</h3><p>Official indoor-only and outdoor-use wording from Square, Uneekor, Rapsodo, Garmin and Bushnell.</p></div><span class="tile-cta">Read official use notes &rarr;</span></a>
"""
        if needle in golf["body"]:
            golf["body"] = golf["body"].replace(needle, extra, 1)

    extras = {
        "/golf/golf-simulator-garden-room/": (
            "<p>Official England outbuilding limits, including the official 2.5-metre height cap within two metres of a boundary, are on [[link:/golf/golf-simulator-planning-permission/|planning permission for a garden golf bay]]. That page is a reading of official Planning Portal and GOV.UK sources, not legal advice. Official indoor-only and outdoor-use wording for individual launch monitors is gathered on [[link:/golf/indoor-or-outdoor-launch-monitors/|indoor or outdoor launch monitors]].</p>",
            [
                ("/golf/golf-simulator-planning-permission/", "Planning permission", "Official England outbuilding limits, next to official ceiling figures."),
                ("/golf/indoor-or-outdoor-launch-monitors/", "Indoor or outdoor use", "Official HOME, OMNI, Uneekor, Rapsodo and Garmin wording."),
            ],
        ),
        "/golf/planning-a-home-golf-simulator/": (
            "<p>If the plan is a new garden room or shed in England, official outbuilding limits are on [[link:/golf/golf-simulator-planning-permission/|planning permission]]. That official 2.5-metre boundary-height cap is lower than the official 9 ft ceiling figures already cited on this site, so the building and the swing still need to be measured separately.</p>",
            [("/golf/golf-simulator-planning-permission/", "Planning permission", "Official Planning Portal and Class E limits for England. Not legal advice.")],
        ),
        "/golf/golf-simulator-ceiling-height/": (
            "<p>If you are building a new garden room in England, official permitted-development height limits, including 2.5 metres within two metres of a boundary, are on [[link:/golf/golf-simulator-planning-permission/|planning permission]]. Compare those official limits with the official maker ceiling figures on this page before you treat the building as a driver bay.</p>",
            [("/golf/golf-simulator-planning-permission/", "Planning permission", "Official England outbuilding height limits set next to official ceiling figures.")],
        ),
        "/golf/golf-simulator-computer-and-devices/": (
            "<p>Official wording on using a TV, a tablet, a built-in screen or a projector is gathered on [[link:/golf/tv-or-projector-for-a-golf-simulator/|TV or projector]]. Official internet, cloud-sync and online-play wording is on [[link:/golf/golf-simulator-internet-and-online-play/|internet and online play]]. Official Ethernet, Wi-Fi and Bluetooth notes are on [[link:/golf/launch-monitor-ethernet-or-wifi/|Ethernet or Wi-Fi]].</p>",
            [
                ("/golf/tv-or-projector-for-a-golf-simulator/", "TV or projector", "Official Awesome Golf, Garmin and GSPro display wording."),
                ("/golf/golf-simulator-internet-and-online-play/", "Internet and online play", "Official GSPro, Square Golf and Rapsodo connection wording."),
                ("/golf/launch-monitor-ethernet-or-wifi/", "Ethernet or Wi-Fi", "Official wired and wireless notes for the launch monitor itself."),
            ],
        ),
        "/golf/impact-screen-care/": (
            "<p>Official SimSpace wall-gap figures, including the official 16 January 2025 article that splits 30 cm and 50 cm by how the screen is installed, plus the official 10–12 ft standing distance, are now gathered on [[link:/golf/impact-screen-distance-and-bounce-back/|impact screen distance and bounce-back]].</p>",
            [("/golf/impact-screen-distance-and-bounce-back/", "Screen distance and bounce-back", "Official SimSpace wall-gap and standing-distance figures in one place.")],
        ),
        "/golf/golf-simulator-impact-screens/": (
            "<p>Official SimSpace distances from the wall, and the official standing distance used to reduce bounce-back, are on [[link:/golf/impact-screen-distance-and-bounce-back/|impact screen distance and bounce-back]].</p>",
            [("/golf/impact-screen-distance-and-bounce-back/", "Screen distance and bounce-back", "Official SimSpace 30 cm, 50 cm, 12–16 inch and 10–12 ft figures.")],
        ),
        "/golf/golf-net-vs-impact-screen/": (
            "<p>If you choose an impact screen, official SimSpace wall-gap and standing-distance figures are on [[link:/golf/impact-screen-distance-and-bounce-back/|impact screen distance and bounce-back]]. Official wording on a TV or tablet beside a net, rather than a projector on a screen, is on [[link:/golf/tv-or-projector-for-a-golf-simulator/|TV or projector]].</p>",
            [
                ("/golf/impact-screen-distance-and-bounce-back/", "Screen distance and bounce-back", "Official SimSpace clearances for the screen path."),
                ("/golf/tv-or-projector-for-a-golf-simulator/", "TV or projector", "Official display wording for a net-and-TV layout."),
            ],
        ),
        "/golf/gspro/": (
            "<p>Official GSPro wording on a stable internet connection, Ethernet or Bluetooth depending on the launch monitor, and play with up to 8 players local or online, is gathered on [[link:/golf/golf-simulator-internet-and-online-play/|internet and online play]] and [[link:/golf/launch-monitor-ethernet-or-wifi/|Ethernet or Wi-Fi]]. Official wording that GSPro needs a Windows PC, not a TV or iPad app, is on [[link:/golf/tv-or-projector-for-a-golf-simulator/|TV or projector]].</p>",
            [
                ("/golf/golf-simulator-internet-and-online-play/", "Internet and online play", "Official stable-internet and up-to-8-players wording."),
                ("/golf/launch-monitor-ethernet-or-wifi/", "Ethernet or Wi-Fi", "Official Ethernet or Bluetooth line from the same GSPro FAQ."),
                ("/golf/tv-or-projector-for-a-golf-simulator/", "TV or projector", "Official GSPro Windows-only wording next to official tablet and HDMI paths."),
            ],
        ),
        "/golf/awesome-golf/": (
            "<p>Official Awesome Golf downloads wording on HDMI, AirPlay and Chromecast to a TV or projector, and official Windows, macOS and iOS system figures from 30 Nov 2026, is on [[link:/golf/tv-or-projector-for-a-golf-simulator/|TV or projector]].</p>",
            [("/golf/tv-or-projector-for-a-golf-simulator/", "TV or projector", "Official five-platform and casting wording, dated 30 Nov 2026.")],
        ),
        "/golf/square-golf/": (
            "<p>Official Square Golf FAQ wording on indoor-only HOME use, outdoor OMNI use, and using the Driving Range without an internet connection, is gathered on [[link:/golf/indoor-or-outdoor-launch-monitors/|indoor or outdoor launch monitors]] and [[link:/golf/golf-simulator-internet-and-online-play/|internet and online play]].</p>",
            [
                ("/golf/indoor-or-outdoor-launch-monitors/", "Indoor or outdoor use", "Official HOME and OMNI indoor and outdoor wording."),
                ("/golf/golf-simulator-internet-and-online-play/", "Internet and online play", "Official Square FAQ wording on login, updates and offline practice."),
            ],
        ),
        "/golf/golf-nets-for-the-garden/": (
            "<p>A garden net only works with a launch monitor that is officially allowed outdoors. Official indoor-only and outdoor-use wording is on [[link:/golf/indoor-or-outdoor-launch-monitors/|indoor or outdoor launch monitors]].</p>",
            [("/golf/indoor-or-outdoor-launch-monitors/", "Indoor or outdoor use", "Official Square, Uneekor, Rapsodo, Garmin and Bushnell wording.")],
        ),
        "/golf/golf-simulator-software/": (
            "<p>Official internet, cloud-sync and online-play wording for GSPro, Square Golf and Rapsodo is on [[link:/golf/golf-simulator-internet-and-online-play/|internet and online play]]. Official wording on a TV, tablet or projector as the display is on [[link:/golf/tv-or-projector-for-a-golf-simulator/|TV or projector]].</p>",
            [
                ("/golf/golf-simulator-internet-and-online-play/", "Internet and online play", "Official connection and online-play wording, software by software."),
                ("/golf/tv-or-projector-for-a-golf-simulator/", "TV or projector", "Official Awesome Golf, Garmin and GSPro display wording."),
            ],
        ),
        "/golf/launch-monitor-setup-and-alignment/": (
            "<p>Official Ethernet, Wi-Fi and Bluetooth wording, including official Uneekor EYE MINI LITE Ethernet and PC requirements, is on [[link:/golf/launch-monitor-ethernet-or-wifi/|Ethernet or Wi-Fi]].</p>",
            [("/golf/launch-monitor-ethernet-or-wifi/", "Ethernet or Wi-Fi", "Official connection type notes, kept separate from placement distances.")],
        ),
        "/golf/start-here/": (
            "<p>New official-source notes from 30 Nov 2026: [[link:/golf/golf-simulator-planning-permission/|planning permission for a garden room or shed]] (England official limits, not legal advice), [[link:/golf/tv-or-projector-for-a-golf-simulator/|TV, tablet or projector]], [[link:/golf/golf-simulator-internet-and-online-play/|internet and online play]], [[link:/golf/impact-screen-distance-and-bounce-back/|impact screen distance and bounce-back]], [[link:/golf/launch-monitor-ethernet-or-wifi/|Ethernet or Wi-Fi]], and [[link:/golf/indoor-or-outdoor-launch-monitors/|indoor or outdoor launch monitors]].</p>",
            [
                ("/golf/golf-simulator-planning-permission/", "Planning permission", "Official England outbuilding limits. Not legal advice."),
                ("/golf/tv-or-projector-for-a-golf-simulator/", "TV or projector", "Official display wording for a TV, tablet or projector."),
            ],
        ),
        "/golf/room-size-guide/": (
            "<p>Official SimSpace wall-gap and standing-distance figures, which add depth behind and in front of an impact screen, are on [[link:/golf/impact-screen-distance-and-bounce-back/|impact screen distance and bounce-back]]. Official England outbuilding height limits, if you are building a garden room, are on [[link:/golf/golf-simulator-planning-permission/|planning permission]].</p>",
            [
                ("/golf/impact-screen-distance-and-bounce-back/", "Screen distance and bounce-back", "Official SimSpace clearances that add to room depth."),
                ("/golf/golf-simulator-planning-permission/", "Planning permission", "Official outbuilding height limits to compare with official ceiling figures."),
            ],
        ),
    }
    for path, (html, rel) in extras.items():
        page = by.get(path)
        if not page:
            continue
        if html:
            page["body"] = _insert_before_sources(page.get("body") or "", html)
        _add_related(page, rel)
