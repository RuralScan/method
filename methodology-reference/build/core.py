"""Shared loaders, text handling and page shell for the methodology reference.

Everything analytical is read from pinned Git objects. Nothing here writes outside the
output directory passed to the build.
"""

import ast
import csv
import io
import json
import os
import re
import subprocess
from datetime import date
from functools import cache
from html import escape
from pathlib import Path

import versioning

ROOT = Path(__file__).resolve().parents[1]
# Inside the method repository the reference sits at its root; otherwise the method, evidence and
# runtime checkouts are siblings two levels up. Each location can be overridden.
_INSIDE_METHOD = (ROOT.parent / "cookbook" / "pages.py").is_file()
WORKSPACE = ROOT.parents[1]
METHOD = Path(
    os.environ.get(
        "RURALSCAN_METHOD", ROOT.parent if _INSIDE_METHOD else WORKSPACE / "method"
    )
)
EVIDENCE = Path(os.environ.get("RURALSCAN_EVIDENCE", WORKSPACE / "evidence"))
OVERRIDE_EVIDENCE = Path(os.environ.get("RURALSCAN_OVERRIDE_EVIDENCE", EVIDENCE))
RUNTIME = Path(os.environ.get("RURALSCAN_RUNTIME", WORKSPACE / "runtime"))
# The producer repository (recipe tables and evidence registers at the pinned revision).
CIAT = Path(os.environ.get("RURALSCAN_CIAT", WORKSPACE.parent / "nbs_ruralscan"))
CONTENT = ROOT / "content"

PIN = json.loads((EVIDENCE / "workflows/recipe_release/pin.json").read_text())
PRODUCER = PIN["source_revision"]
RELEASE = PIN["release_id"]
PRACTICE_IDS = list(PIN["practices"])
# Version numbers. The methodology's own number, date and status, and the number of the evidence base
# that stands for the pinned release, come from VERSION.json. Nothing else in the build states them.
VERSION, VERSION_DATE, VERSION_STATUS = versioning.current()
_EVIDENCE_BASE = versioning.evidence_base(RELEASE)
EVIDENCE_BASE = _EVIDENCE_BASE["version"]
EVIDENCE_BASE_DATE = _EVIDENCE_BASE["date"]
RELEASES_URL = "https://github.com/RuralScan/method/releases"


def _head(repo):
    return subprocess.check_output(
        ["git", "-C", str(repo), "rev-parse", "HEAD"], text=True
    ).strip()


METHOD_REV = _head(METHOD)
EVIDENCE_REV = _head(EVIDENCE)
CIAT_URL = f"https://github.com/CIAT/nbs_ruralscan/blob/{PRODUCER}/"
METHOD_URL = f"https://github.com/RuralScan/method/blob/{METHOD_REV}/"
EVIDENCE_URL = f"https://github.com/RuralScan/evidence/blob/{EVIDENCE_REV}/"


def _published(repo):
    """Revision of the published default branch, so links never point at local work."""
    try:
        return subprocess.check_output(
            ["git", "-C", str(repo), "rev-parse", "origin/main"],
            text=True,
            stderr=subprocess.DEVNULL,
        ).strip()
    except (subprocess.CalledProcessError, OSError):
        return "main"


RUNTIME_REV = _published(RUNTIME)
RUNTIME_URL = f"https://github.com/RuralScan/runtime/blob/{RUNTIME_REV}/"
# The evidence revision whose operating procedures the chapter on continuing the work describes.
# The build must run against exactly this checkout, so that chapter's text and links agree.
EVIDENCE_OPERATING = "75fa9d71a5746e6d8e3652c4dcb7e7e35b702175"
# Review-only candidate publication can advance independently of the operating-method pin.
OVERRIDE_REVIEW_REV = "b5846cbf093b6f22f58c50ebe1a6013ea4fb117a"
# The producer revision at which its evidence records became read-only (the retirement marker).
CIAT_RETIRED = "4d53620f7a9f0f17a42a007fa0a653e5ed55c519"
CIAT_RETIRED_URL = f"https://github.com/CIAT/nbs_ruralscan/blob/{CIAT_RETIRED}/"
REPO_URLS = {
    "method:": METHOD_URL,
    "evidence:": EVIDENCE_URL,
    "override-review:": f"https://github.com/RuralScan/evidence/blob/{OVERRIDE_REVIEW_REV}/",
    "runtime:": RUNTIME_URL,
    "retired:": CIAT_RETIRED_URL,
}
# The visual methodology is published from the producer repository's documentation site.
VISUAL_URL = "https://ciat.github.io/nbs_ruralscan/redesign/"

