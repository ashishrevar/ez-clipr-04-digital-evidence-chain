#!/usr/bin/env python3
"""Generate and verify SHA-256 chain-of-custody manifests for digital evidence (BSA Sec 63 / IEA 65B practice)."""
import argparse
import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as fh:
        for chunk in iter(lambda: fh.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def build_manifest(evidence_dir: Path, custodian: str) -> dict:
    items = []
    for p in sorted(evidence_dir.rglob("*")):
        if p.is_file():
            items.append({"file": p.relative_to(evidence_dir).as_posix(), "size": p.stat().st_size, "sha256": sha256_file(p)})
    return {
        "custodian": custodian,
        "acquired_utc": datetime.now(timezone.utc).isoformat(),
        "items": items,
    }


def verify_manifest(evidence_dir: Path, manifest: dict) -> list[str]:
    mismatches = []
    for item in manifest["items"]:
        target = evidence_dir / item["file"]
        if not target.exists():
            mismatches.append(f"MISSING: {item['file']}")
        elif sha256_file(target) != item["sha256"]:
            mismatches.append(f"MODIFIED: {item['file']}")
    return mismatches


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Digital Evidence Chain-of-Custody Lab")
    parser.add_argument("--dir", default="samples/evidence")
    parser.add_argument("--custodian", default="Student Analyst")
    args = parser.parse_args()
    m = build_manifest(Path(args.dir), args.custodian)
    print(json.dumps(m, indent=2))
    print("Verification mismatches:", verify_manifest(Path(args.dir), m))
