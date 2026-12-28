# Second overnight pass, 28 Dec 2026: viewing-distance, room-darkness,
# seating/pedal and acoustics tools. Official maker figures already cited
# on this site, plus official projector noise figures read on 28 Dec 2026.
# No invented products, prices, tests, garage sizes or cost bands.

GOLF = [("Home golf", "/golf/")]
RACING = [("Sim racing", "/racing/")]

SRC_VIEW = """<h2>Sources</h2><ul class="sources">
<li>SimSpace official Impact Screen Care &amp; Use Guide, 6 August 2024, re-read 28 Dec 2026: https://simspacegolf.com/blogs/articles/simspace-golf-impact-screen-care-use-guide</li>
<li>Rapsodo official golf FAQ, already cited on this site: at least 8 ft from the ball to the net</li>
<li>Garmin Approach R10 official ball-flight distance already cited on this site: at least 2.4 m (8 ft) indoors</li>
<li>SkyTrak official comfortable room depth already cited on this site: 17 ft</li>
</ul>"""

SRC_DARK = """<h2>Sources</h2><ul class="sources">
<li>Square Golf UK Home product page, re-read 28 Dec 2026: https://squaregolf.co.uk/products/square-golf-home-launch-monitor</li>
<li>Square Golf official help article, Does lighting really matter that much?: https://squaregolf.zendesk.com/hc/en-gb/articles/5303396257823-Does-lighting-really-matter-that-much</li>
<li>SkyTrak Launch Monitor Tips for Use Guide, already cited on the conservatory page: https://resources.skytrakgolf.com/tips-for-use-guide</li>
<li>BenQ TH671ST, AH700ST and Optoma GT1080HDR lumen figures already cited on this site</li>
</ul>"""

SRC_SEAT = """<h2>Sources</h2><ul class="sources">
<li>Playseat Challenge ActiFit FAQ: https://www.playseat.com/en-us/pages/faq-challenge-actifit</li>
<li>Next Level Racing F-GT support page: https://support.nextlevelracing.com/hc/en-us/articles/13018208861199-Next-Level-Racing-F-GT-Cockpit-NLR-S010</li>
<li>Official Logitech G PRO pedal floor-mount note and official Fanatec CSL Elite Pedals V2 force figures, already cited on this site</li>
<li>Amazon UK listing for the Grefinity wheel stand, checked 30 Nov 2026</li>
</ul>"""

