#!/usr/bin/env python3
"""IndexNow preparation (dry run by default).

Reads docs/sitemap.xml and prints the payload that would be sent to IndexNow.
It refuses to submit while config.json has noindex true, so the preview cannot
be announced to Bing before Stewart picks a name and domain and approves go-live.

  python3 scripts/indexnow_prepare.py            # dry run, prints payload
  python3 scripts/indexnow_prepare.py --submit   # only works when noindex is false
"""
import argparse, json, os, re, sys, urllib.request
from urllib.parse import urlparse

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CFG = json.load(open(os.path.join(ROOT, "config.json")))
KEY = CFG.get("indexnow_key", "")

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--submit", action="store_true")
    args = ap.parse_args()
    if not re.fullmatch(r"[A-Za-z0-9-]{8,128}", KEY or ""):
        sys.exit("config.json indexnow_key missing or invalid")
    sm = open(os.path.join(ROOT, "docs", "sitemap.xml")).read()
    urls = re.findall(r"<loc>(.*?)</loc>", sm)
    base = CFG["base_url"].rstrip("/")
    host = urlparse(base).netloc
    key_path = os.path.join(ROOT, "docs", KEY + ".txt")
    payload = {"host": host, "key": KEY, "keyLocation": f"{base}/{KEY}.txt", "urlList": urls}
    print(f"IndexNow key file present: {os.path.exists(key_path)} ({KEY}.txt)")
    print(f"Host: {host}; URLs in sitemap: {len(urls)}; noindex: {CFG.get('noindex')}")
    if not args.submit:
        print(json.dumps(payload, indent=1)[:600])
        print("Dry run only. Nothing was sent.")
        return
    if CFG.get("noindex", True):
        sys.exit("Refusing to submit: the site is still noindex preview.")
    req = urllib.request.Request("https://api.indexnow.org/indexnow", data=json.dumps(payload).encode(),
                                 headers={"Content-Type": "application/json; charset=utf-8"})
    with urllib.request.urlopen(req, timeout=30) as r:
        print("IndexNow status", r.status)

if __name__ == "__main__":
    main()
