# Round 13 fact-check log

Date of re-open: 30 Nov 2026, Europe/London. Sample size: 43 published pages. 45 unique cited official URLs were fetched into `/tmp/r13-src/`. Figures that still matched were left in place. Drift was corrected in source modules and in the room-size checker. Sources that could not be re-opened cleanly were logged and were not used to invent a replacement figure.

This is a research log, not a live page. It is kept in the repo so the same facts can be checked again.

## Method

- Sampled buyer-intent, product-hub, room-sizing, software and comparison pages, plus About and the affiliate disclosure.
- Re-opened each cited official URL with curl and, where the official file was a PDF, pdftotext.
- Compared every printed figure on the sampled page with the official source. Matching figures were marked confirmed. Changed official wording was updated or removed. Short or blocked fetches were marked not re-confirmed.
- Official brand-store prices for leftover Amazon items were fetched on the same date and dated separately. Amazon snapshots were not overwritten unless a same-ASIN corePrice had already been verified.

## Confirmed still matching (re-opened 30 Nov 2026)

- Square Golf official UK Home: hitting area 15 x 15 cm, centre 42 cm in front of the monitor and 23 cm to the right. Official FAQ: indoor only, little or no sunlight. Official FAQ: no monthly or annual subscription for basic practice, including the driving range; course simulation uses credits, with 1,000 welcome credits included. Official UK credits: £2.99 for 100 to £19.99 for 1,000. Official UK store price for the Home unit still £699.99, and the official store showed the unit as sold out on this date.
- GSPro official FAQ: Windows 10 or 11, not macOS. GTX 3060 as the printed graphics example. Official price $250. Shot Scope is not named on the official supported list we cited.
- Shot Scope official LM1 placement: 1.4 to 1.5 m behind the ball.
- Garmin Approach R10 official help: 6 to 8 ft (1.8 to 2.4 m) behind the tee and at least 8 ft (2.4 m) of indoor ball flight.
- Garmin Approach R50 official manual: 1.5 ft (0.5 m) to the side; HDMI documented. Official Garmin blog, 17 October 2025: 10 inch colour touchscreen and radar-behind wording for the R10; placement figures remain in the manuals, not only in that blog.
- Rapsodo MLM2PRO figures 7.5 ft behind the ball, at least 8 ft to the net, and a little more than 15 ft of indoor total depth, live on https://rapsodo.com/pages/frequently-asked-golf-questions-faq
- SKLZ official launch mat: 9 feet by 16.25 inches, alignment guides at 3, 5 and 7 feet.
- Fanatec official CSL DD: 5 Nm, or 8 Nm with Boost.
- Playseat official FAQ / official UK store: Challenge ActiFit 136 x 54 x 96 cm, 9 kg, official recommended driver length 120 to 220 cm and official recommended driver weight 20 to 120 kg.
- Honeycomb Bravo official size 273 x 382 x 198 mm and official store price $299.99, kept in US dollars.
- Microsoft Flight Simulator official accessibility and platform wording, and the official SU5 30 April 2026 PS VR2 free-update wording already confirmed earlier on 30 Nov 2026. The older official VR table dated 22 December 2020 (updated 13 July 2023, DirectX 11, 150 GB) is still not used as 2024 official requirements.

## Drift corrected

1. **SkyTrak official plan-your-space page.** The official page, re-read 30 Nov 2026, no longer states a “10 x 10 ft minimum unobstructed area”. It no longer states “16 to 17 ft” as a general comfortable enclosure depth. Current official wording: a 10 ft ceiling typically offers ample clearance, and many golfers say 9 ft is enough; generally suggest 12 ft of width for a more spacious feel, plus 1 to 2 ft if both hands share the bay; from SkyTrak’s experience, a room depth of 17 ft offers a comfortable and spacious setting. Studio product “Ideal Room Size” columns were not used as a general ST MAX bay, and the blocked word “ideal” was not quoted. Site copy, diagrams in `build.py`, and the room-size checker in `static/app.js` were updated to this wording. Historical sentences that say the official page “no longer states a 10 x 10 ft minimum unobstructed area” were kept on purpose.
2. **Rapsodo FAQ URL.** https://rapsodo.com/pages/frequently-asked-questions returned 404. The live golf FAQ with the confirmed 7.5 ft / 8 ft / 15 ft figures is https://rapsodo.com/pages/frequently-asked-golf-questions-faq Citations were retargeted. The figures themselves still matched on the working URL.
3. **Square Golf official UK store availability.** Official price £699.99 still matched, but the official store also showed the unit as sold out on 30 Nov 2026. That availability is now dated next to the official price. The Amazon snapshot was left as a separate figure.
4. **Amazon commission wording.** The UK Associates account was closed on 30 Nov 2026. About, the affiliate disclosure, the disclosure bar and the footer still used “earns from qualifying purchases”. That wording was corrected. Links still use an Associates tag so they work, and they are still marked as sponsored. They do not currently earn a commission.

