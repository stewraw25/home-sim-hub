# Third overnight pass, 28 Dec 2026: flight-sim room-fit checker.
# Official maker figures re-read on 28 Dec 2026. No invented desk size,
# doorway width, prices, tests or reviews.

FLIGHT = [("Flight sim", "/flight/")]

SRC_FLIGHT_FIT = """<h2>Sources</h2><ul class="sources">
<li>Next Level Racing Flight Simulator (NLR-S018) support article, re-read 28 Dec 2026: https://support.nextlevelracing.com/hc/en-us/articles/13705178363407-Next-Level-Racing-Flight-Simulator-NLR-S018</li>
<li>Logitech G UK Flight Yoke System page, re-read 28 Dec 2026: https://www.logitechg.com/en-gb/shop/p/flight-simulator-yoke-system</li>
<li>Logitech Flight Yoke System technical specifications, re-read 28 Dec 2026: https://support.logi.com/hc/en-gb/articles/360023462873-Flight-Yoke-System-Technical-Specifications</li>
<li>Honeycomb Alpha Flight Controls, re-read 28 Dec 2026: https://flyhoneycomb.com/products/alpha-flight-controls</li>
<li>Honeycomb Bravo Throttle Quadrant, re-read 28 Dec 2026: https://flyhoneycomb.com/products/bravo-throttle-quadrant</li>
<li>Honeycomb Charlie Rudder Pedals, re-read 28 Dec 2026: https://flyhoneycomb.com/products/charlie-rudder-pedals</li>
<li>Thrustmaster TCA Sidestick Airbus Edition, re-read 28 Dec 2026: https://www.thrustmaster.com/en-us/products/tca-sidestick-airbus-edition/</li>
<li>Thrustmaster TCA Quadrant Airbus Edition product page, re-read 28 Dec 2026: https://www.thrustmaster.com/en-us/products/tca-quadrant-airbus-edition/</li>
<li>Thrustmaster eshop TCA Quadrant Airbus Edition, re-read 28 Dec 2026: https://eshop.thrustmaster.com/en_us/tca-quadrant-airbus-edition.html</li>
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


FLIGHT_FIT = _page(
    "/flight/room-fit-checker/",
    "Will a flight-sim desk or cockpit fit the space I have measured?",
    "Enter the desk or the clear floor you can use. For a desk, the checker compares each published control size on its own. It does not invent a minimum desk width. The official Logitech UK Flight Yoke System page, re-read 28 Dec 2026, lists the yoke at 31 cm wide and 46.4 cm long. The official Logitech support specifications, re-read the same day, list the yoke at 464 mm wide and 310 mm deep. Because those official labels disagree, the desk check asks whether the desk covers 46.4 cm one way and 31 cm the other, in either orientation. For a dedicated frame, the official Next Level Racing NLR-S018 article, re-read 28 Dec 2026, lists 153 cm long, 99 cm wide and 122 cm high. That figure does not include a monitor stand.",
    "Flight sim room fit checker (UK)",
    "Flight room fit checker",
    FLIGHT,
    "Compare a measured UK flight-sim desk or floor with official Logitech, Honeycomb, Thrustmaster and NLR-S018 sizes.",
    [
        ("Does this tool publish a minimum desk size?", "No. Makers publish the size of each control, not a required desk. The checker compares your desk with each published control size on its own, and it does not add those sizes into one invented desk width."),
        ("Why does the Logitech yoke check use both 31 cm and 46.4 cm?", "The official Logitech UK product page, re-read 28 Dec 2026, lists the yoke as 31 cm wide and 46.4 cm long. The official Logitech support specifications, re-read the same day, list width 464 mm and depth 310 mm. The checker does not pick one label. It asks whether the desk covers both published plan edges."),
        ("Does the 153 x 99 cm cockpit figure include a monitor stand?", "No. The official NLR-S018 article lists the cockpit product dimensions separately, and it names freestanding monitor stands as other items. We have not added a stand size to the footprint."),
        ("Can I check a doorway with the packed cockpit size?", "Only if you enter the clear opening you measured. The official NLR-S018 article lists packed box dimensions of 100 x 54 x 48 cm. We do not publish a standard UK door width."),
    ],
    [
        ("/flight/room-and-desk-setup/", "Room and desk setup", "Official control sizes written out for a desk plan."),
        ("/flight/cockpit-rig-footprint/", "Cockpit-rig footprint", "The official NLR-S018 size, with the desk alternative."),
        ("/flight/start-here/", "Flight: start here", "The reading order for this section."),
        ("/tools/", "Planning tools", "Golf, racing and flight tools in one hub."),
    ],
    """<p class="lede">Golf and sim racing already have room-fit checkers. This one is for a flight-sim desk or the official Next Level Racing flight cockpit. Enter the space you measured. The checker uses official sizes re-read on 28 Dec 2026. It runs in your browser.</p>
