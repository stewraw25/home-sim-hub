# Overnight pass, 29 Dec 2026: first-visit layout polish and a saved set-up plan.
# The plan reuses official figures already used by the room checkers.
# It stores measurements only in the visitor's browser. No invented sizes, prices or reviews.

SETUP_PLAN = {
    "path": "/tools/setup-plan/",
    "title": "Save a room set-up plan (UK)",
    "short": "Set-up plan",
    "crumbs": [("Tools", "/tools/")],
    "og": "compare",
    "tool": True,
    "description": "Enter a golf, racing or flight room once, compare it with official figures already on this site, then save or print the plan in your browser.",
    "direct_answer": (
        "Can I save one set-up plan for my room?",
        "Yes. Choose golf, sim racing or flight, enter the measurements you took, and save the plan in this browser. The plan compares those numbers with official figures already cited on the room checkers. Nothing is sent off the page. This site does not publish a standard UK room size.",
    ),
    "faq": [
        ("Where is the plan saved?", "Only in this browser, using local storage. Clearing the browser data removes it. The plan is not sent to this site."),
        ("Does the plan invent a room size?", "No. It uses the measurements you enter and official figures already used by the golf, racing and flight room checkers."),
        ("Can I print the plan?", "Yes. Use Print this plan after the measurements are usable. The printed page keeps the measurements and the official comparisons."),
    ],
    "related": [
        ("/golf/golf-bay-calculator/", "Golf bay calculator", "The same official ceiling, width and depth figures."),
        ("/racing/room-fit-checker/", "Racing room fit checker", "Official Playseat and Next Level Racing footprints."),
        ("/flight/room-fit-checker/", "Flight room fit checker", "Official control sizes and the NLR-S018 footprint."),
    ],
    "body": '''<p class="lede">Use this page when you want one saved plan for a golf bay, a sim racing floor or a flight-sim desk. Enter the measurements you took. The plan compares them with official figures already used by the room checkers, then lets you save or print that plan. It runs in your browser. Nothing is sent off the page.</p>
<div class="callout">This is a planning check, not a survey and not a product test. Official figures keep the maker's unit first. Conversions use 1 m = 3.28084 ft and are ours.</div>
<div class="room-tool" id="setup-plan">
<h2>Your measurements</h2>
<fieldset class="room-choices setup-kinds">
<legend>What are you planning?</legend>
<label><input type="radio" name="sp-kind" value="golf" checked> Golf bay</label>
<label><input type="radio" name="sp-kind" value="racing"> Sim racing floor</label>
<label><input type="radio" name="sp-kind" value="flight-desk"> Flight-sim desk</label>
<label><input type="radio" name="sp-kind" value="flight-floor"> Flight-sim cockpit floor</label>
</fieldset>
<p class="room-measure-note">Enter metres. The golf bay calculator also accepts feet and inches.</p>
<div class="room-inputs" data-sp-kind="golf">
<div class="room-field"><label for="sp-golf-h">Ceiling height</label><input id="sp-golf-h" type="number" min="0.5" max="8" step="0.01" inputmode="decimal"></div>
<div class="room-field"><label for="sp-golf-w">Room width</label><input id="sp-golf-w" type="number" min="0.5" max="20" step="0.01" inputmode="decimal"></div>
<div class="room-field"><label for="sp-golf-d">Room depth</label><input id="sp-golf-d" type="number" min="0.5" max="20" step="0.01" inputmode="decimal"></div>
</div>
<div class="room-inputs room-inputs-two" data-sp-kind="racing" hidden>
<div class="room-field"><label for="sp-race-l">Clear length</label><input id="sp-race-l" type="number" min="0.3" max="20" step="0.01" inputmode="decimal"></div>
<div class="room-field"><label for="sp-race-w">Clear width</label><input id="sp-race-w" type="number" min="0.3" max="20" step="0.01" inputmode="decimal"></div>
</div>
<div class="room-inputs room-inputs-two" data-sp-kind="flight-desk" hidden>
<div class="room-field"><label for="sp-desk-w">Desk width</label><input id="sp-desk-w" type="number" min="0.2" max="5" step="0.01" inputmode="decimal"></div>
<div class="room-field"><label for="sp-desk-d">Desk depth</label><input id="sp-desk-d" type="number" min="0.2" max="5" step="0.01" inputmode="decimal"></div>
</div>
<div class="room-inputs room-inputs-two" data-sp-kind="flight-floor" hidden>
<div class="room-field"><label for="sp-floor-l">Clear length</label><input id="sp-floor-l" type="number" min="0.3" max="20" step="0.01" inputmode="decimal"></div>
<div class="room-field"><label for="sp-floor-w">Clear width</label><input id="sp-floor-w" type="number" min="0.3" max="20" step="0.01" inputmode="decimal"></div>
</div>
<div class="setup-plan-actions">
<button type="button" class="btn" id="sp-save">Save this plan</button>
<button type="button" class="btn-outline" id="sp-print">Print this plan</button>
<button type="button" class="btn-outline" id="sp-clear">Clear saved plan</button>
</div>
<p class="room-measure-note" id="sp-status" role="status"></p>
<div id="setup-plan-results" class="room-results" aria-live="polite"></div>
</div>
<p>The fuller checks stay on the [[link:/golf/golf-bay-calculator/|golf bay calculator]], the [[link:/racing/room-fit-checker/|racing room fit checker]] and the [[link:/flight/room-fit-checker/|flight room fit checker]].</p>
''',
}