SRC_NOISE = """<h2>Sources</h2><ul class="sources">
<li>BenQ TH671ST specifications, Acoustic Noise (Typ./Eco.) 33/29 dB, read 28 Dec 2026: https://www.benq.com/en-us/projector/home-projectors/th671st/spec.html</li>
<li>BenQ AH700ST specifications, Acoustic Noise (Typ./Eco.) 32db/29db, read 28 Dec 2026: https://www.benq.eu/en-eu/projector/golf/ah700st/spec.html</li>
<li>Optoma GT1080HDR official specifications, Noise level (min) 26dB and (max) 28dB, read 28 Dec 2026: https://www.optomausa.com/product/gt1080hdr</li>
<li>No club, mat, ball, wheel or pedal sound level was measured for this site</li>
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


VIEWING = _page(
    "/golf/viewing-distance-planner/",
    "How far should a golfer and a spectator sit from a golf simulator screen?",
    "Enter the clear depth from the screen face to the back of the hitting area, and the distance you plan to stand from the screen. For a SimSpace screen, the official care guide says to stand at least 10 to 12 feet away to reduce bounce-back. Official Garmin R10 wording already cited on this site asks for at least 2.4 m of ball flight indoors. Official Rapsodo FAQ wording asks for at least 8 ft from the ball to the net. Spectator space is whatever depth remains behind the hitting position. This planner does not use a cinema viewing angle, and it does not replace the throw calculator.",
    "Golf simulator viewing distance planner (UK)",
    "Viewing distance planner",
    GOLF,
    "Plan golfer standing distance and leftover spectator depth from official SimSpace, Garmin and Rapsodo figures, without repeating projector throw.",
    [
        ("Is this the same as the screen and throw calculator?", "No. The throw calculator works projector-to-screen distance from official throw ratios. This planner checks how far the golfer stands from the screen, and how much depth is left behind that hitting position."),
        ("How far should you stand from a SimSpace screen?", "The official SimSpace care and use guide, re-read 28 Dec 2026, says to stand at least 10 to 12 feet away from the screen for safety and to reduce ball bounce-back. That official figure is for SimSpace screens."),
        ("Does this planner use a cinema viewing angle?", "No. A golf bay is not a cinema. We do not apply a withdrawn cinema guideline, and we do not invent a spectator viewing angle."),
        ("Where should a spectator sit?", "Behind the hitting position, out of the swing and out of the ball line. This planner only reports the depth left behind the planned standing distance. It does not invent a chair size."),
    ],
    [
        ("/golf/screen-and-throw-calculator/", "Screen and throw calculator", "Listed screen sizes and official projector throw."),
        ("/golf/impact-screen-distance-and-bounce-back/", "Screen distance and bounce-back", "Official SimSpace wall gap and standing distance."),
        ("/golf/golf-bay-calculator/", "Golf bay calculator", "Ceiling, width and depth against official figures."),
        ("/tools/", "Planning tools", "Every interactive tool on this site."),
    ],
    """<p class="lede">A projected bay has two different distances. Projector throw is lens to image. Viewing and standing distance is golfer to screen. This planner covers the second distance only, using official figures already cited on this site.</p>
<div class="callout">Nothing is sent off this page. Conversions use 1 m = 3.28084 ft. They are ours, not the maker's. Official SimSpace standing distance is a bounce-back figure for SimSpace screens. Follow the maker of the screen you actually buy if they publish a different figure.</div>
<div class="room-tool" id="viewing-distance-planner">
<h2>Enter depth and standing distance</h2>
<p class="small">Clear depth is from the screen face back to the last usable floor behind the golfer. Standing distance is from the screen face to the hitting position.</p>
<fieldset class="room-units">
  <legend>Units</legend>
  <label><input type="radio" name="vdp-units" value="m" checked> Metres</label>
  <label><input type="radio" name="vdp-units" value="ft"> Feet and inches</label>
</fieldset>
<div class="room-inputs room-inputs-two" data-vdp-panel="m">
  <div class="room-field"><label for="vdp-d">Clear depth from the screen (m)</label><input id="vdp-d" type="number" step="0.05" min="1.5" max="15" value="5.00" inputmode="decimal"></div>
  <div class="room-field"><label for="vdp-s">Planned standing distance (m)</label><input id="vdp-s" type="number" step="0.05" min="1.0" max="12" value="3.20" inputmode="decimal"></div>
</div>
<div class="room-inputs room-inputs-two" data-vdp-panel="ft" hidden>
  <div class="room-field"><span>Clear depth from the screen</span>
    <div class="room-ft-pair">
      <label for="vdp-d-ft">ft</label><input id="vdp-d-ft" type="number" min="0" max="50" value="16" inputmode="numeric">
      <label for="vdp-d-in">in</label><input id="vdp-d-in" type="number" min="0" max="11" value="5" inputmode="numeric">
    </div>
  </div>
  <div class="room-field"><span>Planned standing distance</span>
    <div class="room-ft-pair">
      <label for="vdp-s-ft">ft</label><input id="vdp-s-ft" type="number" min="0" max="40" value="10" inputmode="numeric">
      <label for="vdp-s-in">in</label><input id="vdp-s-in" type="number" min="0" max="11" value="6" inputmode="numeric">
    </div>
  </div>
</div>
<fieldset class="room-choices">
  <legend>Catch surface</legend>
  <label><input type="radio" name="vdp-catch" value="simspace" checked> SimSpace impact screen</label>
  <label><input type="radio" name="vdp-catch" value="other-screen"> Another impact screen</label>
  <label><input type="radio" name="vdp-catch" value="net"> Practice net</label>
