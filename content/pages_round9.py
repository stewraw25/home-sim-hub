# Round 9: software hubs, projector hubs, and start-here pillars.
# Official compatibility and dated official prices only. No blocked superlatives.

GOLF = [("Home golf", "/golf/")]
RACE = [("Sim racing", "/racing/")]
COMPARE = [("Compare", "/compare/")]

def _page(path, q, a, title, short, crumbs, desc, faq, related, body):
    return dict(path=path, direct_answer=(q, a), title=title, short=short, crumbs=crumbs,
                type="article", description=desc, faq=faq, related=related, body=body)

GSPRO = _page(
    "/golf/gspro/",
    "Which launch monitors on this site does GSPro officially support?",
    "On the official GSPro supported-devices page, read on 30 Nov 2026, the list includes Garmin Approach R10 and R50, Rapsodo MLM2PRO, Square (Home) and Square Omni, Uneekor EYE MINI and EYE MINI LITE, Foresight GC3, Bushnell Launch Pro, and FlightScope Mevo+. SkyTrak is named on that page as an example of a unit that is not on the official list. Shot Scope LM1 is not on the list. GSPro official page states the subscription as $250 a year, for Windows 10 or Windows 11 only, not for Mac or iOS.",
    "GSPro golf simulator software: official support and price (UK)",
    "GSPro", GOLF,
    "Official GSPro launch-monitor support, Windows-only system notes, and the $250 a year price, all read from GSPro's own page on 30 Nov 2026.",
    [
        ("How much does GSPro cost?", "The official GSPro page we read on 30 Nov 2026 states $250 a year. We have not converted that figure to sterling. Official Bushnell Launch Pro pages already cited on this site also mention GSPro at $250 a year, which requires an active Gold membership for that unit."),
        ("Does official GSPro support include SkyTrak?", "No. The official supported-devices list we read on 30 Nov 2026 does not include SkyTrak. The same page names SkyTrak as an example of a unit that is not officially supported, and asks owners to tell those companies they want official support. GSPro also describes an open interface that other people can use to write their own connections; that is not the same as official support."),
        ("Do some units need a maker plan as well as GSPro?", "Yes, on GSPro official page. Foresight GC3, GCQuad and GCHawk users are required to have FSX 2020 or FSX Play. Bushnell Launch Pro users are required to have a Gold membership. Uneekor units are required to have an active Uneekor Pro Package. The Rapsodo MLM2PRO is required to have the paid Rapsodo membership named on that GSPro page. Check each maker current terms for the cash figure."),
        ("Does GSPro run on a Mac or an iPhone?", "No. The official GSPro FAQ we read on 30 Nov 2026 says it is only available for Windows PCs, and names Windows 10 or Windows 11."),
    ],
    [
        ("/compare/golf-simulator-software-compatibility/", "Software compatibility", "Official lists for GSPro, E6 CONNECT, Awesome Golf and TGC 2019."),
        ("/golf/golf-simulator-software/", "Golf simulator software", "The overview of maker apps and third-party licences."),
        ("/golf/golf-simulator-running-costs/", "Running costs", "Official membership and credit prices we have dated."),
    ],
    """<p class="lede">GSPro is third-party golf simulator software that runs on a Windows PC. The facts below come from the official GSPro page we read on 30 Nov 2026. We have not tested GSPro, and we do not rank it against other software.</p>
<h2>Official subscription price, dated 30 Nov 2026</h2>
<p>The official GSPro page states <strong>$250 a year</strong>. We have not converted that figure to sterling, and we have not recorded a UK store price. The same page says a previous lifetime add-on is no longer available, and that existing lifetime licences continue to work. Official Bushnell Launch Pro pages already cited on [[link:/golf/golf-simulator-running-costs/|running costs]] also mention GSPro at $250 a year, with an active Gold membership required for that unit.</p>
<h2>Official support for units on this site</h2>
<p>The official GSPro supported-devices list we read on 30 Nov 2026 includes the following models that we also cover:</p>
<div class="tbl"><table>
<thead><tr><th>Launch monitor on this site</th><th>On the official GSPro list, 30 Nov 2026</th><th>Extra maker requirement named by GSPro</th></tr></thead>
<tbody>
<tr><td>[[link:/golf/garmin-approach-r10/|Garmin Approach R10]]</td><td>Yes (Garmin R10)</td><td>None named on the GSPro page</td></tr>
<tr><td>[[link:/golf/garmin-approach-r50/|Garmin Approach R50]]</td><td>Yes (Garmin R50)</td><td>None named on the GSPro page</td></tr>
<tr><td>[[link:/golf/rapsodo-mlm2pro/|Rapsodo MLM2PRO]]</td><td>Yes</td><td>The paid Rapsodo membership named on the GSPro page. We have not recorded a dated official Rapsodo cash figure</td></tr>
<tr><td>Square Golf Home</td><td>Yes, as Square (Home). Square Omni is listed separately</td><td>None named on the GSPro page. The Square official FAQ also lists GSPro, with a separate third-party licence</td></tr>
<tr><td>[[link:/golf/uneekor/|Uneekor EYE MINI and EYE MINI LITE]]</td><td>Yes</td><td>An active Uneekor Pro Package, on the GSPro page</td></tr>
<tr><td>[[link:/golf/foresight-gc3/|Foresight GC3]]</td><td>Yes</td><td>FSX 2020 or FSX Play, on the GSPro page</td></tr>
<tr><td>[[link:/golf/bushnell-launch-pro/|Bushnell Launch Pro]]</td><td>Yes</td><td>A Gold membership, on the GSPro page</td></tr>
<tr><td>FlightScope Mevo+</td><td>Yes. Mevo Gen2 is listed separately</td><td>None named on the GSPro page. A FlightScope hardware fee is already described as not required on the software overview, but the GSPro licence is still separate</td></tr>
<tr><td>[[link:/golf/skytrak-st-max/|SkyTrak ST MAX]]</td><td>No. The official page names SkyTrak as a unit that is not on the list</td><td>Not applicable. Any unofficial connection is not official GSPro support</td></tr>
<tr><td>[[link:/golf/shot-scope-lm1-vs-garmin-r10/|Shot Scope LM1]]</td><td>Not on the official list we read</td><td>We do not claim support</td></tr>
</tbody>
</table></div>
<h2>Windows PC only</h2>
<p>Official GSPro wording is that the software is only available for Windows PCs, and the FAQ names Windows 10 or Windows 11. The same page lists recommended PC hardware for 1080p and 4K play. We have not tested those specifications, and we do not repeat marketing claims from the page.</p>
<p>The wider software picture, including maker apps, is on [[link:/golf/golf-simulator-software/|golf simulator software]]. A matrix for other platforms is on [[link:/compare/golf-simulator-software-compatibility/|software compatibility]].</p>
<h2>Sources</h2><ul class="sources">
<li>GSPro official page (supported devices, $250 a year, Windows 10 or 11, maker prerequisites), read 30 Nov 2026: https://gsprogolf.com/supported-launch-monitors/index.html</li>
<li>Square Golf official FAQ (third-party software, including GSPro): https://squaregolf.com/pages/faq-gq</li>
<li>Bushnell Launch Pro official page (GSPro $250 a year and Gold membership note): https://www.bushnellgolf.com/products/launch-pro</li>
</ul>"""
)

