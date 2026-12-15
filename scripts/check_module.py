"""Check a module-content JSON file against references/locked-spec.json.

Usage: python scripts/check_module.py <content.json>
Exit code 0 = all checks pass, 1 = at least one failure (each one is printed).
"""
import ast
import json
import operator
import re
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SPEC = json.loads((ROOT / "references" / "locked-spec.json").read_text(encoding="utf-8"))
BLOCKLIST = [
    line.strip()
    for line in (ROOT / "references" / "blocklist.txt").read_text(encoding="utf-8").splitlines()
    if line.strip() and not line.startswith("#")
]
OPS = {ast.Add: operator.add, ast.Sub: operator.sub, ast.Mult: operator.mul, ast.Div: operator.truediv}


def safe_eval(expr):
    def walk(node):
        if isinstance(node, ast.Expression):
            return walk(node.body)
        if isinstance(node, ast.Constant) and isinstance(node.value, (int, float)):
            return node.value
        if isinstance(node, ast.BinOp) and type(node.op) in OPS:
            return OPS[type(node.op)](walk(node.left), walk(node.right))
        raise ValueError(f"unsupported expression: {expr}")

    return walk(ast.parse(expr, mode="eval"))


def block_text(block):
    parts = [str(block.get(k, "")) for k in ("text", "label", "expr", "stated")]
    parts += [str(i) for i in block.get("items", [])]
    for row in block.get("rows", []) + ([block["header"]] if block.get("header") else []):
        parts += [str(c) for c in row]
    for issue in block.get("issues", []):
        parts += [str(v) for v in issue.values()]
    return " ".join(parts)


def part_text(part):
    return part["title"] + " " + " ".join(block_text(b) for b in part["blocks"])


def check_structure(content, errors):
    for group, key in (("chapters", "required_chapters"), ("appendices", "required_appendices")):
        present = {p["id"]: p["title"] for p in content.get(group, [])}
        for req in SPEC["module"][key]:
            if req["id"] not in present:
                errors.append(f"missing {group[:-1]} '{req['id']}' ({req['title']})")
            elif present[req["id"]] != req["title"]:
                errors.append(f"title of '{req['id']}' must be exactly '{req['title']}'")
    expected = [c["id"] for c in SPEC["module"]["required_chapters"]]
    actual = [p["id"] for p in content["chapters"] if p["id"] in expected]
    if actual != [i for i in expected if i in actual]:
        errors.append(f"chapters out of order: {actual}; expected order {expected}")


def check_cases(content, parts, errors):
    units = content["meta"].get("units", [])
    if not units:
        errors.append("meta.units is empty")
        return
    case_text = part_text(parts.get("struktur-kasus", {"title": "", "blocks": []}))
    for heading in SPEC["module"]["required_sim_headings"]:
        found = case_text.count(heading)
        if found < len(units):
            errors.append(f"'{heading}' appears {found}x in struktur-kasus, need {len(units)} (one per unit)")
    trainer = part_text(parts.get("lampiran-b", {"title": "", "blocks": []}))
    for unit in units:
        if not re.search(rf"Basis[^.\n]*{re.escape(unit)}|{re.escape(unit)}[^.\n]*Basis", trainer):
            errors.append(f"lampiran-b needs a 'Basis' statement for unit {unit}")


def check_issue_tables(content, errors):
    sim3 = SPEC["simulations"]["sim3"]
    blocks = [b for p in content["chapters"] + content.get("appendices", []) for b in p["blocks"]]
    tables = [b for b in blocks if b["type"] == "issue_table"]
    units = content["meta"].get("units", [])
    if len(tables) != len(units):
        errors.append(f"found {len(tables)} issue_table blocks, need {len(units)} (one per unit)")
    for t in tables:
        issues = t["issues"]
        if len(issues) != sim3["issue_count"]:
            errors.append(f"issue_table '{t.get('unit', '?')}' has {len(issues)} issues, need {sim3['issue_count']}")
        counts = Counter(i["severity"] for i in issues)
        if dict(counts) != sim3["severity_counts"]:
            errors.append(f"issue_table '{t.get('unit', '?')}' severities {dict(counts)} != {sim3['severity_counts']}")
    calcs = [b for b in blocks if b["type"] == "calc"]
    if len(calcs) < len(units):
        errors.append(f"need at least one calc block per unit (found {len(calcs)})")
    for c in calcs:
        value = safe_eval(c["expr"])
        if abs(value - float(c["correct"])) > 1e-6 * max(1, abs(value)):
            errors.append(f"calc '{c['label']}': {c['expr']} = {value}, but 'correct' says {c['correct']}")
        if str(c["stated"]) == str(c["correct"]):
            errors.append(f"calc '{c['label']}': stated value equals correct value, so no error is planted")


def check_locked_values(parts, errors):
    rundown = part_text(parts.get("rundown", {"title": "", "blocks": []}))
    for s in SPEC["sessions"]:
        if s["sim_window"] and s["sim_window"] not in rundown:
            errors.append(f"rundown must show {s['id']} simulation window '{s['sim_window']}'")
    kompetensi = part_text(parts.get("kompetensi", {"title": "", "blocks": []}))
    for item in SPEC["pmc"]["soft"] + SPEC["pmc"]["technical"]:
        if item not in kompetensi:
            errors.append(f"kompetensi chapter must list PMC item '{item}'")


def check_blocklist(content, errors):
    text = json.dumps(content, ensure_ascii=False)
    for term in BLOCKLIST:
        if re.search(rf"\b{re.escape(term)}\b", text, flags=re.IGNORECASE):
            errors.append(f"real name '{term}' found; replace with a fictitious one")


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    if len(sys.argv) != 2:
        sys.exit("Usage: python scripts/check_module.py <content.json>")
    content = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
    parts = {p["id"]: p for p in content["chapters"] + content.get("appendices", [])}
    errors = []
    check_structure(content, errors)
    check_cases(content, parts, errors)
    check_issue_tables(content, errors)
    check_locked_values(parts, errors)
    check_blocklist(content, errors)
    for e in errors:
        print(f"FAIL  {e}")
    print("PASS  all checks" if not errors else f"{len(errors)} check(s) failed")
    sys.exit(1 if errors else 0)


if __name__ == "__main__":
    main()
