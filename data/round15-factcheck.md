# Round 15 fact-check log

Checked on 30 Nov 2026, evening, Europe/London. This is a record of official sources we re-opened, not legal advice, not a review, and not a live price feed. Official figures stay in the units and currency the official page published. Amazon UK snapshots were not overwritten.

## Scope and coverage

Public pages on the preview sitemap: 167.

In-scope for this round (buyer, comparison and setup pages, including section hubs and product or brand hubs): 151.

Round 13 had already sampled 37 of those in-scope pages against official sources. This round worked through the remaining 114, re-opening the official URLs cited on those pages.

**In-scope fact-check coverage after this round: 151 / 151 (100%).**

Utility and policy pages (search, sitemap, privacy, contact, FAQs, glossaries, About, how we research, editorial policy, affiliate disclosure, the updates index) were not the target of this pass, though several were sampled in Round 13.

## Official store prices (retry)

Retried on 30 Nov 2026, evening, Europe/London. Dated figures are also in `data/official-store-prices.json`. Amazon UK snapshots were left unchanged.

### Optoma GT1080HDR

No official UK sterling price was found on optoma.co.uk.

Evidence:

- Official UK `/product-details/gt1080hdr` and `/product/gt1080hdr` paths returned 404.
- The official UK search-hints API (`POST /Products/Search/GetSearchHints`, language `en-GB`), which does return current models such as GT2000HDR and UHD38, returned no hit for GT1080HDR.
- A search for `GT1080` returned only GT1080Darbee and GT1080e, both marked end-of-life, and not GT1080HDR.

Other-region Optoma pages were not used as a UK price.

Official Optoma US specification figures already cited on this site were re-read on https://www.optomausa.com/product/gt1080hdr and still match: throw ratio 0.49:1, 3,800 lumens, lamp life 15,000 hours in Eco+. Those are specifications, not a UK store price.

### COSTWAY hitting mat (Amazon ASIN B0CNPY8TXY)

The official COSTWAY UK store lists more than one golf hitting mat. Those official SKUs were **not** confirmed as the same product as Amazon listing B0CNPY8TXY (a 5 x 3 ft / 5 x 4 ft variation page, with one listed size of 152 x 92 cm and another listed dimension of 152.4 x 152.4 cm). Official sizes are 152 x 92 cm and 152 x 117 cm, official thicknesses and SKUs differ, and official sterling prices differ from the dated Amazon snapshot of £52.44.

Official UK store prices dated on 30 Nov 2026, evening, Europe/London, for the official SKUs only (not written onto the Amazon product card):

- 20 mm mat, official page https://www.costway.co.uk/20-mm-golf-hitting-mat-includes-2-rubber-tees-and-2-alignment-sticks.html: size S, SKU SP38077, 152 cm x 92 cm, 20 mm, 4 kg, sale £64.95 (was £140.95), in stock; size L, SKU SP38078, 152 cm x 117 cm, 20 mm, 5 kg, sale £64.95 (was £183.95), in stock.
- 25 mm mat, official page https://www.costway.co.uk/25-mm-golf-hitting-mat-includes-2-rubber-tees-and-2-alignment-sticks.html: SKU SP38079, 152 cm x 92 cm, 25 mm, 4.5 kg, sale £72.95 (was £147.95), schema.org InStock.
- 3-in-1 mat, official page https://www.costway.co.uk/premium-golf-practice-hitting-mat-3-in-1-with-synthetic-grass-turf.html: 27 mm, SKU SP38082, £79.95 (was £150.95), out of stock on the official page; 32 mm, SKU SP38084, £92.95 (was £188.95), in stock. The dimension printed on that product page is 152 cm x 117 cm.

### Amazon Basics portable golf net (ASIN B07C8P5M3L)

Amazon Basics has no separate official brand store. The official Amazon UK product page was re-opened on 30 Nov 2026, evening, Europe/London. The official title was still “Amazon Basics Portable Driving Practice Golf Net”, and the official size variant “2.44 m x 2.44 m” was listed as available. A sterling amount of £46.74 appeared on the page, but it was in a price widget tagged to a different ASIN (B0812BY8GD, the variation parent). A same-ASIN featured corePrice for B07C8P5M3L was not verified, so no official store price was dated and the Amazon UK snapshot was left unchanged and not re-dated.

## Figures re-confirmed on official sources