</fieldset>
<div id="vdp-results" class="room-results" role="status" aria-live="polite">
<p class="small">Enable JavaScript to compare the planned standing distance with official figures already cited on this site.</p>
</div>
</div>
<h2>Official figures used here</h2>
<div class="tbl"><table>
<thead><tr><th scope="col">Figure</th><th scope="col">Official or already cited</th><th scope="col">What it is not</th></tr></thead>
<tbody>
<tr><td>SimSpace standing distance</td><td>At least 10 to 12 feet from the screen, official care guide, 6 August 2024</td><td>Not a projector throw distance, and not a figure for every screen brand</td></tr>
<tr><td>Garmin Approach R10 ball flight</td><td>At least 2.4 m (8 ft) indoors, already cited on this site</td><td>Not a spectator seating distance</td></tr>
<tr><td>Rapsodo ball to net</td><td>At least 8 ft, official golf FAQ already cited on this site</td><td>Radar units also need official depth behind the ball</td></tr>
<tr><td>SkyTrak comfortable room depth</td><td>17 ft, already cited on this site</td><td>A maker comfort figure, not a UK room standard</td></tr>
</tbody>
</table></div>
<p>Work projector throw on the [[link:/golf/screen-and-throw-calculator/|screen and throw calculator]]. Official wall-gap notes stay on [[link:/golf/impact-screen-distance-and-bounce-back/|impact screen distance and bounce-back]].</p>
""" + SRC_VIEW,
    tool=True,
)


DARKNESS = _page(
    "/golf/room-darkness-planner/",
    "How dark does a golf simulator room need to be?",
    "There is no lux figure on this site. Official Square Golf Home wording asks for indoor use in a room with little or no sunlight, with the front of the unit not facing sunlight. Official Square Golf help wording says bright sunlight or infrared from windows can interfere with readings. Official SkyTrak Launch Monitor wording already cited on the conservatory page says direct sun into the optic lens can create problems. Cited projector brightness is 3,000 ANSI lumens on the TH671ST, 4,000 ANSI lumens on the AH700ST, and 3,800 lumens on the GT1080HDR. Keep the mat and your feet visible so you can swing safely.",
    "Golf simulator room darkness planner (UK)",
    "Room darkness planner",
    GOLF,
    "Plan golf-bay light from official Square Golf sunlight notes and cited projector lumens, without inventing a lux or blackout rating.",
    [
        ("Have you measured how dark a bay should be?", "No. We do not publish a lux or nits figure. Follow the official manual for the launch monitor and projector you own."),
        ("What does Square Golf officially say about sunlight?", "Official UK Home wording, re-read 28 Dec 2026, is indoor use only, keep out of direct sunlight, a room with little or no sunlight, and the front of the monitor should not directly face sunlight. Official help wording says bright sunlight or infrared from windows can interfere with readings."),
        ("Do the listed projectors publish a lumen figure?", "Yes. Figures already cited on this site are 3,000 ANSI lumens for the TH671ST, 4,000 ANSI lumens for the AH700ST, and 3,800 lumens for the GT1080HDR. We have not measured brightness."),
        ("Is this the same as the lighting and glare guide?", "The lighting and glare guide is the general reading page. This planner asks about windows, a garage door, the monitor type and whether you will project a picture, then repeats the official notes that match those answers."),
    ],
    [
        ("/golf/golf-simulator-lighting-and-glare/", "Lighting and glare", "Keep light off the screen and the swing area visible."),
        ("/golf/golf-simulator-in-a-conservatory/", "Conservatory bay", "Official sunlight notes for a glass room."),
        ("/golf/golf-simulator-projectors/", "Golf simulator projectors", "Cited lumens and official throw."),
        ("/tools/", "Planning tools", "Every interactive tool on this site."),
    ],
    """<p class="lede">A camera launch monitor and a projector both care about stray light, but they care in different ways. This planner uses official sunlight notes and cited lumen figures. It does not invent a darkness rating.</p>
