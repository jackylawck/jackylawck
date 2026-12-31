# System Lifecycle, Change Management & Ongoing Verification

> **Control-Mapping & Scope Disclosure:** Maintained as a portfolio-wide reference governance artifact mapped to **ISO/IEC 42001:2023 (AIMS)** (Clauses 6.3, 8.1, 8.4, 9.1, 10.2 & Annex A.6: AI System Life Cycle), **ISO/IEC 27001:2022** (Controls A.8.10, A.8.25, A.8.29 & A.8.32), **ISO/IEC 27701:2025**, **ISO 37000 / ISO 37002**, **IAPP AIGP Domain III (Governing AI Development) & Domain IV (Governing AI Deployment and Use)**, and informed by robustness and post-market monitoring principles in **EU AI Act (Regulation (EU) 2024/1689, Articles 15 & 72)**.  
> *Scope Note: References to ISO standards and statutory provisions denote technical control mapping and reference engineering practices for open-source implementations only; they do not constitute organizational ISO certification or formal legal advice (the maintainer holds an LL.M. and is a GBA Mediator, not a practicing lawyer).*

- **Baseline Version:** `v2.2.0` | **Last Reviewed:** `2026-12-31`
- **Portfolio Scope:** **87 open-source repositories** indexed via [`llms.txt`](https://jackylawck.github.io/llms.txt) (Concise Index), [`llms-full.txt`](https://jackylawck.github.io/llms-full.txt) (Full Profile & Portfolio · 87 Repos), and [`sitemap.xml`](https://jackylawck.github.io/sitemap.xml)
- **Maintainer & PGP Identity:** Jacky Law (羅子淇) | GPG Key ID `FFA3E47793F1CA32` ([keybase.io/jackylawck](https://keybase.io/jackylawck) · [Raw PGP Public Key](https://keybase.io/jackylawck/pgp_keys.asc))

---

## 1. Lifecycle Architecture & Stage Gates (ISO/IEC 42001 Annex A.6)

Active governance sandboxes, AI-assisted lookup prototypes, zero-backend client utilities, macro-free SSOT templates, Power BI Desktop reference models, and customer-managed Microsoft 365 (`EnterpriseDemo-*`) and Google Workspace (`OrgDemo-*`) workflows follow a five-stage lifecycle baseline. Progression between phases is governed by defined exit criteria:

```text
+-------------------------------------------------------------------------+
|                    SYSTEM LIFECYCLE QUALITY GATEWAYS                    |
+-------------------------------------------------------------------------+
| [ Phase 1: Intake, Scoping & Regulatory Triage ]                        |
|   - Deliverables: Scope boundary, Non-AI check (Art. 3(1) / Recital 12),|
|                   applicability manifest, MODEL_CARD & runtime tier     |
|   - Gate 1 Exit: Intended/prohibited scope & impact baseline documented |
|          |                                                              |
|          v                                                              |
| [ Phase 2: Design, Build & Deterministic Verification ]                 |
|   - Deliverables: Source code, JSON SSOT / Draft 2020-12 schemas,       |
|                   unit tests (`node:test`), RLS & fault-injection runs  |
|   - Gate 2 Exit: Parity/boundary tests + CSP/DOM/CSV injection checks   |
|          |                                                              |
|          v                                                              |
| [ Phase 3: Governance Control Review & Boundary Testing ]               |
|   - Deliverables: Control mapping check, rubric/prompt red-teaming,     |
|                   COI/RBAC/k=5 isolation & cross-page disclosure audit  |
|   - Gate 3 Exit: Control-alignment review & residual risk disclosure    |
|          |                                                              |
|          v                                                              |
| [ Phase 4: Controlled Release & Cryptographic Provenance ]              |
|   - Deliverables: PGP-signed commits, SHA-256 manifest, Rekor log*,     |
|                   synchronized `llms.txt`, `llms-full.txt` & sitemap    |
|   - Gate 4 Exit: CI/CD security gate pass & zero-telemetry verification |
|          |                                                              |
|          v                                                              |
| [ Phase 5: Ongoing Monitoring, Calibration & End-of-Life (EOL) ]        |
|   - Ongoing: Statutory calibration, vulnerability fixes, tiered EOL     |
+-------------------------------------------------------------------------+

```

**Note: Sigstore keyless Rekor attestation applies to configured ledger pipelines (e.g., **The Veracity**, **Veritas**) and CI-attested release artifacts; all formal repository commits are signed via PGP Key ID `FFA3E47793F1CA32`.*

---

## 2. Stage-Gate Accountability & Exit Criteria

In open-source stewardship, the repository maintainer executes technical and governance verification directly. Where organizations adopt these reference architectures internally, accountability maps to the enterprise reference roles below:

| Lifecycle Phase | Enterprise Reference Role | Mandatory Exit Criteria |
| --- | --- | --- |
| **Phase 1: Intake & Scoping** | Governance / Legal Owner | Clear intended-use, prohibited-use, and runtime-tier boundaries documented; deterministic non-AI scope-out assessment (e.g., `governance-applicability.json`) recorded under EU AI Act Art. 3(1) & Recital 12 where applicable. |
| **Phase 2: Build & Verification** | Technical Lead | Exact pinned or self-hosted dependencies; JSON SSOT / Draft 2020-12 schema parity and domain automated tests passing; `Object.freeze` state, `textContent`-only DOM rendering, and CSV formula-injection neutralization (including leading-whitespace vectors) verified; zero inline scripts violating strict `<meta>` CSP (`default-src 'none'` / `'self'`). |
| **Phase 3: Control Review** | ISO Lead Auditor / Compliance | Control-alignment review against HK PCPD (2024), HK DPO, ISO 37002, and statutory checklists; prompt-injection, DLP, sandbox fault-injection, `C01–C03` contradiction gating, `k=5` suppression / static RLS cross-page disclosure testing, or COI/ACL boundary testing completed. |
| **Phase 4: Controlled Release** | Security Lead | Automated CI/CD security gate passing; SHA-256 vendor/dataset checksums verified; PGP-signed commits (Key ID `FFA3E47793F1CA32`), Sigstore Rekor attestation where configured, and synchronized portfolio indexes (`llms.txt`, `llms-full.txt`, `sitemap.xml`). |
| **Phase 5: Monitoring & EOL** | Risk / Audit Committee | Periodic statutory and dependency reviews; timely vulnerability handling per [suspicious link removed]; orderly tiered data wind-down and read-only archival upon end-of-life. |

---

## 3. Change Control & Semantic Versioning (ISO/IEC 27001 A.8.32 & ISO/IEC 42001 Clauses 6.3 & 10.2)

Versioned codebases, rule tables, JSON SSOT policy parameters, BI/spreadsheet schemas, statutory reference corpora, and cloud workflow blueprints follow semantic versioning (`vMAJOR.MINOR.PATCH`):

### 3.1 Modification Tiers

* **Major Releases (`vX.0.0` — Structural, Architectural, or Regulatory Shifts):**
* *Triggers:* Enactment of new primary legislation (such as Hong Kong Cap. 57 continuous-contract threshold revisions or EU AI Act enforcement milestones), breaking JSON/SharePoint/Apps Script/BI schema migrations (`raw-export`, `employee-master`, `policy-params`), core engine replacements, adding protected demographic attributes to HR analytics models (*TurnoverBI*), or **any downstream integration of an LLM, Copilot agent, or predictive ML model into a previously deterministic Non-AI workflow** (such as activating `COPILOT_PLAYBOOK.md` on live employee data in *AppraisalTracker* or adding churn prediction to *TurnoverBI*, which invalidates Art. 3(1) scope exclusions).
* *Controls:* Mandatory return to Phase 1 scoping, full update of [suspicious link removed], risk re-assessment in [`./RISK_ASSESSMENT.md`](https://www.google.com/search?q=./RISK_ASSESSMENT.md), and regression baseline renewal prior to release.


* **Minor Releases (`vX.Y.0` — Regulatory Calibration & Feature Additions):**
* *Triggers:* Updated regulatory guidance (HK PCPD advisories, HK DPO guidelines, CAC cross-border rules), policy-parameter or applicability manifest updates (`policy-params.json`, `governance-applicability.json`), new archival adapters (*The Veracity* / *Veritas*), expanded lexical sets (*KidsPrepDictate*), or additional enterprise, BI, and educational prototypes (*SafeDoc-Handover*, *AppraisalTracker*, *MeritCalibration*, *TurnoverBI*, *LeadWell*, *OrgDemo-**).
* *Controls:* Automated test pass, bilingual parity verification, and synchronized updates across `README.md`, `llms.txt`, `llms-full.txt`, and `sitemap.xml`.


* **Patch Releases (`vX.Y.Z` — Security Hardening & Defect Fixes):**
* *Triggers:* Security or CSP hardening, prompt-injection, DLP, URL-hash, or CSV formula-sanitization fixes, `k=5` suppression or Apps Script / ACL drift edge-case patches, UI defects, dependency checksum refreshes, or documentation corrections.
* *Controls:* Expedited review and best-effort patch deployment aligned with target response timelines in [suspicious link removed].



---

## 4. Automated CI/CD Verification & Regression Gates (ISO/IEC 27001 A.8.29)

Before merging changes into `main` or publishing to GitHub Pages, repository workflows enforce verification checks tailored to each project's architectural tier and test maturity:

* **Domain-Specific Functional, BI & SSOT Regression:**
* *HR, Compensation, BI & Statutory Prototypes (e.g., Laboris, EnterpriseDemo-AppraisalTracker, EnterpriseDemo-MeritCalibration, EnterpriseDemo-TurnoverBI, Cap. 57 Lookup Prototypes):* Deterministic boundary and schema tests verifying statutory thresholds, 3-step state machines and seeded `C01–C03` contradiction fixtures (`EMP-019`, `EMP-037`) with 8 data-quality checks (*AppraisalTracker*), small-sample tier transitions (`N=4→5`, `N=9→10`), Rank Pay Cap clamping, rounding parity, and budget-neutral bounds via `node:test` (*MeritCalibration*), 24-month headcount bridge and 12-month average headcount turnover calculations plus `k=5` primary/secondary suppression parity (*TurnoverBI*), CSV formula-injection neutralization (covering leading-whitespace vectors before `= + - @ \t \r`), and reproducible template/schema contracts (`policy-params.json` → `build_template.py`, Draft 2020-12 JSON schemas). *Scope Caveat:* Automated unit tests and JSON schemas validate rule-engine logic and contract parity rather than uncached `.xlsx` or `.pbix` cell recalculations.
* *Offline Client-Side PWAs (e.g., SlimVid, KidsPrepDictate, KidsDictate, SpeakFlow, LeadWell):* Automated unit tests (`node --test` / Vitest), strict TypeScript or ES module syntax checks, bilingual i18n key-parity checks, zero-external-chart / zero-`innerHTML` XSS guards, URL-hash state validation (*LeadWell*), and zero-upload verification (including client-side WASM OCR in *KidsDictate*).
* *Zero-Relay BYOK Client Connectors (e.g., DeepGate-Zero):* Automated CI security gate verifying strict `default-src 'none'` CSP headers, official upstream endpoint allowlisting (`https://api.deepseek.com`), absence of browser persistence APIs (`localStorage`, `sessionStorage`, `IndexedDB`, Service Worker cache), `bfcache` handling, and `sk-` DLP scanner coverage.
* *Enterprise Microsoft 365 & Power BI Reference Templates (e.g., SpeakUp-Mediation, CBPA, SafeDoc-Handover, AppraisalTracker, MeritCalibration, TurnoverBI, DailyStaffAppraisal):* JSON schema validation, COI bypass and dual-evidence override verification, pre-sanitization sandbox fault-injection testing (*SafeDoc-Handover* Tests 1–4 verifying SharePoint Shared Lock escalation, Point-of-No-Return guards, and idempotent `ScopeRollback`), static RLS role-isolation testing (`Role_Executive_Unmasked`, `Role_FieldOps_Manager`, `Role_CorpGov_Protected` in *TurnoverBI* with candid cross-page disclosure documentation), offline Flow template flags (`importable: false`, `connectedToLiveTenant: false`), and sanitized placeholder audits ensuring zero live tenant credentials, real employee PII, or production GUIDs enter source control.
* *Google Workspace Reference Workflows (e.g., OrgDemo-SpeakUp-Mediation, OrgDemo-CouncilCOI, OrgDemo-PeerAppraisal-Mediation):* Apps Script schema-mismatch guards, `LockService` atomic commit checks, Drive API v3 recursive `PRIVATE` ACL locking and 6-hour drift remediation checks, zero-plaintext cloud logging verification, and sanitized placeholder audits ensuring no live organizational IDs or personal `@gmail.com` bindings enter source control.


* **Non-AI Scope-Out & Zero-Telemetry Guard:** Verifies that deterministic repositories introduce no unapproved machine learning runtimes, external analytics beacons, inline scripts, or unauthorized outbound network requests (`connect-src 'none'`).
* **Supply-Chain & Cryptographic Integrity:** Verifies SHA-256 checksums for self-hosted vendor bundles and precompiled datasets, alongside PGP commit signatures and Sigstore Rekor attestations where configured.

---

## 5. Decommissioning & End-of-Life (EOL) Protocol (ISO/IEC 42001 Clause 8.1 & ISO/IEC 27001 A.8.10)

When a prototype or reference architecture reaches end-of-life, retirement follows an orderly wind-down protocol aligned with the four execution tiers in [`./DATA_LINEAGE.md`](https://www.google.com/search?q=./DATA_LINEAGE.md):

* **Target Deprecation Notice:** Active web portals slated for retirement display an on-screen deprecation banner and repository notice for a target window of **60 calendar days** prior to archival (except where immediate takedown is required to mitigate a critical security risk).
* **Tiered Data Wind-Down:**
* *Tier 1 — Offline & Local-First Client Tools:* Volatile in-memory tools, zero-egress sandboxes, and offline workbooks (e.g., *SlimVid*, *LeadWell*, *Laboris*, *AppraisalTracker*, *MeritCalibration*, and *TurnoverBI* sandboxes) hold zero server-side data and require no backend purge (*AskIf* removes its ephemeral Cloudflare Worker route with zero persistent state). For PWAs using user-controlled local browser storage (e.g., *KidsPrepDictate*, *LeaveWell*, *PauseWell*), deprecation notices remind users to export or clear local data prior to retirement.
* *Tier 2 — Zero-Relay BYOK Client Connectors (*DeepGate-Zero*):* No local credentials or remote proxy logs exist to purge; deprecation notices remind users they may rotate or revoke their upstream API keys directly with the API provider, whose cloud retention remains governed by provider terms.
* *Tier 3 — Customer-Managed Cloud Tenant Workflows & Desktop BI Models (M365 & Google Workspace):*
* *Microsoft 365 & Power BI:* Adopting organizations retain full responsibility for exporting audit records (`Boss_Only_Cases`, `7_Archived`, `Governance_Delivery_Log`, optional PDF archives) and decommissioning SharePoint lists, Teams webhooks, Power Automate flows, Power BI semantic models, split Executive/Manager Apps, scheduled refresh credentials, and local `.pbix` / `.xlsx` snapshots inside their own tenants under corporate Microsoft Purview retention and disposal schedules (mapped to HK PDPO DPP2 and PRC PIPL Art. 47 where applicable).
* *Google Workspace:* Adopting organizations disable all Apps Script time-driven triggers (hourly expiry, 6-hour ACL drift repair, daily 23:00 HKT witness anchoring), export final Root Hash witness receipts, complete 90-day PDPO redaction and Drive API v3 permanent deletion, and destroy `TERM_HMAC_KEY` to enforce cryptographic shredding (ISO/IEC 27001 A.8.10).


* *Tier 4 — Local Enterprise RAG, Python Apps & MCP Audit Gateways:* Adopting teams decommission local FAISS/BM25 vector indexes, retire local Streamlit operational prototypes (*Site-KPI*, *Safety-Quiz*, *OnboardingQuiz*), and archive or purge tenant-hosted audit chains (e.g., Azure SHA-256 hash-chained logs) in accordance with organizational ISO/IEC 27001 A.8.10 disposal procedures.


* **Read-Only Archival:** Upon formal EOL, the repository is marked archived (read-only) with its final commit history, signed tags, release manifest, and transparency log proofs preserved for retrospective audit reference.

---

## 6. Companion Portfolio Governance Baselines

* **Model & System Card:** [suspicious link removed]
* **Security & CVD Policy:** [suspicious link removed]
* **Algorithmic Risk Assessment:** [`./RISK_ASSESSMENT.md`](https://www.google.com/search?q=./RISK_ASSESSMENT.md)
* **Human Oversight & Redress:** [`./HUMAN_OVERSIGHT.md`](https://www.google.com/search?q=./HUMAN_OVERSIGHT.md)
* **Data Lineage & Retention:** [`./DATA_LINEAGE.md`](https://www.google.com/search?q=./DATA_LINEAGE.md)