def apply_overnight10(pages):
    by = {pg["path"]: pg for pg in pages}

    missing = by.get("/404.html")
    if missing:
        missing["related"] = [
            ("/golf/", "Home golf", "Room sizes, launch monitors, nets and planning tools for a UK golf bay."),
            ("/racing/", "Sim racing", "Wheels, pedals, cockpits and floor checks for a UK sim racing rig."),
            ("/flight/", "Flight sim", "Desk space, official control sizes and simulator requirements."),
        ]
        missing["body"] = (
            "<p>That page couldn't be found. Try the [[link:/|home page]], [[link:/compare/|compare brands]], "
            "[[link:/golf/|home golf]], [[link:/racing/|sim racing]], [[link:/flight/|flight sim]], "
            "[[link:/tools/|planning tools]] or [[link:/search/|search]].</p>"
        )

    tools = by.get("/tools/")
    if tools and "/tools/setup-plan/" not in (tools.get("body") or ""):
        card = (
            '<a class="card tile" href="[[BP]]/tools/setup-plan/"><div><h3>Saved set-up plan</h3>'
            "<p>Enter a golf, racing or flight room once, compare it with official figures, then save or print the plan in this browser.</p>"
            '</div><span class="tile-cta">Open the set-up plan &rarr;</span></a>\n'
        )
        tools["body"] = card + (tools.get("body") or "")
        related = list(tools.get("related") or [])
        if not any(item[0] == "/tools/setup-plan/" for item in related):
            related.insert(0, ("/tools/setup-plan/", "Saved set-up plan", "Save or print one room plan in this browser."))
            tools["related"] = related[:6]
        if tools.get("direct_answer"):
            q, a = tools["direct_answer"]
            if "set-up plan" not in a:
                tools["direct_answer"] = (q, a + " A saved set-up plan can keep one golf, racing or flight measurement set in the browser.")

    links = (
        ("/golf/golf-bay-calculator/", "<p>To keep these measurements with the official comparisons, save them on the [[link:/tools/setup-plan/|set-up plan]]. The plan stays in this browser.</p>"),
        ("/racing/room-fit-checker/", "<p>To keep this floor measurement with the official footprints, save it on the [[link:/tools/setup-plan/|set-up plan]]. The plan stays in this browser.</p>"),
        ("/flight/room-fit-checker/", "<p>To keep this desk or floor measurement with the official sizes, save it on the [[link:/tools/setup-plan/|set-up plan]]. The plan stays in this browser.</p>"),
        ("/golf/", "<p>If you already have the room measurements, save them on the [[link:/tools/setup-plan/|set-up plan]] and print that plan.</p>"),
        ("/racing/", "<p>If you already have the floor measurements, save them on the [[link:/tools/setup-plan/|set-up plan]] and print that plan.</p>"),
        ("/flight/", "<p>If you already have the desk or floor measurements, save them on the [[link:/tools/setup-plan/|set-up plan]] and print that plan.</p>"),
    )
    for path, sentence in links:
        page = by.get(path)
        if page and "/tools/setup-plan/" not in (page.get("body") or ""):
            page["body"] = (page.get("body") or "") + sentence

    updated = by.get("/updated/")
    if updated and "Saved set-up plan" not in (updated.get("body") or ""):
        updated["body"] = updated["body"].replace(
            "<li>Page titles are kept to 60 characters and meta descriptions to 160 characters. The garage fit checker and the dated UK hardware page now open with a short answer.</li>",
            "<li>Page titles are kept to 60 characters and meta descriptions to 160 characters. The garage fit checker and the dated UK hardware page now open with a short answer.</li>\n"
            "<li>Saved set-up plan: enter a golf, racing or flight room, compare it with official figures already on the site, then save or print the plan in the browser.</li>",
            1,
        )


OVERNIGHT10_PAGES = [SETUP_PLAN]