<div class="callout">Nothing is sent off this page. We have not measured contrast, lux or a blackout-blind rating. New lighting circuits are electrical work for a qualified electrician.</div>
<div class="room-tool" id="room-darkness-planner">
<h2>Describe the room and the kit</h2>
<fieldset class="room-choices">
  <legend>Windows or glass</legend>
  <label><input type="radio" name="rdp-glass" value="none" checked> No window facing the hitting area</label>
  <label><input type="radio" name="rdp-glass" value="window"> A window can light the ball or the screen</label>
  <label><input type="radio" name="rdp-glass" value="glass"> Conservatory or other glass room</label>
</fieldset>
<fieldset class="room-choices">
  <legend>Garage door, if the bay is in a garage</legend>
  <label><input type="radio" name="rdp-door" value="na" checked> Not a garage, or the door stays shut</label>
  <label><input type="radio" name="rdp-door" value="open"> The door may be open while you practise</label>
</fieldset>
<fieldset class="room-choices">
  <legend>Launch monitor type</legend>
  <label><input type="radio" name="rdp-lm" value="square" checked> Square Golf Home</label>
  <label><input type="radio" name="rdp-lm" value="camera"> Another camera unit</label>
  <label><input type="radio" name="rdp-lm" value="radar"> A radar unit</label>
  <label><input type="radio" name="rdp-lm" value="undecided"> Not chosen yet</label>
</fieldset>
<fieldset class="room-choices">
  <legend>Picture</legend>
  <label><input type="radio" name="rdp-pic" value="projector" checked> Impact screen and projector</label>
  <label><input type="radio" name="rdp-pic" value="none"> Net or numbers only, no projector</label>
</fieldset>
<div id="rdp-results" class="room-results" role="status" aria-live="polite">
<p class="small">Enable JavaScript to match these answers with official sunlight notes and cited lumen figures.</p>
</div>
</div>
<h2>A short check at the time you will practise</h2>
<ol>
<li>Stand at the planned tee and look at the planned screen or net face for bright patches.</li>
<li>If you will use Square Golf Home, keep the room to little or no sunlight, and do not point the front of the unit at sunlight.</li>
<li>If you will project a picture, dim lights that fall on the screen face, but keep the mat and your feet visible.</li>
<li>Do not hang a fitting where a club could hit it. Measure from the mat, as on the [[link:/golf/golf-simulator-ceiling-height/|ceiling height]] guide.</li>
</ol>
<p>General lighting notes stay on [[link:/golf/golf-simulator-lighting-and-glare/|lighting and glare]]. Glass-room notes stay on [[link:/golf/golf-simulator-in-a-conservatory/|a conservatory bay]].</p>
""" + SRC_DARK,
    tool=True,
)


SEATING = _page(
    "/racing/seating-and-pedal-planner/",
    "How should you plan sim racing seat and pedal positions from official figures?",
    "Choose the mount, whether the pedals sit on the floor or on a cockpit, and which listed pedal set you have. The planner repeats official footprints already cited on this site: Grefinity listed 57.4 x 48 cm, Playseat Challenge ActiFit 136 x 54 cm, Next Level Racing F-GT 140 x 60 cm in GT mode or 170 x 60 cm in Formula mode. Official Logitech G PRO wording is that 30 kg is likely the maximum unless floor pedals are secured. Official Fanatec CSL Elite Pedals V2 wording is up to 90 kg at the plate. Those kilogram figures are maker input ranges, not a target for your legs. This is not medical advice, and we do not invent a seating angle.",
    "Sim racing seating and pedal planner (UK)",
    "Seating and pedal planner",
    RACING,
    "Plan a UK sim racing seat and pedal layout from official footprints and official Logitech and Fanatec pedal-force notes.",
    [
        ("Is this the same as the seating position checklist?", "The seating position page is a short reading checklist. This planner asks which mount, pedal location and listed pedal set you have, then repeats the official footprint and pedal-force notes that match those answers."),
        ("What if the pedals sit on the floor?", "Official Logitech G PRO guidance already cited on this site is that 30 kg is likely the maximum unless the pedals are secured, and that lower values may be needed to stop them sliding."),
        ("Do you publish a seating angle?", "No. Bodies and cars differ. Sit so you can press each pedal fully with a slight bend left in the knee, and stop if anything hurts. That is a planning check, not medical advice."),
        ("Which footprints does this planner use?", "Only footprints already cited on this site: listed Grefinity 57.4 x 48 cm, official Playseat Challenge ActiFit 136 x 54 cm, and official Next Level Racing F-GT 140 x 60 cm in GT mode or 170 x 60 cm in Formula mode."),
    ],
    [
        ("/racing/sim-racing-seating-position/", "Seating position", "A checklist after the mount is decided."),
        ("/racing/room-fit-checker/", "Racing room fit checker", "Official footprints against a measured floor."),
        ("/racing/gt-vs-formula-seating/", "GT vs Formula seating", "Official F-GT sizes for the two sitting positions."),
        ("/racing/load-cell-vs-potentiometer-pedals/", "Load-cell pedals", "Official Fanatec and Logitech force figures."),
    ],
    """<p class="lede">Seat and pedal position starts with the mount you actually have. This planner uses official footprints and official pedal-force notes already cited on this site. It does not invent a joint angle or a brake-force target.</p>
