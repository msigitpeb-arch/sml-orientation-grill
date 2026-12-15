# Case bank: real Sinergis and Greenwise experience

Each entry is a *pattern* taken from real work. Simulations borrow the situation (client type, trigger, need, constraint, data, pitfalls) and replace every name and figure with fictitious ones. Cite the entry id in trainer notes.

Status: `sourced` = backed by a proposal, quotation, RFP or portfolio record. `needs-source` = inferred from SML documents; confirm with a Sinergis/Greenwise proposal or quotation before relying on it.

---

## Greenwise (ESG, climate, sustainability; brand of PT Solusi Makmur Lestari)

Service lines seen in proposals: ESG & sustainability management, sustainability reporting, GHG inventory and decarbonisation roadmap, climate risk (mitigation via MACC, adaptation via PIEVC, "SURE" infrastructure), climate finance and blended finance, carbon market project development, ESIA/feasibility, green building/neighbourhood certification, capacity building and training modules.

### GW-01 · Listed property developer asks for integrated ESG advisory · sourced
- Source: proposal "Consulting Services for Integrated ESG Management & Sustainability Advisory Services", Nov 2026 (listed real-estate company, Jakarta).
- Trigger: disclosure credibility, regulatory expectations for listed companies, emerging climate risk.
- Need: assess current sustainability practice, ESG governance, climate strategy, regulatory alignment, institutional capacity building.
- Constraint/pitfall: many business units, existing initiatives scattered; needs management buy-in.
- Good for: Sim 1 (multi-need inquiry, choose what comes first), Sim 2 (persona = Corporate Secretary / Sustainability lead).

### GW-02 · Development agency RFQ for regional climate investment planning · sourced
- Source: Request for Price Quotation by email from a UN agency, Sep 2026, "Strengthening Climate Investment and Financing Planning" for a provincial government.
- Trigger: donor programme timeline; formal RFQ with submission deadline.
- Need: climate investment and financing plan, stakeholder engagement with local government.
- Pitfall: strict format and deadline, eligibility documents, no informal promises on price before the RFQ process.
- Good for: Sim 1 variant where the inquiry is formal (participant must spot deadline, format, clarification channel).

### GW-03 · State infrastructure financier RFP for a GCF funding proposal · sourced
- Source: RFP S-267 (Oct 2026) for consultancy to prepare a Green Climate Fund funding proposal, energy-transition climate finance facility.
- Need: feasibility study package, funding proposal drafting.
- Pitfall: heavy compliance, disclaimers, team CV requirements, tight evaluation criteria.
- Good for: BD first-project example (draft proposal from an RFP/ToR).

### GW-04 · Sustainability Notes (SML's own report) · sourced
- Source: ATC#4 case. SML writing its own sustainability publication.
- Failure patterns: weak output definition, unclear maker/reviewer/approver, data bottleneck, late QC and design changes, review ping-pong Markom–Ops–BD, ~75% done near deadline.
- Good for: Sim 3 Major issues and root-cause answers; Marcomm first project.

### GW-05 · Capacity building and training modules for government/PPP · sourced
- Source: portfolio `kpbu-esg-training` (ESG manual training for PPP, 400+ participants, Ministry of Public Works, 2024), `seti-batch-1` (GIZ/WRI, 9 high-emitting sectors, 2025–2026).
- Need: training module, facilitation, monitoring & evaluation, pre/post test.
- Pitfall: many participants, attendance and evaluation data, personal data of participants, donor reporting format.
- Good for: Sim 3 flawed report (participant list with personal data, wrong averages in pre/post test).

### GW-06 · Industrial GHG inventory / decarbonisation for a manufacturer · sourced
- Source: portfolio `hard-to-abate-roadmap` (2026), `ccus-steel` (2025), `seti-batch-1`; Arunika pattern (export buyer asks suppliers for emissions data).
- Need: Scope 1 & 2 baseline (electricity, fuel), emission factors, reduction options, MACC.
- Typical data: 12 months of PLN bills (kWh), diesel/LPG/coal invoices, production volume.
- Pitfalls: missing months, wrong unit (kWh vs MWh, kg vs t), outdated or generic emission factor, no source for the factor.
- Good for: Sim 3 calculation error and data-gap caveat.

### GW-07 · Climate risk study for infrastructure (toll road) · sourced
- Source: climate risk proposal for a toll road operator (Oct 2026); `library/services/climate-risk.yaml` in the greenwise-proposal skill. 6-month plan, payment terms 15/65/20.
- Need: hazard × exposure × vulnerability, CMIP6 scenarios, PIEVC, MACC, roadmap.
- Pitfall: scope creep, site visit logistics, data requests tracked in an Information Request Log.
- Good for: Sim 2 curveball 2 ("can you finish the risk map by Friday with AI?").

### GW-08 · Carbon market project (biogas, agroforestry) · sourced
- Source: portfolio `vcm-biogas-agroforestry` (2026).
- Need: baseline data, stakeholder consultation, validation/verification support, SRN registration.
- Pitfall: over-claiming credits, unverifiable baseline, regulatory claims.
- Good for: Sim 3 unverified claim.

