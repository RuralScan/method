"""Current evidence views for section 6, plus explicitly archived downloads."""

import csv
import io
import json
from pathlib import Path
from urllib.parse import urlencode

import review_coverage as coverage
from core import FILES, PRACTICE_IDS, esc, link, page, practice_name, table


def finding_link(label, node="", lane="all", state="retained", relation="included"):
    query = urlencode(
        {"node": node, "lane": lane, "state": state, "relation": relation}
    )
    return link("evidence-findings.html?" + query, label)


def pin_note():
    return ('<p class="basis live-evidence-status" role="status">Loading the live evidence base…</p>'
            '<noscript><p>JavaScript is needed for current counts. '
            '<a href="https://ruralscan.github.io/method/dashboard.html#review-queue">Open the evidence review queue</a>.</p></noscript>')


def live_table(kind, caption, practice=""):
    return (f'<div class="tablewrap" data-live-coverage="{kind}" data-practice="{esc(practice)}" '
            f'data-node="{esc("practice:" + practice if practice else "")}" data-caption="{esc(caption)}">'
            f'<table><caption>{esc(caption)}</caption><tbody><tr><td>Loading current evidence…</td></tr></tbody></table></div>')


def headline(practice=""):
    node = "practice:" + practice if practice else ""
    return ('<section class="review-coverage"><h2 id="review-coverage">Evidence collected and reviewed</h2>'
            + pin_note() + f'<div data-live-coverage="headline" data-node="{esc(node)}">Loading current counts…</div>'
            '<p>Kept and rejected are distinct outcomes. Holds remain unresolved. Pending is not proof that nobody '
            'has inspected a finding. Automated/AI checks, individual human reviews and official decisions are '
            'different steps; these totals describe official finding status, not total review effort.</p></section>')


def lane_table(practice=""):
    return live_table('lanes', 'Finding coverage by review lane', practice) + (
        '<p class="basis">T3 and T6 are overlapping cited subsets, not additional findings. '
        'All collected effects includes uncited findings. Operational feasibility is M2b; asset-hazard findings are in effects.</p>')


def practice_table():
    return live_table('practices', 'Evidence review coverage across practices')


def scope_table(practice):
    return ('<details><summary>Evidence by family and broader group</summary>'
            '<p>Each finding counts once within a scope. Broader context and earlier-scope pointers remain separate.</p>'
            + live_table('scopes', 'Evidence scopes and contextual support', practice) + '</details>')


def family_suitability(family):
    model = coverage.load()
    key = 'legacy_family:' + family
    if key not in model.nodes:
        key = 'family:' + family
    if key not in model.nodes:
        return ''
    return '<p class="basis">' + finding_link('Browse current suitability evidence for this recorded scope', key, 'T4') + '.</p>'