<div class="callout">Nothing is sent off this page. Ticks stay in this browser only. Stop if you feel pain or numbness, and seek advice from a health professional if it persists.</div>
<div class="room-tool" id="seating-pedal-planner">
<h2>Choose the mount and the pedals</h2>
<fieldset class="room-choices">
  <legend>Mount</legend>
  <label><input type="radio" name="spp-mount" value="stand" checked> Grefinity wheel stand, listed 57.4 x 48 cm, plus your own chair</label>
  <label><input type="radio" name="spp-mount" value="playseat"> Playseat Challenge ActiFit, official 136 x 54 cm</label>
  <label><input type="radio" name="spp-mount" value="fgt-gt"> Next Level Racing F-GT, official GT 140 x 60 cm</label>
  <label><input type="radio" name="spp-mount" value="fgt-f"> Next Level Racing F-GT, official Formula 170 x 60 cm</label>
  <label><input type="radio" name="spp-mount" value="desk"> Desk clamp, no extra cockpit footprint</label>
</fieldset>
<fieldset class="room-choices">
  <legend>Where the pedals sit</legend>
  <label><input type="radio" name="spp-pedal-loc" value="floor" checked> On the floor</label>
  <label><input type="radio" name="spp-pedal-loc" value="cockpit"> On a cockpit or stand plate</label>
</fieldset>
<fieldset class="room-choices">
  <legend>Listed pedal set, if you have one</legend>
  <label><input type="radio" name="spp-pedal" value="logitech" checked> Logitech G PRO Racing Pedals</label>
  <label><input type="radio" name="spp-pedal" value="fanatec"> Fanatec CSL Elite Pedals V2</label>
  <label><input type="radio" name="spp-pedal" value="bundled"> Pedals bundled with a wheel kit</label>
  <label><input type="radio" name="spp-pedal" value="other"> Another set, or not chosen yet</label>