E6 = _page(
    "/golf/e6-connect/",
    "Which launch monitors does official E6 CONNECT documentation list?",
    "The official E6 CONNECT manual supported-devices section lists FlightScope X3, X2 and Xi, SkyTrak (by that name), Uneekor/QED, and several other tracking systems that we do not sell pages for. It does not name Mevo+, Garmin R10 or R50, Rapsodo MLM2PRO, Square Golf or Shot Scope LM1 in that section. Square Golf official FAQ, already cited on this site, lists E6 CONNECT as compatible with Square, with a separate third-party licence. We have not recorded a dated official E6 CONNECT subscription price.",
    "E6 CONNECT golf software: official device list (UK)",
    "E6 CONNECT", GOLF,
    "What the official E6 CONNECT manual lists, what Square official FAQ adds, and a clear note that we have not recorded a dated official E6 price.",
    [
        ("Have you recorded an official E6 CONNECT price?", "No. We have not recorded a dated cash figure from an official TruGolf or E6 CONNECT store page, so we do not quote one. Check the official E6 CONNECT site for the current plan that applies to your launch monitor."),
        ("Does the official E6 CONNECT manual list the Garmin R10 or R50?", "Not in the supported-devices section we cite. We do not add retailer claims to that list. Confirm the current official manual or TruGolf support before you buy software for those units."),
        ("Is SkyTrak ST MAX on the official E6 list?", "The official manual lists SkyTrak by that name. It does not say ST MAX. We have not confirmed whether that wording includes ST MAX, so we do not claim that it does."),
    ],
    [
        ("/compare/golf-simulator-software-compatibility/", "Software compatibility", "Official lists side by side."),
        ("/golf/gspro/", "GSPro", "Official GSPro support and the dated $250 a year price."),
        ("/golf/golf-simulator-software/", "Golf simulator software", "The overview of maker apps and third-party licences."),
    ],
    """<p class="lede">E6 CONNECT is golf simulator software from TruGolf. The device list below is from the official E6 CONNECT manual. Where a launch-monitor maker, not that manual, is the source, we say so. We have not tested the software.</p>
<h2>Official manual list</h2>
<p>Section 12 of the official E6 CONNECT manual lists these tracking systems: Ernest Sports ES16 and ES2020; FlightScope X3, X2 and Xi; GPRO; GSA; GTS; Pro Sim; ProTee United; SkyTrak; Smart Golf; Tittle X; TrackMan 3e and 4; TruGolf TruFlight, TruFlight 2, TruTrack, TruTrack 2 and TruGolf Home Swing Studio; and Uneekor/QED.</p>
<div class="tbl"><table>
<thead><tr><th>Unit or brand on this site</th><th>What we can cite</th></tr></thead>
<tbody>
<tr><td>SkyTrak</td><td>The official manual lists SkyTrak. It does not name ST MAX. We do not claim that the wording includes ST MAX</td></tr>
<tr><td>Uneekor</td><td>The official manual lists Uneekor/QED. See the [[link:/golf/uneekor/|Uneekor hub]] for models we cover</td></tr>
<tr><td>FlightScope Mevo+</td><td>The official manual lists FlightScope X3, X2 and Xi, not Mevo+ by name. FlightScope materials already cited on this site say Mevo+ can include E6 courses. Those are two different statements</td></tr>
<tr><td>Square Golf Home</td><td>Not named in that official manual section. Square Golf official FAQ lists E6 CONNECT as compatible, with a separate third-party licence</td></tr>
<tr><td>Garmin R10 and R50, Rapsodo MLM2PRO, Shot Scope LM1, Bushnell Launch Pro, Foresight GC3</td><td>Not named in that official manual section. We do not add retailer lists. Check the current official manual or TruGolf support</td></tr>
</tbody>
</table></div>
<h2>Price</h2>
<p>We have not recorded a dated official E6 CONNECT subscription price, so we do not quote one. Official SkyTrak, Square credit, GSPro and Bushnell figures that we have dated are on [[link:/golf/golf-simulator-running-costs/|running costs]].</p>
<p>The official manual also describes a Settings, Simulator, Tracking System path for connecting a listed device. Follow that manual for the unit you own, not a general summary here.</p>
<h2>Sources</h2><ul class="sources">
<li>Official E6 CONNECT manual, supported devices (section 12): https://connect.e6golf.com/e6-connect/manual/</li>
<li>Square Golf official FAQ (third-party software, including E6 CONNECT): https://squaregolf.com/pages/faq-gq</li>
</ul>"""
)