## Official brand-store prices (dated separately, 30 Nov 2026)

Recorded in `data/official-store-prices.json` and on the relevant product-card notes. Amazon snapshots were not overwritten.

- Playseat Challenge ActiFit, official UK store: £199. Official size 136 x 54 x 96 cm, 9 kg. Stock availability unknown on that page.
- Playseat Trophy Logitech, official UK store: £549. Official size 140 x 58 x 100 cm, 16 kg, official MPN G.00320. Stock availability unknown on that page.
- GT Omega INERTIA, official UK store: £269.95 list, £229.95 sale, sold out. Official size 60 x 90 x 54 cm.
- SimSpace official UK collection (https://www.simspacegolf.co.uk/collections/enclosures), SIM 2: £1,349.99, official frame 3 x 2.5 x 1.5 m (width x height x depth). The Amazon listing model number is SIM/002. The Amazon two-figure frame size matches official width and height only; official depth 1.5 m (4 ft 11 in) was missing from that two-figure size and is now noted. Official SIM 5 dimensions on the UK collection page disagreed with the US collection (the UK page appeared to repeat the SIM 4 size). Official SIM 5 figures from that typo were not used.
- Optoma GT1080HDR: no official UK sterling price found on optoma.co.uk. Other-region Optoma prices were not used. Amazon snapshot left unchanged.
- COSTWAY hitting mat: official UK store lists other mats at other prices; Amazon B0CNPY8TXY was not confirmed as the same SKU. No official store price dated. Amazon snapshot left unchanged.
- Amazon Basics golf net: Amazon is the official brand store. A same-ASIN corePrice was still not verified. Snapshot left unchanged and not re-dated.

Amazon UK snapshots already re-dated on 30 Nov 2026 in an earlier pass, with availability “In stock”: logitech-g923 £199.99, logitech-rs50 £499.99, grefinity-wheel-stand £49.99, philips-27m2n3200nf £79.00.

## Sources not re-confirmed on this pass

These official URLs were blocked, too short, or did not contain the cited figure when re-opened with curl on 30 Nov 2026. Already-cited official wording was left in place unless a better official URL was already the source. No figure was invented.

- Official Logitech G923 and RS50 product pages (short responses, about 919 bytes).
- Official Thrustmaster T300 / TCA / eshop pages (short responses). An earlier WebFetch had succeeded for TCA; that earlier success was not treated as a fresh 30 Nov re-open for this log.
- Official Next Level Racing F-GT and Elite triple-stand support articles (about 6 KB, likely blocked).
- Official Microsoft Flight Simulator Zendesk FAQ and VR pages (short curls). Earlier WebFetch success is already reflected in the MSFS 2024 VR guide and was not overturned.
- Official Optoma US product page (short, 919 bytes) and was not used as a UK price.
- Official E6 Connect manual (16 bytes on this fetch).
- Official ProTee section (short).
- Official MOZA wheel-base FAQ pages did not contain 5.5 Nm. The official R5 product page remains the source for 5.5 Nm. The FAQ URL is the wrong or insufficient citation and was flagged on the money pages, not used to remove the product-page figure.

## Sample of 43 pages

The sample included, among others: the homepage; About; affiliate disclosure; room size guide; how to measure a room; garage vs spare room vs loft; small rooms; enclosure vs open bay; golf simulators under £1,000 and under £2,500; budget golf simulator builds; how to choose a launch monitor; Garmin R10 vs R50; Square Golf vs SkyTrak ST MAX; golf mats compared; golf net vs impact screen; radar vs camera; Square Golf, Shot Scope LM1, Garmin R10, Garmin R50, SkyTrak ST MAX, Rapsodo MLM2PRO, Garmin R50 vs ST MAX and ST MAX vs MLM2PRO product or comparison pages; GSPro and running-costs notes already on those hubs; wheels by budget; Logitech G923 vs Thrustmaster T300 RS GT; direct drive vs belt; wheel stands vs cockpits; sim-racing budget tiers; Playseat and cockpit notes; flight budget tiers; Microsoft Flight Simulator 2024 VR; one room, three sims; plus the start-here pillars and the shared-garage guide.

## Readability

`scripts/phrase_lint.py` was added and run on `content/*.py`. Official quotations are ignored when `--allow-quoted` is on (the default). After a “plethora” paraphrase of official Microsoft Flight Simulator wording was rewritten in our own voice, the lint reported no hits.

## What was not changed

- Site name remains in `config.json`. Noindex remains on. No domain was bought.
- Amazon UK snapshots were not overwritten with official store prices.
- Official SIM 5 UK-collection dimensions were not used.
- Blocked or short official pages were not replaced with guessed figures.