</fieldset>
<div id="spp-results" class="room-results" role="status" aria-live="polite">
<p class="small">Enable JavaScript to match these answers with official footprints and pedal-force notes.</p>
</div>
<h2>A position checklist you can tick</h2>
<p><button type="button" class="btn" id="print-seating-planner">Print this planner</button>
<button type="button" class="btn btn-outline" id="reset-seating-planner">Clear ticks on this device</button></p>
<ol class="tick-list printable-checklist">
<li><label><input type="checkbox" data-spp="footprint"> <span><strong>Tape the official footprint</strong> of the mount you chose, then add space to get in and out. Check the floor with the [[link:/racing/room-fit-checker/|racing room fit checker]].</span></label></li>
<li><label><input type="checkbox" data-spp="pedals"> <span><strong>Set the pedals first.</strong> Sit so you can press each pedal fully with a slight bend left in the knee. This is a planning check, not medical advice.</span></label></li>
<li><label><input type="checkbox" data-spp="secure"> <span><strong>Secure floor pedals</strong> if you use them. Official Logitech G PRO wording is that 30 kg is likely the maximum unless the pedals are secured.</span></label></li>
<li><label><input type="checkbox" data-spp="wheel"> <span><strong>Set the wheel next.</strong> With your back against the seat, reach the wheel with a slight bend in the elbows.</span></label></li>
<li><label><input type="checkbox" data-spp="screen"> <span><strong>Set the screen last</strong> so you can see it without leaning. Display notes are on [[link:/racing/monitors-triple-screens-vr/|monitors, triples and VR]].</span></label></li>
</ol>
<p id="spp-progress" class="room-measure-note" role="status" aria-live="polite">0 of 5 steps ticked on this device.</p>
</div>
<p>The written checklist stays on [[link:/racing/sim-racing-seating-position/|seating position]]. Official F-GT layout sizes stay on [[link:/racing/gt-vs-formula-seating/|GT vs Formula seating]].</p>
""" + SRC_SEAT,
    howto=dict(
        name="Sim racing seating and pedal planner for a UK room",
        steps=[
            ("Tape the official footprint", "Mark the official or listed size of the mount, then add space to get in and out."),
            ("Set the pedals first", "Sit so you can press each pedal fully with a slight bend left in the knee."),
            ("Secure floor pedals if needed", "Official Logitech G PRO wording is that 30 kg is likely the maximum unless floor pedals are secured."),
            ("Set the wheel and then the screen", "Reach the wheel with a slight bend in the elbows, then place the screen so you can see it without leaning."),
        ],
    ),
    tool=True,
)


ACOUSTICS = _page(
    "/golf/golf-simulator-acoustics/",
    "What official noise figures exist for a home golf simulator room?",
    "Official projector specifications, read 28 Dec 2026, list acoustic noise of 33/29 dB typical/Eco for the BenQ TH671ST, 32/29 dB typical/Eco for the BenQ AH700ST, and 26 dB minimum and 28 dB maximum for the Optoma GT1080HDR. Those figures are maker fan-noise ratings, not a measurement of a club, a mat or a ball into a screen. We have not measured impact noise, and we do not invent a room-treatment figure or a legal limit. Neighbour courtesy stays on the noise and neighbours page.",
    "Golf simulator acoustics and projector noise (UK)",
    "Acoustics and projector noise",
    GOLF,
    "Official BenQ and Optoma projector noise figures for a UK golf bay, with no invented club, mat or legal noise rating.",
    [
        ("Have you measured how loud a golf shot is?", "No. We have not measured a club, a mat or a ball into a net or screen, and we will not invent a decibel figure for those sounds."),
        ("What official projector noise figures can you cite?", "Official specifications read on 28 Dec 2026 list 33/29 dB typical/Eco for the BenQ TH671ST, 32/29 dB typical/Eco for the BenQ AH700ST, and 26 dB minimum and 28 dB maximum for the Optoma GT1080HDR. We have not measured those fans."),
        ("Is projector fan noise the same as impact noise?", "No. A maker fan rating describes the projector. Club, mat and ball sounds are separate, and this site has no measured figure for them."),
        ("Where is the neighbour courtesy page?", "On golf simulator noise and neighbours, which still publishes no legal limit and no invented impact figure."),
    ],
    [
        ("/golf/golf-simulator-noise-and-neighbours/", "Noise and neighbours", "Courtesy and building rules, without invented decibels."),
        ("/golf/golf-simulator-projectors/", "Golf simulator projectors", "Cited lumens, throw and dated prices."),
        ("/racing/sim-racing-noise-and-neighbours/", "Sim racing noise", "Neighbour courtesy for a racing rig, without invented wheel noise."),
        ("/golf/golf-simulator-flooring/", "Flooring and mats", "Official hitting-mat notes, with no invented noise figure."),
    ],
    """<p class="lede">A home bay makes more than one kind of sound. The only official noise figures we can cite today are projector fan ratings. Club, mat and ball sounds have not been measured here, and this page does not invent them.</p>