# The live evidence dashboard. Everything about it is read from one published site revision,
# so its label, its producer revisions and the list of drafts are never retyped here.
SITE_URL = "https://ruralscan.github.io/method/"
SITE_REV = "1ca12f6e8462dbe4c17d35190fd8f4988edbf8c2"
# The address under the site root where this reference is published. Its name and menu group are read
# from the site's edition catalogue, where it is listed by this address; its number and date are its own.
REFERENCE_HREF = "reference/index.html"
# False while the reference is published at an address that nothing links to. Every page then asks
# search engines not to index it. Set to True in the same change that lists it on the site.
LISTED = True
ROBOTS = "" if LISTED else '<meta name="robots" content="noindex">\n'
# House style: the live evidence dashboard's fonts, mark and dark default. See STYLE.md.
FONTS = (
    "https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700"
    "&family=Outfit:wght@400;500;600;700;800&display=swap"
)
THEME_SCRIPT = (
    "try{var t=localStorage.getItem('reference-theme');"
    "if(t==='light'||t==='dark')document.documentElement.setAttribute('data-theme',t)}catch(e){}"
)
PROJECT_LOGO = "assets/nbs-rural-scan-tagline.png"
PROJECT_LOGO_ALT = "NBS Rural Scan — Scoping the potential of rural nature-based solutions in least developed countries"


def _site(path):
    try:
        return subprocess.check_output(
            ["git", "-C", str(METHOD), "show", f"{SITE_REV}:{path}"],
            text=True,
            stderr=subprocess.DEVNULL,
        )
    except (subprocess.CalledProcessError, OSError):
        raise SystemExit(
            f"Published site revision {SITE_REV[:8]} is not in {METHOD}. "
            "Run: git fetch origin gh-pages"
        ) from None


def _site_constant(name, script):
    found = re.search(rf'^\s*{name} = "([^"]+)"', script, re.MULTILINE)
    if not found:
        raise SystemExit(f"{name} is not defined in the published site build script")
    return found.group(1)


def _menu_label(label, day, version=None):
    """Menu text for one entry. A numbered entry leads with its number."""
    stamp = f"{date.fromisoformat(day):%d %b %Y}"
    return f"v{version} · {label} · {stamp}" if version else f"{label} · {stamp}"


_SITE_SCRIPT = _site("publish_editions.py")
LIVE_LABEL = _site_constant("legacy_title", _SITE_SCRIPT)
LIVE_SNAPSHOT = _site_constant(
    "LIVE_PIN", _SITE_SCRIPT
)  # analytical snapshot of the live dashboard
LIVE_REVIEWS = _site_constant(
    "QUEUE_PIN", _SITE_SCRIPT
)  # archived finding reviews, review batches and notes built into the live queue
# The live dashboard takes the provisional status of hazard ratings from a third revision.
LIVE_RATING_STATUS = _site_constant("LIVE_REVIEW_PIN", _SITE_SCRIPT)
# The version menu is built from the site's edition catalogue, in the groups the live dashboard uses.
_CATALOGUE = json.loads(_site("editions.json"))
LIVE_GROUP = "Live"
DRAFTS_GROUP = "Earlier drafts"
# Earlier drafts: the catalogue records that carry an edition identifier, newest first.
SITE_DRAFTS = [
    (
        f"{SITE_URL}editions/{e['edition']}/index.html",
        _menu_label(e["label"], e["date"], e.get("version")),
    )
    for e in reversed(_CATALOGUE)
    if "edition" in e
]
_LISTED_AS = [e for e in _CATALOGUE if e.get("href") == REFERENCE_HREF]
if len(_LISTED_AS) != 1:
    raise SystemExit(
        f"The edition catalogue at site revision {SITE_REV[:8]} lists this reference {len(_LISTED_AS)} times; "
        "it must list it once."
    )
REFERENCE_GROUP = _LISTED_AS[0]["group"]
REFERENCE_URL = SITE_URL + _LISTED_AS[0]["href"]
REFERENCE_NAME = _LISTED_AS[0]["label"]
REFERENCE_LABEL = (
    f"{REFERENCE_NAME} v{VERSION} · {date.fromisoformat(VERSION_DATE):%d %b %Y}"
)
REVIEW_QUEUES = [
    ("T3", "review-t3", "Hazard findings"),
    ("T4", "review-t4", "Suitability findings"),
    ("T6", "review-t6", "Scorecard findings"),
]


def live(fragment="overview"):
    return f"{SITE_URL}dashboard.html#{fragment}"


