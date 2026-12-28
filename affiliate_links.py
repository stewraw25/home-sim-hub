#!/usr/bin/env python3
"""Central affiliate link manager.

Every outbound product link on the site (product cards, [[btn:...]] buttons,
[[buy:...]] text links and comparison-table links) is resolved here from
data/affiliate-links.json.

Resolution for a product slug:
1. Look at the offers for the region (default UK).
2. If an offer's merchant has programme_status "joined" and the offer has an
   affiliate_url (or the merchant has an affiliate_template), use that tracked URL.
3. Otherwise use the clean fallback URL. Amazon UK is the default fallback and is
   always written without a tag while config.json amazon_tag is empty.
4. Refuse to emit any closed Amazon tag (the UK tag closed on 30 Nov 2026) or any tag= on Amazon links
   while no live tag is configured.

Flip from clean links to live affiliate links: edit data/affiliate-links.json only.
"""
from __future__ import annotations

import json
import os
from urllib.parse import quote, urlparse

ROOT = os.path.dirname(os.path.abspath(__file__))
DATA_PATH = os.path.join(ROOT, "data", "affiliate-links.json")

AFFILIATE_REL = "sponsored nofollow noopener"


class AffiliateConfigError(Exception):
    pass


class LinkManager:
    def __init__(self, data: dict, products: dict, amazon_tag: str = "", store: str = "www.amazon.co.uk"):
        self.data = data
        self.products = products
        self.amazon_tag = (amazon_tag or "").strip()
        self.store = store
        self.merchants = data.get("merchants", {})
        self.region = data.get("default_region", "UK")
        self.closed = ["".join(parts).lower() for parts in data.get("closed_amazon_tag_parts", [])]
        self.rel = data.get("rel") or AFFILIATE_REL
        self._validate()

    def _validate(self):
        if self.amazon_tag and self.amazon_tag.lower() in self.closed:
            raise AffiliateConfigError(f"config.json amazon_tag {self.amazon_tag!r} is a closed tag")
        for slug, entry in self.data.get("products", {}).items():
            if slug not in self.products:
                raise AffiliateConfigError(f"affiliate-links.json lists unknown product {slug}")
            for offer in entry.get("offers", []):
                if offer.get("merchant") not in self.merchants:
                    raise AffiliateConfigError(f"{slug}: unknown merchant {offer.get('merchant')}")
                for key in ("url", "affiliate_url"):
                    self._guard(offer.get(key) or "", slug)
        missing = sorted(set(self.products) - set(self.data.get("products", {})))
        if missing:
            raise AffiliateConfigError("products missing from affiliate-links.json: " + ", ".join(missing))

    def _guard(self, url: str, where: str):
        low = url.lower()
        for tag in self.closed:
            if tag and tag in low:
                raise AffiliateConfigError(f"{where}: closed Amazon tag in {url}")
        if "amazon." in low and "tag=" in low and not self.amazon_tag:
            raise AffiliateConfigError(f"{where}: Amazon link carries a tag while no live tag is configured: {url}")

    def _clean_amazon(self, asin: str) -> str:
        base = f"https://{self.store}/dp/{asin}"
        return f"{base}?tag={self.amazon_tag}" if self.amazon_tag else base

    def _tracked(self, offer: dict) -> str | None:
        merchant = self.merchants[offer["merchant"]]
        if merchant.get("programme_status") != "joined":
            return None
        if offer.get("affiliate_url"):
            return offer["affiliate_url"]
        template = merchant.get("affiliate_template")
        if template:
            return template.replace("{url}", quote(offer["url"], safe="")).replace("{raw_url}", offer["url"])
        return None

    def resolve(self, slug: str, region: str | None = None) -> dict:
        region = region or self.region
        p = self.products[slug]
        entry = self.data.get("products", {}).get(slug, {})
        offers = [o for o in entry.get("offers", []) if o.get("region", region) == region] or entry.get("offers", [])
        offers = sorted(offers, key=lambda o: -int(o.get("priority", 0)))
        for offer in offers:
            tracked = self._tracked(offer)
            if tracked:
                self._guard(tracked, slug)
                return {"href": tracked, "merchant": offer["merchant"], "label": offer.get("label") or self.merchants[offer["merchant"]]["name"], "affiliate": True}
        fallback = next((o for o in offers if o["merchant"] == "amazon-uk"), offers[0] if offers else None)
        if fallback is None or fallback["merchant"].startswith("amazon"):
            href = self._clean_amazon(p["asin"])
            merchant = "amazon-uk"
            label = "Amazon UK"
        else:
            href = fallback["url"]
            merchant = fallback["merchant"]
            label = fallback.get("label") or self.merchants[merchant]["name"]
        self._guard(href, slug)
        return {"href": href, "merchant": merchant, "label": label, "affiliate": False}

    def href(self, slug: str) -> str:
        return self.resolve(slug)["href"]

    def button_text(self, slug: str) -> str:
        r = self.resolve(slug)
        if r["merchant"] == "amazon-uk" and not r["affiliate"]:
            return "Check price on Amazon"
        return f"Check price on {r['label']}"

    def any_live(self) -> bool:
        return any(m.get("programme_status") == "joined" for m in self.merchants.values()) or bool(self.amazon_tag)

    def live_merchants(self) -> list[str]:
        names = [m["name"] for m in self.merchants.values() if m.get("programme_status") == "joined"]
        if self.amazon_tag:
            names.append("Amazon UK")
        return names


def load(products: dict, amazon_tag: str = "", store: str = "www.amazon.co.uk") -> LinkManager:
    with open(DATA_PATH) as fh:
        data = json.load(fh)
    return LinkManager(data, products, amazon_tag, store)


if __name__ == "__main__":
    cfg = json.load(open(os.path.join(ROOT, "config.json")))
    products = {p["slug"]: p for p in json.load(open(os.path.join(ROOT, "data", "products.json")))}
    lm = load(products, cfg.get("amazon_tag", ""), cfg.get("amazon_store") or "www.amazon.co.uk")
    live = lm.live_merchants()
    print(f"Affiliate link manager: {len(products)} products, live affiliate merchants: {', '.join(live) if live else 'none (clean links)'}")
    for slug in sorted(products):
        r = lm.resolve(slug)
        host = urlparse(r["href"]).netloc
        print(f"  {slug:36} {host:24} {'affiliate' if r['affiliate'] else 'clean'}")
