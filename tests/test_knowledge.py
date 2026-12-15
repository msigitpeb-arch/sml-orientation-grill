"""Checks that the knowledge layer stays consistent after anyone edits it.

Usage: python tests/test_knowledge.py   (no pytest needed)
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CASE_BANK = (ROOT / "references" / "case-bank.md").read_text(encoding="utf-8")
BLOCKLIST = [
    line.strip()
    for line in (ROOT / "references" / "blocklist.txt").read_text(encoding="utf-8").splitlines()
    if line.strip() and not line.startswith("#")
]
PROFILES = {unit: ROOT / "knowledge" / unit / "profile.md" for unit in ("sinergis", "greenwise")}
HEADING = re.compile(r"^### ((GW|SN)-\d{2}) · (.+) · (sourced|needs-source)$")


def entries():
    """Yield (id, status, body) for every case-bank entry except the format example."""
    parts = re.split(r"(?m)^(?=### )", CASE_BANK)
    for part in parts:
        first = part.splitlines()[0] if part.startswith("### ") else ""
        if not first or first.startswith("### <UNIT>"):
            continue
        match = HEADING.match(first)
        yield first, match, part


def check(errors):
    seen = set()
    for first, match, body in entries():
        if not match:
            errors.append(f"bad heading format: '{first}' (expected '### GW-01 · title · sourced|needs-source')")
            continue
        entry_id, _, _, status = match.groups()
        if entry_id in seen:
            errors.append(f"duplicate id {entry_id}")
        seen.add(entry_id)
        if status == "sourced" and "- Source:" not in body:
            errors.append(f"{entry_id} is 'sourced' but has no '- Source:' line")
        if "- Good for:" not in body:
            errors.append(f"{entry_id} has no '- Good for:' line")
        if status == "needs-source" and entry_id.startswith("SN"):
            if entry_id not in PROFILES["sinergis"].read_text(encoding="utf-8"):
                errors.append(f"{entry_id} is needs-source but not listed in knowledge/sinergis/profile.md Gap table")
    if not seen:
        errors.append("case bank has no entries")

    for unit, path in PROFILES.items():
        if not path.exists():
            errors.append(f"missing {path.relative_to(ROOT)}")
            continue
        text = path.read_text(encoding="utf-8")
        for heading in ("## Fakta yang sudah bersumber", "## Dokumen yang sudah di-ingest"):
            if heading not in text:
                errors.append(f"{path.relative_to(ROOT)} lacks section '{heading}'")
        if not (ROOT / "knowledge" / unit / "inbox").is_dir():
            errors.append(f"missing knowledge/{unit}/inbox/")

    distilled = {"references/case-bank.md": CASE_BANK}
    distilled.update({str(p.relative_to(ROOT)): p.read_text(encoding="utf-8") for p in PROFILES.values()})
    for name, text in distilled.items():
        for term in BLOCKLIST:
            if re.search(rf"\b{re.escape(term)}\b", text, flags=re.IGNORECASE):
                errors.append(f"real name '{term}' in {name}; distilled knowledge must stay anonymous")


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    errors = []
    check(errors)
    for e in errors:
        print(f"FAIL  {e}")
    count = sum(1 for _ in entries())
    print(f"PASS  knowledge consistent ({count} case-bank entries)" if not errors else f"{len(errors)} problem(s)")
    sys.exit(1 if errors else 0)


if __name__ == "__main__":
    main()
