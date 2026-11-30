#!/usr/bin/env python3
"""Flip config.json noindex from true to false.

Default is a dry run. Pass --apply to write the flag only.
This script does not rebuild the site, does not change the site name,
does not set a custom domain, and does not push to GitHub.

After --apply, run: python3 build.py
That rebuild writes index,follow meta tags, an allowing robots.txt
(with a Sitemap line), and a CNAME file if custom_domain is also set.

Do not run --apply until Stewart has picked a name, the domain DNS
is ready, and go-live has been approved. See
/workspace/golfbaybuilder/launch-checklist.md.
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CONFIG_PATH = ROOT / "config.json"


def load_config() -> dict:
    return json.loads(CONFIG_PATH.read_text())


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--apply",
        action="store_true",
        help="Write noindex=false to config.json. Default is dry-run.",
    )
    args = parser.parse_args(argv)

    cfg = load_config()
    current = cfg.get("noindex")
    name = cfg.get("site_name")
    base = cfg.get("base_url")
    domain = cfg.get("custom_domain") or "(empty)"

    print(f"config: {CONFIG_PATH}")
    print(f"site_name: {name}")
    print(f"base_url: {base}")
    print(f"custom_domain: {domain}")
    print(f"noindex (current): {current!r}")

    if current is False:
        print("noindex is already false. Nothing to change.")
        return 0

    if current is not True:
        print(f"Unexpected noindex value {current!r}. Aborting.", file=sys.stderr)
        return 1

    print("Would set noindex to false.")
    print("Would not change site_name, base_url, custom_domain or amazon_tag.")
    print("Would not run build.py, commit, or push.")
    if not args.apply:
        print("Dry run only. Re-run with --apply to write the flag, then run python3 build.py.")
        return 0

    cfg["noindex"] = False
    CONFIG_PATH.write_text(json.dumps(cfg, indent=2) + "\n")
    print("Wrote noindex=false. Run python3 build.py next. Do not push until checks pass.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
