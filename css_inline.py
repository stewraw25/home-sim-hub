"""Purge unused CSS, inline critical rules, and defer the rest."""
import hashlib, re, sys
from html.parser import HTMLParser

_minify_site = "/tmp/py-minify/lib/python3.13/site-packages"
if _minify_site not in sys.path:
    sys.path.insert(0, _minify_site)

# Classes and attributes that JavaScript can add after load, so they may
# be absent from the first HTML snapshot.
DYNAMIC_CLASSES = {
    "is-hidden",
    "is-active",
    "fit-ok",
    "fit-warn",
    "fit-no",
    "bay-budget-lines",
    "bay-reco",
    "bc-lines",
    "bc-name",
    "bc-tier",
    "bc-tiers",
    "bc-result",
    "bc-total",
    "fit-card",
    "bb-name",
    "bb-price",
    "bb-src",
    "table-price-note",
    "budget-select-group",
    "budget-checklist",
    "budget-group",
    "budget-item",
    "room-measure-note",
}
DYNAMIC_IDS = {
    "room-fit-results",
    "qz-results",
    "throw-out",
    "search-results",
    "search-status",
    "search-q",
    "site-q",
    "print-checklist",
    "budget-groups",
    "budget-data",
    "budget-calculator",
    "budget-total",
    "bay-budget",
    "bay-budget-grid",
    "bay-budget-total",
}
DYNAMIC_ATTRS = {
    "hidden",
    "aria-sort",
    "aria-pressed",
    "aria-current",
    "aria-live",
    "data-filter",
    "data-filter-group",
    "data-attr",
    "data-cat",
    "data-room-preset",
    "data-quiz-pane",
    "data-unit-panel",
    "data-budget-cats",
    "data-bb-group",
    "data-sort",
}

# Always keep these base rules even on a nearly empty shell page.
ALWAYS_KEEP_SELECTOR = re.compile(
    r"(?x)"
    r":root|^html\b|^body\b|^\*|skip-link|visually-hidden"
    r"|:focus-visible|:focus-within|:focus\b"
    r"|\[hidden\]|\[aria-sort|\[aria-pressed\]|\[aria-current"
)

CRITICAL_SELECTOR = re.compile(
    r"(?x)"
    r":root|^html\b|^body\b|^\*|skip-link|visually-hidden"
    r"|header\.site|\.logo|nav\.main|\.wrap|\.disc-bar|\.nav-open|\.nav-toggle|\.nav-panel-body"
    r"|\.hero|\.eyebrow|\.btn-hero|\.crumbs|^main\b|^article\b"
    r"|^h[1-6]\b|\.lede|\.meta|\.site-search|\.btn\b|\.btn-outline"
    r"|\.callout|\.aeo-|\.card|\.tile|\.cards|\.card-tag"
    r"|:focus-visible|:focus-within|:focus\b|^a\b|^p\b|^img\b|^svg\b"
    r"|\.narrow"
)

CLASS_RE = re.compile(r"\.(-?[_a-zA-Z]+[_a-zA-Z0-9-]*)")
ID_RE = re.compile(r"#(-?[_a-zA-Z]+[_a-zA-Z0-9-]*)")
ATTR_RE = re.compile(r"\[([a-zA-Z_:][-a-zA-Z0-9_:]*)")
# Tag names at the start of a compound or after a combinator, not in attr values.
TAG_RE = re.compile(r"(^|[\s>+~])([a-zA-Z][a-zA-Z0-9-]*)")


class _UseCollector(HTMLParser):
    def __init__(self):
        super().__init__()
        self.classes = set()
        self.ids = set()
        self.tags = set()
        self.attrs = set()

    def handle_starttag(self, tag, attrs):
        self.tags.add(tag.lower())
        for name, value in attrs:
            self.attrs.add(name.lower())
            if name.lower() == "class" and value:
                self.classes.update(value.split())
            elif name.lower() == "id" and value:
                self.ids.add(value)


def collect_used(html_text):
    c = _UseCollector()
    try:
        c.feed(html_text)
    except Exception:
        pass
    c.classes |= DYNAMIC_CLASSES
    c.ids |= DYNAMIC_IDS
    c.attrs |= DYNAMIC_ATTRS
    # Layout always includes these tags.
    c.tags.update(
        {
            "html",
            "head",
            "body",
            "header",
            "footer",
            "nav",
            "main",
            "article",
            "section",
            "div",
            "span",
            "a",
            "p",
            "h1",
            "h2",
            "h3",
            "ul",
            "li",
            "form",
            "label",
            "input",
            "button",
            "script",
            "meta",
            "link",
            "title",
            "time",
            "strong",
            "svg",
            "img",
        }
    )
    return c


def _strip_comments(css):
    return re.sub(r"/\*.*?\*/", "", css, flags=re.S)


def _read_block(css, i):
    """Return (prelude, block_without_braces, index_after) starting at i."""
    n = len(css)
    while i < n and css[i].isspace():
        i += 1
    start = i
    while i < n and css[i] != "{":
        if css[i] == ";" and css[start:i].lstrip().startswith("@"):
            prelude = css[start : i + 1].strip()
            return prelude, None, i + 1
        i += 1
    if i >= n:
        return css[start:].strip(), None, n
    prelude = css[start:i].strip()
    i += 1
    depth = 1
    body_start = i
    while i < n and depth:
        if css[i] == "{":
            depth += 1
        elif css[i] == "}":
            depth -= 1
        i += 1
    body = css[body_start : i - 1] if i else ""
    return prelude, body, i


