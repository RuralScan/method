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
        raise ValueError("Override evidence checkout differs from the review pin")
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
        catalogues = [{"url": f"https://github.com/RuralScan/evidence/blob/{revision}/{path.relative_to(repo).as_posix()}",
                       "sha256": hashlib.sha256(path.read_bytes()).hexdigest()}
                      for path in candidates.catalogue_paths(folder)]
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
        for name in ("fmnr-dan-saga", "mangrove-partial-unit", "forest-native-dry-woodland"):
            sample = json.loads((folder / "examples" / (name + ".json")).read_bytes())
            matching = [r for r in records if any(s["family_id"] == sample["context"]["family_id"] for s in r["profile"]["scope"])]
            if len(matching) != 1:
                raise ValueError("Example does not identify one pending candidate")
            examples.append({"id": name, "candidate_id": matching[0]["id"], "inputs": sample,
                             "result": profiles.evaluate_candidate(matching[0], sample["values"], sample["context"])})
        forest_id = "forest_restoration__native_forest_woodland__climate_fallback_v1"
        forest_folder = folder / "reviews/forest-moisture-2026-12-11"
        choices = []
        for choice in csv.DictReader(io.StringIO((forest_folder / 'review-choices.csv').read_text())):
            node = dict(kind='log_logistic', input='ai', x20=float(choice['x20']), x80=float(choice['x80']))
            xs = sorted({i/1000 for i in range(501)} | {node['x20'],node['x80']})
            choices.append(dict(choice, **node, points=[[x,profiles.smooth(node['kind'],node['x20'],node['x80'],x)] for x in xs]))
        return {"format": "ruralscan.override-review.v2", "revision": revision,
                "contract_sha256": hashlib.sha256((repo / "workflows/t4_synthesis/contract.json").read_bytes()).hexdigest(),
                "source_csv": f"https://github.com/RuralScan/evidence/blob/{revision}/suitability/overrides/overrides.csv",
                "summary_url": f"https://github.com/RuralScan/evidence/blob/{revision}/suitability/overrides/README.md",
                "catalogues": catalogues, "manifest": manifest, "records": summaries, "examples": examples,
                "forest_review": {"candidate_id": forest_id,
                                  "base_url": f"https://github.com/RuralScan/evidence/blob/{revision}/suitability/overrides/reviews/forest-moisture-2026-12-11/",
                                  "choices": choices,
                                  "choices_sha256": hashlib.sha256((forest_folder/'review-choices.csv').read_bytes()).hexdigest()},
                "registration_review": {"url": "https://github.com/RuralScan/evidence/pull/189",
                                        "audit_url": "https://github.com/RuralScan/evidence/blob/3e6faa211b6fa696054ed9cd55dae7f8f6e4937d/suitability/overrides/reviews/forest-source-admission-2026-12-11/README.md",
                                        "source_ids": ["fr_bastin_dryland_forest_2017", "fr_mesasierra_dryforest_restoration_2024"],
                                        "prepared_status": "Source-registration PR #189 prepared; verified PDFs acquired; claim review pending. Not merged at preparation."},
                "source_status": source_status(repo, revision, records),
                "scientific_acceptance": "pending", "runtime_integration": "not_established_by_candidate", "activate": False}
    finally:
        sys.path.pop(0)


def build():
    import core
    import forest_review

    model = payload(core.OVERRIDE_EVIDENCE, core.OVERRIDE_REVIEW_REV)
    model['review_worksheets'] = forest_review.payload()
    # Preserve original review bytes. Presentation history does not retire or accept science.
    model['historical_worksheet_ids'] = [r['id'] for r in model['review_worksheets']['records']
                                       if r['review_kind'] in ('cold_component','moisture_component')]
    core.FILES["data/t4-overrides.json"] = json.dumps(model, indent=2, ensure_ascii=False, allow_nan=False) + "\n"
    for name in ("override-review.js", "override-review.css"):
        core.FILES[name] = Path(__file__).with_name(name).read_text()
    mount = ('<link rel="stylesheet" href="override-review.css?v=3">'
             '<div class="override-review" data-override-review data-source="data/t4-overrides.json?v=3">'
             '<p role="status">Loading original candidate records…</p></div>'
             '<script src="override-review.js?v=4" defer></script>')
    target = "ch-t4-overrides.html"
    placeholder = '<h2 id="original-candidate-catalogue">Original candidate catalogue</h2>'
    if core.PAGES[target].count(placeholder) != 1:
        raise ValueError("Pending override chapter must have one catalogue mount")
    core.PAGES[target] = core.PAGES[target].replace(placeholder, '<span id="pending-rule-catalogue"></span>' + placeholder + mount)
    # Discoverability follows actual scope, including a candidate naming several practices.
    # Keep the existing chapter as the methods home; do not create a competing catalogue.
    practices = sorted({scope["nbs_id"] for item in model["records"] for scope in item["candidate"]["profile"]["scope"]} | {'forest_restoration'})
    for target in [f"practice-{practice}.html" for practice in practices] + ["ch-m1-suitability.html", "ch-suitability-synthesis.html", "ch-t4-overrides.html"]:
        note = ('<aside class="callout" aria-label="Proposed suitability rules"><p><strong>Suitability rule decisions.</strong> '
                + core.link(core.live("overrides") + ("/forest_restoration" if target == "practice-forest_restoration.html" else ""), "Inspect the candidate records and evidence")
                + '. Pending labels describe the original submissions. See the December 2026 decisions for current scope and conditions. '
                + (core.link("ch-t4-overrides.html", "Read the method decisions") + '.' if target != "ch-t4-overrides.html" else '')
                + '</p></aside>')
        core.PAGES[target], count = re.subn(r'(<h1\b[^>]*>.*?</h1>)', lambda m: m[1] + note, core.PAGES[target], count=1, flags=re.S)
        if count != 1:
            raise ValueError(f"Missing page heading for override navigation: {target}")
    return model
