# Home Sim Hub

Static UK guide site for home golf simulator bays, brand comparisons and sim racing rigs.

## Rebrand or Go Live (Single Config)
All brand identity, wordmark, domain and preview-noindex settings live in `config.json`:
1. Edit `site_name`, `brand_wordmark`, `tagline`, `base_url`, `custom_domain`, and `noindex` in `config.json`.
2. Regenerate brand SVGs/PNGs (`favicon.svg`, `logo.svg`, `logo.png`, `og.png`):
   ```bash
   python3 build_assets.py
   ```
3. Build `docs/` and run full SEO/link/compliance checks:
   ```bash
   python3 build.py && python3 check_links.py
   ```

When `noindex` is `false` and `custom_domain` is set, `build.py` removes `noindex` tags, switches `docs/robots.txt` to allow crawling with the sitemap URL, and writes `docs/CNAME`.

## Amazon links (no affiliate tag)

The Amazon Associates UK account and its tag were closed on 30 Nov 2026 and cannot be reactivated, so `amazon_tag` in `config.json` is now empty (`""`). While it is empty, `build.py` writes plain Amazon UK product links (`https://www.amazon.co.uk/dp/ASIN`) with no `?tag=` parameter, and `check_links.py` fails the build if any Amazon product link carries a `tag=`.

If a new Amazon Associates account is approved later, put the new tag in `amazon_tag`, rebuild, and update the disclosure wording (disclosure bar, footer, About and the affiliate disclosure page) so it says the links are affiliate links again.

## Price snapshots

Amazon UK prices in `data/products.json` are dated snapshots, not live quotes. The original site-wide check was 24 Nov 2026 (`price_checked` in `config.json`). Products added or re-checked later have their own `checked` field (for example 30 Nov 2026). Product cards use that per-item date when it is present.

To take a new snapshot later, run the script by hand. It is not scheduled:

```bash
# Dry run (default): fetch public Amazon UK pages and write
# data/price-snapshots/YYYY-MM-DD.json without changing products.json
python3 scripts/recheck_prices.py

# After reviewing the snapshot, apply successful fetches to products.json
python3 scripts/recheck_prices.py --apply

# Optional: only some slugs, or a fixed snapshot date
python3 scripts/recheck_prices.py --slugs garmin-approach-r10 wellputt-4m --date 2026-12-15
```

Rebuild the site after applying prices (`python3 build.py && python3 check_links.py`). Failed fetches (captcha, missing featured price) are recorded in the snapshot and left unchanged.

## Open Graph images

`python3 build_assets.py` writes typographic PNGs locally (no stock photos of people):

- `static/og.png` — default / home
- `static/og-golf.png` — pages under `/golf/`
- `static/og-racing.png` — pages under `/racing/`
- `static/og-compare.png` — pages under `/compare/`


## Site search

`build.py` writes `docs/search-index.json` (title, short name, description and a short excerpt for every page). The header search form goes to `/search/?q=`, and `static/app.js` filters the index in the browser. No query is sent to a third-party search engine by that page.

## Sortable comparison tables

`data/compare-attrs.json` holds placement, indoor/outdoor and platform notes for listed launch monitors and wheels. `build.py` merges those with dated prices from `data/products.json` into `/compare/launch-monitors-and-wheels/`. Sorting and filtering run in the browser.

## Affiliate link manager (28 Dec 2026)

Every product button, product card, comparison-table link and configurator link is resolved from `data/affiliate-links.json` by `affiliate_links.py`. Today no merchant is joined, so every link is a clean Amazon UK product URL with no tag.

To switch a merchant on after it approves the site:

1. Set that merchant's `programme_status` to `"joined"`.
2. Add an `affiliate_template` on the merchant (use `{url}` for the encoded destination) or paste a tracked URL into each offer's `affiliate_url`.
3. Run `python3 build.py && python3 check_links.py`.

The manager and `check_links.py` fail the build if the closed Amazon UK tag appears anywhere in the built site, or if an Amazon link carries `tag=` while `amazon_tag` is empty. `python3 affiliate_links.py` lists the resolved link for every product.

## IndexNow (prepared, not used)

`static/<indexnow_key>.txt` is published with the site, and `config.json` stores the same `indexnow_key`. `python3 scripts/indexnow_prepare.py` prints the payload as a dry run. `--submit` refuses to send while `noindex` is true.

## New tools (28 Dec 2026)

- `/golf/golf-bay-calculator/` — room size and ceiling height calculator, metres or feet and inches, with a launch monitor type suggestion.
- `/golf/budget-build-configurator/` — dated golf and sim racing baskets by budget band.
