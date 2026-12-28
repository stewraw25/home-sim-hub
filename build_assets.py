#!/usr/bin/env python3
"""Generate brand SVG & PNG assets from config.json.
Swap site_name / brand_wordmark / tagline in config.json and re-run to rebrand all assets.
"""
import html, json, os, shutil, subprocess, tempfile, time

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
<linearGradient id="cBg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#0d4a33"/><stop offset="1" stop-color="#03150e"/></linearGradient>
<linearGradient id="cArc" x1="0" y1="1" x2="1" y2="0"><stop offset="0" stop-color="#f6e3a1"/><stop offset="1" stop-color="#d9a93a"/></linearGradient>
</defs>
<rect x="1.5" y="1.5" width="61" height="61" rx="18" fill="url(#cBg)"/>
<rect x="1.5" y="1.5" width="61" height="61" rx="18" fill="none" stroke="#d4a437" stroke-opacity="0.45" stroke-width="1.4"/>
<circle cx="32" cy="32" r="21" fill="none" stroke="#ffffff" stroke-width="2.4"/>
<path d="M32 11v4.5M32 48.5V53M11 32h4.5M48.5 32H53" stroke="#ffffff" stroke-width="2.4" stroke-linecap="round"/>
<circle cx="32" cy="32" r="13.5" fill="none" stroke="#34d399" stroke-opacity="0.8" stroke-width="1.6" stroke-dasharray="2.4 3.4"/>
<path d="M18.5 43C22 29 30.5 21.5 45 19" fill="none" stroke="url(#cArc)" stroke-width="3.6" stroke-linecap="round"/>
<circle cx="18.5" cy="43" r="3" fill="#ffffff"/>
<circle cx="45.5" cy="18.8" r="3" fill="#f6e3a1"/>
<circle cx="32" cy="32" r="2.6" fill="#34d399"/>'''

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
    profile = tempfile.mkdtemp(prefix="hsp-chrome-")
    chrome_bin = "/usr/bin/google-chrome-stable" if os.path.exists("/usr/bin/google-chrome-stable") else "google-chrome"
    if os.path.exists(out_path):
        os.unlink(out_path)
    proc = subprocess.Popen([
        chrome_bin, "--headless=new", "--disable-gpu", "--no-sandbox",
        "--disable-dev-shm-usage", "--hide-scrollbars",
        f"--user-data-dir={profile}", f"--window-size={w},{h}",
        f"--screenshot={out_path}", f"file://{tmp_html}",
    ], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    try:
        deadline = time.time() + 45
        last_size = -1
        stable = 0
        while time.time() < deadline:
            if os.path.exists(out_path):
                size = os.path.getsize(out_path)
                if size > 0 and size == last_size:
                    stable += 1
                    if stable >= 3:
                        break
                else:
                    stable = 0
                    last_size = size
            if proc.poll() is not None:
                break
            time.sleep(0.2)
        if not os.path.exists(out_path) or os.path.getsize(out_path) == 0:
            raise RuntimeError(f"Chrome did not write {out_path}")
    finally:
        if proc.poll() is None:
            proc.terminate()
            try:
                proc.wait(timeout=5)
            except subprocess.TimeoutExpired:
                proc.kill()
                proc.wait(timeout=5)
        os.unlink(tmp_html)
        shutil.rmtree(profile, ignore_errors=True)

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
<linearGradient id="cBg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#0d4a33"/><stop offset="1" stop-color="#03150e"/></linearGradient>
<linearGradient id="cArc" x1="0" y1="1" x2="1" y2="0"><stop offset="0" stop-color="#f6e3a1"/><stop offset="1" stop-color="#d9a93a"/></linearGradient>
</defs>
<rect x="1.5" y="1.5" width="61" height="61" rx="18" fill="url(#cBg)"/>
<rect x="1.5" y="1.5" width="61" height="61" rx="18" fill="none" stroke="#d4a437" stroke-opacity="0.45" stroke-width="1.4"/>
<circle cx="32" cy="32" r="21" fill="none" stroke="#ffffff" stroke-width="2.4"/>
<path d="M32 11v4.5M32 48.5V53M11 32h4.5M48.5 32H53" stroke="#ffffff" stroke-width="2.4" stroke-linecap="round"/>
<circle cx="32" cy="32" r="13.5" fill="none" stroke="#34d399" stroke-opacity="0.8" stroke-width="1.6" stroke-dasharray="2.4 3.4"/>
<path d="M18.5 43C22 29 30.5 21.5 45 19" fill="none" stroke="url(#cArc)" stroke-width="3.6" stroke-linecap="round"/>
<circle cx="18.5" cy="43" r="3" fill="#ffffff"/>
<circle cx="45.5" cy="18.8" r="3" fill="#f6e3a1"/>
<circle cx="32" cy="32" r="2.6" fill="#34d399"/></svg>"""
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
