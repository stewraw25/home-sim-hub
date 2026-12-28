#!/usr/bin/env python3
"""Generate brand SVG & PNG assets from config.json.
Swap site_name / brand_wordmark / tagline in config.json and re-run to rebrand all assets.
"""
import html, json, os, subprocess, tempfile

ROOT = os.path.dirname(os.path.abspath(__file__))
CFG = json.load(open(os.environ.get("HSH_CONFIG", os.path.join(ROOT, "config.json"))))
STATIC = os.environ.get("HSH_STATIC", os.path.join(ROOT, "static"))
os.makedirs(STATIC, exist_ok=True)

SITE_NAME = CFG["site_name"]
PARTS = CFG.get("brand_wordmark") or [SITE_NAME, ""]
RAW1 = PARTS[0]
RAW2 = PARTS[1] if len(PARTS) > 1 else ""
P1 = html.escape(RAW1)
P2 = html.escape(RAW2)
WM_GAP = "" if (RAW2 and (RAW1 + RAW2) == SITE_NAME) else (" " if RAW2 else "")
TAGLINE = html.escape(CFG["tagline"])

MARK_INNER = '''<defs>
<linearGradient id="aBg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#0c3f2d"/><stop offset="1" stop-color="#03170f"/></linearGradient>
<linearGradient id="aArc" x1="0" y1="1" x2="1" y2="0"><stop offset="0" stop-color="#f5d98b"/><stop offset="1" stop-color="#d9a93a"/></linearGradient>
<linearGradient id="aScreen" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffffff" stop-opacity="0.14"/><stop offset="1" stop-color="#ffffff" stop-opacity="0.03"/></linearGradient>
</defs>
<rect x="1.5" y="1.5" width="61" height="61" rx="15" fill="url(#aBg)"/>
<rect x="1.5" y="1.5" width="61" height="61" rx="15" fill="none" stroke="#d4a437" stroke-opacity="0.5" stroke-width="1.4"/>
<rect x="13" y="15" width="34" height="29" rx="2.5" fill="url(#aScreen)"/>
<path d="M13 45V19.5C13 17 15 15 17.5 15H42.5C45 15 47 17 47 19.5V30" fill="none" stroke="#f8fafc" stroke-width="3.6" stroke-linecap="round" stroke-linejoin="round"/>
<path d="M47 40v5" stroke="#f8fafc" stroke-width="3.6" stroke-linecap="round"/>
<path d="M8.5 48.5H55.5" stroke="#34d399" stroke-width="2.8" stroke-linecap="round"/>
<path d="M18 45C23 29 34 19 56 13.5" fill="none" stroke="url(#aArc)" stroke-width="3.4" stroke-linecap="round"/>
<circle cx="18" cy="45" r="2.8" fill="#f8fafc"/>
<circle cx="56" cy="13.5" r="3.3" fill="#f5d98b" stroke="#03170f" stroke-width="1.4"/>'''

FAVICON_SVG = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64" role="img" aria-label="{html.escape(SITE_NAME)} icon">{MARK_INNER}</svg>\n'''

# Editable SVG wordmark lockup
WORDMARK_SVG = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 360 60" role="img" aria-label="{html.escape(SITE_NAME)} logo">
  <g transform="translate(4,6) scale(0.75)">{MARK_INNER}</g>
  <text x="64" y="34" font-family="system-ui,-apple-system,Segoe UI,Roboto,Arial,sans-serif" font-size="25" font-weight="800" letter-spacing="-0.6" fill="#0f172a">{P1}<tspan fill="#15803d">{WM_GAP}{P2}</tspan></text>
  <text x="65" y="50" font-family="system-ui,-apple-system,Segoe UI,Roboto,Arial,sans-serif" font-size="10.5" font-weight="600" letter-spacing="1.4" fill="#475569">UK HOME GOLF &amp; SIMULATOR GUIDES</text>
