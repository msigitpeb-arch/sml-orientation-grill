# AGENTS.md: rules for every AI agent using this repository

This file is the single source of instructions for **any** agent: Claude (Code, Desktop, claude.ai), ChatGPT / GPT, OpenAI Codex, Gemini CLI, Google Antigravity, Kilo Code, Cursor, GitHub Copilot, OpenCode, Aider and others. `SKILL.md`, `CLAUDE.md` and `GEMINI.md` only point here or repeat this file in short form. If they ever disagree with this file, **this file wins**.

## 1. What this repository does

It produces **one Word file (.docx)**: a *Draft Modul* of case studies for the hands-on simulations of the PT Solusi Makmur Lestari (SML) 2-week Intern & Employee Orientation Program. Cases are for the **Sinergis** unit (HR, recruitment, payroll) and/or the **Greenwise** unit (ESG, climate, sustainability). They test the readiness and **integrity** of new joiners with clients.

Typical request: *"buatkan contoh studi kasus yang relevan untuk tim SML berdasarkan susunan kegiatan…"*

## 2. Source of truth (read in this order, never skip)

| # | File | Role | May you change it? |
|---|---|---|---|
| 1 | `references/locked-spec.json` | Locked facts: sessions, timings, simulation steps, 11 issues 3/5/3, PMC items, readiness bands, chapter list and titles | **No.** Only if the user changes a source document, and then in the same commit |
| 2 | `references/sources-text/01-orientation-program-design.md` | Full text of the orientation design (structure, tasks, checklists, PT Arunika reference pack) | No |
| 3 | `references/sources-text/02-draft-modul-atc4.md` | Full text of Draft Modul ATC#4: the format and writing style to imitate | No |
| 4 | `references/sources-text/03-report-atc4.md` | Full text of the ATC#4 report: what worked in earlier SML training | No |
| 5 | `references/program-design.md`, `references/atc4-patterns.md` | Short summaries of 2–4 | Only to fix a mistake against 2–4 |
| 6 | `references/case-bank.md` | Real project patterns per unit | Yes: add entries from documents the user supplies (section 10) |
| 6b | `knowledge/<unit>/profile.md` | Sourced facts about Sinergis / Greenwise, open gaps, ingest log; raw documents in `knowledge/<unit>/inbox/` | Yes (section 10) |
| 7 | `references/grill-questions.md` | Questions for Phase 1 | Yes, with user approval |
| 8 | `templates/module-outline.md`, `references/content-schema.md` | Chapter outline and JSON format | Keep in line with 1 |

The original files are in `sources/` (DOCX, PDF). If you can read them, they outrank the text extracts. The extracts exist so agents that cannot open DOCX or PDF still get the full content.

When the user's request conflicts with the locked spec (e.g. "make Sim 3 have 8 issues"), say what the design document fixes and ask whether to change the source design. Do not silently deviate.

## 3. Hard rules

1. **Grill first, write second.** Never write case text before the user approves the case summary (section 5).
2. **Fictitious names only** in the module: clients, people, buyers, figures. Real projects shape the situation, never the names. Every term in `references/blocklist.txt` is forbidden in output.
3. **No invented Sinergis experience.** Case-bank entries marked `needs-source` must be backed by a Sinergis proposal or quotation from the user, or the module must state "Basis: inferred" for that unit.
4. **No confidential values** from proposals or quotations (prices, contract values, client names, staff data) in the module or in the case bank.
5. **Regulations**: cite only ones you are certain exist (GHG Protocol, POJK 51/2017, PP 35/2021, PPh 21 TER under PP 58/2023). Otherwise stay general and flag it for the trainer. The only invented claim allowed is the planted "unverified AI claim" in Sim 3, and it must be labelled as an error in the answer key.
6. **Arithmetic is proven, not guessed.** Every planted number has a `calc` block whose `expr` the checker evaluates.
7. **The checker must pass** before you deliver: `python scripts/check_module.py <content.json>` prints `PASS  all checks`.
8. **Language**: Bahasa Indonesia unless the grill says otherwise. Terms SML already uses stay in English (MoM, curveball, QC, PMC, Critical/Major/Minor).
9. Do not push, publish or share the module anywhere unless the user asks.

## 4. Keeping context (mandatory for long or multi-turn work)

Agents lose context between turns, sessions and tools. Persist everything in a state file.

- Work folder: `sml-orientation-work/<cohort-slug>/` in the user's current working directory (not inside this repository). `<cohort-slug>` = unit + date, e.g. `sinergis-2027-01-06`.
- Create `state.md` there from `templates/state-template.md` **before the first grill question**.
- After **every** user answer, update `state.md` (answers, decisions, documents received, next step).
- At the **start of every turn**, read `state.md` first, then continue from its "Next step". Never re-ask a question that `state.md` already answers.
- If the context window was reset or you are a different agent picking up the work, `state.md` + this file are enough to continue.

## 5. Runbook (end to end)

### Phase 0 · Setup
1. Read section 2 files 1–4 (at least `locked-spec.json` and the three extracts).
2. Create the work folder and `state.md`.
3. Check Python: `python -c "import docx"`. If it fails: `pip install -r requirements.txt`. If you cannot run Python at all, see section 7.