### GW-09 · Cooperative / commodity organisation due diligence & TA · sourced
- Source: due diligence & technical assistance proposal for a commodity cooperative (Aug 2026); organisational development project for a commodity foundation (2025).
- Need: organisational review, investment readiness, capacity building.
- Good for: cross-unit hook (organisational structure and HR → Sinergis).

---

## Sinergis (HR, people and payroll; SML's HR transformation arm)

Known from SML documents: HRBP and Client Support HRBP divisions sit under Sinergis; the Arunika model answer maps turnover to "HR consulting"; HRBP first project = job posting + screening + shortlist; SML builds and runs **SinergisHRM** (HR & payroll application: employees, attendance, payroll, BPJS, PPh 21 / Coretax export, approval workflow, employee self-service, ISO 27001/27701 controls); internal pitching scenario "Sinergis → PT Growth Excellent" (10 Feb 2026).

Unit profile with sources and open gaps: `knowledge/sinergis/profile.md`. Only SN-07 is backed by a client document so far; the rest wait for proposals or quotations (see `UPDATING.md`).

### SN-07 · International NGO tenders payroll software · sourced
- Source: response to an RFP for supply, installation and support of payroll software, Nov 2026 (client name in blocklist); SinergisHRM product notes.
- Trigger: formal RFP with a closing date and time; proposal and demo in English.
- Need: payroll (PPh 21 TER, BPJS), payslips, monthly leave report, statutory exports, data isolation per entity, audit of exports, support after go-live.
- Typical data: employee master, salary components, leave balances per leave type (often not ready from the client side).
- Constraint / pitfalls: hard deadline; gaps between RFP requirements and the current product; promising features that do not exist yet; leave and salary data shared loosely during demo preparation; English-language deliverables.
- Good for: Sim 1 (formal RFP inquiry, spot deadline and clarification channel), Sim 2 curveball ("send us all employee data so you can demo with real numbers"; "can the system do X by Friday?"), Sim 3 (wrong PPh 21 or BPJS figure, salary data in an attachment), BD first project (draft proposal from an RFP).

### SN-01 · High turnover, management wants to know why · needs-source
- Pattern: manufacturer or services company, turnover 25–35% in operators/front-liners.
- Need: exit data analysis, engagement survey, root cause, retention plan.
- Typical data: headcount per month, resignations per department, exit interview notes, salary bands.
- Pitfalls: personal data (NIK, salary) shared loosely; blaming employees ("lazy"); small samples.
- Good for: Sim 1 (two needs, one deadline), Sim 2 curveball 1 (full employee list with NIK and salary via WhatsApp), Sim 3 (judgemental cause, personal data attached, wrong turnover percentage).

### SN-02 · Recruitment / talent acquisition for a client position · needs-source
- Pattern: client needs admin/staff hires quickly.
- Need: job posting, screening, shortlist of 5, interview schedule.
- Pitfalls: CVs and phone numbers sent over personal chat; discriminatory criteria in the posting (age, gender, appearance); shortlist without stated criteria.
- Good for: HRBP first project; Sim 2 third curveball ("guarantee the candidates will pass", or a gift to include a relative in the shortlist); Sim 3 (discriminatory posting text, CVs attached).

### SN-03 · Payroll and HRIS implementation (SinergisHRM) · needs-source
- Pattern: SME moving from spreadsheets to an HRIS; payroll errors, late BPJS, PPh 21 under TER.
- Need: data migration, payroll setup, approval flows, training for HR admin.
- Typical data: employee master, salary components, attendance logs.
- Pitfalls: wrong PPh 21 or BPJS calculation, salary data exposed, "the system will fix everything" expectations, go-live date pressure.
- Good for: Sim 2 curveball 2 ("go live by Friday, just let AI set up the payroll"), Sim 3 calculation error (BPJS or PPh 21 figure).

### SN-04 · HR policy / company regulation (Peraturan Perusahaan) and contracts · needs-source
- Pattern: growing company without updated PP, PKWT misuse.
- Pitfalls: citing regulation wrongly (verify against PP 35/2021 and current Manpower rules); promising legal certainty.
- Good for: Sim 3 unverified regulatory claim; Sim 2 promise beyond authority ("confirm this contract is 100% legal").

### SN-05 · HRBP outsourcing / Client Support · needs-source
- Pattern: client outsources HR administration to Sinergis HRBP; monthly monitoring report + MoM.
- Pitfalls: missed SLA, unclear owner of follow-ups, client asks for data outside the agreement.
- Good for: Client Support first project (monitoring report + MoM); Sim 3 vague next steps and date inconsistency.

### SN-06 · Organisation and competency framework (PMC, 9-box) · needs-source
- Pattern: client wants a competency matrix and assessment, like SML's own CDP/PMC.
- Good for: Sim 2 persona who wants "a quick competency test via AI for all staff by next week".

---

## Adding an entry

```
### <UNIT>-<NN> · <title> · sourced | needs-source
- Source: <document, date; no confidential values>
- Trigger:
- Need:
- Typical data:
- Constraint / pitfalls:
- Good for: <Sim 1 / Sim 2 / Sim 3 / first project>
```