# The published data package for this edition: ten tables with field definitions, keys and
# checksums. Its address and edition come from the site; its digest is the one the edition's
# catalogue lists. `build/fetch_package.py` downloads it once; the build reads the copy offline
# and checks every digest again.
PACKAGE_EDITION = _site_constant("LIVE_REVIEW_EDITION", _SITE_SCRIPT)
EDITION_URL = f"{SITE_URL}editions/{PACKAGE_EDITION}/"
PACKAGE_BASE = EDITION_URL + "evidence-tables/"
PACKAGE_URL = PACKAGE_BASE + "datapackage.json"
EDITION_CATALOG_URL = EDITION_URL + "catalog.json"
CATALOG_URL = SITE_URL + "catalog.json"
PACKAGE_SHA256 = "6470c8759c782bd9a9bf17dce2acc8b6654a39a3d907818e1a9f1ea1b07d4ec0"
PACKAGE_DIR = Path(
    os.environ.get("RURALSCAN_PACKAGE", ROOT / ".cache" / "package" / PACKAGE_EDITION)
)
# Direct file addresses at the pinned revisions, for downloads and scripts.
CIAT_RAW = f"https://raw.githubusercontent.com/CIAT/nbs_ruralscan/{PRODUCER}/"
EVIDENCE_RAW = f"https://raw.githubusercontent.com/RuralScan/evidence/{EVIDENCE_REV}/"
# The live review records: the evidence repository's current main branch.
EVIDENCE_LIVE = "https://github.com/RuralScan/evidence/blob/main/"
FILES = {}  # extra files written beside the pages: relative path -> text
ASSETS = {}  # binary files written beside the pages: relative path -> bytes
ASSETS[PROJECT_LOGO] = (ROOT / PROJECT_LOGO).read_bytes()
for capture in sorted((ROOT / "assets/visual-method").glob("*.jpg")):
    ASSETS["assets/visual-method/" + capture.name] = capture.read_bytes()
FILES["assets/visual-method/sources.json"] = (ROOT / "assets/visual-method/sources.json").read_text()
FILES["assets/nbs-rural-scan-tagline.source.txt"] = (ROOT / "assets/nbs-rural-scan-tagline.source.txt").read_text()

# The top bar is shared with the visual methodology: version menu, theme switch, review tool, change
# history, programme logo and help link. The review tool and the logo are read from the visual
# methodology at this revision and adapted by the substitutions below, so the two cannot drift apart.
VISUAL_REV = CIAT_RETIRED
PROGRAMME_URL = "https://www.worldbank.org/en/programs/nbs-invest"
LOGO = "assets/nbs-invest-logo.jpg"
ALLIANCE_LOGO = "assets/alliance-logo.png"
ALLIANCE_URL = "https://alliancebioversityciat.org/"
REVIEW_TARGETS = (
    ".pcard, .msteps li, .mrules li, table, figure, .card, .callout, dl.facts, pre, "
    ".chapter h2, .chapter h3, .chapter p, .chapter li, main > h2, main > p, main > ol > li, main > ul > li"
)


def _visual(path):
    try:
        return subprocess.check_output(
            ["git", "-C", str(CIAT), "show", f"{VISUAL_REV}:docs/redesign/{path}"],
            stderr=subprocess.DEVNULL,
        )
    except (subprocess.CalledProcessError, OSError):
        raise SystemExit(
            f"Visual methodology revision {VISUAL_REV[:8]} is not in {CIAT}."
        ) from None


def _review_tool():
    """The visual methodology's review tool, pointed at this reference. Every substitution must apply."""
    js = _visual("review-mode.js").decode()

    def sub(pattern, replacement, flags=0):
        nonlocal js
        js, n = re.subn(pattern, lambda _: replacement, js, flags=flags)
        if not n:
            raise SystemExit(
                f"Review tool: nothing matched {pattern!r}. Re-read the visual methodology's file."
            )

    sub(
        r"\A/\*.*?\*/",
        "/* Review tool for the methodology reference. Generated at build time from the visual methodology's\n"
        f"   review-mode.js at revision {VISUAL_REV[:12]}, with storage keys, targets, page names and the issue\n"
        "   address changed. Do not edit this file: change the substitutions in build/core.py.\n"
        "   Notes stay in the viewer's browser until exported or sent as an issue. */",
        re.DOTALL,
    )
    sub(r"nbs_v2_review", "nbs_reference_review")
    sub(r"nbs-v2-review-", "nbs-reference-review-")
    sub(
        r"https://github\.com/CIAT/nbs_ruralscan/issues/new",
        "https://github.com/RuralScan/method/issues/new",
    )
    sub(r"<b>CIAT/nbs_ruralscan</b>", "<b>RuralScan/method</b>")
    sub(r"var TARGETS = '[^']*';", f"var TARGETS = '{REVIEW_TARGETS}';")
    sub(r"var NAMES = \{.*?\};", "var NAMES = {};", re.DOTALL)
    sub(
        r"function pageTitle\(p\) \{[^\n]*\}",
        "function pageTitle(p) { p = p || page; return p === page ? document.title.split(' · ')[0] : p.replace('.html', ''); }",
    )
    sub(r"across the v2 pages", "across the methodology")
    sub(r"across all v2 pages", "across all reference pages")
    sub(r"v2 review notes", "Methodology review notes")
    sub(r"v2 prototype", "methodology")
    sub(re.escape('<span>Review</span>'), '<span>Comment on this page</span>')
    sub(re.escape("on ? 'Review on' : 'Review'"), "on ? 'Finish commenting' : 'Comment on this page'")
    sub(re.escape('Review mode on —'), 'Commenting enabled —')
    css = _visual("review-mode.css").decode()
    css = re.sub(
        r"\A/\*.*?\*/",
        "/* Review tool styles, generated from the visual methodology's review-mode.css. Do not edit. */",
        css,
        count=1,
        flags=re.DOTALL,
    )
    return js, css