AWESOME = _page(
    "/golf/awesome-golf/",
    "Which launch monitors does Awesome Golf officially support, and what does it cost in the UK?",
    "The official Awesome Golf launch-monitor page, read on 30 Nov 2026, lists connection guides for Garmin Approach R10 and R50, Rapsodo MLM2PRO and MLM2XPRO, Square Golf Home and Omni, Uneekor EYE MINI, Foresight GC3 (and other Foresight models), Bushnell Launch Pro and LPi, and FlightScope Mevo+ (and other FlightScope models). SkyTrak and Shot Scope are not on that list. Official UK pricing, read the same day, is £14.99 a month, £149.99 a year or £349.99 for a lifetime licence at normal prices, each with a 14-day free trial. Awesome Golf says Rapsodo, Foresight and Bushnell units also need the maker's own paid plan before they will connect.",
    "Awesome Golf software: official device list and UK price (UK)",
    "Awesome Golf", GOLF,
    "Official Awesome Golf launch-monitor list and UK prices, read 30 Nov 2026, plus the maker plans Awesome Golf says Rapsodo, Foresight and Bushnell units need. No ratings.",
    [
        ("Which monitors on this site officially work with Awesome Golf?", "On the official Awesome Golf launch-monitor page, read 30 Nov 2026: Garmin Approach R10 and R50, Rapsodo MLM2PRO, Square Golf Home, Uneekor EYE MINI, Foresight GC3, Bushnell Launch Pro and FlightScope Mevo+. SkyTrak ST MAX and Shot Scope LM1 are not on that list, and the EYE MINI LITE is not named separately."),
        ("How much does Awesome Golf cost in the UK?", "Official UK pricing, read 30 Nov 2026: £14.99 a month, £149.99 a year, or £349.99 one-off for a lifetime licence, at normal prices. A time-limited Cyber Monday offer, ending 3 Dec 2026, was also showing that day. Every plan starts with a 14-day free trial."),
        ("Do I need anything else for a Rapsodo, Foresight or Bushnell unit?", "Yes, on official Awesome Golf help pages updated 26 Nov 2026. The MLM2PRO and MLM2XPRO need an active paid Rapsodo membership. Foresight and Bushnell units need an active Foresight Plus/FSX Gold subscription. Those are separate from the Awesome Golf licence."),
        ("Does Awesome Golf need a gaming PC?", "No, on the official Windows help page. It lists Windows 10 or later, an 11th-generation Intel Core i5 or comparable processor, 4 GB of memory, integrated graphics and 4 GB of free storage. The app also runs on iOS, Android, ChromeOS and macOS."),
    ],
    [
        ("/compare/golf-simulator-software-compatibility/", "Software compatibility", "Official lists side by side."),
        ("/golf/gspro/", "GSPro", "Official GSPro support and the dated $250 a year price."),
        ("/golf/golf-simulator-software/", "Golf simulator software", "The software overview."),
    ],
    """<p class="lede">Awesome Golf is third-party golf software. Everything below comes from official Awesome Golf pages read on 30 Nov 2026, or from launch-monitor makers' own pages. We have not tested the app, and we do not rank it against other software.</p>
<h2>Official launch-monitor list, read 30 Nov 2026</h2>
<p>The official Awesome Golf launch-monitor page links a connection guide for each supported model. For the units covered on this site, it says:</p>
<div class="tbl"><table>
<thead><tr><th scope="col">Unit on this site</th><th scope="col">On the official Awesome Golf list?</th><th scope="col">Maker plan Awesome Golf says you also need</th></tr></thead>
<tbody>
<tr><td>[[link:/golf/garmin-approach-r10/|Garmin Approach R10]]</td><td>Yes</td><td>None named on the pages we read</td></tr>
<tr><td>[[link:/golf/garmin-approach-r50/|Garmin Approach R50]]</td><td>Yes</td><td>None named on the pages we read</td></tr>
<tr><td>[[link:/golf/rapsodo-mlm2pro/|Rapsodo MLM2PRO]]</td><td>Yes (MLM2XPRO is also listed)</td><td>An active paid Rapsodo membership</td></tr>
<tr><td>[[link:/golf/square-golf/|Square Golf Home]]</td><td>Yes (Omni is also listed)</td><td>None named on the pages we read. Square Golf's own FAQ also lists Awesome Golf, with a separate third-party licence</td></tr>
<tr><td>[[link:/golf/uneekor/|Uneekor EYE MINI]]</td><td>Yes, as EYE MINI. The EYE MINI LITE is not named separately</td><td>None named on the Awesome Golf pages we read</td></tr>
<tr><td>[[link:/golf/foresight-gc3/|Foresight GC3]]</td><td>Yes (GC3S, GCQuad, QuadMAX, GCHawk, Falcon and GC2 (2026) are also listed)</td><td>An active Foresight Plus/FSX Gold subscription</td></tr>
<tr><td>[[link:/golf/bushnell-launch-pro/|Bushnell Launch Pro]]</td><td>Yes (LPi is also listed)</td><td>An active Foresight Plus/FSX Gold subscription</td></tr>
<tr><td>FlightScope Mevo+</td><td>Yes, as Mevo+ (Plus). Other FlightScope models are also listed</td><td>None named on the pages we read</td></tr>
<tr><td>[[link:/golf/skytrak-st-max/|SkyTrak ST MAX]]</td><td>No. SkyTrak is not on the list</td><td>Not applicable</td></tr>
<tr><td>[[link:/golf/shot-scope-lm1/|Shot Scope LM1]]</td><td>No. Shot Scope is not on the list</td><td>Not applicable</td></tr>
</tbody>
</table></div>
<p>A listed model is official compatibility wording, not a test by us. If your exact model is not on the official page, Awesome Golf asks owners to contact its support team. We do not claim support it has not published.</p>
<h2>Maker plans that sit on top of the licence</h2>
<p>Two official Awesome Golf help pages, both last updated 26 Nov 2026, say some makers block third-party software unless their own plan is active:</p>
<ul>
<li>Rapsodo MLM2PRO and MLM2XPRO need an active paid Rapsodo membership, the tier Rapsodo sells above its free app. Awesome Golf says this is enforced by Rapsodo. The earlier six-month extended trial that came with new Rapsodo units has ended. The standard 14-day trial remains.</li>
<li>Foresight Sports and Bushnell units need an active Foresight Plus/FSX Gold subscription. Awesome Golf says new Plus/FSX Gold subscribers no longer get a year of Awesome Golf included.</li>
</ul>
<p>Foresight's own help pages, updated 22 Oct 2026, price the Foresight+ Gold tier at $599 a year in US dollars. See [[link:/golf/foresight-gc3/|Foresight GC3]] for the full official tier list. We have not converted that figure to sterling.</p>
<h2>Official UK price, read 30 Nov 2026</h2>
<div class="tbl"><table>
<thead><tr><th scope="col">Plan</th><th scope="col">Normal official UK price</th><th scope="col">Notes on the official page</th></tr></thead>
<tbody>
<tr><td>Monthly</td><td>£14.99 a month</td><td>14-day free trial, cancel any time</td></tr>
<tr><td>Annual</td><td>£149.99 a year</td><td>14-day free trial</td></tr>
<tr><td>Lifetime</td><td>£349.99 one-off</td><td>14-day free trial</td></tr>
</tbody>
</table></div>
<p>On 30 Nov 2026 the official page also showed a Cyber Monday offer on the Annual and Lifetime plans, ending 3 Dec 2026 at 8:00 GMT. We list the normal prices because that offer will have ended. The official page says each licence is multi-platform, with no per-device fees, and covers every game mode, course and update.</p>
<p>Awesome Golf is not in our dated [[link:/golf/budget-builder/|budget builder]] yet. Other dated official software prices, such as GSPro, SkyTrak membership and Square Golf credits, are on [[link:/golf/golf-simulator-running-costs/|running costs]].</p>
<h2>Official computer requirements</h2>
<p>The official Windows help page, last updated 26 Nov 2026, lists a minimum of Windows 10 or later, an 11th-generation Intel Core i5 or a comparable AMD or ARM processor, 4 GB of memory, integrated graphics and 4 GB of free storage. It says there is no need for a gaming PC. The official pricing page lists apps for Windows, macOS, iOS, Android and ChromeOS, and casting to a TV or projector by AirPlay, Chromecast or HDMI.</p>
<p>That is a different official table from [[link:/golf/gspro/|GSPro]], which is Windows-only on its official FAQ. Check the requirements for the software you will actually run.</p>
<h2>Who this fits, from official wording</h2>
<ul>
<li>It fits if your exact launch monitor is on the official Awesome Golf list and you will keep any maker plan that Awesome Golf names for that unit.</li>
<li>It fits a household that wants to play on a phone, tablet, Mac, Chromebook or a modest Windows laptop. On the official pages, a gaming PC is not needed.</li>
<li>It does not fit a SkyTrak ST MAX or a Shot Scope LM1 on the official list we read. Check those makers' own software pages instead.</li>
</ul>
<h2>Sources</h2><ul class="sources">
<li>Awesome Golf official launch-monitor list, read 30 Nov 2026: https://www.awesome-golf.com/en/launch-monitors</li>
<li>Awesome Golf official UK pricing, read 30 Nov 2026: https://www.awesome-golf.com/en/pricing/gb</li>
<li>Awesome Golf official Windows requirements, updated 26 Nov 2026: https://www.awesome-golf.com/en/docs/reference/devices/windows</li>
<li>Awesome Golf official help, Rapsodo membership requirement, updated 26 Nov 2026: <a href="https://www.awesome-golf.com/en/docs/concepts/understanding-rapsodo-premium-requirement" rel="noopener" target="_blank">awesome-golf.com help article on the Rapsodo requirement</a></li>
<li>Awesome Golf official help, Foresight Plus/FSX Gold requirement, updated 26 Nov 2026: https://www.awesome-golf.com/en/docs/concepts/understanding-foresight-sports-plus-requirement</li>
<li>Square Golf official FAQ (third-party software, including Awesome Golf): https://squaregolf.com/pages/faq-gq</li>
</ul>"""
)

TGC = _page(
    "/golf/tgc-2019/",
    "What official TGC 2019 setup guides can you cite?",
    "TGC 2019 is published with official ProTee United support pages. That official support section includes setup guides for SkyTrak, SkyTrak Plus, Garmin Approach R10, and FlightScope Mevo+ and X3. We have not found an official ProTee guide that names SkyTrak ST MAX, Garmin Approach R50, Rapsodo MLM2PRO, Square Golf, Shot Scope LM1, Bushnell Launch Pro or Foresight GC3, so we do not claim support for those models. We have not recorded a dated official TGC 2019 licence price.",
    "TGC 2019 golf software: official ProTee setup guides (UK)",
    "TGC 2019", GOLF,
    "Official ProTee TGC 2019 support guides for SkyTrak, SkyTrak Plus, Garmin R10 and FlightScope Mevo+ and X3. No invented support or licence price.",
    [
        ("Does official TGC 2019 documentation include the Garmin R50 or ST MAX?", "The official ProTee support section we cite includes a Garmin Approach R10 setup guide, and SkyTrak and SkyTrak Plus interface or setup guides. We have not found an official ProTee guide that names the Garmin Approach R50 or SkyTrak ST MAX."),
        ("How much does TGC 2019 cost?", "We have not recorded a dated official TGC 2019 licence price, so we do not quote one. Check ProTee current official pages for the figure that applies to your launch monitor."),
    ],
    [
        ("/compare/golf-simulator-software-compatibility/", "Software compatibility", "Official lists side by side."),
        ("/golf/gspro/", "GSPro", "Official GSPro support and the dated $250 a year price."),
        ("/golf/golf-simulator-software/", "Golf simulator software", "The software overview."),
    ],
    """<p class="lede">TGC 2019 (The Golf Club 2019) is golf simulator software with official support pages at ProTee United. We only cite those official guides. Retailer compatibility lists are not used here.</p>
<h2>Official ProTee support guides we can point to</h2>
<p>The official ProTee Customer Support section for The Golf Club Simulator 2019 includes, among other articles:</p>
<ul>
<li>TGC 2019 for Garmin R10 Setup Guide</li>
<li>TGC2019 for SkyTrak Setup Guide</li>
<li>NEW TGC 2019 SkyTrak Plus and SkyTrak Original interface</li>
<li>TGC2019 for FlightScope Setup Guide (Mevo+ and X3)</li>
</ul>
<p>Those titles are official evidence that ProTee has published setup or interface guides for those models. They are not a test by us, and they are not a complete device list.</p>
<div class="tbl"><table>
<thead><tr><th>Unit on this site</th><th>Official ProTee TGC 2019 guide found?</th></tr></thead>
<tbody>
<tr><td>Garmin Approach R10</td><td>Yes: a TGC 2019 for Garmin R10 setup guide</td></tr>
<tr><td>SkyTrak (original / Plus wording)</td><td>Yes: SkyTrak setup and SkyTrak Plus / Original interface guides. The titles do not say ST MAX</td></tr>
<tr><td>FlightScope Mevo+</td><td>Yes: a FlightScope setup guide that names Mevo+ and X3</td></tr>
<tr><td>Garmin Approach R50, SkyTrak ST MAX, Rapsodo MLM2PRO, Square Golf, Shot Scope LM1, Bushnell Launch Pro, Foresight GC3, Uneekor</td><td>We have not found an official ProTee TGC 2019 guide that names these models, so we do not claim support</td></tr>
</tbody>
</table></div>
<h2>Price</h2>
<p>We have not recorded a dated official TGC 2019 licence price, so we do not quote one. Check ProTee current official pages. Dated official prices we do have are on [[link:/golf/golf-simulator-running-costs/|running costs]].</p>
<h2>Sources</h2><ul class="sources">
<li>ProTee Customer Support, The Golf Club Simulator 2019 section: https://csc.protee-united.com/hc/en-us/sections/360003455813-The-Golf-Club-Simulator-2019</li>
</ul>"""
)