</svg>\n'''

open(os.path.join(STATIC, "favicon.svg"), "w").write(FAVICON_SVG)
open(os.path.join(STATIC, "logo.svg"), "w").write(WORDMARK_SVG)

def chrome_render(html_str, out_path, w, h):
    with tempfile.NamedTemporaryFile("w", suffix=".html", delete=False) as tf:
        tf.write(html_str)
        tmp_html = tf.name
    try:
        subprocess.run([
            "google-chrome", "--headless=new", "--disable-gpu", "--no-sandbox",
            "--hide-scrollbars", f"--window-size={w},{h}",
            f"--screenshot={out_path}", f"file://{tmp_html}"
        ], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    finally:
        os.unlink(tmp_html)

logo_html = f'''<!DOCTYPE html><html><body style="margin:0;background:#07261a;display:flex;align-items:center;justify-content:center;width:512px;height:512px;">
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64" width="440" height="440">{MARK_INNER}</svg>
</body></html>'''
chrome_render(logo_html, os.path.join(STATIC, "logo.png"), 512, 512)

og_html = f'''<!DOCTYPE html><html><body style="margin:0;width:1200px;height:630px;background:radial-gradient(circle at 85% 20%, #15803d 0%, #0b3b2a 42%, #061c14 100%);font-family:system-ui,-apple-system,'Segoe UI',Roboto,Arial,sans-serif;color:#fff;position:relative;overflow:hidden;display:flex;align-items:center;">
<div style="position:absolute;inset:0;background-image:linear-gradient(rgba(255,255,255,0.04) 1px,transparent 1px),linear-gradient(90deg,rgba(255,255,255,0.04) 1px,transparent 1px);background-size:48px 48px;"></div>
<div style="position:relative;z-index:2;padding:64px 76px;display:flex;align-items:center;justify-content:space-between;width:100%;box-sizing:border-box;gap:48px;">
  <div style="max-width:740px;">
    <div style="display:inline-flex;align-items:center;gap:14px;background:rgba(255,255,255,0.08);border:1px solid rgba(255,255,255,0.16);padding:10px 18px;border-radius:999px;font-size:20px;font-weight:700;letter-spacing:0.4px;color:#86efac;margin-bottom:28px;">
      <span>UK BUYING &amp; ROOM SIZE GUIDES</span>
    </div>
    <div style="font-size:74px;font-weight:800;line-height:1.05;letter-spacing:-1.8px;margin:0 0 22px;">{P1}{WM_GAP}<span style="color:#4ade80;">{P2}</span></div>
    <div style="font-size:30px;line-height:1.38;color:#d1fae5;font-weight:500;max-width:680px;">{TAGLINE}</div>
    <div style="margin-top:34px;display:flex;gap:14px;font-size:19px;font-weight:600;color:#e2e8f0;">
      <span style="background:rgba(245,158,11,0.18);border:1px solid rgba(245,158,11,0.45);color:#fde68a;padding:8px 16px;border-radius:10px;">Compare Launch Monitor Brands</span>
      <span style="background:rgba(255,255,255,0.08);border:1px solid rgba(255,255,255,0.18);padding:8px 16px;border-radius:10px;">Makers' Room Specs</span>
    </div>
  </div>
  <div style="flex-shrink:0;">
    <svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64" width="260" height="260">{MARK_INNER}</svg>
  </div>