FILES["review-mode.js"], FILES["review-mode.css"] = _review_tool()

# The programme logo identifies the programme context. Its use on this site awaits confirmation from the
# programme. Set to False to remove it from every page; nothing else needs to change.
SHOW_PROGRAMME_LOGO = True


def _team():
    people = json.loads((ROOT / 'team.json').read_text())
    def cards(group):
        return '<div class="team-cards">' + ''.join(
            f'<article class="team-person"><img src="{escape(p["image"])}" alt="{escape(p["name"])}" width="80" height="80" loading="lazy">'
            f'<div><h4><a href="{escape(p["profile"])}">{escape(p["name"])}</a></h4><p>{escape(p["role"])}</p></div></article>'
            for p in people if p['group'] == group) + '</div>'
    return ('<h2 id="team">Project team and counterparts</h2><div class="tp-grid">'
            '<section class="card"><h3>Alliance of Bioversity International and CIAT</h3>'
            '<p class="basis">Climate Action Research Theme</p>' + cards('alliance') + '</section>'
            '<section class="card"><h3>World Bank / NBS Invest</h3>' + cards('bank') + '</section></div>'
            '<h3 id="advisory-team">Advisory team</h3><p>Alliance of Bioversity International and CIAT · '
            'Multifunctional Landscapes (MFL) research area</p>' + cards('advisory'))


def _contacts():
    """Contact, team and programme sections of the visual methodology's help page, at the pinned revision.

    The help page is the only page naming project staff. Contact/programme copy is pinned;
    verified profile links and portraits come from the local team manifest.
    """
    html = _visual("help.html").decode()
    parts = []
    for pattern in (
        r"(<h2>Contact us</h2>.*?)</section>",
        r'id="team">(.*?)</section>',
        r'id="programme">(.*?)</section>',
    ):
        found = re.search(pattern, html, re.DOTALL)
        if not found:
            raise SystemExit(
                f"Help page: nothing matched {pattern!r} in the visual methodology's help.html."
            )
        parts.append(found.group(1))
    parts[1] = _team()
    text = "".join(parts)
    for old, new in (
        ('class="tp-grid"', 'class="grid2 contacts"'),
        ('class="sub"', 'class="basis"'),
        ("<h2>Contact us</h2>", '<h2 id="contact">Contact us</h2>'),
        ("<h2>About NBS Invest</h2>", '<h2 id="programme">About NBS Invest</h2>'),
        ("This mock-up does not submit", "This page does not submit"),
        (' · <a href="history.html">Wireframe history and feedback</a>', ""),
        (
            "These pages remain an illustrative methodology mock-up, not an operational World Bank platform.",
            "This methodology is not an operational World Bank platform.",
        ),
    ):
        if old not in text:
            raise SystemExit(
                f"Help page: {old!r} is no longer in the visual methodology's help.html."
            )
        text = text.replace(old, new)
    return text


CONTACTS = _contacts()
for portrait in (ROOT / 'assets/team').glob('*.jpg'):
    ASSETS['assets/team/' + portrait.name] = portrait.read_bytes()
FILES['assets/team/sources.json'] = (ROOT / 'assets/team/sources.json').read_text()
PROGRAMME_MARK = (
    (
        f'<a class="partner-mark programme" href="{PROGRAMME_URL}" aria-label="NBS Invest programme at the World Bank">'
        f'<img src="{LOGO}" alt="NBS Invest: Accelerating Nature Based Solutions in Least Developed Countries" '
        'width="700" height="439"></a>'
    )
    if SHOW_PROGRAMME_LOGO
    else ""
)
ALLIANCE_MARK = (
    f'<a class="partner-mark alliance" href="{ALLIANCE_URL}" aria-label="Alliance of Bioversity International and CIAT">'
    f'<img src="{ALLIANCE_LOGO}" alt="Alliance Bioversity &amp; CIAT" width="1549" height="1126"></a>'
)
ASSETS[ALLIANCE_LOGO] = (ROOT / ALLIANCE_LOGO).read_bytes()
FILES["assets/alliance-logo.source.txt"] = (ROOT / "assets/alliance-logo.source.txt").read_text()
ASSETS[LOGO] = _visual("assets/nbs-invest-logo.jpg")
FILES["assets/nbs-invest-logo.source.txt"] = _visual(
    "assets/nbs-invest-logo.source.txt"
).decode()