COMPAT = _page(
    "/compare/golf-simulator-software-compatibility/",
    "Which official pages say which launch monitors work with which golf software?",
    "Use official lists only. GSPro official page, read on 30 Nov 2026, includes Garmin R10 and R50, Rapsodo MLM2PRO, Square Home, Uneekor EYE MINI and LITE, Foresight GC3, Bushnell Launch Pro and FlightScope Mevo+, and does not officially include SkyTrak. The official E6 CONNECT manual lists SkyTrak and Uneekor/QED, among others, and does not name several units we cover. Square official FAQ lists GSPro, E6 CONNECT and Awesome Golf for Square. The official Awesome Golf list, read 30 Nov 2026, names Garmin R10 and R50, Rapsodo MLM2PRO, Square Home, Uneekor EYE MINI, Foresight GC3, Bushnell Launch Pro and FlightScope Mevo+, and not SkyTrak or Shot Scope. Official ProTee TGC 2019 support includes guides for SkyTrak, SkyTrak Plus, Garmin R10 and FlightScope Mevo+ and X3.",
    "Golf simulator software compatibility (official lists, UK)",
    "Software compatibility", COMPARE,
    "A matrix of official GSPro, E6 CONNECT, Awesome Golf and TGC 2019 compatibility for the launch monitors on this site, dated where we read the official page.",
    [
        ("Why are some cells blank or marked as not found?", "If we have not read an official page that names that pairing, we do not invent it. A retailer list or a forum post is not enough."),
        ("Where are the dated subscription prices?", "GSPro $250 a year and SkyTrak membership figures were read from official pages on 30 Nov 2026. Square credit prices were read from Square official UK pricing page on the same date. Awesome Golf UK prices and E6 Golf store prices (in US dollars) were read from official pages on 30 Nov 2026. We have not recorded a dated official TGC 2019 licence price."),
    ],
    [
        ("/golf/gspro/", "GSPro", "Official support and the dated $250 a year price."),
        ("/golf/e6-connect/", "E6 CONNECT", "What the official manual lists."),
        ("/golf/golf-simulator-software/", "Software overview", "Maker apps and third-party licences."),
    ],
    """<p class="lede">This matrix only uses official compatibility pages or official maker FAQs already cited in the software hubs. A blank or &quot;not found&quot; cell means we have not found an official source, not that the pairing is impossible.</p>
<div class="tbl"><table>
<thead><tr><th>Launch monitor</th><th>GSPro (official list, 30 Nov 2026)</th><th>E6 CONNECT</th><th>Awesome Golf (official list, 30 Nov 2026)</th><th>TGC 2019</th></tr></thead>
<tbody>
<tr><td>Garmin Approach R10</td><td>On the official GSPro list</td><td>Not named in the official manual section we cite</td><td>On the official Awesome Golf list</td><td>Official ProTee R10 setup guide</td></tr>
<tr><td>Garmin Approach R50</td><td>On the official GSPro list</td><td>Not named in the official manual section we cite</td><td>On the official Awesome Golf list</td><td>Official ProTee guide not found</td></tr>
<tr><td>Rapsodo MLM2PRO</td><td>On the official list; paid Rapsodo membership named by GSPro</td><td>Not named in the official manual section we cite</td><td>On the official list; paid Rapsodo membership required, on Awesome Golf help</td><td>Official ProTee guide not found</td></tr>
<tr><td>Square Golf Home</td><td>On the official GSPro list as Square (Home)</td><td>Square official FAQ lists E6 CONNECT</td><td>On the official Awesome Golf list as Square Golf Home; Square official FAQ also lists it</td><td>Official ProTee guide not found</td></tr>
<tr><td>SkyTrak / ST MAX</td><td>Not on the official GSPro list. SkyTrak is named as an unsupported example</td><td>Official manual lists SkyTrak, not ST MAX by name</td><td>Not on the official Awesome Golf list read 30 Nov 2026</td><td>Official ProTee guides for SkyTrak and SkyTrak Plus; ST MAX not named</td></tr>
<tr><td>Shot Scope LM1</td><td>Not on the official list</td><td>Not named in the official manual section we cite</td><td>Not on the official Awesome Golf list read 30 Nov 2026</td><td>Official ProTee guide not found</td></tr>
<tr><td>Uneekor EYE MINI / LITE</td><td>On the official list; Uneekor Pro Package required</td><td>Official manual lists Uneekor/QED</td><td>EYE MINI on the official list; LITE not named separately</td><td>Official ProTee guide not found</td></tr>
<tr><td>Foresight GC3</td><td>On the official list; FSX 2020 or FSX Play required</td><td>Not named in the official manual section we cite</td><td>On the official list; Foresight Plus/FSX Gold required, on Awesome Golf help</td><td>Official ProTee guide not found</td></tr>
<tr><td>Bushnell Launch Pro</td><td>On the official list; Gold membership required</td><td>Not named in the official manual section we cite</td><td>On the official list (and LPi); Foresight Plus/FSX Gold required, on Awesome Golf help</td><td>Official ProTee guide not found</td></tr>
<tr><td>FlightScope Mevo+</td><td>On the official GSPro list</td><td>Manual lists FlightScope X3, X2 and Xi, not Mevo+ by name. FlightScope materials already cited say Mevo+ can include E6 courses</td><td>On the official list as Mevo+ (Plus)</td><td>Official ProTee FlightScope guide names Mevo+ and X3</td></tr>
</tbody>
</table></div>
<h2>Dated official software prices we can cite</h2>
<ul>
<li>GSPro: $250 a year, official GSPro page, read 30 Nov 2026.</li>
<li>SkyTrak membership, official page read 30 Nov 2026: Essential $99.99, Core Foresight $299.99, Core Trackman $349.99, Elite $599.99 a year, in US dollars as published.</li>
<li>Square Golf official UK pricing, read 30 Nov 2026: no monthly subscription; course-play credits from &pound;2.99 for 100 credits to &pound;19.99 for 1,000, after 1,000 welcome credits.</li>
<li>Awesome Golf official UK pricing, read 30 Nov 2026: &pound;14.99 a month, &pound;149.99 a year or &pound;349.99 for a lifetime licence, at normal prices, each with a 14-day free trial.</li>
<li>E6 Golf official store, read 30 Nov 2026: E6 Golf CORE at a regular $300 and E6 Golf PRO at a regular $600 for an annual subscription, in US dollars, with the licence chosen per tracking system. Sale prices were also showing that day.</li>
<li>TGC 2019: no dated official licence price recorded on this site.</li>
</ul>
<p>Full write-ups: [[link:/golf/gspro/|GSPro]], [[link:/golf/e6-connect/|E6 CONNECT]], [[link:/golf/awesome-golf/|Awesome Golf]] and [[link:/golf/tgc-2019/|TGC 2019]]. Maker-app terms are on [[link:/golf/golf-simulator-software/|golf simulator software]] and [[link:/golf/golf-simulator-running-costs/|running costs]].</p>
<h2>Sources</h2><ul class="sources">
<li>GSPro official page, read 30 Nov 2026: https://gsprogolf.com/supported-launch-monitors/index.html</li>
<li>Official E6 CONNECT manual, supported devices: https://connect.e6golf.com/e6-connect/manual/</li>
<li>Square Golf official FAQ: https://squaregolf.com/pages/faq-gq</li>
<li>Square Golf official UK pricing, read 30 Nov 2026: https://squaregolf.co.uk/pages/pricing</li>
<li>ProTee Customer Support, TGC 2019 section: https://csc.protee-united.com/hc/en-us/sections/360003455813-The-Golf-Club-Simulator-2019</li>
<li>SkyTrak official membership plans, read 30 Nov 2026: https://www.skytrakgolf.com/pages/membership</li>
<li>Awesome Golf official launch-monitor list, read 30 Nov 2026: https://www.awesome-golf.com/en/launch-monitors</li>
<li>Awesome Golf official UK pricing, read 30 Nov 2026: https://www.awesome-golf.com/en/pricing/gb</li>
<li>E6 Golf official store, read 30 Nov 2026: https://e6golf.com/</li>
</ul>"""
)

