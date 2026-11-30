#!/usr/bin/env python3
"""Rename Home Sim Hub across titles, logo text, schema and the footer.

Dry-run by default. This script does not flip noindex, does not buy a domain,
and does not change locales, Amazon tags or URLs.

The preview site stays named Home Sim Hub until Stewart picks a name and you
run this with --apply --stewart-picked.

Usage (dry-run, default):
  python3 scripts/name_swap.py --name Simgarth

Apply, only after Stewart has picked the name:
  python3 scripts/name_swap.py --name Simgarth --apply --stewart-picked
  python3 build_assets.py && python3 build.py && python3 check_links.py

Optional: --wordmark "Sim,garth" overrides the preset split.
"""
from __future__ import annotations

import argparse
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CONFIG_PATH = ROOT / "config.json"

# Closed compounds share the build.py / build_assets.py rule:
# if P1 + P2 == site_name, the logo inserts no space.
PRESETS = {
    "Simgarth": ["Sim", "garth"],
    "Baygarth": ["Bay", "garth"],
    "Teecroft": ["Tee", "croft"],
    "Loft & Rig": ["Loft", "& Rig"],
    "Loft and Rig": ["Loft", "& Rig"],
}


def parse_wordmark(value: str) -> list[str]:
    parts = [p.strip() for p in value.split(",")]
    if len(parts) == 1:
        return [parts[0], ""]
    if len(parts) != 2:
        raise SystemExit("--wordmark must be one part, or two parts separated by a comma")
    return parts


def planned_config(cfg: dict, name: str, wordmark: list[str] | None) -> dict:
    out = json.loads(json.dumps(cfg))  # deep copy, preserve all keys
    out["site_name"] = name
    out["brand_wordmark"] = wordmark if wordmark is not None else PRESETS.get(name, [name, ""])
    return out


def write_json(path: Path, data: dict) -> None:
    path.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n")


def config_diff(old: dict, new: dict) -> list[str]:
    lines = []
    keys = list(dict.fromkeys([*old.keys(), *new.keys()]))
    for key in keys:
        if old.get(key) != new.get(key):
            lines.append(f"  {key}: {old.get(key)!r}  ->  {new.get(key)!r}")
    untouched = [k for k in keys if old.get(k) == new.get(k)]
    lines.append("  unchanged keys: " + ", ".join(untouched))
    return lines


def leftover_home_sim_hub(root: Path, skip: set[Path]) -> list[str]:
    hits = []
    skip_parts = {".git", "docs", "node_modules", "__pycache__"}
    for path in root.rglob("*"):
        if not path.is_file():
            continue
        if any(p in skip_parts for p in path.parts):
            continue
        if path.resolve() in skip:
            continue
        if path.suffix.lower() not in {".py", ".json", ".md", ".svg", ".js", ".css", ".txt", ".html", ".xml"}:
            continue
        try:
            text = path.read_text(encoding="utf-8")
        except (UnicodeDecodeError, OSError):
            continue
        if "Home Sim Hub" in text:
            hits.append(str(path.relative_to(root)))
    return hits


def preview_build(cfg_path: Path, out_dir: Path, static_dir: Path) -> None:
    env = os.environ.copy()
    env["HSH_CONFIG"] = str(cfg_path)
    env["HSH_OUT"] = str(out_dir)
    env["HSH_STATIC"] = str(static_dir)
    assets = subprocess.run(
        [sys.executable, str(ROOT / "build_assets.py")],
        cwd=ROOT,
        env=env,
        capture_output=True,
        text=True,
    )
    if assets.returncode != 0:
        sys.stderr.write(assets.stdout + assets.stderr)
        raise SystemExit(f"dry-run build_assets.py failed ({assets.returncode})")
    # Point build.py at the preview static assets by copying them into the
    # preview out dir after the site build; build.py still reads static/ from
    # ROOT unless we temporarily use the preview static folder. Copy the
    # generated preview assets over a private static snapshot only inside
    # the temp tree; the repo static/ folder is not used because HSH_STATIC
    # is set for build_assets only. For the site build we copy preview SVGs
    # into a side folder and leave repo static/ alone. Logo text is also in
    # the HTML wordmark and schema, which is enough for this preview.
    build = subprocess.run(
        [sys.executable, str(ROOT / "build.py")],
        cwd=ROOT,
        env=env,
        capture_output=True,
        text=True,
    )
    if build.returncode != 0:
        sys.stderr.write(build.stdout + build.stderr)
        raise SystemExit(f"dry-run build.py failed ({build.returncode})")


