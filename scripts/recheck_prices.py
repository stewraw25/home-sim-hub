#!/usr/bin/env python3
"""Re-check Amazon UK prices for products in data/products.json.

Default is a dry run: fetch public product pages, write a dated snapshot
under data/price-snapshots/YYYY-MM-DD.json, and print a diff. Nothing in
products.json is changed unless you pass --apply.

This script does not schedule itself. Run it by hand when you want a new
snapshot. It uses a simple HTTP GET (no login). If Amazon returns a captcha
or no featured price, the item is recorded as a failed check and left unchanged.
"""
from __future__ import annotations

import argparse
import json
import os
import re
import subprocess
import sys
import time
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PRODUCTS_PATH = ROOT / "data" / "products.json"
SNAP_DIR = ROOT / "data" / "price-snapshots"
UA = (
    "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 "
    "(KHTML, like Gecko) Chrome/122.0.0.0 Safari/537.36"
)

MONTHS = [
    "Jan", "Feb", "Mar", "Apr", "May", "Jun",
    "Jul", "Aug", "Sep", "Oct", "Nov", "Dec",
]


def human_date(d: date) -> str:
    return f"{d.day} {MONTHS[d.month - 1]} {d.year}"


def clean(s: str) -> str:
    s = re.sub(r"<[^>]+>", " ", s or "")
    s = re.sub(r"\s+", " ", s)
    return s.strip()


def fetch_dp(asin: str) -> dict:
    url = f"https://www.amazon.co.uk/dp/{asin}"
    proc = subprocess.run(
        [
            "curl",
            "-sL",
            "--connect-timeout",
            "12",
            "--max-time",
            "25",
            "-A",
            UA,
            "-H",
            "Accept-Language: en-GB",
            url,
        ],
        capture_output=True,
        text=True,
        errors="ignore",
        check=False,
    )
    html = proc.stdout or ""
    rec = {
        "asin": asin,
        "url": url,
        "len": len(html),
        "captcha": "captcha" in html.lower()[:20000],
        "title": None,
        "price": None,
        "avail": None,
        "ok": False,
        "error": None,
    }
    if proc.returncode != 0:
        rec["error"] = f"curl exit {proc.returncode}"
        return rec
    if rec["captcha"] or len(html) < 20000:
        rec["error"] = "captcha or short response"
        return rec
    m = re.search(r'id="productTitle"[^>]*>(.*?)</span>', html, re.S)
    rec["title"] = clean(m.group(1)) if m else None
    rec["price"] = extract_price(html, asin)
    rec["avail"] = extract_avail(html)
    if rec["price"] and rec["title"]:
        rec["ok"] = True
    else:
        rec["error"] = rec["error"] or "no featured price or title"
    return rec


def extract_price(html: str, asin: str) -> str | None:
    """Prefer a featured price whose widget is for this ASIN.

    Amazon pages often include an early apex_desktop block for a different
    ASIN, or comparison widgets with other sterling amounts. Those must not
    be recorded as this listing's price.
    """
    # Use %s for the ASIN so regex quantifiers like {0,4000} are not treated
    # as str.format fields. Do not use an unscoped corePriceDisplay fallback:
    # that widget can belong to a different ASIN.
    patterns = [
        r'id="corePriceDisplay_desktop_feature_div".{0,4000}?id="price-asin"[^>]*value="%s".{0,2000}?<span class="a-offscreen">\s*£([\d,]+\.\d\d)',
        r'data-csa-c-asin="%s"[^>]{0,400}data-feature-name="corePrice".{0,2500}?<span class="a-offscreen">\s*£([\d,]+\.\d\d)',
        r'data-feature-name="corePrice"[^>]{0,400}data-csa-c-asin="%s".{0,2500}?<span class="a-offscreen">\s*£([\d,]+\.\d\d)',
        r'id="corePrice_feature_div"[^>]{0,400}data-csa-c-asin="%s".{0,2500}?<span class="a-offscreen">\s*£([\d,]+\.\d\d)',
    ]
    esc = re.escape(asin)
    for pat in patterns:
        m = re.search(pat % esc, html, re.S | re.I)
        if m:
            return m.group(1)
    return None