TH671 = _page(
    "/golf/benq-th671st/",
    "What official throw figures apply to the BenQ TH671ST in a golf bay?",
    "Official BenQ TH671ST specifications list a throw ratio of 0.69 to 0.83. The worked distances already published on our throw-ratio page, for a 16:9 image, are about 1.38 to 1.66 m for a 2.0 m image, 1.66 to 1.99 m for a 2.4 m image, and 2.00 to 2.41 m for a 2.9 m image. The Amazon UK price was £738.99 when we checked on 30 Nov 2026.",
    "BenQ TH671ST short-throw projector for a golf simulator (UK)",
    "BenQ TH671ST", GOLF,
    "Official BenQ TH671ST throw ratio 0.69 to 0.83, worked distances for 2.0, 2.4 and 2.9 m images, and the Amazon UK price checked on 24 Nov 2026.",
    [
        ("How far should a TH671ST sit from a 2.4 m screen?", "Using the official 0.69 to 0.83 throw ratio, about 1.66 to 1.99 m from the screen for a 2.4 m wide 16:9 image. That is a planning figure, not a survey of your room."),
        ("What did the Amazon UK listing cost?", "£738.99 when we checked on 30 Nov 2026. Prices change, so check the live listing before you buy."),
    ],
    [
        ("/golf/golf-simulator-projectors/", "Golf simulator projectors", "All three short-throw models, side by side."),
        ("/golf/projector-throw-ratio-and-room-depth/", "Throw ratio and room depth", "How the distances are worked out."),
        ("/golf/benq-ah700st/", "BenQ AH700ST", "The laser short-throw model with the same official throw range."),
    ],
    """<p class="lede">The BenQ TH671ST is a short-throw projector already listed on this site. The throw figures below are official. The price is a dated Amazon UK snapshot. We have not tested the projector in a bay.</p>
[[p:benq-th671st]]
<h2>Official throw and worked distances</h2>
<p>Official BenQ TH671ST specifications list a throw ratio of 0.69 to 0.83. The worked distances below already appear on [[link:/golf/projector-throw-ratio-and-room-depth/|throw ratio and room depth]]. They assume a 16:9 image and are planning figures only.</p>
<div class="tbl"><table>
<thead><tr><th>Image width</th><th>Worked distance at 0.69</th><th>Worked distance at 0.83</th></tr></thead>
<tbody>
<tr><td>2.0 m</td><td>About 1.38 m</td><td>About 1.66 m</td></tr>
<tr><td>2.4 m</td><td>About 1.66 m</td><td>About 1.99 m</td></tr>
<tr><td>2.9 m</td><td>About 2.00 m</td><td>About 2.41 m</td></tr>
</tbody>
</table></div>
<p>The Amazon UK listing we checked also stated a maximum image size of 300 inches, dimensions of 29.6 x 22.1 x 12 cm and a weight of 2.7 kg. Those are listing facts, checked on 24 Nov 2026, not measurements by us.</p>
<p>Mounting, glare and screen distance are covered on [[link:/golf/golf-simulator-projector-placement/|projector placement]], [[link:/golf/golf-simulator-lighting-and-glare/|lighting and glare]] and [[link:/golf/golf-simulator-impact-screens/|impact screens]]. Official SimSpace standing distance is 10 to 12 ft, with 12 to 16 inches from the screen to any wall (care guide, 6 August 2024).</p>
<h2>Sources</h2><ul class="sources">
<li>BenQ TH671ST official specifications: https://www.benq.com/en-us/projector/home-projectors/th671st/spec.html</li>
<li>Amazon UK price and listing facts, checked 24 Nov 2026, on the product card above</li>
<li>SimSpace official care guide, 6 August 2024, already cited on the impact screen care page</li>
</ul>"""
)

AH700 = _page(
    "/golf/benq-ah700st/",
    "What official throw figures apply to the BenQ AH700ST in a golf bay?",
    "Official BenQ AH700ST specifications list a throw ratio of 0.69 to 0.83, the same official range as the TH671ST. Worked distances for a 16:9 image are about 1.38 to 1.66 m for 2.0 m, 1.66 to 1.99 m for 2.4 m, and 2.00 to 2.41 m for 2.9 m. The Amazon UK price was £1,749.00 when we checked on 24 Nov 2026.",
    "BenQ AH700ST short-throw golf projector (UK)",
    "BenQ AH700ST", GOLF,
    "Official BenQ AH700ST throw ratio 0.69 to 0.83, worked image distances, and the Amazon UK price checked on 24 Nov 2026.",
    [
        ("Is the official throw the same as the TH671ST?", "Yes. Official BenQ specifications for both the AH700ST and the TH671ST list 0.69 to 0.83. The dated Amazon UK prices differ: AH700ST £1,749.00 and TH671ST £738.99, both checked on 30 Nov 2026."),
        ("What did the Amazon UK listing cost?", "£1,749.00 when we checked on 24 Nov 2026. Prices change, so check the live listing before you buy."),
    ],
    [
        ("/golf/benq-th671st/", "BenQ TH671ST", "The lamp short-throw model with the same official throw range."),
        ("/golf/golf-simulator-projectors/", "Golf simulator projectors", "All three short-throw models, side by side."),
        ("/golf/projector-throw-ratio-and-room-depth/", "Throw ratio and room depth", "How the distances are worked out."),
    ],
    """<p class="lede">The BenQ AH700ST is the golf-labelled short-throw projector already listed on this site. Official throw is the same range as the TH671ST. The price is a dated Amazon UK snapshot. We have not tested the projector.</p>
[[p:benq-ah700st]]
<h2>Official throw and worked distances</h2>
<p>Official BenQ AH700ST specifications list a throw ratio of 0.69 to 0.83. Worked 16:9 distances, already published on [[link:/golf/projector-throw-ratio-and-room-depth/|throw ratio and room depth]], are:</p>
<div class="tbl"><table>
<thead><tr><th>Image width</th><th>Worked distance at 0.69</th><th>Worked distance at 0.83</th></tr></thead>
<tbody>
<tr><td>2.0 m</td><td>About 1.38 m</td><td>About 1.66 m</td></tr>
<tr><td>2.4 m</td><td>About 1.66 m</td><td>About 1.99 m</td></tr>
<tr><td>2.9 m</td><td>About 2.00 m</td><td>About 2.41 m</td></tr>
</tbody>
</table></div>
<p>The Amazon UK listing we checked also stated a maximum image size of 300 inches and a weight of 4.4 kg (checked 24 Nov 2026). Those are listing facts, not measurements by us.</p>
<p>Compare the dated prices with the [[link:/golf/benq-th671st/|TH671ST]] and the shorter official throw of the [[link:/golf/optoma-gt1080hdr/|Optoma GT1080HDR]]. Placement and glare notes are on [[link:/golf/golf-simulator-projector-placement/|projector placement]] and [[link:/golf/golf-simulator-lighting-and-glare/|lighting]].</p>
<h2>Sources</h2><ul class="sources">
<li>BenQ AH700ST official specifications: https://www.benq.com/en-us/projector/golf/ah700st/spec.html</li>
<li>Amazon UK price and listing facts, checked 24 Nov 2026, on the product card above</li>
</ul>"""
)

