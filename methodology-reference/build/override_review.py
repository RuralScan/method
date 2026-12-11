"""Publish review inputs from the pinned evidence contract; never author rules."""

import hashlib
import importlib
import csv
import io
from collections import Counter
import json
from pathlib import Path
import subprocess
import sys
import re


def blob(repo, revision, path):
    return subprocess.check_output(["git", "-C", str(repo), "show", f"{revision}:{path}"])


def source_status(repo, revision, records):
    """Project committed source and finding records without changing candidate provenance."""
    source_path = "registers/schema/registers/SRC_source_register.csv"
    evidence_path = "registers/schema/registers/EV_evidence_register.csv"
    sources = list(csv.DictReader(io.StringIO(blob(repo, revision, source_path).decode())))
    evidence = list(csv.DictReader(io.StringIO(blob(repo, revision, evidence_path).decode())))
    result = {}
    for sid in sorted({ref["source_id"] for record in records for ref in record["evidence_refs"]}):
        found = [row for row in sources if row["source_id"] == sid]
        if len(found) > 1:
            raise ValueError(f"Duplicate source identifier: {sid}")
        units = [row for row in evidence if row["source_id"] == sid]
        result[sid] = {
            "registered": bool(found),
            "extraction_status": found[0]["extraction_status"] if found else None,
            "finding_count": len(units),
            "review_states": dict(Counter(row["review_state"] or "unrecorded" for row in units)),
            "source_url": f"https://github.com/RuralScan/evidence/blob/{revision}/{source_path}",
            "evidence_url": f"https://github.com/RuralScan/evidence/blob/{revision}/{evidence_path}",
        }
    return result


def payload(repo, revision):
    """Use the official validator and evaluator from an exact, verified checkout."""
    repo = Path(repo).resolve()
    head = subprocess.check_output(["git", "-C", str(repo), "rev-parse", "HEAD"], text=True).strip()
    if head != revision:
        raise ValueError("Override evidence checkout differs from the operating pin")
    paths = subprocess.check_output([
        "git", "-C", str(repo), "ls-tree", "-r", "--name-only", revision,
        "suitability/overrides", "workflows/t4_synthesis", "workflows/synthesis/core.py",
    ], text=True).splitlines()
    for path in paths:
        if (repo / path).read_bytes() != blob(repo, revision, path):
            raise ValueError(f"Override input differs from pinned bytes: {path}")
    sys.path.insert(0, str(repo / "workflows"))
    try:
        candidates = importlib.import_module("t4_synthesis.override_candidates")
        profiles = importlib.import_module("t4_synthesis.profiles")
        for module in (candidates, profiles):
            if not Path(module.__file__).resolve().is_relative_to(repo):
                raise ValueError("Override evaluator loaded from another checkout")
        folder = repo / "suitability/overrides"
        manifest = candidates.generate(folder, check=True)
        records = candidates.records(folder)
        summaries = []
        for record in records:
            curves = []

            def visit(node):
                if node["kind"] == "minimum":
                    for child in node["children"]:
                        visit(child)
                    return
                # Plot domain is display-only. It neither defines tails nor a screen.
                lo = 0 if node["kind"] == "log_logistic" else node["x20"] - (node["x80"] - node["x20"]) / 2
                hi = node["x80"] * 1.5
                xs = sorted({lo + (hi - lo) * i / 100 for i in range(101)} | {node["x20"], node["x80"]})
                curves.append(dict(node, points=[[x, profiles.smooth(node["kind"], node["x20"], node["x80"], x)] for x in xs]))

            if record["profile"]["type"] == "composite_scoping":
                visit(record["profile"]["score"])
            name = record["id"] + ".json"
            summaries.append({"candidate": record, "curves": curves,
                              "sha256": hashlib.sha256((folder / "candidates" / name).read_bytes()).hexdigest()})
        examples = []
        for name in ("fmnr-dan-saga", "mangrove-partial-unit"):
            sample = json.loads((folder / "examples" / (name + ".json")).read_bytes())
            matching = [r for r in records if any(s["family_id"] == sample["context"]["family_id"] for s in r["profile"]["scope"])]
            if len(matching) != 1:
                raise ValueError("Example does not identify one pending candidate")
            examples.append({"id": name, "candidate_id": matching[0]["id"], "inputs": sample,
                             "result": profiles.evaluate_candidate(matching[0], sample["values"], sample["context"])})
        return {"format": "ruralscan.override-review.v2", "revision": revision,
                "contract_sha256": hashlib.sha256((repo / "workflows/t4_synthesis/contract.json").read_bytes()).hexdigest(),
                "source_csv": f"https://github.com/RuralScan/evidence/blob/{revision}/suitability/overrides/overrides.csv",
                "summary_url": f"https://github.com/RuralScan/evidence/blob/{revision}/suitability/overrides/README.md",
                "manifest": manifest, "records": summaries, "examples": examples,
                "source_status": source_status(repo, revision, records),
                "scientific_acceptance": "pending", "runtime_integration": "not_established_by_candidate", "activate": False}
    finally:
        sys.path.pop(0)


def build():
    import core
    import forest_review

    model = payload(core.EVIDENCE, core.EVIDENCE_OPERATING)
    model['review_worksheets'] = forest_review.payload()
    core.FILES["data/t4-overrides.json"] = json.dumps(model, indent=2, ensure_ascii=False, allow_nan=False) + "\n"
    for name in ("override-review.js", "override-review.css"):
        core.FILES[name] = Path(__file__).with_name(name).read_text()
    mount = ('<link rel="stylesheet" href="override-review.css?v=2">'
             '<div class="override-review" data-override-review data-source="data/t4-overrides.json?v=2">'
             '<p role="status">Loading pinned pending rule proposals…</p></div>'
             '<script src="override-review.js?v=2" defer></script>')
    target = "ch-t4-overrides.html"
    placeholder = '<h2 id="pending-rule-catalogue">Pending rule catalogue</h2>'
    if core.PAGES[target].count(placeholder) != 1:
        raise ValueError("Pending override chapter must have one catalogue mount")
    core.PAGES[target] = core.PAGES[target].replace(placeholder, placeholder + mount)
    # Discoverability follows actual scope, including a candidate naming several practices.
    # Keep the existing chapter as the methods home; do not create a competing catalogue.
    practices = sorted({scope["nbs_id"] for item in model["records"] for scope in item["candidate"]["profile"]["scope"]} | {'forest_restoration'})
    for target in [f"practice-{practice}.html" for practice in practices] + ["ch-m1-suitability.html", "ch-suitability-synthesis.html", "ch-t4-overrides.html"]:
        note = ('<aside class="callout" aria-label="Proposed suitability rules"><p><strong>Proposed suitability rule overrides.</strong> '
                + core.link(core.live("overrides") + ("/forest_restoration" if target == "practice-forest_restoration.html" else ""), "Open rules, evidence and approval status in the dashboard")
                + '. Relationships remain pending and inactive. '
                + (core.link("ch-t4-overrides.html", "Read the override method") + '.' if target != "ch-t4-overrides.html" else '')
                + '</p></aside>')
        core.PAGES[target], count = re.subn(r'(<h1\b[^>]*>.*?</h1>)', lambda m: m[1] + note, core.PAGES[target], count=1, flags=re.S)
        if count != 1:
            raise ValueError(f"Missing page heading for override navigation: {target}")
    return model