TABLE_FILES = {
    "T4": "T4_suitability_mappings.json",
    "T3": "T3_nbs_hazard_farming.json",
    "T6": "T6_nbs_scorecard.json",
    "T6E": "T6E_economic_profile.json",
}
# One display name per table, used everywhere.
TABLE_NAMES = {
    "T0": "Practice registry",
    "T1": "Data registry",
    "T2": "Climate-risk variables",
    "T3": "Hazard responses",
    "T4": "Suitability mappings",
    "T5": "Opportunity-space variables",
    "T6": "Scorecard effects",
    "T6E": "Indicative economic profiles",
    "T7": "Geographic context",
    "SRC": "Source register",
    "EV": "Evidence register",
    "VONT": "Variable ontology",
    "FAM": "Suitability-family registry",
    "BIND": "Dataset bindings",
    "SRCH": "Search register",
    "XW": "Outcome crosswalk",
    "BANDS": "Magnitude bands",
    "TOOL": "Tool registry",
    "T4_RUN": "Suitability run policy",
}
ROW_TABLES = ("T4", "T3", "T6", "T6E")


# ---------------------------------------------------------------- pinned reads


@cache
def pinned(path):
    return subprocess.check_output(
        ["git", "-C", str(CIAT), "show", f"{PRODUCER}:{path}"]
    )


def pinned_exists(path):
    return (
        subprocess.run(
            ["git", "-C", str(CIAT), "cat-file", "-e", f"{PRODUCER}:{path}"],
            capture_output=True,
            check=False,
        ).returncode
        == 0
    )


@cache
def pinned_json(path):
    return json.loads(pinned(path))


@cache
def pinned_csv(path):
    return list(csv.DictReader(io.StringIO(pinned(path).decode("utf-8"), newline="")))


def pinned_list(directory):
    out = subprocess.check_output(
        ["git", "-C", str(CIAT), "ls-tree", "-r", "--name-only", PRODUCER, directory],
        text=True,
    )
    return out.split("\n")[:-1]


# ---------------------------------------------------------------- text hygiene

# Fields that record who did something. The public reference shows what was decided, not who.
BLOCKED_KEYS = re.compile(
    r"(^|_)(reviewer|reviewed_by|reviewed_date|review_date|ratified_by|ratified_date|"
    r"searched_by|raised_by|extractor|library_path|extraction_run_id|mapping_reviewer|"
    r"mapping_review_date)$"
)


def _people():
    """Names to remove from recorded free text, kept in a local file that is not committed.

    One name per line; `name => replacement` overrides the default replacement.
    """
    path = Path(
        os.environ.get("RURALSCAN_PEOPLE", Path(__file__).with_name("people.local.txt"))
    )
    if not path.is_file() and os.environ.get("RURALSCAN_PEOPLE_OPTIONAL") == "1":
        # A check-only build (continuous integration without the names list). Its pages are not
        # scrubbed, so the build marks its output as not for publication.
        return None
    if not path.is_file():
        raise SystemExit(
            f"Missing {path.name}. Copy people.example.txt to people.local.txt and list the personal "
            "names that appear in recorded review notes, so they can be removed from public pages."
        )
    table = {}
    for line in path.read_text().splitlines():
        line = line.strip()
        if line and not line.startswith("#"):
            name, _, swap = line.partition("=>")
            table[name.strip()] = swap.strip() or "a reviewer"
    return table


_SUPPLIED = _people()
PEOPLE_SUPPLIED = _SUPPLIED is not None
PEOPLE = _SUPPLIED or {}
_NAMES = (
    "|".join(re.escape(n) for n in sorted(PEOPLE, key=len, reverse=True)) or r"(?!x)x"
)
_RULING = re.compile(r"(?:" + _NAMES + r")(?:[,:]?\s*\d{4}-\d{2}-\d{2})")
_PERSON = re.compile(r"\b(?:" + _NAMES + r")\b")
_START = re.compile(r"(^|[.!?]\s+|\"\s*)a reviewer")


def scrub(text):
    """Remove personal attributions from recorded free text."""
    if not isinstance(text, str) or not text:
        return text
    text = _RULING.sub("project ruling", text)
    text = _PERSON.sub(lambda m: PEOPLE[m.group(0)], text)
    text = re.sub(r"/Claude\b|\bClaude(?:-[a-z0-9.-]+)?\b", "", text)
    return _START.sub(lambda m: m.group(1) + "A reviewer", text)


def esc(value):
    return escape(str(value), quote=True)


def text(value):
    return esc(scrub(value) if isinstance(value, str) else value)


def words(value):
    """Turn an identifier into readable words without changing its meaning."""
    if value is None or value == "":
        return "Not recorded"
    out = str(value).replace("__", " · ").replace("_", " ")
    return out[:1].upper() + out[1:]


def link(href, label, cls=None):
    c = f' class="{cls}"' if cls else ""
    return f'<a href="{esc(href)}"{c}>{label}</a>'


def code(value):
    return f"<code>{esc(value)}</code>"


def badge(table):
    key = (
        table
        if table in {"T0", "T1", "T2", "T3", "T4", "T5", "T6", "T6E", "T7"}
        else "register"
    )
    return f'<span class="tb" data-t="{key}">{esc(table)}</span>'


def slug(value):
    return re.sub(r"[^a-zA-Z0-9_.-]+", "-", str(value)).strip("-")


