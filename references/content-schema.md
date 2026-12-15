# content.json format

`scripts/build_module.py` turns this JSON into the .docx; `scripts/check_module.py` validates it against `locked-spec.json`. The complete, passing example is `examples/arunika-greenwise.content.json`. Copy it and rewrite; do not start from an empty file.

```jsonc
{
  "meta": {
    "title": "DRAFT MODUL ORIENTASI · Studi Kasus Hands-on Simulation",
    "header": "running header text",
    "subtitle_lines": ["...", "..."],
    "units": ["Sinergis"],            // or ["Greenwise"] or ["Sinergis", "Greenwise"]
    "language": "id",
    "versions": [["1", "date", "description", "prepared by", "checked by"]]
  },
  "chapters":   [ { "id": "...", "title": "...", "blocks": [ ... ], "page_break_after": false } ],
  "appendices": [ { "id": "lampiran-a", "title": "...", "blocks": [ ... ] } ]
}
```

Chapter and appendix `id`, `title` and order: exactly as in `locked-spec.json` → `module.required_chapters` / `required_appendices`.

## Block types

| type | Fields | Renders as |
|---|---|---|
| `p` | `text` | paragraph |
| `h` | `text`, `level` (2 default, 3 for sub) | sub-heading |
| `bullets` / `numbered` | `items` (list of strings) | list |
| `table` | `header` (list), `rows` (list of lists) | table with shaded header |
| `kv` | `rows` (list of [label, value]) | 2-column table, bold labels |
| `issue_table` | `unit`, `issues`: [{`no`, `issue`, `severity` Critical/Major/Minor, `fix`}] | Sim 3 answer key; exactly one per unit, 11 issues, 3/5/3 |
| `calc` | `label`, `expr` (numbers and + - * / only), `correct`, `unit`, `stated` (the wrong value in the report) | proven calculation line; at least one per unit |
| `page_break` | none | page break |

Use `\n` inside a table cell for line breaks.

## Where things must appear (checked)

- `struktur-kasus`: the strings "Simulasi 1", "Simulasi 2", "Simulasi 3" once per unit (as `h` blocks).
- `rundown`: the simulation windows "65–110′", "45–105′", "30–75′" (copy these characters exactly: en dash and prime).
- `kompetensi`: all 12 PMC items by their exact names.
- `lampiran-b`: a sentence with "Basis" and the unit name for each unit, e.g. "Basis kasus Sinergis: case bank SN-01, SN-02 (sourced dari proposal rekrutmen 2026)".
- Anywhere: no term from `references/blocklist.txt`.