<div class="callout">Nothing is sent off this page. The tool does not invent a minimum desk, a doorway width, or extra clearance around a cockpit. Walk the published size with a tape before you order. We have not measured these products.</div>
<div class="room-tool" id="flight-fit-checker">
<h2>Enter the space you can use</h2>
<fieldset class="room-units">
  <legend>Layout</legend>
  <label><input type="radio" name="ffc-layout" value="desk" checked> Desk</label>
  <label><input type="radio" name="ffc-layout" value="cockpit"> Next Level Racing NLR-S018 cockpit</label>
</fieldset>
<fieldset class="room-units">
  <legend>Units</legend>
  <label><input type="radio" name="ffc-units" value="m" checked> Metres</label>
  <label><input type="radio" name="ffc-units" value="ft"> Feet and inches</label>
</fieldset>
<div data-ffc-layout="desk">
<p class="small">Desk width is left to right. Desk depth is front to back. The starting numbers are only a blank to replace with your own tape measure.</p>
<div class="room-inputs room-inputs-two" data-ffc-panel="m">
  <div class="room-field"><label for="ffc-dw">Desk width (m)</label><input id="ffc-dw" type="number" step="0.01" min="0.2" max="4" value="1.20" inputmode="decimal"></div>
  <div class="room-field"><label for="ffc-dd">Desk depth (m)</label><input id="ffc-dd" type="number" step="0.01" min="0.2" max="2" value="0.60" inputmode="decimal"></div>
</div>
<div class="room-inputs room-inputs-two" data-ffc-panel="ft" hidden>
  <div class="room-field"><span>Desk width</span>
    <div class="room-ft-pair">
      <label for="ffc-dw-ft">ft</label><input id="ffc-dw-ft" type="number" min="0" max="13" value="3" inputmode="numeric">
      <label for="ffc-dw-in">in</label><input id="ffc-dw-in" type="number" min="0" max="11" value="11" inputmode="numeric">
    </div>
  </div>
  <div class="room-field"><span>Desk depth</span>
    <div class="room-ft-pair">
      <label for="ffc-dd-ft">ft</label><input id="ffc-dd-ft" type="number" min="0" max="6" value="1" inputmode="numeric">
      <label for="ffc-dd-in">in</label><input id="ffc-dd-in" type="number" min="0" max="11" value="11" inputmode="numeric">
    </div>
  </div>
</div>
<fieldset class="room-units">
  <legend>Floor under the desk</legend>
  <label><input type="checkbox" id="ffc-pedals"> Check Honeycomb Charlie pedals on the floor</label>
</fieldset>
<div class="room-inputs room-inputs-two" data-ffc-pedals hidden>
  <div class="room-field"><label for="ffc-fw">Clear floor width under the desk (m)</label><input id="ffc-fw" type="number" step="0.01" min="0.2" max="4" value="0.70" inputmode="decimal"></div>
  <div class="room-field"><label for="ffc-fd">Clear floor depth under the desk (m)</label><input id="ffc-fd" type="number" step="0.01" min="0.2" max="2" value="0.55" inputmode="decimal"></div>