<div class="callout">Maker acoustic figures describe the projector under the maker's own test. They are not a measurement of your room, and they are not a legal noise limit.</div>
<div class="room-tool" id="acoustics-planner">
<h2>Show the official projector fan rating</h2>
<fieldset class="room-choices">
  <legend>Listed projector</legend>
  <label><input type="radio" name="acp-proj" value="th671st" checked> BenQ TH671ST</label>
  <label><input type="radio" name="acp-proj" value="ah700st"> BenQ AH700ST</label>
  <label><input type="radio" name="acp-proj" value="optoma"> Optoma GT1080HDR</label>
  <label><input type="radio" name="acp-proj" value="none"> No projector yet</label>
</fieldset>
<div id="acp-results" class="room-results" role="status" aria-live="polite">
<p class="small">Enable JavaScript to show the official fan-noise figure for the projector you pick.</p>
</div>
</div>
<h2>Official projector noise figures</h2>
<div class="tbl"><table>
<thead><tr><th scope="col">Projector</th><th scope="col">Official acoustic figure</th><th scope="col">Source read 28 Dec 2026</th></tr></thead>
<tbody>
<tr><td>[[buy:benq-th671st|BenQ TH671ST]]</td><td>33/29 dB typical/Eco</td><td>Official BenQ specifications</td></tr>
<tr><td>[[buy:benq-ah700st|BenQ AH700ST]]</td><td>32/29 dB typical/Eco</td><td>Official BenQ Europe specifications</td></tr>
<tr><td>[[buy:optoma-gt1080hdr|Optoma GT1080HDR]]</td><td>26 dB minimum, 28 dB maximum</td><td>Official Optoma specifications</td></tr>
</tbody>
</table></div>
<p class="small">We have not measured these fans. Confirm the current official page for the unit you buy.</p>
<h2>What we still will not claim</h2>
<ul>
<li>No measured club, mat, net or screen impact figure.</li>
<li>No claim that a thicker mat, a curtain or a foam panel makes a bay quiet enough. We have not tested those treatments.</li>
<li>No legal UK noise limit and no reading of a lease. If you rent or live in a managed building, read those rules. Courtesy notes stay on [[link:/golf/golf-simulator-noise-and-neighbours/|noise and neighbours]].</li>
</ul>
<p>A racing rig in the same house is a separate question, covered on [[link:/racing/sim-racing-noise-and-neighbours/|sim racing noise and neighbours]].</p>
""" + SRC_NOISE,
    tool=True,
)


RACE_NOISE = _page(
    "/racing/sim-racing-noise-and-neighbours/",
    "How should you think about sim racing noise and neighbours in the UK?",
    "We have not measured wheel, pedal, shifter or seat noise, and we do not invent a decibel figure. A direct-drive base, a load-cell pedal set and a moving seat can still be heard through a floor or a shared wall. Official footprints and official Logitech temperature notes do not include a noise rating. Agree hours with neighbours, check a lease or building rules if you have them, and treat late sessions as a courtesy issue. Golf-bay projector fan ratings are on the golf acoustics page and do not describe a racing rig.",
    "Sim racing noise and neighbours (UK)",
    "Racing noise and neighbours",
    RACING,
    "Courtesy notes for a UK sim racing rig in a flat, spare room or garage, without invented wheel or pedal decibel figures.",
    [
        ("Have you measured how loud a sim racing rig is?", "No. We have not measured wheel, pedal, shifter or seat noise, and we will not invent a decibel figure."),
        ("Do official cockpit pages publish a noise rating?", "The Playseat and Next Level Racing pages cited on this site publish footprints, weights and a 130 kg maximum for the F-GT. They do not, in those sources, give a noise rating."),
        ("Can I use the golf projector noise figures for a racing rig?", "No. Those official BenQ and Optoma figures describe projector fans. A racing rig has no projector in the usual single-monitor or VR layout."),
        ("Is a garage quieter than a spare room?", "We have not measured either. A garage may be further from bedrooms, but a shared wall or floor still matters. Check your own layout."),
    ],
    [
        ("/racing/sim-racing-in-a-uk-flat/", "Sim racing in a UK flat", "Official footprints and neighbour courtesy."),
        ("/racing/sim-racing-in-a-spare-room/", "Spare room", "Official footprints and door-swing checks."),
        ("/golf/golf-simulator-acoustics/", "Golf acoustics", "Official projector fan ratings, not racing noise."),
        ("/racing/room-fit-checker/", "Racing room fit checker", "Official footprints against a measured floor."),
    ],
    """<p class="lede">A sim racing rig is usually quieter to plan than a golf bay, but that is not a measurement. We have not recorded a wheel, pedal or seat sound level, and this page does not invent one. It is about courtesy and the building's own rules.</p>
