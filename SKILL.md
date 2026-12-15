---
name: sml-orientation-simulation
description: Builds the case-study module for the PT Solusi Makmur Lestari (SML) 2-week Intern & Employee Orientation Program as one Word file in the style of SML's "Draft Modul ATC#4", after a short grill (Q&A) with the user. Cases test new joiners' readiness and integrity with clients and are grounded in real Sinergis (HR / payroll) and Greenwise (ESG / climate) projects, proposals and quotations. Use whenever the user asks for "contoh studi kasus" or "hands on simulation" for the SML team or orientation, mentions "susunan kegiatan" with ATC training references, Appendix A, Simulation 1/2/3, Client Inquiry, Client Meeting Role-Play, QC Clinic, PT Arunika, or wants role-play scripts, curveballs or flawed-report exercises for new joiners at Sinergis or Greenwise, even if they don't name this skill.
---

# SML Orientation: Case-Study Module (Claude entry point)

**Read `AGENTS.md` in this folder now and follow it end to end.** It holds every rule, the source-of-truth order, the runbook and the context-keeping protocol shared by all AI agents. This file only adds Claude-specific notes.

## Claude-specific notes

- Phase 1 grill: use **AskUserQuestion** (2–4 questions per call, recommended option first, labelled "(Recommended)"). Questions and options are in `references/grill-questions.md`.
- Before the first grill question, create `sml-orientation-work/<cohort-slug>/state.md` from `templates/state-template.md` in the session's working folder, and update it after every answer.
- Read the locked facts from `references/locked-spec.json` and the full source texts in `references/sources-text/` before proposing anything. The originals are in `sources/`.
- Phase 2: write `content.json` from `examples/arunika-greenwise.content.json`, run `python scripts/check_module.py`, fix until `PASS  all checks`, then `python scripts/build_module.py`. Do not replace the build script with the generic docx skill: the script keeps the layout identical between runs.
- Send the finished .docx to the user with SendUserFile when available.

## Quick reference (details in AGENTS.md)

- 3 simulations per unit (S1 Client Inquiry 65–110′, S2 Client Meeting Role-Play 45–105′, S3 QC Clinic 30–75′), one running client; S4 has no simulation.
- Sim 3: 11 issues, 3 Critical / 5 Major / 3 Minor; Critical = calculation, personal data, unverified AI/regulatory claim.
- Fictitious names only; `references/blocklist.txt` is forbidden; Sinergis `needs-source` entries need a document or "Basis: inferred".
- Grill first; write only after the user approves the case summary.