</div>
</div>
<div data-ffc-layout="cockpit" hidden>
<p class="small">Length is the direction the seat faces. Width is side to side. Measure the clear floor, not the whole room, if furniture stays in place.</p>
<div class="room-inputs room-inputs-two" data-ffc-panel="m">
  <div class="room-field"><label for="ffc-cl">Clear length (m)</label><input id="ffc-cl" type="number" step="0.01" min="0.4" max="6" value="1.80" inputmode="decimal"></div>
  <div class="room-field"><label for="ffc-cw">Clear width (m)</label><input id="ffc-cw" type="number" step="0.01" min="0.4" max="6" value="1.20" inputmode="decimal"></div>
  <div class="room-field"><label for="ffc-ch">Clear height above the floor (m), optional</label><input id="ffc-ch" type="number" step="0.01" min="0" max="4" value="" inputmode="decimal"></div>
  <div class="room-field"><label for="ffc-uh">User height (m), optional</label><input id="ffc-uh" type="number" step="0.01" min="0" max="2.4" value="" inputmode="decimal"></div>
</div>
<div class="room-inputs room-inputs-two" data-ffc-panel="ft" hidden>
  <div class="room-field"><span>Clear length</span>
    <div class="room-ft-pair">
      <label for="ffc-cl-ft">ft</label><input id="ffc-cl-ft" type="number" min="0" max="20" value="5" inputmode="numeric">
      <label for="ffc-cl-in">in</label><input id="ffc-cl-in" type="number" min="0" max="11" value="11" inputmode="numeric">
    </div>
  </div>
  <div class="room-field"><span>Clear width</span>
    <div class="room-ft-pair">
      <label for="ffc-cw-ft">ft</label><input id="ffc-cw-ft" type="number" min="0" max="20" value="3" inputmode="numeric">
      <label for="ffc-cw-in">in</label><input id="ffc-cw-in" type="number" min="0" max="11" value="11" inputmode="numeric">
    </div>
  </div>
</div>
<p class="small">Feet-and-inches entry covers length and width. Use metres for the optional height and user-height checks.</p>
<fieldset class="room-units">
  <legend>Packed box, optional</legend>
  <label><input type="checkbox" id="ffc-door"> Check a doorway opening against the official packed box</label>
</fieldset>
<div class="room-inputs room-inputs-two" data-ffc-door hidden>
  <div class="room-field"><label for="ffc-door-w">Clear doorway width (m)</label><input id="ffc-door-w" type="number" step="0.01" min="0.3" max="3" value="0.76" inputmode="decimal"></div>
  <div class="room-field"><label for="ffc-door-h">Clear doorway height (m)</label><input id="ffc-door-h" type="number" step="0.01" min="0.3" max="3" value="1.98" inputmode="decimal"></div>