GT1080 = _page(
    "/golf/optoma-gt1080hdr/",
    "What official throw figure applies to the Optoma GT1080HDR in a golf bay?",
    "Official Optoma GT1080HDR specifications list a fixed throw ratio of 0.49:1. The worked distances already published on our throw-ratio page, for a 16:9 image, are about 0.98 m for a 2.0 m image, 1.18 m for a 2.4 m image, and 1.42 m for a 2.9 m image. Official figures already cited on this site also include 3,800 lumens and lamp life up to 15,000 hours in Eco+ mode. The Amazon UK price was £795.99 when we checked on 24 Nov 2026.",
    "Optoma GT1080HDR short-throw projector for a golf simulator (UK)",
    "Optoma GT1080HDR", GOLF,
    "Official Optoma GT1080HDR 0.49:1 throw, worked distances for 2.0, 2.4 and 2.9 m images, 3,800 lumens, Eco+ lamp life, and the Amazon UK price checked on 24 Nov 2026.",
    [
        ("How far should a GT1080HDR sit from a 2.4 m screen?", "Using the official 0.49:1 throw ratio, about 1.18 m from the screen for a 2.4 m wide 16:9 image. That is closer than the official 0.69 to 0.83 BenQ range for the same image."),
        ("What official brightness and lamp figures do you cite?", "Figures already cited on this site from official Optoma materials are 3,800 lumens and lamp life up to 15,000 hours in Eco+ mode. We have not measured either figure."),
    ],
    [
        ("/golf/golf-simulator-projectors/", "Golf simulator projectors", "All three short-throw models, side by side."),
        ("/golf/benq-th671st/", "BenQ TH671ST", "Official throw 0.69 to 0.83, dated £738.99."),
        ("/golf/projector-throw-ratio-and-room-depth/", "Throw ratio and room depth", "How the distances are worked out."),
    ],
    """<p class="lede">The Optoma GT1080HDR is the shortest official throw of the three projectors we list. Figures below are official or already cited on this site. The price is a dated Amazon UK snapshot. We have not tested the projector.</p>
[[p:optoma-gt1080hdr]]
<h2>Official throw and worked distances</h2>
<p>Official Optoma GT1080HDR specifications list a fixed throw ratio of 0.49:1. Worked 16:9 distances, already published on [[link:/golf/projector-throw-ratio-and-room-depth/|throw ratio and room depth]], are:</p>
<div class="tbl"><table>
<thead><tr><th>Image width</th><th>Worked distance at 0.49:1</th></tr></thead>
<tbody>
<tr><td>2.0 m</td><td>About 0.98 m</td></tr>
<tr><td>2.4 m</td><td>About 1.18 m</td></tr>
<tr><td>2.9 m</td><td>About 1.42 m</td></tr>
</tbody>
</table></div>
<p>Official figures already cited on this site also include 3,800 lumens and lamp life up to 15,000 hours in Eco+ mode. The Amazon UK listing we checked stated a maximum image size of 100 inches, dimensions of 31.5 x 24.1 x 11.4 cm, and a weight of 6.61 pounds (checked 24 Nov 2026). Those listing facts may not match a larger image width you plan from the throw ratio, so use the official throw and measure your room.</p>
<p>Compare with the [[link:/golf/benq-th671st/|TH671ST]] and [[link:/golf/benq-ah700st/|AH700ST]] if you have more depth in front of the screen. Placement is on [[link:/golf/golf-simulator-projector-placement/|projector placement]].</p>
<h2>Sources</h2><ul class="sources">
<li>Optoma GT1080HDR official product page: https://www.optomausa.com/product/gt1080hdr</li>
<li>Amazon UK price and listing facts, checked 24 Nov 2026, on the product card above</li>
</ul>"""
)

def _links(items):
    lines = ["<ul>"]
    for path, title, blurb in items:
        lines.append(f"<li>[[link:{path}|{title}]] — {blurb}</li>")
    lines.append("</ul>")
    return "\n".join(lines)