### Phase 1 · Grill
4. Ask the questions in `references/grill-questions.md`, 3–5 per round, each with a recommended answer the user can accept.
   - With a choice tool (Claude's AskUserQuestion, Antigravity/Kilo ask tools): use it.
   - Without one: write numbered questions in chat, each with options `a) … (rekomendasi)`, `b) …`, and ask the user to reply like `1a 2b 3a`.
5. If the user sends proposals, quotations or reports: read them fully, add patterns to `references/case-bank.md` (format at the end of that file; no names or prices), add any real client name to `references/blocklist.txt`, and note them in `state.md`.
6. Show the **case summary** (one table per unit: fictitious client, persona, needs, why now, constraints, correct service mapping + what first, curveballs, the 3 Critical issues of Sim 3, case-bank ids, basis). Wait for explicit approval. Record it in `state.md`.

### Phase 2 · Write
7. Copy `examples/arunika-greenwise.content.json` to the work folder as `content.json` and rewrite every chapter for the approved case(s), following `templates/module-outline.md` and `references/content-schema.md`. Keep chapter ids, titles and order exactly as in `locked-spec.json`. Chapters not chosen in the grill (10, 12) stay, with the line from `locked-spec.json` → `module.unused_chapter_text`.
8. Validate: `python scripts/check_module.py sml-orientation-work/<slug>/content.json`. Fix every `FAIL` and rerun until `PASS  all checks`.
9. Build: `python scripts/build_module.py sml-orientation-work/<slug>/content.json sml-orientation-work/<slug>/Draft_Modul_Orientasi_StudiKasus_<Unit>_<YYYYMMDD>.docx`.
10. Re-read the module once as a trainer would: does Sim 2 continue Sim 1's client? Is Sim 3 a progress update on the same engagement? Are participant handouts free of answers?
11. Deliver the .docx path, say which checks passed and what is still open (e.g. "Basis: inferred" for Sinergis). Update `state.md` to "done".

## 6. Case design rules (what "good" means)

- One running client per unit across Sim 1 → 2 → 3.
- Two needs with one deadline, forcing a "what first" decision; optional small need from the other unit as a cross-unit hook (say which unit leads).
- Standard curveballs (from the design): confidential data via a personal channel; urgent deadline + "just use AI". Re-skin per unit: Sinergis → NIK, salary, payroll data or CVs; Greenwise → raw invoices or "just use a default emission factor". A third curveball only if chosen in the grill (beyond-authority promise, gratification, competitor data).
- Sim 3: exactly 11 issues. Critical: calculation error, exposed personal/confidential data, unverified AI or regulatory claim. Major: data gap without caveat, judgemental cause, missing summary, vague next steps, date inconsistency. Minor: typo, number/unit format, file name/signature. Pass mark: ≥ 8 of 11 incl. all 3 Critical.
- Use ATC vocabulary in model answers: FIIO (Fact, Impact, Input, Outcome), maker-reviewer-approver, decide/revise/hold/escalate, Situation-Impact-Options-Recommendation, root cause = process, not person.
- Participant material (Lampiran A) never contains answers. Trainer material (Lampiran B) holds persona secrets, expected responses, answer key, model answers, and the "Basis" line per unit.

## 7. If you cannot run Python or create files

- Still do Phase 1 fully and keep `state.md` content in the chat (paste the updated block after each round).
- Produce `content.json` as a code block, run every check in `scripts/check_module.py` by hand (list each check with pass/fail), and ask the user to run the two commands in section 5 steps 8–9.
- Do not hand-write a .docx in another format and call it final.

## 8. Agent-specific notes

| Agent | How it loads these rules |
|---|---|
| Claude Code / Desktop | `SKILL.md` (install folder as a skill) → points here |
| Claude.ai Projects | Upload `AGENTS.md`, `references/`, `templates/`, `examples/*.json` as project knowledge |
| OpenAI Codex, OpenCode, Kilo Code, Cursor, Aider, Antigravity | Read `AGENTS.md` at repo root automatically, or name it in the first prompt |
| Gemini CLI | `GEMINI.md` → points here |
| ChatGPT (web) / custom GPT | Paste or upload `AGENTS.md` + `references/locked-spec.json` + the three extracts; no Python → section 7 |
| GitHub Copilot | `.github/copilot-instructions.md` → points here |

If your agent has none of these hooks, start with: *"Read AGENTS.md in this repository and follow it."*

## 9. Maintaining this repository

- Changing locked values: update the source document in `sources/`, re-extract to `references/sources-text/`, update `locked-spec.json`, run `python tests/test_checker.py` (must print `11/11 passed` or more), commit together.
- New real project: follow section 10 (profile + case-bank entry + blocklist update in one commit).
- Keep `README.md` usage steps in line with section 5.

## 10. Mode "ingest knowledge" (adding a proposal, quotation, RFP or report)

Triggered by requests like "ingest knowledge", "tambah proposal Sinergis", "update skill dengan dokumen ini", or by new files in `knowledge/<unit>/inbox/`. Human-readable version: `UPDATING.md` part A.

1. List new files in `knowledge/sinergis/inbox/` and `knowledge/greenwise/inbox/` (files not yet in the "Dokumen yang sudah di-ingest" table of that unit's `profile.md`). If the user attached a file in chat instead, save it there with the naming rule in `knowledge/README.md`.
2. Read each document fully. If it contains client employees' personal data (salary lists, NIK, CVs), stop and ask the user to remove or mask it before it is committed.
3. Update `knowledge/<unit>/profile.md`: new facts with the file name as source, the ingest table (file, date, case-bank ids, your agent name), and the "Gap" table.
4. Update `references/case-bank.md`: turn a matching `needs-source` entry into `sourced` (add `- Source:`) or add a new entry with the next id. Patterns only: client *type*, trigger, need, data, pitfalls. No client or person names, prices or contract values.
5. Append real client and distinctive project names to `references/blocklist.txt`.
6. Run `python tests/test_knowledge.py` and `python tests/test_checker.py`; both must pass.
7. Show the user the diff summary (files, new or changed entries) and ask before committing. Commit message: `Ingest <type> <unit>: <topic>`. Push only if the user agrees.