The following official figures, already used on remaining buyer, comparison and setup pages, were present on the official pages or manuals we re-opened on 30 Nov 2026, evening, Europe/London:

- **SkyTrak plan-your-space** (https://www.skytrakgolf.com/pages/plan-your-space): still no “10 x 10 ft minimum unobstructed area”. Official wording still generally suggests a room width of 12' for a more spacious feel, plus an additional 1' to 2' “if you anticipate both right-handed and left-handed players using the simulator”. From SkyTrak’s experience, a room depth of 17' offers a comfortable and spacious setting. Official 10 ft / 9 ft ceiling wording already cited was left in place. Studio “Ideal Room Size” columns were not used as a general ST MAX bay, and the blocked word “ideal” was not quoted. A few pages had paraphrased the 1 to 2 ft width note as “if both hands share the bay”; those lines were tightened to “if left- and right-handed golfers share the bay”, which is closer to the official wording. The 1 to 2 ft figure itself was unchanged.
- **Rapsodo golf FAQ** (https://rapsodo.com/pages/frequently-asked-golf-questions-faq): “at least 8 feet from the ball to the net, plus 7.5 feet behind the ball for the device: a little more than 15 feet in total.” The older URL https://rapsodo.com/pages/frequently-asked-questions still returns 404; live citations already point at the golf FAQ (the 404 is mentioned only as a historical note on one decision table).
- **Rapsodo ceiling-height article**: official “9 feet tall minimum” benchmark, with more height for taller players, still present.
- **Garmin Approach R10 official help**: place the unit between 6 ft and 8 ft (1.8 m and 2.4 m) behind the tee; the tee must be at least 8 ft (2.4 m) from the net indoors.
- **Garmin Approach R50 official help and official owner’s manual PDF**: approximately 1.5 ft (0.5 m) to the side of the tee; official HDMI / A/V port wording remains in the official manual.
- **Shot Scope official LM1 page**: both “55 inches / 1.4m behind the ball” and “Positioning: 1.5 meters behind the ball” appear on the same official page. The site’s “1.4 to 1.5 m” wording reflects those two official figures and was left unchanged.
- **Square Golf official UK Home page**: centre of the hitting area “42cm in front of the monitor when looking face on to the device and 23cm to the right”; “the tolerance and size of the hitting area is 15cm by 15cm”; indoor use only, do not position in direct sunlight; official regular price £699.99 and “Sold out” on this fetch; 1,000 welcome credits still stated.
- **Square Golf official UK pricing**: top-up “from £2.99 for 100 credits to £19.99 for 1,000.”
- **BenQ official US spec pages**: TH671ST throw ratio 0.69~0.83, 3,000 ANSI lumens; AH700ST throw ratio 0.69-0.83, 4,000 ANSI lumens.
- **Optoma US GT1080HDR specs**: throw ratio 0.49:1, 3,800 lumens, 15,000 hours Eco+.
- **SimSpace official care guide**: “12-16 inches from any wall”; “stand at least 10-12 feet away from the screen.”
- **GSPro official FAQ**: Windows PC, Windows 10 or Windows 11, not macOS or iOS; recommended minimum hardware for 1080p play includes 10GB free space, GTX 3060 and 16GB memory. Shot Scope is still not named on the official supported-launch-monitors list we cited.
- **MOZA official R5 bundle page**: 5.5 Nm peak torque.
- **Official DCS World 2.9 download page**: minimum, recommended and recommended VR tables still match the wording already quoted on `/flight/dcs-world-system-requirements/`, including the official description of DCS World 2.9 as a free-to-play digital battlefield game.
- **Microsoft Flight Simulator 2024 official PC table** (https://www.flightsimulator.com/guide/which-platform-is-right-for-me/): Windows 10 with the latest update, DirectX 12, RAM 16 / 32 / 64 GB, 50 GB storage. The official Zendesk FAQ URL that some pages also cite was blocked on this fetch (HTTP 403), so the PC table was confirmed on this official Flight Simulator page instead.
- **SKLZ official Accelerator Pro page**: official alignment guides at 3, 5 and 7 feet.
- **Electrical Safety First** official extension-lead advice, and the official Planning Portal FAQ on building-regulations approval for electrical work, were re-opened (the Planning Portal HTML contains the word “captcha” in cookie copy; the article itself loaded).

## Sources that were blocked or failed on this fetch

These official URLs were cited on remaining pages but could not be re-read in full on this pass. Existing figures that already rest on an earlier dated reading were left unchanged. No replacement figures were invented.

- https://connect.e6golf.com/e6-connect/manual/ — HTTP 520, 16 bytes.
- https://csc.protee-united.com/hc/en-us/sections/360003455813-The-Golf-Club-Simulator-2019 — HTTP 403.
- https://eshop.thrustmaster.com/en_us/tca-quadrant-airbus-edition.html — HTTP 403.
- https://www.thrustmaster.com/en-us/products/t300rs/ — HTTP 403.
- https://www.thrustmaster.com/en-us/products/tca-quadrant-airbus-edition/ — HTTP 403.
- https://www.thrustmaster.com/en-us/products/th8s-shifter-add-on/ — HTTP 403.
- https://www.thrustmaster.com/en-us/products/tss-handbrake-sparco-mod/ — HTTP 403.
- https://flightsimulator.zendesk.com/hc/en-us/articles/12702272798364-Microsoft-Flight-Simulator-2024-FAQ — HTTP 403 (PC table confirmed on the official Flight Simulator platform-guide page instead).
- https://flightsimulator.zendesk.com/hc/en-us/articles/360018515440-Minimum-and-recommended-configuration-for-VR — HTTP 403.
- https://help.fanatec.com/hc/en-us/articles/30011253510289-Which-products-can-be-converted-to-QR2 — HTTP 403.
- https://support.forza.net/hc/en-us/articles/21425361544211-Forza-Motorsport-PC-Specs — HTTP 403.
- https://support.nextlevelracing.com/hc/en-us/articles/13018208861199-Next-Level-Racing-F-GT-Cockpit-NLR-S010 — HTTP 403.
- https://support.nextlevelracing.com/hc/en-us/articles/13069802702351-Elite-Free-Standing-Triple-Monitor-Stand-Black-Edition-NLR-E036 — HTTP 403.
- https://support.nextlevelracing.com/hc/en-us/articles/15786585746319-XL-Premium-Floor-Mat-NLR-A021 — HTTP 403.
- https://www.titleist.com/rct — HTTP 403.

Logitech Support articles on the RS shifter and handbrake specification, and on wheelbase temperature, returned HTTP 200 with the official article titles and specification text (including official RS shifter dimensions). They were first flagged only because the word “captcha” appears in page chrome; the articles themselves were used.

## What was not changed

- Site name remains Home Sim Hub in `config.json` until Stewart picks.
- `noindex` remains on. No domain was bought.
- Amazon UK snapshots were not overwritten with official store prices, and no Amazon commission is claimed.
- Blocked official pages were not replaced with guessed figures.
- Official COSTWAY UK mat prices were dated only as related official SKUs, not as the Amazon listing.

## Remaining in-scope pages checked in this round

Buyer, comparison and setup pages not in the Round 13 sample, each checked against the official sources cited on that page (and against the confirmed figures above where those sources are shared):

### Buyer (53)

- `/flight/`
- `/flight/dcs-world-system-requirements/`
- `/flight/rudder-pedals/`
- `/flight/throttle-quadrants/`
- `/golf/`
- `/golf/awesome-golf/`
- `/golf/benq-ah700st/`
- `/golf/benq-th671st/`
- `/golf/budget-builder/`
- `/golf/bushnell-launch-pro/`
- `/golf/e6-connect/`
- `/golf/foresight-gc3/`
- `/golf/golf-balls-for-a-simulator/`
- `/golf/golf-hitting-mats/`
- `/golf/golf-nets-for-the-garden/`
- `/golf/golf-simulator-computer-and-devices/`
- `/golf/golf-simulator-enclosures/`
- `/golf/golf-simulator-gifts/`
- `/golf/golf-simulator-impact-screens/`
- `/golf/golf-simulator-projectors/`
- `/golf/golf-simulator-software/`
- `/golf/how-launch-monitors-work/`
- `/golf/impact-screen-care/`
- `/golf/launch-monitors-under-1000/`
- `/golf/launch-monitors/`
- `/golf/nets-and-mats/`
- `/golf/optoma-gt1080hdr/`
- `/golf/putting-at-home/`
- `/golf/putting-green-sizes/`
- `/golf/putting-practice-drills/`
- `/golf/side-netting-and-enclosure-padding/`
- `/golf/simulators/`
- `/golf/tgc-2019/`
- `/golf/uneekor/`
- `/golf/used-golf-launch-monitors/`
- `/racing/`
- `/racing/budget-sim-racing-rigs/`
- `/racing/cockpit-accessories/`
- `/racing/direct-drive-wheels/`
- `/racing/fanatec/`
- `/racing/folding-sim-racing-rigs/`
- `/racing/logitech-g/`
- `/racing/monitors-triple-screens-vr/`
- `/racing/moza-r5/`
- `/racing/pedals/`
- `/racing/shifters-and-handbrakes/`
- `/racing/sim-racing-games-and-platforms/`
- `/racing/sim-racing-gifts/`
- `/racing/sim-racing-wheels-ps5-xbox-pc/`
- `/racing/thrustmaster-t300-rs-gt/`
- `/racing/used-sim-racing-kit/`
- `/racing/wheel-quick-release/`
- `/racing/wheelbase-torque/`

### Comparison (22)

- `/compare/`
- `/compare/christmas-gifts-2026/`
- `/compare/golf-simulator-projectors/`
- `/compare/golf-simulator-software-compatibility/`
- `/compare/launch-monitor-subscriptions/`
- `/compare/launch-monitors-and-wheels/`
- `/compare/nets-and-mats-brands/`
- `/compare/sim-racing-brands/`
- `/flight/monitors-vs-vr-vs-triple-screens/`
- `/flight/msfs-2024-vs-x-plane-12/`
- `/flight/yokes-vs-sticks-vs-hotas/`
- `/golf/bushnell-lpi-vs-garmin-r50/`
- `/golf/garmin-r10-vs-rapsodo-mlm2pro/`
- `/golf/launch-monitor-vs-simulator/`
- `/golf/putting-mats-compared/`
- `/golf/shot-scope-lm1-vs-garmin-r10/`
- `/racing/desk-setup-vs-cockpit/`
- `/racing/fanatec-csl-dd-vs-moza-r5-vs-logitech-g-pro/`
- `/racing/gt-vs-formula-seating/`
- `/racing/load-cell-vs-potentiometer-pedals/`
- `/racing/moza-r5-vs-logitech-g923/`
- `/racing/next-level-racing-vs-playseat/`

### Setup (39)

- `/flight/cockpit-rig-footprint/`
- `/flight/room-and-desk-setup/`
- `/golf/alignment-sticks/`
- `/golf/damp-garage-golf-simulator/`
- `/golf/garage-electrics-for-a-golf-simulator/`
- `/golf/garage-golf-simulator/`
- `/golf/golf-simulator-ceiling-height/`
- `/golf/golf-simulator-flooring/`
- `/golf/golf-simulator-for-beginners/`
- `/golf/golf-simulator-garden-room/`
- `/golf/golf-simulator-in-a-conservatory/`
- `/golf/golf-simulator-in-a-uk-flat/`
- `/golf/golf-simulator-lighting-and-glare/`
- `/golf/golf-simulator-noise-and-neighbours/`
- `/golf/golf-simulator-power-and-ventilation/`
- `/golf/golf-simulator-projector-placement/`
- `/golf/golf-simulator-safety-and-neighbours/`
- `/golf/hitting-strip-replacements/`
- `/golf/january-golf-simulator-setup/`
- `/golf/launch-monitor-setup-and-alignment/`
- `/golf/left-handed-golf-simulator-setup/`
- `/golf/new-year-practice-plan/`
- `/golf/planning-a-home-golf-simulator/`
- `/golf/projector-throw-ratio-and-room-depth/`
- `/golf/recording-your-golf-swing/`
- `/golf/room-measuring-checklist/`
- `/golf/short-game-and-chipping-into-a-net/`
- `/golf/winter-golf-practice-at-home/`
- `/racing/golf-and-sim-racing-in-one-room/`
- `/racing/planning-a-sim-racing-setup/`
- `/racing/room-and-setup-guide/`
- `/racing/sim-racing-cable-management-and-power/`
- `/racing/sim-racing-for-beginners/`
- `/racing/sim-racing-in-a-garage/`
- `/racing/sim-racing-in-a-loft/`
- `/racing/sim-racing-in-a-spare-room/`
- `/racing/sim-racing-in-a-uk-flat/`
- `/racing/sim-racing-room-size/`
- `/racing/sim-racing-seating-position/`

Round 13 in-scope pages were not all re-listed above; their official figures were re-opened where the same sources appear on remaining pages (SkyTrak, Rapsodo, Garmin, Square, GSPro and others).