GOLF_START = _page(
    "/golf/start-here/",
    "Where should you start if you want a home golf simulator?",
    "Start by measuring the room against official SkyTrak, Garmin and Rapsodo figures, then choose a launch monitor type, then a net or an impact screen, then software. The lists below link every golf guide on this site in that order. They are a reading order, not a product ranking.",
    "Home golf simulator: start here (UK)",
    "Start here (golf)", GOLF,
    "A start-here order for every home golf simulator guide on this site, from measuring the room to software and dated budgets.",
    [
        ("Is this the same as the beginners guide?", "No. The beginners guide is a short introduction. This page lists every golf guide in a logical reading order, including brand hubs and comparisons."),
        ("Should you buy anything before measuring?", "No. Official placement figures differ by model. Use the measuring checklist first."),
    ],
    [
        ("/golf/golf-simulator-for-beginners/", "Golf simulator for beginners", "A shorter introduction."),
        ("/golf/planning-a-home-golf-simulator/", "Planning order", "Measure, then choose a monitor type."),
        ("/racing/start-here/", "Sim racing: start here", "The same idea for a racing rig."),
    ],
    """<p class="lede">This is a reading order for every golf guide on this site, not a ranking. Measure first. Official placement and membership figures live on the child pages, not in this list.</p>
<h2>1. Measure the room and plan the space</h2>
""" + _links([
    ("/golf/golf-simulator-for-beginners/", "Golf simulator for beginners", "A short introduction if you are new to this."),
    ("/golf/planning-a-home-golf-simulator/", "Planning a home golf simulator", "The measure-then-buy sequence."),
    ("/golf/how-to-measure-a-golf-simulator-room/", "How to measure a golf simulator room", "Where to put the tape."),
    ("/golf/room-measuring-checklist/", "Room measuring checklist", "A printable list with official figures to compare."),
    ("/golf/beginner-setup-checklist/", "Beginner set-up checklist", "The same first-bay order as a tick list."),
    ("/golf/golf-bay-calculator/", "Golf bay calculator", "Enter ceiling, width and depth against official figures."),
    ("/golf/garage-room-fit-checker/", "Garage and room fit checker", "Official space figures, with handedness and golfer-height notes."),
    ("/tools/", "Planning tools", "Every interactive tool on this site."),
    ("/golf/room-size-guide/", "Room size guide", "Official SkyTrak, Garmin and Rapsodo space figures."),
    ("/golf/golf-simulator-ceiling-height/", "Ceiling height", "Measure under lights and door tracks, at the tee."),
    ("/golf/golf-simulator-small-rooms/", "Small rooms", "When official depth or width may not fit."),
    ("/golf/garage-vs-spare-room-vs-loft/", "Garage vs spare room vs loft", "The same official figures in three settings."),
    ("/golf/garage-golf-simulator/", "Garage golf simulator", "Door tracks, damp and electrics."),
    ("/golf/golf-simulator-in-a-shared-garage/", "Shared garage", "Measure the remaining floor if a car still parks there."),
    ("/golf/golf-simulator-garden-room/", "Garden room", "Official indoor and keep-dry notes in an outbuilding."),
    ("/golf/golf-simulator-in-a-uk-flat/", "Golf simulator in a UK flat", "Space, lease and neighbour notes."),
    ("/golf/damp-garage-golf-simulator/", "Damp UK garages", "Official keep-dry notes, no invented humidity figure."),
    ("/golf/left-handed-golf-simulator-setup/", "Left-handed setup", "Official extra width and both-handed notes."),
    ("/golf/golf-simulator-flooring/", "Flooring and mats", "Official hitting-mat and level-surface notes."),
    ("/golf/golf-simulator-lighting-and-glare/", "Lighting and glare", "Official sunlight notes and projector contrast."),
    ("/golf/room-darkness-planner/", "Room darkness planner", "Official sunlight notes and cited projector lumens."),
    ("/golf/golf-simulator-power-and-ventilation/", "Power and ventilation", "Planning only; use a qualified electrician."),
    ("/golf/garage-electrics-for-a-golf-simulator/", "Garage electrics", "Questions to ask a qualified electrician."),
    ("/golf/golf-simulator-noise-and-neighbours/", "Noise and neighbours", "Planning checks, with no invented decibel figure."),
    ("/golf/golf-simulator-acoustics/", "Acoustics and projector noise", "Official projector fan ratings, no invented impact figure."),
    ("/golf/golf-simulator-safety-and-neighbours/", "Safety and neighbours", "Rebound, glass and shared spaces."),
    ("/golf/winter-golf-practice-at-home/", "Winter practice at home", "Official keep-dry and lighting notes."),
    ("/golf/january-golf-simulator-setup/", "January golf simulator setup", "A longer winter plan."),
    ("/golf/new-year-practice-plan/", "New year practice plan", "January practice using official placement and dated putting mats."),
]) + """
<h2>2. Choose a launch monitor</h2>
""" + _links([
    ("/golf/how-launch-monitors-work/", "How launch monitors work", "Radar behind the ball, camera beside it."),
    ("/golf/launch-monitors/", "Launch monitors", "The section hub for the units we list."),
    ("/golf/launch-monitors-under-1000/", "Launch monitors under £1,000", "Dated prices and official placement."),
    ("/compare/radar-vs-camera-launch-monitors/", "Radar vs camera", "Official depth versus official side placement."),
    ("/golf/launch-monitor-vs-simulator/", "Launch monitor vs simulator", "Numbers only, or a projected course."),
    ("/compare/launch-monitor-subscriptions/", "Launch monitor subscriptions", "Maker plans already cited."),
    ("/golf/launch-monitor-setup-and-alignment/", "Setup and alignment", "Official placement and alignment notes."),
    ("/golf/used-golf-launch-monitors/", "Used launch monitors", "A checklist, with no used prices."),
    ("/golf/golf-balls-for-a-simulator/", "Golf balls for a simulator", "Official ball and marking notes."),
    ("/golf/garmin-approach-r10/", "Garmin Approach R10", "Official behind-the-tee placement and a dated price."),
    ("/golf/garmin-approach-r50/", "Garmin Approach R50", "Official side placement and a dated price."),
    ("/golf/skytrak-st-max/", "SkyTrak ST MAX", "Official space figures; this is ST MAX, not SkyTrak+."),
    ("/golf/rapsodo-mlm2pro/", "Rapsodo MLM2PRO", "Official depth and RPT-ball notes."),
    ("/golf/bushnell-launch-pro/", "Bushnell Launch Pro", "Official Gold and GSPro notes."),
    ("/golf/uneekor/", "Uneekor", "EYE MINI and LITE official notes."),
    ("/golf/foresight-gc3/", "Foresight GC3", "Official notes, with no Amazon snapshot."),
    ("/golf/square-golf/", "Square Golf", "Official UK Home placement, indoor-only and credit notes."),
    ("/golf/shot-scope-lm1/", "Shot Scope LM1", "Official 1.4 to 1.5 m placement and free-app terms."),
    ("/golf/how-to-choose-a-golf-launch-monitor/", "How to choose a launch monitor", "A decision order, not a ranking."),
    ("/golf/garmin-r10-vs-rapsodo-mlm2pro/", "R10 vs MLM2PRO", "Two behind-the-ball units."),
    ("/golf/garmin-r50-vs-skytrak-st-max/", "R50 vs ST MAX", "Two beside-the-ball units."),
    ("/golf/skytrak-st-max-vs-rapsodo-mlm2pro/", "ST MAX vs MLM2PRO", "Camera versus radar."),
    ("/golf/bushnell-lpi-vs-garmin-r50/", "Bushnell LPi vs R50", "A dated LPi listing compared with the R50."),
    ("/golf/shot-scope-lm1-vs-garmin-r10/", "Shot Scope LM1 vs R10", "Two behind-the-ball units under £1,000."),
    ("/golf/square-golf-vs-skytrak-st-max/", "Square Golf vs ST MAX", "Two indoor camera units."),
    ("/golf/garmin-approach-r10-vs-r50/", "R10 vs R50", "Official Garmin placement, screen and ball notes."),
    ("/golf/launch-monitor-glossary/", "Launch monitor glossary", "Carry, spin and other terms."),
    ("/compare/launch-monitors-and-wheels/", "Launch monitors and wheels", "Sortable tables across both sides of the site."),
]) + """
<h2>3. Stop the ball, then add a picture if you want one</h2>
""" + _links([
    ("/golf/simulators/", "Simulators", "The section hub for bays, nets and enclosures."),
    ("/golf/nets-and-mats/", "Nets and mats", "How the parts fit together."),
    ("/golf/golf-nets-for-the-garden/", "Garden nets", "Dated listed sizes."),
    ("/golf/golf-hitting-mats/", "Hitting mats", "The mats hub."),
    ("/golf/golf-mats-compared/", "Hitting mats compared", "Strike strip versus stance mat."),
    ("/golf/putting-at-home/", "Putting at home", "Indoor putting practice."),
    ("/golf/putting-green-sizes/", "Putting green sizes", "Official 9 ft, 11 ft and 4 m lengths."),
    ("/golf/short-game-and-chipping-into-a-net/", "Short game into a net", "Official high-loft notes; no invented shorter distance."),
    ("/golf/golf-net-vs-impact-screen/", "Net vs impact screen", "When a net is enough, and when you need a screen."),
    ("/golf/golf-simulator-impact-screens/", "Impact screens", "Official SimSpace gaps."),
    ("/golf/impact-screen-care/", "Impact screen care", "Official cleaning and replacement notes."),
    ("/golf/enclosure-vs-open-bay/", "Enclosure vs open bay", "Official 17 ft comfortable room depth, re-read 30 Nov 2026."),
    ("/golf/golf-simulator-enclosures/", "Enclosures", "Dated enclosure listings."),
    ("/golf/side-netting-and-enclosure-padding/", "Side netting and padding", "Official Garmin padding notes and dated SimSpace listings."),
    ("/golf/alignment-sticks/", "Alignment sticks", "Official SKLZ guides and listed COSTWAY pack sticks."),
    ("/golf/hitting-strip-replacements/", "Hitting strip replacements", "Dated strike and stance mats, no invented wear figure."),
]) + """
<h2>4. Projectors</h2>
""" + _links([
    ("/golf/golf-simulator-projectors/", "Golf simulator projectors", "The three short-throw models we list."),
    ("/golf/golf-simulator-projector-placement/", "Projector placement", "Mounting and image position."),
    ("/golf/projector-throw-ratio-and-room-depth/", "Throw ratio and room depth", "Official ratios and worked distances."),
    ("/golf/screen-and-throw-calculator/", "Screen and throw calculator", "Listed screen sizes and official throw ratios."),
    ("/golf/viewing-distance-planner/", "Viewing distance planner", "Official standing distance and leftover spectator depth."),
    ("/golf/benq-th671st/", "BenQ TH671ST", "Official 0.69 to 0.83 throw and a dated price."),
    ("/golf/benq-ah700st/", "BenQ AH700ST", "The same official throw range, dated on 24 Nov 2026."),
    ("/golf/optoma-gt1080hdr/", "Optoma GT1080HDR", "Official 0.49:1 throw and a dated price."),
]) + """
<h2>5. Software and ongoing cost</h2>
""" + _links([
    ("/golf/golf-simulator-software/", "Golf simulator software", "Maker apps and third-party licences."),
    ("/compare/golf-simulator-software-compatibility/", "Software compatibility", "Official GSPro, E6 CONNECT, Awesome Golf and TGC 2019 lists."),
    ("/golf/gspro/", "GSPro", "Official support and $250 a year, read 30 Nov 2026."),
    ("/golf/golf-simulator-computer-and-devices/", "Computers and devices", "Official GSPro Windows 10 or 11 wording, plus phones and built-in screens."),
    ("/golf/e6-connect/", "E6 CONNECT", "What the official manual lists."),
    ("/golf/awesome-golf/", "Awesome Golf", "Official device list and dated UK price."),
    ("/golf/tgc-2019/", "TGC 2019", "Official ProTee setup guides."),
    ("/golf/golf-simulator-running-costs/", "Running costs", "Official membership and credit prices, not electricity."),
]) + """
<h2>6. Dated budgets and extras</h2>
""" + _links([
    ("/golf/golf-simulators-under-1000/", "Simulators under £1,000", "Dated net-and-monitor baskets."),
    ("/golf/golf-simulators-under-2500/", "Simulators under £2,500", "Dated baskets that can include a screen or projector."),
    ("/golf/budget-golf-simulator-builds/", "Budget golf simulator builds", "Worked hardware totals from dated cards."),
    ("/golf/budget-builder/", "Budget builder", "Add up dated hardware and official software prices."),
    ("/golf/first-year-cost-planner/", "First-year cost planner", "Hardware in pounds, official software in the published currency."),
    ("/golf/budget-builder-uk/", "UK dated hardware costs", "Dated Amazon UK prices already recorded on this site."),
    ("/compare/christmas-gifts-2026/", "Christmas gifts 2026", "Dated golf and sim racing gift indexes."),
    ("/golf/golf-simulator-gifts/", "Golf simulator gifts", "Match the gift to a measured room."),
    ("/golf/faq/", "Golf FAQ", "Short answers with the same official sources."),
    ("/golf/", "Home golf section", "The golf section home, with every tile."),
]) + """
<p>If you would rather start with a racing rig, use [[link:/racing/start-here/|sim racing: start here]].</p>
"""
)

