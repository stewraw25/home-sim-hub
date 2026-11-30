# Round 14 fact-check log (software, wheel and projector pages)

Date: 30 Nov 2026, Europe/London (22:43 to about 23:20 GMT). Pages here were not in the 43-page Round 13 sample, or they had cited only "already cited on this site" wording without a maker URL. Every figure below was re-read on the maker's own page with curl, pdftotext, or (for bot-blocked help centres) a read-only fetch. Saved copies are in `/workspace/golfbaybuilder/round14-sources/` (box only, not published).

This is a research log, not a live page.

## Pages checked (15)

`/golf/awesome-golf/`, `/golf/foresight-gc3/`, `/racing/moza-r5/`, `/racing/thrustmaster-t300-rs-gt/`, `/golf/tgc-2019/`, `/golf/e6-connect/`, `/golf/uneekor/`, `/golf/benq-ah700st/`, `/golf/benq-th671st/`, `/golf/optoma-gt1080hdr/`, `/racing/moza-r5-vs-logitech-g923/`, `/compare/golf-simulator-software-compatibility/`, `/compare/launch-monitor-subscriptions/`, `/compare/` (brand matrix), `/golf/golf-simulator-software/` (subscription FAQ).

## Drift corrected

1. **Awesome Golf.** The site said no official Awesome Golf device list or price had been recorded. Official list (https://www.awesome-golf.com/en/launch-monitors, read 30 Nov 2026) names Garmin R10 and R50, Rapsodo MLM2PRO and MLM2XPRO, Square Golf Home and Omni, Uneekor EYE MINI, Foresight GC3 / GC3S / GCQuad / QuadMAX / GCHawk / Falcon / GC2 (2026), Bushnell Launch Pro and LPi, ProTee VX, and FlightScope Mevo Gen2 / Mevo+ / X3C / X3 / Xi Tour / Xi+ / Xi / X2 Elite / X2. SkyTrak and Shot Scope are not listed; EYE MINI LITE is not named separately. Official UK pricing (/en/pricing/gb): £14.99 a month, £149.99 a year, £349.99 lifetime at normal prices; a Cyber Monday offer (£99.99 first year, £279.99 lifetime) ended 3 Dec 2026 08:00 GMT and was not used as the headline price. Official help pages updated 26 Nov 2026: Rapsodo MLM2PRO/MLM2XPRO need a paid Rapsodo membership; Foresight and Bushnell units need Foresight Plus/FSX Gold. Windows minimum: Windows 10+, 11th-gen Core i5 or comparable, 4 GB, integrated graphics, 4 GB free. Page rewritten; compatibility matrix column filled in.
2. **Foresight GC3 and FSX Play.** Site said "FSX Play included, no recurring Foresight fee" in about a dozen places. Official Foresight help (What Is Foresight+?, updated 22 Oct 2026) says Foresight+ replaces FSX Live/Play/Pro with tiers Free $0, Silver $199/yr, Gold $599/yr (third-party software access, GSPro), Course Pass $295 / Pro $595 (need Silver+); eligible FSX licence gets Silver and Course Pass free. Second article: club data is included at every tier on Foresight-branded devices; BLP club data needs Silver+. GSPro's page (read 30 Nov 2026) still says GC3 users need FSX 2020 or FSX Play; both statements quoted, not merged. Official GC3 page spec table added (3 cameras, 7 x 10 in hitting zone, touchscreen LCD, Wi-Fi/Ethernet/USB-C/Bluetooth, 6 x 12 x 5 in, 2.3 kg, 1-year US warranty, putting analysis No). "Club markers for club data" was not on the official GC3 page and was dropped for the GC3 row. UK retail £7,500 could not be re-dated (foresightsports.co.uk redirects to foresightsports.eu, which returned HTTP 500).
3. **MOZA R5.** Round 13 flagged that the cited MOZA FAQ did not show 5.5 Nm. Now cited: official bundle page (https://mozaracing.com/pages/r5-racing-bundle: 5.5 Nm, PC, 2700°, 15-bit, 1000 Hz, 4 bottom holes, desk clip standard) and official support article (84 W, 174 x 157 x 124 mm, 3.45 kg, clamp for desks up to 50 mm, 24-month warranty). Conflict quoted, not resolved: the support table says "PC & Xbox ready via ESX", while the same article's FAQ says the bundle is PC only and not compatible with Xbox or PlayStation. Page plans for PC.
4. **Thrustmaster T300 RS GT.** Previously no maker URL. Thrustmaster product pages return 403 to curl. Official user manual PDF (ts.thrustmaster.com) and official Gran Turismo product page now cited: PS5/PS4/PC, USB switch positions, 10 cm wall gap for vents, cockpit M6 screw length ≤ shelf + 12 mm, pedal M6 ≤ plate + 10 mm, power-supply variants, T3PA GT Edition pedals; brushless motor, dual-belt, 270–1080°.
5. **Product-card dates vs prose.** `[[checked]]` always rendered the site-wide 24 Nov 2026 date, even beside prices whose cards had been re-dated 30 Nov 2026 (for example "£389.00 when we checked on 24 Nov 2026"). `build.py` now gives `[[checked]]` the product's own date when it sits in the same sentence, list item, paragraph or table row as a `[[price:ID]]` macro, and adds `[[checked:ID]]`.
6. **Dead link.** `/compare/one-room-three-sims/` still cited https://rapsodo.com/pages/frequently-asked-questions (404). Retargeted to the live golf FAQ.
7. **BenQ AH700ST weight.** Amazon listing 4.4 kg; official net weight 3.3 kg ±100 g. Official figure added for mount planning; listing figure kept and labelled.

## Added from official sources (no drift, new facts)

- TGC 2019: ProTee official computer requirements (article dated 27 Sep 2024): min Windows 10 64-bit, i5-760, 4 GB, GTX 670, DX11, 30 GB; rec Windows 11, i7 3.2 GHz, 8 GB, GTX 1060 (GTX 1080 for 4K). ProTee section re-read: same guides listed.
- E6 CONNECT: manual section 12 re-read, unchanged. Official E6 Golf store: CORE regular $300, PRO regular $600 a year (US dollars; sale $240 / $450 that day); licence chosen per tracking system.
- Uneekor: official UK store 30 Nov 2026: EYE MINI LITE £1,699 (against £1,999, VAT incl., free year of GSPro, three-month higher software package), EYE MINI £2,999, EYE MINI CORE £1,199 (not covered). LITE spec: 12 x 8 in hitting zone, PC and Ethernet required, indoors only, trouble mat not compatible, stickers recommended.

## Confirmed still matching

- BenQ TH671ST and AH700ST throw 0.69–0.83; TH671ST 3,000 ANSI lumens, 2.7 kg; AH700ST 4,000 ANSI, laser 20,000 h.
- Optoma GT1080HDR 0.49:1, 3,800 lumens (ISO 21118), lamp up to 15,000 h Eco+, 6.61 lb.
- GSPro supported list unchanged (includes GC3, Bushnell Launch Pro, Uneekor, R10, R50, MLM2PRO, Square Home and Omni; SkyTrak not supported).

## External link sweep (96 cited official URLs, curl, 30 Nov 2026)

81 returned 200. One real 404 (fixed above). 14 returned 403 to a script (Thrustmaster, Zendesk help centres for Next Level Racing / Fanatec / Microsoft Flight Simulator / Forza, ProTee, Titleist). Those are bot blocks, not dead pages; the ProTee section was confirmed by a read-only fetch. Not re-confirmed this pass: Thrustmaster TH8S / TSS / TCA product pages, NLR support articles, MSFS Zendesk, Forza PC specs, Fanatec QR2 article, Titleist RCT.

## Not changed

- Site name stays in config.json (Home Sim Hub); noindex true; robots Disallow: /. No domain bought. Nothing bought.
- No US-dollar figure was converted to sterling. No reviews, tests, ratings or invented figures.