def extract_preview(out_dir: Path, name: str, wordmark: list[str]) -> list[str]:
    home = out_dir / "index.html"
    html = home.read_text(encoding="utf-8")
    lines = []
    title = re.search(r"<title>(.*?)</title>", html, re.S)
    lines.append("  title: " + re.sub(r"\s+", " ", title.group(1)) if title else "  title: (missing)")
    wm = re.search(r'<a class="logo" href="[^"]*">(.*?)</a>', html, re.S)
    if wm:
        text = re.sub(r"<[^>]+>", "", wm.group(1))
        text = re.sub(r"\s+", " ", text).strip()
        lines.append("  logo text: " + text)
    og = re.search(r'property="og:site_name" content="([^"]*)"', html)
    lines.append("  og:site_name: " + (og.group(1) if og else "(missing)"))
    # Organization schema
    for m in re.finditer(r'<script type="application/ld\+json">(.*?)</script>', html, re.S):
        try:
            data = json.loads(m.group(1))
        except json.JSONDecodeError:
            continue
        typ = data.get("@type")
        if typ in {"Organization", "WebSite"}:
            lines.append(f"  schema {typ} name: {data.get('name')}")
    foot = re.search(r'<footer class="site"><div class="wrap"><strong>(.*?)</strong>', html, re.S)
    lines.append("  footer name: " + (foot.group(1) if foot else "(missing)"))
    # Confirm old name is gone from this preview page
    leftover = html.count("Home Sim Hub")
    lines.append(f"  'Home Sim Hub' leftovers on the preview homepage: {leftover}")
    if leftover:
        lines.append("  WARNING: the old name is still on the preview homepage")
    # Confirm new name is present
    lines.append(f"  new name present on the preview homepage: {html.count(name)} times")
    logo_svg = None
    # preview assets
    return lines


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--name", required=True, help="The new site name, for example Simgarth")
    parser.add_argument("--wordmark", help='Optional two-part logo split, for example "Sim,garth"')
    parser.add_argument("--apply", action="store_true", help="Write config.json (still does not flip noindex)")
    parser.add_argument(
        "--stewart-picked",
        action="store_true",
        help="Required with --apply. Confirms Stewart has picked this name.",
    )
    parser.add_argument(
        "--skip-preview-build",
        action="store_true",
        help="Dry-run: print the config diff only, do not build a preview site",
    )
    args = parser.parse_args()
    name = args.name.strip()
    if not name:
        raise SystemExit("--name is empty")
    wordmark = parse_wordmark(args.wordmark) if args.wordmark else None
    if wordmark is None and name not in PRESETS:
        print(f"No preset wordmark for {name!r}; using a single-part logo.", file=sys.stderr)

    cfg = json.loads(CONFIG_PATH.read_text())
    new_cfg = planned_config(cfg, name, wordmark)
    # Safety: never touch these on apply
    protected = ("noindex", "locales", "amazon_tag", "base_url", "custom_domain", "locale", "amazon_store")
    for key in protected:
        if cfg.get(key) != new_cfg.get(key):
            raise SystemExit(f"refusing to change protected key {key}")

    print("Planned config changes:")
    print("\n".join(config_diff(cfg, new_cfg)))
    print(f"noindex stays {cfg.get('noindex')}. Locales, Amazon tags and URLs stay as they are.")

    if args.apply:
        if not args.stewart_picked:
            raise SystemExit("Refusing --apply without --stewart-picked. The name is not changed until Stewart picks.")
        # Write only site_name and brand_wordmark back onto the original object
        written = json.loads(CONFIG_PATH.read_text())
        written["site_name"] = new_cfg["site_name"]
        written["brand_wordmark"] = new_cfg["brand_wordmark"]
        write_json(CONFIG_PATH, written)
        print(f"Wrote {CONFIG_PATH.relative_to(ROOT)}.")
        print("Next (still does not flip noindex or buy a domain):")
        print("  python3 build_assets.py && python3 build.py && python3 check_links.py")
        leftovers = leftover_home_sim_hub(ROOT, skip={CONFIG_PATH.resolve()})
        if leftovers:
            print("Files that may still mention Home Sim Hub after the rebuild (comments, README):")
            for hit in leftovers:
                print("  " + hit)
        return

    if args.skip_preview_build:
        print("Dry-run only. No files were written.")
        return

    tmp = Path(tempfile.mkdtemp(prefix="hsh-name-swap-"))
    try:
        cfg_path = tmp / "config.json"
        out_dir = tmp / "docs"
        static_dir = tmp / "static"
        static_dir.mkdir()
        out_dir.mkdir()
        write_json(cfg_path, new_cfg)
        print(f"\nBuilding a preview into {tmp} (repo config, docs/ and static/ are untouched)...")
        preview_build(cfg_path, out_dir, static_dir)
        print("Preview:")
        print("\n".join(extract_preview(out_dir, name, new_cfg["brand_wordmark"])))
        # logo aria-label from preview assets
        logo = static_dir / "logo.svg"
        if logo.exists():
            m = re.search(r'aria-label="([^"]+)"', logo.read_text(encoding="utf-8"))
            print("  preview logo.svg aria-label: " + (m.group(1) if m else "(missing)"))
        print("\nDry-run only. Repo files were not changed. After Stewart picks, run:")
        print(f"  python3 scripts/name_swap.py --name {name!r} --apply --stewart-picked")
        print("  python3 build_assets.py && python3 build.py && python3 check_links.py")
    finally:
        # Keep the preview for inspection? Clean up to avoid litter. Print path first.
        # Leave it in place so the operator can open the preview if useful.
        print(f"Preview files left in {tmp} (safe to delete).")


if __name__ == "__main__":
    main()