def table(headers, rows, caption=None, cls="", ident=None, numeric=()):
    """Accessible data table. `rows` are lists of already-escaped HTML cells."""
    cap = f"<caption>{caption}</caption>" if caption else ""
    head = "".join(f'<th scope="col">{h}</th>' for h in headers)
    body = []
    for row in rows:
        cells = "".join(
            f'<td class="num">{c}</td>' if i in numeric else f"<td>{c}</td>"
            for i, c in enumerate(row)
        )
        body.append(f"<tr>{cells}</tr>")
    label = re.sub(r"<[^>]+>", "", caption) if caption else "Data table"
    i = f' id="{ident}"' if ident else ""
    return (
        f'<div class="tablewrap" role="region" aria-label="{esc(label)}" tabindex="0">'
        f'<table class="{cls}"{i}>{cap}<thead><tr>{head}</tr></thead>'
        f"<tbody>{''.join(body)}</tbody></table></div>"
    )


def dl(pairs, cls="facts"):
    items = "".join(
        f"<div><dt>{k}</dt><dd>{v}</dd></div>" for k, v in pairs if v not in (None, "")
    )
    return f'<dl class="{cls}">{items}</dl>'


def render_value(value, depth=0):
    """Render any recorded JSON value. Personal-attribution keys are left out."""
    if value is None or value == "" or value == [] or value == {}:
        return '<span class="none">Not recorded</span>'
    if isinstance(value, bool):
        return "Yes" if value else "No"
    if isinstance(value, (int, float)):
        return esc(value)
    if isinstance(value, str):
        return text(value)
    if isinstance(value, list):
        if all(not isinstance(v, (dict, list)) for v in value):
            return ", ".join(render_value(v) for v in value)
        return (
            "<ol class='nested'>"
            + "".join(f"<li>{render_value(v, depth + 1)}</li>" for v in value)
            + "</ol>"
        )
    if isinstance(value, dict):
        pairs = [
            (esc(words(k)), render_value(v, depth + 1))
            for k, v in value.items()
            if not BLOCKED_KEYS.search(k)
        ]
        return dl(pairs, "nested")
    return esc(value)


# ---------------------------------------------------------------- page shell

NAV = [
    ("index.html", "Overview"),
    ("method.html", "Method"),
    ("evidence-methods.html", "Evidence methods"),
    ("data-model.html", "Data model"),
    ("practices.html", "Practices"),
    ("evidence-base.html", "Evidence base"),
    ("editions.html", "Editions and checks"),
    ("ch-system-setup.html", "System and setup"),
]
# One line per part. Shown as the tooltip on each tab and in the overview's list of parts.
NAV_TIP = {
    "index.html": "What the method is for, who it is for and how it works.",
    "method.html": "The analysis, step by step: questions, inputs, formulas, outputs and limits.",
    "evidence-methods.html": "How sources are found, read, checked and pooled into rules.",
    "data-model.html": "Every table and field the rules are written in.",
    "practices.html": "Practice definitions, sub-practices and review progress.",
    "evidence-base.html": "Browse findings, check detailed review coverage, and download data.",
    "editions.html": "About versions, change history, what is established, how to reproduce, glossary.",
    "ch-system-setup.html": "Repositories, setup, continuing evidence work and human controls on agents.",
}
SITE_NAME = "Rural NbS Scan methodology"
SIDE = {}  # section file -> [(href, label)], filled by the build before pages are written
PAGES = {}  # filename -> html, written at the end


def version_line(*more, dated=True):
    """The two numbers that identify what a reader is looking at. The identifiers behind them are on the Editions page.

    Each part is kept whole, so a narrow header breaks the line between parts and never inside one.
    `more` adds parts at the end. The header leaves the date to the version menu directly above it.
    """
    state = " (draft)" if VERSION_STATUS == "draft" else ""
    parts = [f'<a class="vno" href="editions.html#methodology">Methodology v{VERSION}</a>{state}']
    if dated:
        parts.append(versioning.short_date(VERSION_DATE))
    parts += [f'<a href="editions.html#evidence-base">Historical evidence v{EVIDENCE_BASE}</a>', *more]
    return " ".join(
        f'<span class="vpart">{part}{" ·" if i < len(parts) - 1 else ""}</span>'
        for i, part in enumerate(parts)
    )


# Read by the site when it publishes: the version menu and the home page take their label from here.
FILES["version.json"] = (
    json.dumps(
        {
            "name": REFERENCE_NAME,
            "version": VERSION,
            "date": VERSION_DATE,
            "status": VERSION_STATUS,
            "evidence_base": {"version": EVIDENCE_BASE, "date": EVIDENCE_BASE_DATE},
        },
        indent=1,
    )
    + "\n"
)