def parse_css(css):
    css = _strip_comments(css)
    rules = []
    i, n = 0, len(css)
    while i < n:
        while i < n and css[i].isspace():
            i += 1
        if i >= n:
            break
        prelude, body, i = _read_block(css, i)
        if not prelude:
            continue
        if body is None:
            rules.append(("stmt", prelude, ""))
            continue
        low = prelude.lower()
        if low.startswith("@media") or low.startswith("@supports"):
            rules.append(("at", prelude, parse_css(body)))
        else:
            rules.append(("rule", prelude, body.strip()))
    return rules


def _selector_needed(sel, used):
    sel = sel.strip()
    if not sel:
        return False
    if ALWAYS_KEEP_SELECTOR.search(sel):
        return True
    for cls in CLASS_RE.findall(sel):
        if cls not in used.classes:
            return False
    for ident in ID_RE.findall(sel):
        if ident not in used.ids:
            return False
    for attr in ATTR_RE.findall(sel):
        if attr.lower() not in used.attrs:
            return False
    # Tag-only compounds: if no class/id/attr was listed, keep when the
    # tags in the selector appear in the document.
    if not CLASS_RE.search(sel) and not ID_RE.search(sel) and not ATTR_RE.search(sel):
        tags = [t[1].lower() for t in TAG_RE.findall(sel)]
        if tags and any(t not in used.tags for t in tags):
            return False
    return True


def _filter_rules(rules, used, keep_print=True):
    kept = []
    for kind, prelude, payload in rules:
        if kind == "stmt":
            if prelude.lower().startswith("@charset"):
                continue
            kept.append((kind, prelude, payload))
            continue
        if kind == "at":
            if keep_print and "print" in prelude.lower():
                kept.append((kind, prelude, payload))
                continue
            inner = _filter_rules(payload, used, keep_print=keep_print)
            if inner:
                kept.append((kind, prelude, inner))
            continue
        selectors = [s.strip() for s in prelude.split(",") if s.strip()]
        kept_sels = [s for s in selectors if _selector_needed(s, used)]
        if kept_sels:
            kept.append((kind, ", ".join(kept_sels), payload))
    return kept


def _is_critical_rule(kind, prelude):
    if kind == "at":
        if "print" in prelude.lower():
            return False
        # Responsive chrome (header/hero/cards) should stay in the first paint.
        return True
    if kind == "stmt":
        return True
    parts = [s.strip() for s in prelude.split(",")]
    return any(CRITICAL_SELECTOR.search(s) for s in parts)


def _split_critical(rules):
    critical, deferred = [], []
    for rule in rules:
        kind, prelude, payload = rule
        if kind == "at" and "print" in prelude.lower():
            deferred.append(rule)
            continue
        if kind == "at":
            # Split inner rules of a non-print media query.
            c_inner, d_inner = _split_critical(payload)
            if c_inner:
                critical.append((kind, prelude, c_inner))
            if d_inner:
                deferred.append((kind, prelude, d_inner))
            continue
        if _is_critical_rule(kind, prelude):
            critical.append(rule)
        else:
            deferred.append(rule)
    return critical, deferred


def _emit(rules):
    out = []
    for kind, prelude, payload in rules:
        if kind == "stmt":
            out.append(prelude if prelude.endswith(";") else prelude + ";")
        elif kind == "at":
            inner = _emit(payload)
            if inner:
                out.append(f"{prelude}{{{inner}}}")
        else:
            out.append(f"{prelude}{{{payload}}}")
    return "".join(out)


def minify_css(text):
    if not text:
        return ""
    try:
        import csscompressor

        return csscompressor.compress(text)
    except Exception:
        return re.sub(r"\s+", " ", text).strip()


def attach_css(html_text, source_css, url_fn, placeholder="[[CSS_TAGS]]"):
    """Return (html, deferred_filename_or_None, deferred_minified_or_None)."""
    used = collect_used(html_text.replace(placeholder, ""))
    rules = _filter_rules(parse_css(source_css), used)
    critical_rules, deferred_rules = _split_critical(rules)
    critical = minify_css(_emit(critical_rules))
    deferred = minify_css(_emit(deferred_rules))
    tags = []
    if critical:
        tags.append(f"<style>{critical}</style>")
    deferred_name = deferred_min = None
    if deferred:
        digest = hashlib.sha1(deferred.encode("utf-8")).hexdigest()[:12]
        deferred_name = f"c-{digest}.css"
        deferred_min = deferred
        href = url_fn("/css/" + deferred_name)
        tags.append(
            f'<link rel="stylesheet" href="{href}" media="print" onload="this.media=\'all\'">'
            f'<noscript><link rel="stylesheet" href="{href}"></noscript>'
        )
    html_text = html_text.replace(placeholder, "".join(tags))
    return html_text, deferred_name, deferred_min