</div>
</div>
<div id="ffc-results" class="room-results" role="status" aria-live="polite">
<p class="small">Enable JavaScript to compare your measurements with the official sizes.</p>
</div>
</div>
<h2>Official sizes used here</h2>
<div class="tbl"><table>
<thead><tr><th scope="col">Item</th><th scope="col">Official figure, re-read 28 Dec 2026</th><th scope="col">How the checker uses it</th></tr></thead>
<tbody>
<tr><td>Logitech Flight Yoke, UK product page</td><td>Height 18.5 cm, width 31 cm, length 46.4 cm. Yoke clamp listed separately at 24.7 x 15.5 x 16.7 cm</td><td>Desk must cover 46.4 cm and 31 cm, either way round. The clamp is not added into that check</td></tr>
<tr><td>Logitech Flight Yoke, support specifications</td><td>Height 185 mm, width 464 mm, depth 310 mm</td><td>Same two plan edges. The checker does not choose which edge is width</td></tr>
<tr><td>Logitech throttle quadrant, included with that yoke</td><td>UK product page: 9 cm high, 17.5 cm wide, 17.5 cm long. Support page: 90 x 175 x 175 mm</td><td>Desk must cover 17.5 cm by 17.5 cm</td></tr>
<tr><td>Honeycomb Alpha</td><td>Width 273 mm, depth 410 mm, height 208 mm</td><td>Desk must cover 410 mm and 273 mm, either way round. The dimension block did not print a clamp size</td></tr>
<tr><td>Honeycomb Bravo</td><td>Width 273 mm, depth 382 mm, height 198 mm</td><td>Desk must cover 382 mm and 273 mm, either way round. The dimension block did not print a clamp size</td></tr>
<tr><td>Thrustmaster TCA Sidestick Airbus Edition</td><td>Width 195 mm, depth 195 mm, height 225 mm</td><td>Desk must cover 195 mm by 195 mm</td></tr>
<tr><td>Thrustmaster TCA Quadrant Airbus Edition</td><td>Product page: width 85 mm, depth 255 mm, height 145 mm. Eshop page: width 255 mm, depth 145 mm, height 85 mm</td><td>A desk that covers 255 mm both ways covers every published edge. A smaller desk is marked as unconfirmed, because the official labels disagree</td></tr>
<tr><td>Honeycomb Charlie rudder pedals</td><td>Width 498 mm, depth 457 mm, height 210 mm</td><td>Floor under the desk, not the desktop</td></tr>
<tr><td>Next Level Racing NLR-S018</td><td>153 cm long, 99 cm wide, 122 cm high. Supported user height 120 to 210 cm. Packed box 100 x 54 x 48 cm</td><td>Clear floor, optional height, optional user height, optional doorway against the packed box</td></tr>
</tbody>
</table></div>
<p>The official NLR-S018 article says Boeing military and commercial editions are separate variants. We have not opened those variant pages for a different size, so they are not in this checker. Honeycomb Alpha and Bravo box contents list a dual mounting solution. Leave extra desk room for that mount. The official UK Logitech throttle-clamp width is still printed as 11 mm, while the official US page printed 11 cm, so this checker does not use the clamp width. Written desk notes stay on [[link:/flight/room-and-desk-setup/|room and desk setup]]. The written cockpit size stays on [[link:/flight/cockpit-rig-footprint/|cockpit-rig footprint]].</p>
""" + SRC_FLIGHT_FIT,
    tool=True,
    howto={
        "name": "Check a flight-sim desk or cockpit against official sizes",
        "steps": [
            ("Choose desk or cockpit", "Use the desk path for clamped controls, or the cockpit path for the official NLR-S018 frame."),
            ("Enter the measured space", "Replace the starting numbers with the desk or clear floor you measured, in metres or in feet and inches."),
            ("Read each official size on its own", "A desk that covers one control may still be too small for two controls side by side. The checker does not invent a combined desk width."),
            ("Add the floor or doorway only if you measured it", "Charlie pedals need floor under the desk. A packed NLR-S018 box can be checked only against a doorway opening you measured."),
        ],
    },
)


def apply_overnight3(pages):
    """Link the flight room-fit checker from hubs and related flight guides."""
    by = {p["path"]: p for p in pages}

    tools = by.get("/tools/")
    if tools and "/flight/room-fit-checker/" not in (tools.get("body") or ""):
        tools["description"] = (
            "UK planning tools for a home golf bay, sim racing rig or flight-sim desk: room fit, throw, viewing distance and seating."
        )
        tools["direct_answer"] = (
            tools["direct_answer"][0],
            "This hub lists the interactive planning tools on [[SITE_NAME]]. Golf tools cover room fit, screen and projector throw, viewing distance, room darkness, dated costs, a beginner checklist and official projector fan ratings. Racing tools compare a measured floor with official footprints, and plan seat and pedal positions from official figures. The flight tool compares a measured desk or floor with official control sizes and the official NLR-S018 footprint. Each tool runs in the browser. Nothing is sent off the page. Figures are official maker numbers or dated snapshots, not tests.",
        )
        tools["body"] = tools["body"].replace(
            "These tools help you plan a UK home golf bay or sim racing rig from figures already cited on this site.",
            "These tools help you plan a UK home golf bay, sim racing rig or flight-sim desk from official figures.",
            1,
        )
        tools["body"] = tools["body"].replace(
            '<a class="card tile" href="[[BP]]/golf/budget-build-configurator/"><div><h3>Budget build configurator</h3><p>Includes dated sim racing baskets as well as golf bands.</p></div><span class="tile-cta">Open the configurator &rarr;</span></a>\n</div>',
            '<a class="card tile" href="[[BP]]/golf/budget-build-configurator/"><div><h3>Budget build configurator</h3><p>Includes dated sim racing baskets as well as golf bands.</p></div><span class="tile-cta">Open the configurator &rarr;</span></a>\n</div>\n'
            "<h2>Flight sim tools</h2>\n"
            '<div class="cards two">\n'
            '<a class="card tile" href="[[BP]]/flight/room-fit-checker/"><div><h3>Flight sim room fit checker</h3><p>Compare a measured desk or floor with official control sizes and the official NLR-S018 footprint.</p></div><span class="tile-cta">Open the flight checker &rarr;</span></a>\n'
            "</div>",
            1,
        )
        tools["body"] = tools["body"].replace(
            "The golf reading order is on [[link:/golf/start-here/|home golf: start here]].",
            "The golf reading order is on [[link:/golf/start-here/|home golf: start here]]. The flight reading order is on [[link:/flight/start-here/|home flight sim: start here]].",
            1,
        )
        related = list(tools.get("related") or [])
        if not any(item[0] == "/flight/room-fit-checker/" for item in related):
            related.append(("/flight/room-fit-checker/", "Flight sim room fit checker", "Official control sizes and the NLR-S018 footprint."))
            tools["related"] = related
        itemlist = list(tools.get("itemlist") or [])
        if not any(item[1] == "/flight/room-fit-checker/" for item in itemlist):
            itemlist.append(("Flight sim room fit checker", "/flight/room-fit-checker/"))
            tools["itemlist"] = itemlist

    hub = by.get("/flight/")
    if hub and "/flight/room-fit-checker/" not in (hub.get("body") or ""):
        hub["description"] = (
            "UK home flight sim guides: official control sizes, a desk and cockpit fit checker, and MSFS 2024 requirements."
        )
        needle = '<a class="card tile" href="[[BP]]/flight/cockpit-rig-footprint/">'
        insert = (
            '<a class="card tile" href="[[BP]]/flight/room-fit-checker/"><div><h3>Room fit checker</h3>'
            "<p>Compare a measured desk or floor with official control sizes and the NLR-S018 footprint.</p>"
            '</div><span class="tile-cta">Open the checker &rarr;</span></a>\n'
        )
        if needle in hub["body"]:
            hub["body"] = hub["body"].replace(needle, insert + needle, 1)
        if "[[link:/tools/|planning tools]]" not in hub["body"]:
            hub["body"] += (
                "<p>Interactive checks for a golf bay, a racing rig and a flight-sim desk are on the "
                "[[link:/tools/|planning tools]] hub.</p>"
            )
        related = list(hub.get("related") or [])
        if related and not any(item[0] == "/flight/room-fit-checker/" for item in related):
            related[-1] = ("/flight/room-fit-checker/", "Room fit checker", "Official sizes against a measured desk or floor.")
            hub["related"] = related

    start = by.get("/flight/start-here/")
    if start and "/flight/room-fit-checker/" not in (start.get("body") or ""):
        needle = "<li>[[link:/flight/cockpit-rig-footprint/|Cockpit-rig footprint]]"
        extra = (
            "<li>[[link:/flight/room-fit-checker/|Room fit checker]] — Compare a measured desk or floor with the official sizes on the two pages above.</li>\n"
            + needle
        )
        if needle in start["body"]:
            start["body"] = start["body"].replace(needle, extra, 1)

    desk = by.get("/flight/room-and-desk-setup/")
    if desk and "/flight/room-fit-checker/" not in (desk.get("body") or ""):
        desk["body"] += (
            "<p>To compare a desk you have already measured with these official sizes, use the "
            "[[link:/flight/room-fit-checker/|flight sim room fit checker]].</p>"
        )

    foot = by.get("/flight/cockpit-rig-footprint/")
    if foot and "/flight/room-fit-checker/" not in (foot.get("body") or ""):
        foot["body"] += (
            "<p>To compare a floor you have already measured with the official NLR-S018 size, use the "
            "[[link:/flight/room-fit-checker/|flight sim room fit checker]].</p>"
        )

    shared = by.get("/compare/one-room-three-sims/")
    if shared and "/flight/room-fit-checker/" not in (shared.get("body") or ""):
        shared["body"] += (
            "<p>For the flight rectangle on its own, use the "
            "[[link:/flight/room-fit-checker/|flight sim room fit checker]]. "
            "Golf and racing checks stay on the [[link:/golf/garage-room-fit-checker/|garage and room fit checker]] and the "
            "[[link:/racing/room-fit-checker/|sim racing room fit checker]].</p>"
        )


OVERNIGHT3_PAGES = [FLIGHT_FIT]