def version_bar(filename):
    """The site's version menu, in the live dashboard's three groups, with this reference selected."""
    match = re.match(r"row-(t3|t4|t6)-", filename)
    target = live(f"review-{match.group(1)}" if match else "overview")
    name = LIVE_LABEL + (
        "" if match or filename == "index.html" else " (opens overview)"
    )
    groups = [
        (LIVE_GROUP, [(target, name, False)]),
        (REFERENCE_GROUP, [(REFERENCE_URL, REFERENCE_LABEL, True)]),
        ("Methodology change history", [("editions.html#v" + v, "v" + v + " · " + versioning.short_date(day) + " · change notes", False) for v, day, _ in versioning.changelog()[0] if v != VERSION]),
        (DRAFTS_GROUP, [(url, label, False) for url, label in SITE_DRAFTS]),
    ]
    options = "".join(
        f'<optgroup label="{esc(group)}">'
        + "".join(
            f'<option value="{esc(url)}"{" selected" if chosen else ""}>{esc(label)}</option>'
            for url, label, chosen in items
        )
        + "</optgroup>"
        for group, items in groups
    )
    links = [
        f"<strong>{esc(group)}</strong> "
        + " · ".join(link(url, esc(label)) for url, label, _ in items)
        for group, items in groups
    ]
    return (
        '<div class="vbar edition-selector" role="region" aria-label="Versions"><div class="vb-in">'
        '<label for="dashboard-version">Version</label>'
        f'<select id="dashboard-version" aria-describedby="dashboard-version-note">{options}</select>'
        '<span id="dashboard-version-note"><b class="reviewing">Under review</b> Draft for approval</span>'
        '<button type="button" class="vb-theme is-dark" id="theme-toggle" aria-pressed="true" hidden>'
        '<svg viewBox="0 0 16 16" aria-hidden="true"><path class="ic-moon" d="M11.5 10.6A5 5 0 0 1 5.4 4.5a5 5 0 1 0 6.1 6.1z"/>'
        '<g class="ic-sun"><circle cx="8" cy="8" r="2.8"/><path d="M8 1.5v1.6M8 12.9v1.6M1.5 8h1.6M12.9 8h1.6M3.4 3.4l1.1 1.1'
        'M11.5 11.5l1.1 1.1M3.4 12.6l1.1-1.1M11.5 4.5l1.1-1.1"/></g></svg><span>Light theme</span></button>'
        f"<noscript>{' · '.join(links)}</noscript></div></div>"
    )


def number_sections(body, number):
    """Number a page's second-level headings from their order (1.1, 1.2 ...) and list them."""
    listed = []

    def numbered(m):
        n = f"{number}.{len(listed) + 1}"
        listed.append((m.group(1), f"{n} {re.sub(r'<[^>]+>', '', m.group(2))}"))
        return f'<h2 id="{m.group(1)}"><span class="secno">{n}</span> {m.group(2)}</h2>'

    return re.sub(r'<h2 id="([^"]+)">(.*?)</h2>', numbered, body), listed


def new_tab(html):
    """Links that leave the published site open in a new tab. Links inside it stay in the same tab."""

    def mark(m):
        tag = m.group(0)
        if m.group(1).startswith(SITE_URL) or " target=" in tag:
            return tag
        return f'{tag[:-1]} target="_blank" rel="noopener">'

    return re.sub(r'<a\b[^>]*\bhref="(https?://[^"]*)"[^>]*>', mark, html)