</div>
</body></html>'''
chrome_render(og_html, os.path.join(STATIC, "og.png"), 1200, 630)


def section_og(filename, kicker, heading, sub, accent, icon_svg):
    html_str = f"""<!DOCTYPE html><html><body style="margin:0;width:1200px;height:630px;background:radial-gradient(circle at 85% 20%, {accent} 0%, #0b3b2a 42%, #061c14 100%);font-family:system-ui,-apple-system,'Segoe UI',Roboto,Arial,sans-serif;color:#fff;position:relative;overflow:hidden;display:flex;align-items:center;">
<div style="position:absolute;inset:0;background-image:linear-gradient(rgba(255,255,255,0.04) 1px,transparent 1px),linear-gradient(90deg,rgba(255,255,255,0.04) 1px,transparent 1px);background-size:48px 48px;"></div>
<div style="position:relative;z-index:2;padding:64px 76px;display:flex;align-items:center;justify-content:space-between;width:100%;box-sizing:border-box;gap:48px;">
  <div style="max-width:760px;">
    <div style="display:inline-flex;align-items:center;gap:14px;background:rgba(255,255,255,0.08);border:1px solid rgba(255,255,255,0.16);padding:10px 18px;border-radius:999px;font-size:20px;font-weight:700;letter-spacing:0.4px;color:#86efac;margin-bottom:28px;">
      <span>{kicker}</span>
    </div>
    <div style="font-size:70px;font-weight:800;line-height:1.05;letter-spacing:-1.8px;margin:0 0 22px;">{heading}</div>
    <div style="font-size:28px;line-height:1.38;color:#d1fae5;font-weight:500;max-width:700px;">{sub}</div>
  </div>
  <div style="flex-shrink:0;">{icon_svg}</div>
</div>
</body></html>"""
    chrome_render(html_str, os.path.join(STATIC, filename), 1200, 630)

# Geometric section marks only: no photographs and no people.
GOLF_ICON = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64" width="240" height="240"><defs>
<linearGradient id="aBg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#0c3f2d"/><stop offset="1" stop-color="#03170f"/></linearGradient>
<linearGradient id="aArc" x1="0" y1="1" x2="1" y2="0"><stop offset="0" stop-color="#f5d98b"/><stop offset="1" stop-color="#d9a93a"/></linearGradient>
<linearGradient id="aScreen" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffffff" stop-opacity="0.14"/><stop offset="1" stop-color="#ffffff" stop-opacity="0.03"/></linearGradient>
</defs>
<rect x="1.5" y="1.5" width="61" height="61" rx="15" fill="url(#aBg)"/>
<rect x="1.5" y="1.5" width="61" height="61" rx="15" fill="none" stroke="#d4a437" stroke-opacity="0.5" stroke-width="1.4"/>
<rect x="13" y="15" width="34" height="29" rx="2.5" fill="url(#aScreen)"/>
<path d="M13 45V19.5C13 17 15 15 17.5 15H42.5C45 15 47 17 47 19.5V30" fill="none" stroke="#f8fafc" stroke-width="3.6" stroke-linecap="round" stroke-linejoin="round"/>
<path d="M47 40v5" stroke="#f8fafc" stroke-width="3.6" stroke-linecap="round"/>
<path d="M8.5 48.5H55.5" stroke="#34d399" stroke-width="2.8" stroke-linecap="round"/>
<path d="M18 45C23 29 34 19 56 13.5" fill="none" stroke="url(#aArc)" stroke-width="3.4" stroke-linecap="round"/>
<circle cx="18" cy="45" r="2.8" fill="#f8fafc"/>
<circle cx="56" cy="13.5" r="3.3" fill="#f5d98b" stroke="#03170f" stroke-width="1.4"/></svg>"""
RACE_ICON = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 48 48" width="240" height="240">
  <rect width="48" height="48" rx="12" fill="#071a24"/>
  <circle cx="24" cy="24" r="14" fill="none" stroke="#67e8f9" stroke-width="2.2"/>
  <circle cx="24" cy="24" r="6.5" fill="none" stroke="#f59e0b" stroke-width="2"/>
  <circle cx="24" cy="24" r="2.2" fill="#fff"/>
  <path d="M24 10V16M24 32V38M10 24H16M32 24H38" stroke="#a5f3fc" stroke-width="1.8" stroke-linecap="round"/>
</svg>"""
COMPARE_ICON = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 48 48" width="240" height="240">
  <rect width="48" height="48" rx="12" fill="#12200f"/>
  <rect x="8" y="12" width="13" height="24" rx="3" fill="none" stroke="#86efac" stroke-width="2"/>
  <rect x="27" y="12" width="13" height="24" rx="3" fill="none" stroke="#f59e0b" stroke-width="2"/>
  <path d="M16 22H32M16 28H32" stroke="#fff" stroke-width="1.6" stroke-linecap="round"/>
</svg>"""

section_og(
    "og-golf.png",
    "HOME GOLF GUIDES",
    f"{P1}{WM_GAP}<span style='color:#4ade80;'>{P2}</span>",
    "Launch monitors, nets, mats, projectors and room sizes from makers' manuals.",
    "#15803d",
    GOLF_ICON,
)
section_og(
    "og-racing.png",
    "SIM RACING GUIDES",
    f"{P1}{WM_GAP}<span style='color:#67e8f9;'>{P2}</span>",
    "Wheels, pedals, cockpits and displays compared from official specs and dated UK prices.",
    "#0e7490",
    RACE_ICON,
)
section_og(
    "og-compare.png",
    "SIDE-BY-SIDE COMPARISONS",
    f"{P1}{WM_GAP}<span style='color:#fbbf24;'>{P2}</span>",
    "Brand and model comparisons using official specifications and Amazon UK snapshots.",
    "#a16207",
    COMPARE_ICON,
)
print("Generated static/favicon.svg, static/logo.svg, static/logo.png, static/og.png, static/og-golf.png, static/og-racing.png, static/og-compare.png")

import shutil
if shutil.which("ffmpeg"):
    for png in ("logo.png", "og.png", "og-golf.png", "og-racing.png", "og-compare.png"):
        pth = os.path.join(STATIC, png)
        tmp = pth + ".opt.png"
        subprocess.run(["ffmpeg", "-y", "-i", pth, "-compression_level", "9", "-pred", "mixed", tmp, "-loglevel", "error"], check=True)
        os.replace(tmp, pth)
    print("Losslessly optimized PNG assets via ffmpeg")
