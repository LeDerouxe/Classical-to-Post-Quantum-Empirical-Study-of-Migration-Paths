#!/usr/bin/env python3
"""Check that the English supplement remains optional and internally complete."""
from __future__ import annotations

from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
SUPPLEMENT = ROOT / "manuscript" / "supplementary-en.md"
DOCX = ROOT / "submission" / "jisa" / "jisa-supplementary-material-en.docx"


def main() -> None:
    text = SUPPLEMENT.read_text(encoding="utf-8")
    normalized = " ".join(text.split())
    required = (
        "# Supplementary Material",
        "## S1 Scope and use",
        "## S2 Evaluated configuration matrix",
        "## S3 Campaign inventory and inclusion rules",
        "## S4 Artifact map and reproduction entry points",
        "## S5 Supplementary figures",
        "## S6 Material intentionally excluded",
        "figure-s1-primary-batches.svg",
        "figure-s2-compatibility-matrix.svg",
        "without repeating its interpretation",
    )
    missing = [item for item in required if item not in normalized and item not in text]
    if text.count("![("):
        raise SystemExit("unexpected malformed figure markup")
    if text.count("![") != 2:
        missing.append("exactly two supplementary figures")
    if not DOCX.exists() or DOCX.stat().st_size < 100_000:
        missing.append("generated supplementary Word file")
    print("Supplementary-material audit: " + ("PASS" if not missing else "FAIL"))
    for item in missing:
        print("ERROR: missing " + item)
    if missing:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