def page(
    filename, section, title, body, crumbs=(), lead=None, toc=None, numbered=False
):
    """Register one page. `section` is the nav file the page belongs to.

    `numbered` numbers the page's sections from the tab number and the section order, and lists them.
    """
    if 'data-live-coverage=' in body or 'id="coverage-browser"' in body:
        body = '<script src="live-coverage.js" defer></script>' + body
    nav = []
    for i, (href, label) in enumerate(NAV, 1):
        cur = ' aria-current="page"' if href == section else ""
        nav.append(
            f'<a href="{href}"{cur} title="{esc(NAV_TIP[href])}"><span class="n">{i}</span> {esc(label)}</a>'
        )
    sections = []
    if numbered:
        body, sections = number_sections(body, [h for h, _ in NAV].index(section) + 1)
    number = [h for h, _ in NAV].index(section) + 1
    caption_scope = str(number)
    for j, (href, _) in enumerate(SIDE.get(section, []), 1):
        if href == filename and filename != section:
            caption_scope = f"{number}.{j}"
            break
    doc_title = title if title == SITE_NAME else f"{title} · {SITE_NAME}"
    side = ""
    entries = SIDE.get(section, [])
    if entries:
        number = [h for h, _ in NAV].index(section) + 1
        items = []
        for j, (href, label) in enumerate(entries, 1):
            cur = ' aria-current="page"' if href == filename else ""
            items.append(
                f'<li><a href="{href}"{cur}><span class="n">{number}.{j}</span> {esc(label)}</a></li>'
            )
        if toc and section == "practices.html":
            items.append('<li class="local-toc"><strong>On this page</strong><ul>' + ''.join(
                f'<li><a href="#{ident}">{esc(label)}</a></li>' for ident, label in toc
            ) + '</ul></li>')
        side = (
            '<nav class="side" aria-label="Section contents"><details open>'
            f"<summary>In this section</summary><ol>{''.join(items)}</ol></details></nav>"
        )
    elif sections:
        # A page with numbered sections and no chapters lists its sections in the same side bar.
        items = []
        for ident, label in sections:
            n, _, name = label.partition(" ")
            items.append(
                f'<li><a href="#{ident}"><span class="n">{n}</span> {esc(name)}</a></li>'
            )
        side = (
            '<nav class="side" aria-label="On this page"><details open>'
            f"<summary>On this page</summary><ol>{''.join(items)}</ol></details></nav>"
        )
    trail = ""
    if crumbs:
        parts = [
            link(h, esc(lab)) if h else f"<span>{esc(lab)}</span>" for h, lab in crumbs
        ]
        trail = f'<nav class="crumbs" aria-label="Breadcrumb">{" › ".join(parts)}</nav>'
    onpage = ""
    if toc:
        onpage = (
            '<nav class="onpage" aria-label="On this page"><h2>On this page</h2><ul>'
            + "".join(f'<li><a href="#{i}">{esc(t)}</a></li>' for i, t in toc)
            + "</ul></nav>"
        )
    intro = f'<p class="lead">{lead}</p>' if lead else ""
    html = f"""<!doctype html>
<html lang="en" data-theme="dark"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
{ROBOTS}<title>{esc(doc_title)}</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="{FONTS}" rel="stylesheet">
<link rel="stylesheet" href="review-mode.css">
<link rel="stylesheet" href="site.css?v={VERSION}">
<script>{THEME_SCRIPT}</script></head>
<body>
<a class="skip" href="#main">Skip to content</a>
{version_bar(filename)}
<header class="mast"><div class="wrap">
<a class="brand project-brand" href="index.html"><img src="{PROJECT_LOGO}" alt="{PROJECT_LOGO_ALT}" width="2172" height="724"></a>
<span class="ed">{version_line(dated=False)}</span>
<a class="help-entry" href="help.html">Help / Contact / Team</a>
<a class="review-entry" href="{live("review-queue")}">Review queue</a>
</div>
<nav class="tabs" aria-label="Sections"><div class="wrap">{"".join(nav)}</div></nav></header>
<div class="wrap layout{" with-side" if side else ""}">
{side}
<main id="main" data-caption-scope="{caption_scope}">{trail}<h1>{esc(title)}</h1>{intro}{onpage}
{body}
</main></div>
<footer><div class="wrap footer-layout">
<div class="footer-partners" role="group" aria-label="Programme and organisation">{PROGRAMME_MARK}{ALLIANCE_MARK}</div>
<p>{version_line()}. Scoping method: it flags where to look;
local feasibility assessment validates. <a href="editions.html">Editions and checks</a> ·
<a href="glossary.html">Glossary</a></p></div></footer>
<script src="site.js" defer></script>
<script src="review-mode.js" defer></script>
</body></html>
"""
    if filename in PAGES:
        raise ValueError(f"Duplicate page {filename}")
    PAGES[filename] = new_tab(html)


# ---------------------------------------------------------------- shared naming


def _cookbook_names():
    """Read practice, product and family display names from the method cookbook (single home)."""
    source = (METHOD / "cookbook/pages.py").read_text()
    start = source.index("PRACTICES = {")
    end = source.index("\ndef ", start)
    scope = {}

    def value(node):
        # Literal dictionaries, tuples and strings, plus names assigned earlier in the slice.
        if isinstance(node, ast.Constant):
            return node.value
        if isinstance(node, ast.Tuple):
            return tuple(value(e) for e in node.elts)
        if isinstance(node, ast.Dict):
            return {
                value(k): value(v) for k, v in zip(node.keys, node.values, strict=True)
            }
        if isinstance(node, ast.Name) and node.id in scope:
            return scope[node.id]
        raise ValueError(
            f"Unexpected expression in cookbook names: {ast.dump(node)[:80]}"
        )

    for node in ast.parse(source[start:end]).body:
        if isinstance(node, ast.Assign) and isinstance(node.targets[0], ast.Name):
            scope[node.targets[0].id] = value(node.value)
    return scope["PRACTICES"], scope["PRODUCTS"], scope["FAMILIES"]


PRACTICE_TEXT, PRODUCTS, FAMILY_TEXT = _cookbook_names()


def practice_name(nbs_id):
    row = pinned_json(f"schema/recipes/{nbs_id}/T0_nbs_registry.json")[0]
    return row["nbs_name"]


def family_name(family_id):
    if family_id in FAMILY_TEXT:
        return FAMILY_TEXT[family_id][0]
    return words(family_id.split("__", 1)[-1]) if family_id else "Practice-wide"


def row_id(row):
    return row.get("mapping_id") or row["record_id"]


def row_file(table_id, row):
    return f"row-{table_id.lower()}-{slug(row_id(row))}.html"


def source_file(source_id):
    return f"source-{slug(source_id)}.html"