RACE_START = _page(
    "/racing/start-here/",
    "Where should you start if you want a sim racing rig?",
    "Confirm the platform first, then a wheel that officially supports it, then pedals, then a mount, then a display, then measure the floor and plan power. The lists below link every sim racing guide on this site in that order. They are a reading order, not a product ranking.",
    "Sim racing: start here (UK)",
    "Start here (racing)", RACE,
    "A start-here order for every sim racing guide on this site, from platform and room size to wheels, pedals and dated budgets.",
    [
        ("Is this the same as sim racing for beginners?", "No. The beginners guide is a short introduction. This page lists every racing guide in a logical reading order, including brand hubs and comparisons."),
        ("Should you buy a cockpit first?", "Not before you know the platform and the official footprint. Official Playseat and Next Level Racing sizes are on the room and cockpit guides."),
    ],
    [
        ("/racing/sim-racing-for-beginners/", "Sim racing for beginners", "A shorter introduction."),
        ("/racing/planning-a-sim-racing-setup/", "Planning order", "Platform, then wheel, then mount."),
        ("/golf/start-here/", "Home golf: start here", "The same idea for a golf bay."),
    ],
    """<p class="lede">This is a reading order for every sim racing guide on this site, not a ranking. Official footprints, torque and pedal-force figures live on the child pages.</p>
<h2>1. Plan the platform and the room</h2>
""" + _links([
    ("/racing/sim-racing-for-beginners/", "Sim racing for beginners", "A short introduction if you are new to this."),
    ("/racing/planning-a-sim-racing-setup/", "Planning a sim racing setup", "Platform first, then wheel, then mount."),
    ("/racing/sim-racing-games-and-platforms/", "Games and platforms", "Official publisher notes, plus wheel-platform checks."),
    ("/racing/sim-racing-wheels-ps5-xbox-pc/", "Wheels for PS5, Xbox and PC", "Platform notes for the listed wheels."),
    ("/racing/room-and-setup-guide/", "Room and setup guide", "Official footprints to tape out."),
    ("/racing/sim-racing-room-size/", "Sim racing room size", "Official sizes and doorway checks."),
    ("/racing/room-fit-checker/", "Racing room fit checker", "Compare a measured floor with official footprints."),
    ("/tools/", "Planning tools", "Golf and racing tools in one hub."),
    ("/racing/sim-racing-seating-position/", "Seating position", "A checklist after the mount is decided."),
    ("/racing/seating-and-pedal-planner/", "Seating and pedal planner", "Official footprints and pedal-force notes."),
    ("/racing/sim-racing-noise-and-neighbours/", "Noise and neighbours", "Courtesy notes, with no invented wheel or pedal decibels."),
    ("/racing/sim-racing-cable-management-and-power/", "Cables and power", "Slack, sockets and official extension-lead caution."),
    ("/racing/sim-racing-in-a-uk-flat/", "Sim racing in a UK flat", "Official footprints and neighbour courtesy."),
    ("/racing/sim-racing-in-a-garage/", "Sim racing in a garage", "Official temperature notes and cockpit weights."),
    ("/racing/sim-racing-in-a-spare-room/", "Sim racing in a spare room", "Official footprints in a UK box room."),
    ("/racing/golf-and-sim-racing-in-one-room/", "Golf and racing in one room", "Separate official measurements, no combined layout."),
]) + """
<h2>2. Choose a mount</h2>
""" + _links([
    ("/racing/desk-setup-vs-cockpit/", "Desk setup vs cockpit", "When a desk clamp is enough, and when a frame helps."),
    ("/racing/wheel-stands-vs-cockpits/", "Wheel stands vs cockpits", "A stand compared with a full frame."),
    ("/racing/folding-sim-racing-rigs/", "Folding sim racing rigs", "Official Playseat Challenge size."),
    ("/racing/cockpits-and-rigs/", "Cockpits and rigs", "Official Playseat and F-GT footprints."),
    ("/racing/next-level-racing-vs-playseat/", "Next Level Racing vs Playseat", "The two frames we list, side by side."),
    ("/racing/gt-vs-formula-seating/", "GT vs Formula seating", "Official F-GT sizes for the two sitting positions."),
]) + """
<h2>3. Wheels, pedals and add-ons</h2>
""" + _links([
    ("/racing/wheels-by-budget/", "Wheels by budget", "Dated baskets, after the platform is known."),
    ("/racing/direct-drive-wheels/", "Direct drive wheels", "Official peak-torque figures already cited."),
    ("/racing/direct-drive-vs-belt/", "Direct drive vs belt", "Official drive-type wording."),
    ("/racing/wheelbase-torque/", "Wheelbase torque", "Official Nm figures, and gaps where none was recorded."),
    ("/racing/pedals/", "Pedals", "Official Fanatec and Logitech force figures."),
    ("/racing/load-cell-vs-potentiometer-pedals/", "Load-cell pedals explained", "How those official force figures are described."),
    ("/racing/shifters-and-handbrakes/", "Shifters and handbrakes", "Official add-on notes, with no accessory prices."),
    ("/racing/cockpit-accessories/", "Cockpit accessories", "A hub for official add-on notes and dated pedals."),
    ("/racing/wheel-quick-release/", "Wheel quick release", "Official Fanatec QR2 and Logitech RS QR notes."),
    ("/racing/used-sim-racing-kit/", "Used sim racing kit", "A checklist, with no used prices."),
    ("/racing/fanatec/", "Fanatec", "CSL DD, GT DD Pro and CSL Elite Pedals V2."),
    ("/racing/moza-r5/", "MOZA R5", "Official 5.5 Nm and a dated bundle price."),
    ("/racing/logitech-g/", "Logitech G", "G923, RS50 and G PRO."),
    ("/racing/thrustmaster-t300-rs-gt/", "Thrustmaster T300 RS GT", "Belt-driven wheel and three pedals."),
    ("/racing/fanatec-csl-dd-vs-moza-r5-vs-logitech-g-pro/", "CSL DD vs R5 vs G PRO", "Three direct-drive options."),
    ("/racing/moza-r5-vs-logitech-g923/", "MOZA R5 vs Logitech G923", "Direct drive versus a geared kit."),
    ("/racing/logitech-g923-vs-thrustmaster-t300/", "G923 vs T300 RS GT", "Official drive-type wording and dated prices."),
]) + """
<h2>4. Displays and dated budgets</h2>
""" + _links([
    ("/racing/monitors-triple-screens-vr/", "Monitors, triples and VR", "Including official PlayStation VR2 notes already cited."),
    ("/racing/sim-racing-budget-tiers/", "Budget tiers", "Dated hardware baskets."),
    ("/racing/budget-sim-racing-rigs/", "Budget sim racing rigs", "Worked hardware totals from dated cards."),
    ("/racing/sim-racing-gifts/", "Sim racing gifts", "Dated wheels, stands and cockpits for Christmas 2026."),
    ("/compare/christmas-gifts-2026/", "Christmas gifts 2026", "Golf and sim racing gifts in one list."),
    ("/racing/sim-racing-glossary/", "Sim racing glossary", "Direct drive, load cell and other terms."),
    ("/racing/faq/", "Sim racing FAQ", "Short answers with the same official sources."),
    ("/compare/launch-monitors-and-wheels/", "Launch monitors and wheels", "Sortable tables across both sides of the site."),
    ("/racing/", "Sim racing section", "The racing section home, with every tile."),
]) + """
<p>If you would rather start with a golf bay, use [[link:/golf/start-here/|home golf: start here]].</p>
"""
)

ROUND9_PAGES = [GSPRO, E6, AWESOME, TGC, COMPAT, TH671, AH700, GT1080, GOLF_START, RACE_START]
