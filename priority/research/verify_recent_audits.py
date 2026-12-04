"""Offline integrity and scientific checks for the December 2026 audit bundle."""
import hashlib
import json
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parent
AUDITS = {
    "ipc-geometry-audit-20261202": "verify_audit.py",
    "poverty-haiti-audit-20261202": "verify_audit.py",
    "humeris-audit-20261203": None,
    "soil-carbon-calibration-20261203": "verify.py",
    "woody-carbon-classification-20261204": None,
    "woody-carbon-calibration-20261204": "verify.py",
}


def main():
    for name, verifier in AUDITS.items():
        directory = ROOT / name
        manifest = json.loads((directory / "manifest.json").read_text())
        for filename, expected in manifest.items():
            path = directory / filename
            if not path.resolve().is_relative_to(directory.resolve()):
                raise ValueError(f"Out-of-audit manifest path: {name}/{filename}")
            if hashlib.sha256(path.read_bytes()).hexdigest() != expected:
                raise ValueError(f"Hash mismatch: {name}/{filename}")
        for script in directory.rglob("*.py"):
            compile(script.read_text(), str(script), "exec")
        if verifier:
            subprocess.run([sys.executable, str(directory / verifier)], check=True)
        print(f"PASS: {name}: {len(manifest)} pinned files", flush=True)
    print("PASS: recent audit bundle; integrity and offline diagnostics, not runtime acceptance")


if __name__ == "__main__":
    main()