def extract_avail(html: str) -> str | None:
    """Prefer the visible primary availability message for this listing."""
    m = re.search(
        r'id="availability"[^>]*>.{0,1200}?class="[^"]*primary-availability-message[^"]*"[^>]*>\s*([^<]{3,80})',
        html,
        re.S | re.I,
    )
    if not m:
        m = re.search(
            r'id="availability"[^>]*>.{0,800}?(?:<span[^>]*>)?\s*([A-Za-z][^<]{2,80})',
            html,
            re.S | re.I,
        )
    if not m:
        return None
    text = clean(m.group(1))
    if not text:
        return None
    lowered = text.lower()
    if text.endswith(":") or lowered in {"size name", "colour", "color", "style", "pattern"}:
        return None
    if "stock" in lowered or "dispatch" in lowered or "delivery" in lowered or "unavailable" in lowered:
        text = re.split(r"[.\n]", text, maxsplit=1)[0].strip()
        return text or None
    return None



def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--apply",
        action="store_true",
        help="Update price, avail and checked date in data/products.json for successful fetches.",
    )
    parser.add_argument(
        "--slugs",
        nargs="*",
        default=None,
        help="Optional product slugs to check (default: all in products.json).",
    )
    parser.add_argument(
        "--sleep",
        type=float,
        default=2.0,
        help="Seconds to wait between requests (default 2).",
    )
    parser.add_argument(
        "--date",
        default=None,
        help="Override the snapshot date as YYYY-MM-DD (default: today).",
    )
    args = parser.parse_args()

    if args.date:
        snap_day = date.fromisoformat(args.date)
    else:
        snap_day = date.today()
    checked = human_date(snap_day)

    products = json.loads(PRODUCTS_PATH.read_text())
    chosen = products
    if args.slugs:
        wanted = set(args.slugs)
        chosen = [p for p in products if p["slug"] in wanted]
        missing = wanted - {p["slug"] for p in chosen}
        if missing:
            print("Unknown slugs:", ", ".join(sorted(missing)), file=sys.stderr)
            return 2

    results = []
    changed = []
    failed = []
    for i, p in enumerate(chosen):
        rec = fetch_dp(p["asin"])
        rec["slug"] = p["slug"]
        rec["previous_price"] = p.get("price")
        rec["previous_avail"] = p.get("avail")
        rec["previous_checked"] = p.get("checked") or "see config.json price_checked"
        rec["checked"] = checked
        results.append(rec)
        status = "OK" if rec["ok"] else "FAIL"
        print(
            f"{status} {p['slug']} {p['asin']} "
            f"{rec.get('previous_price')} -> {rec.get('price')} | {rec.get('avail') or rec.get('error')}"
        )
        if rec["ok"]:
            if rec["price"] != p.get("price") or (rec.get("avail") or "") != (p.get("avail") or ""):
                changed.append(rec)
        else:
            failed.append(rec)
        if i < len(chosen) - 1:
            time.sleep(args.sleep)

    SNAP_DIR.mkdir(parents=True, exist_ok=True)
    out = SNAP_DIR / f"{snap_day.isoformat()}.json"
    payload = {
        "checked": checked,
        "checked_iso": snap_day.isoformat(),
        "source": "Public Amazon UK product pages fetched with a simple HTTP GET (no login).",
        "apply": bool(args.apply),
        "items": results,
        "changed_count": len(changed),
        "failed_count": len(failed),
    }
    out.write_text(json.dumps(payload, indent=2, ensure_ascii=False) + "\n")
    print(f"Wrote snapshot {out} ({len(results)} items, {len(changed)} changed, {len(failed)} failed)")

    if args.apply:
        by_slug = {r["slug"]: r for r in results if r["ok"]}
        for p in products:
            rec = by_slug.get(p["slug"])
            if not rec:
                continue
            p["price"] = rec["price"]
            if rec.get("avail"):
                p["avail"] = rec["avail"]
            p["checked"] = checked
        PRODUCTS_PATH.write_text(json.dumps(products, indent=2, ensure_ascii=False) + "\n")
        print(f"Applied successful checks to {PRODUCTS_PATH}")
    else:
        print("Dry run only. Re-run with --apply to update products.json.")

    return 1 if failed and not results else 0


if __name__ == "__main__":
    sys.exit(main())
