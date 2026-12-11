"""Number and audit native table/figure captions on each methodology page."""

from html import escape, unescape
from html.parser import HTMLParser
import re


def plain(value):
    return re.sub(r"\s+", " ", unescape(re.sub(r"<[^>]+>", "", value))).strip()


def number_displays(body, title, prefix, starts=None):
    """Section/chapter sequences; preserve descriptions and source quotation numbers."""
    if not re.fullmatch(r"[1-9]\d*(?:\.\d+)*", str(prefix)):
        raise ValueError("A numeric section or chapter prefix is required")
    starts = starts or {}
    for kind, caption_tag, label in (("table", "caption", "Table"), ("figure", "figcaption", "Figure")):
        counter = starts.get(kind, 0)
        source = body

        def render(match):
            nonlocal counter
            counter += 1
            block = match.group(0)
            cap = re.search(rf"<{caption_tag}\b[^>]*>(.*?)</{caption_tag}>", block, re.S)
            if cap:
                description = re.sub(rf"^{label}\s+\d+(?:\.\d+)*[.:]?\s+", "", cap.group(1)).strip()
            elif kind == "table":
                headings = re.findall(r"<h[2-6]\b[^>]*>(.*?)</h[2-6]>", source[:match.start()], re.S)
                topic = plain(headings[-1]) if headings else title
                headers = [plain(h) for h in re.findall(r"<th\b[^>]*>(.*?)</th>", block, re.S)]
                description = escape(topic + (": " + ", ".join(headers[:3]) if headers else ""))
            else:
                raise ValueError(f"Figure without a descriptive caption on {title}")
            if not plain(description):
                raise ValueError(f"Empty {kind} caption on {title}")
            caption = f"<{caption_tag}>{label} {prefix}.{counter}. {description}</{caption_tag}>"
            if cap:
                return block[:cap.start()] + caption + block[cap.end():]
            opening = re.match(r"<table\b[^>]*>", block)
            return block[:opening.end()] + caption + block[opening.end():]

        body = re.sub(rf"<{kind}\b[^>]*>.*?</{kind}>", render, source, flags=re.S)
    return body


def number_site(pages):
    """Continue counters across detail pages sharing a scope, independent of build order."""
    counts = {}
    # Section landing pages precede auxiliary/detail pages sharing their scope.
    landing = {"index.html", "method.html", "evidence-methods.html", "data-model.html", "practices.html", "evidence-base.html", "editions.html", "ch-system-setup.html"}
    for name in sorted(pages, key=lambda n: (n not in landing, n)):
        html = pages[name]
        scope = re.search(r'<main\b[^>]*data-caption-scope="([\d.]+)"', html)
        if not scope:
            raise ValueError(f"No caption scope on {name}")
        prefix = scope[1]
        starts = counts.setdefault(prefix, {"table": 0, "figure": 0})
        html = re.sub(r' data-(?:table|figure)-start="\d+"', '', html)
        html = re.sub(r'<main\b', f'<main data-table-start="{starts["table"]}" data-figure-start="{starts["figure"]}"', html, count=1)
        pages[name] = number_displays(html, name, prefix, starts)
        for kind in starts:
            starts[kind] += len(re.findall(rf'<{kind}\b', html))


class CaptionAudit(HTMLParser):
    def __init__(self, prefix=None, starts=None):
        super().__init__()
        self.stack = []
        self.errors = []
        self.prefix = prefix
        self.counts = dict(starts or {"table": 0, "figure": 0})

    def handle_starttag(self, tag, attrs):
        if tag == "main":
            attrs = dict(attrs)
            self.prefix = attrs.get("data-caption-scope", self.prefix)
            for kind in self.counts:
                self.counts[kind] = int(attrs.get(f"data-{kind}-start", 0))
        if tag in self.counts:
            self.counts[tag] += 1
            self.stack.append(dict(kind=tag, number=self.counts[tag], captions=[], reading=False))
        elif self.stack and tag == {"table": "caption", "figure": "figcaption"}[self.stack[-1]["kind"]]:
            self.stack[-1]["captions"].append("")
            self.stack[-1]["reading"] = True

    def handle_data(self, data):
        if self.stack and self.stack[-1]["reading"]:
            self.stack[-1]["captions"][-1] += data

    def handle_endtag(self, tag):
        if not self.stack:
            return
        current = self.stack[-1]
        if tag in ("caption", "figcaption"):
            current["reading"] = False
        elif tag == current["kind"]:
            self.stack.pop()
            prefix = f"{tag.title()} {self.prefix}.{current['number']}. "
            captions = current["captions"]
            if len(captions) != 1 or not captions[0].startswith(prefix) or not captions[0][len(prefix):].strip():
                self.errors.append(f"{tag} {current['number']}: expected one numbered, descriptive caption")


def audit(html, prefix=None, starts=None):
    parser = CaptionAudit(prefix, starts)
    parser.feed(html)
    if parser.stack:
        parser.errors.append("Unclosed table or figure")
    return parser.errors