def build():
    model = coverage.load()
    summary = model.summary()
    FILES["data/review-coverage.json"] = (
        json.dumps(summary, ensure_ascii=False, indent=1) + "\n"
    )
    FILES["data/review-findings.json"] = (
        json.dumps(model.export(), ensure_ascii=False, separators=(",", ":")) + "\n"
    )
    out = io.StringIO()
    writer = csv.DictWriter(out, fieldnames=list(summary["rows"][0]))
    writer.writeheader()
    writer.writerows(summary["rows"])
    FILES["data/review-coverage.csv"] = out.getvalue()
    FILES["live-coverage.js"] = Path(__file__).with_name("live-coverage.js").read_text()
    FILES["review-coverage.js"] = (
        Path(__file__).with_name("review-coverage.js").read_text()
    )
    body = (
        headline()
        + '<h2 id="practice">Review progress by practice</h2>'
        + practice_table()
    )
    body += '<h2 id="findings">Coverage by review lane</h2>' + lane_table()
    body += (
        '<h2 id="definitions">What these counts mean</h2><dl>'
        + "".join(
            f"<dt>{esc(key.replace('_', ' '))}</dt><dd>{esc(value)}</dd>"
            for key, value in coverage.DEFINITIONS.items()
        )
        + '</dl><h2 id="downloads">Download evidence data</h2><p><a data-live-download="findings" aria-disabled="true">Current finding IDs, scopes and statuses JSON</a> · <a href="https://raw.githubusercontent.com/RuralScan/evidence/main/publication/review-queue.json">Current evidence base JSON</a></p><details><summary>Historical build snapshot downloads (25 November 2026)</summary><p>'
        + link("data/review-coverage.csv", "Counts CSV")
        + " · "
        + link("data/review-coverage.json", "Counts and definitions JSON")
        + " · "
        + link("data/review-findings.json", "Finding IDs, scopes and statuses JSON")
        + "</p></details>"
        '<h2 id="sources">Historical edition and sources</h2><p id="searches">'
        "Recipe rows, search records and source pages below retain their original edition pin. "
        "They are not newly accepted outputs from the review snapshot. "
        + link("edition-counts.html", "Historical edition counts and definitions")
        + " · "
        + link("evidence-base.html#download", "Historical edition downloads")
        + "</p>"
    )
    page(
        "evidence-counts.html",
        "evidence-base.html",
        "Evidence counts and review progress",
        body,
        lead="Reviewed versus total, with pending, held and broader evidence still accessible.",
    )
    for practice in PRACTICE_IDS:
        name = practice_name(practice)
        body = (
            '<p>' + link(f"practice-{practice}.html", "Practice definition and sub-practices") + ' · '
            + finding_link("Browse all retained findings →", "practice:" + practice) + '</p>'
            + headline(practice)
            + '<p>' + finding_link("Browse reviewed and kept findings", "practice:" + practice, state="reviewed_kept") + '</p>'
            + '<h2 id="lanes">Evidence by table and review lane</h2>' + lane_table(practice)
            + '<h2 id="scopes">Family and broader evidence</h2>' + scope_table(practice)
            + '<h2 id="records">Historical recipe records</h2><p>Compiled outputs are separate from collected findings. '
            'A practice can have pending evidence without a compiled mapping. '
            + link(f"practice-{practice}.html#historical-rows", "Inspect the earlier T4, T3, T6 and T6E records") + '.</p>'
        )
        page(f"evidence-practice-{practice}.html", "evidence-base.html", name + ": evidence",
             body, crumbs=[("evidence-base.html", "Evidence base"), ("", name)],
             lead="Review progress and findings, including pending, held and broader evidence.",
             toc=[("review-coverage", "Reviewed versus total"), ("lanes", "Tables and review lanes"),
                  ("scopes", "Family and broader evidence"), ("records", "Historical outputs")])

    options = lambda values: "".join(
        f'<option value="{esc(k)}">{esc(v)}</option>' for k, v in values.items()
    )
    body = (
        pin_note()
        + "<p>Browse the findings behind a count. Source counts use the same filters and cover all matching pages. "
        "Source records are not independent studies; independence has not been assessed in this view. "
        "Open a finding to inspect its source and review history in the live queue.</p>"
        '<div id="coverage-browser"><form id="coverage-filters" class="grid3">'
        '<label>Practice or evidence scope<select name="node"><option value="">All practices</option></select></label>'
        '<label>Evidence lane<select name="lane">'
        + options(coverage.LANES)
        + "</select></label>"
        '<label>Review status<select name="state">'
        + options(coverage.STATES)
        + "</select></label>"
        '<label>Relationship to scope<select name="relation">'
        + options(coverage.RELATIONS)
        + "</select></label>"
        '<label>Find a source, variable or evidence ID<input name="q" type="search" placeholder="Search findings"></label>'
        '<div><button type="reset">Reset filters</button></div></form>'
        '<p id="coverage-status" role="status" aria-live="polite">Loading current findings…</p>'
        '<p id="coverage-scope-note"></p><div id="coverage-results"><table><caption>Findings matching your filters</caption></table></div>'
        '<div class="coverage-pagination"><button id="coverage-prev" type="button">Previous</button> '
        '<span id="coverage-page"></span> <button id="coverage-next" type="button">Next</button></div></div>'
        "<noscript><p>Open the current evidence base JSON without JavaScript.</p></noscript>"
        "<p>"
        + link("https://raw.githubusercontent.com/RuralScan/evidence/main/publication/review-queue.json", "Download current evidence base")
        + "</p>"
        '<script src="review-coverage.js" defer></script>'
    )
    page(
        "evidence-findings.html",
        "evidence-base.html",
        "Collected evidence findings",
        body,
        lead="Pending and broader findings remain visible even where no recipe mapping has been accepted.",
    )