<h2>What we will not claim</h2>
<p>We do not know how much sound or vibration travels through your floor, party wall or ceiling. A desk clamp in a spare room is not the same as a cockpit on a joisted floor. Anyone quoting a single quiet-enough number is guessing. If you need a measured figure, that is a job for a specialist, not for this site.</p>
<p>We also do not interpret statutory nuisance rules or a lease. If you rent, or you live in a leasehold flat, read the agreement and the building handbook before late sessions, and get advice if the wording is unclear. Footprint notes for a flat stay on [[link:/racing/sim-racing-in-a-uk-flat/|sim racing in a UK flat]].</p>
<h2>Courtesy that does not need a meter</h2>
<ul>
<li>Agree hours with neighbours if you share a wall or a floor, rather than assuming a headset makes the room silent.</li>
<li>Start with a short session at a reasonable hour and ask how it sounded.</li>
<li>Keep the rig on the official footprint, with space to get in and out, so the seat is not knocking a shared wall. Check the floor with the [[link:/racing/room-fit-checker/|racing room fit checker]].</li>
<li>If the same house also has a golf bay, projector fan ratings and unmeasured impact noise are on [[link:/golf/golf-simulator-acoustics/|golf simulator acoustics]].</li>
</ul>
<h2>Official figures that are not noise ratings</h2>
<div class="tbl"><table>
<thead><tr><th scope="col">Already cited figure</th><th scope="col">What it is</th><th scope="col">What it is not</th></tr></thead>
<tbody>
<tr><td>Playseat Challenge ActiFit 136 x 54 x 96 cm, 9 kg</td><td>Official unfolded size and weight</td><td>Not a noise rating</td></tr>
<tr><td>Next Level Racing F-GT GT 140 x 60 x 125 cm or Formula 170 x 60 x 100 cm, 130 kg max</td><td>Official footprint and maximum supported weight</td><td>Not a noise rating</td></tr>
<tr><td>Logitech G PRO floor-pedal note: 30 kg likely maximum unless secured</td><td>Official pedal-force guidance</td><td>Not a sound level</td></tr>
</tbody>
</table></div>
<p>If you want someone to look at a garage electrical supply, use the [[link:/contact/|contact page]]. That page links to the existing Jobber request form.</p>
<h2>Sources</h2><ul class="sources">
<li>No sound-level tests were carried out for this page. Building and neighbour rules come from your own lease, tenancy or handbook.</li>
<li>Official Playseat and Next Level Racing footprints already cited on this site.</li>
<li>Official Logitech G PRO floor-pedal wording already cited on this site.</li>
</ul>
""",
)


OVERNIGHT2_PAGES = [VIEWING, DARKNESS, SEATING, ACOUSTICS, RACE_NOISE]
