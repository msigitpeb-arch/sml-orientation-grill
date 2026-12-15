"""Proves check_module.py accepts the example and rejects each kind of drift.

Usage: python tests/test_checker.py   (no pytest needed)
"""
import copy
import json
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
EXAMPLE = json.loads((ROOT / "examples" / "arunika-greenwise.content.json").read_text(encoding="utf-8"))


def part(content, pid):
    return next(p for p in content["chapters"] + content["appendices"] if p["id"] == pid)


def issue_table(content):
    return next(b for b in part(content, "lampiran-b")["blocks"] if b["type"] == "issue_table")


def drop_issue(c):
    issue_table(c)["issues"].pop()


def wrong_severity(c):
    issue_table(c)["issues"][0]["severity"] = "Major"


def wrong_calc(c):
    next(b for b in part(c, "lampiran-b")["blocks"] if b["type"] == "calc")["correct"] = 10000


def real_name(c):
    part(c, "lampiran-a")["blocks"][1]["rows"][0][1] = "Rina, PT Modernland"


def changed_window(c):
    rows = part(c, "rundown")["blocks"][0]["rows"]
    rows[1][1] = "60–110′"


def renamed_chapter(c):
    part(c, "ringkasan")["title"] = "1. Executive Summary"


def missing_appendix(c):
    c["appendices"] = [a for a in c["appendices"] if a["id"] != "lampiran-c"]


def missing_basis(c):
    part(c, "lampiran-b")["blocks"][0]["text"] = "Kasus disusun dari pola proyek."


def missing_pmc_item(c):
    rows = part(c, "kompetensi")["blocks"][0]["rows"]
    rows[:] = [r for r in rows if r[0] != "Integrity"]


def swapped_order(c):
    ch = c["chapters"]
    ch[0], ch[1] = ch[1], ch[0]


MUTATIONS = [drop_issue, wrong_severity, wrong_calc, real_name, changed_window,
             renamed_chapter, missing_appendix, missing_basis, missing_pmc_item, swapped_order]


def run_check(content):
    with tempfile.NamedTemporaryFile("w", suffix=".json", delete=False, encoding="utf-8") as fh:
        json.dump(content, fh, ensure_ascii=False)
    result = subprocess.run([sys.executable, str(ROOT / "scripts" / "check_module.py"), fh.name],
                            capture_output=True, text=True, encoding="utf-8")
    Path(fh.name).unlink()
    return result.returncode, result.stdout


def main():
    failures = 0
    code, out = run_check(EXAMPLE)
    print(("ok   " if code == 0 else "FAIL ") + "example passes")
    failures += code != 0
    for mutate in MUTATIONS:
        content = copy.deepcopy(EXAMPLE)
        mutate(content)
        code, out = run_check(content)
        caught = code == 1
        print(("ok   " if caught else "FAIL ") + f"rejects {mutate.__name__}")
        failures += not caught
    print(f"{len(MUTATIONS) + 1 - failures}/{len(MUTATIONS) + 1} passed")
    sys.exit(1 if failures else 0)


if __name__ == "__main__":
    main()
