# Human Oversight, Escalation & Redress Framework

> **Control-Mapping & Scope Disclosure:** Maintained as a portfolio-wide reference governance artifact mapped to **ISO/IEC 42001:2023 (AIMS)** (Clauses 8.2, 8.4 & Annex A.6.2.6, A.8.2–A.8.4, A.9.2–A.9.4), **ISO 37000:2021** (Governance of Organizations), **ISO 37002** (Whistleblowing Management), **EU AI Act (Regulation (EU) 2024/1689, Articles 14 & 86)**, **PRC PIPL (Article 24)**, **Hong Kong PCPD Model Personal Data Protection Framework (2024 — Areas 2 & 4)**, **Hong Kong PDPO (Cap. 486)**, **Hong Kong Mediation Ordinance (Cap. 620)**, and **IAPP AIGP Domain IV (Governing AI Deployment and Use)**.  
> *Scope Note: References to ISO standards and statutory provisions denote technical control mapping and reference design patterns for open-source implementations only; they do not constitute organizational ISO certification or formal legal advice.*

- **Baseline Version:** `v2.1.0` | **Last Reviewed:** `2026-12-10`
- **Portfolio Scope:** **84 open-source repositories** indexed via [`llms.txt`](https://jackylawck.github.io/llms.txt) (Concise Index), [`llms-full.txt`](https://jackylawck.github.io/llms-full.txt) (Full Technical Ledger), and [`sitemap.xml`](https://jackylawck.github.io/sitemap.xml)
- **Maintainer & PGP Identity:** Jacky Law (羅子淇) | GPG Key ID `FFA3E47793F1CA32` ([keybase.io/jackylawck](https://keybase.io/jackylawck))

---

## 1. Human Oversight Governance Tiers (HITL / HOTL / HIC)

All AI-assisted sandboxes, regulatory lookup prototypes, and deterministic workflow templates in this portfolio operate under non-autonomous boundaries. Human oversight is structured across three operational tiers:

```text
+-------------------------------------------------------------------------+
|                  HUMAN OVERSIGHT GOVERNANCE HIERARCHY                   |
+-------------------------------------------------------------------------+
| 1. Human-in-the-Loop (HITL) — Pre-Action Sign-Off & Due-Process Gates   |
|    * Prototypes generate draft risk triage tags, statutory citations,   |
|      statistical outlier flags, or rubric checks strictly as advisory   |
|      inputs.                                                            |
|    * No binding HR, compensation, academic, legal, or governance action |
|      takes effect without authenticated human review and sign-off.      |
|                                                                         |
| 2. Human-on-the-Loop (HOTL) — Operational Monitoring & Intervention     |
|    * Designated process owners monitor retrieval relevance, override    |
|      rates, ACL drift logs, Point-of-No-Return warnings, and fairness   |
|      indicators during ongoing operation.                               |
|    * Reviewers retain immediate authority to pause execution, trigger   |
|      manual fallback, or route edge cases to blind inspection.          |
|                                                                         |
| 3. Human-in-Command (HIC) — Executive Override & Decommissioning        |
|    * Ultimate governance authority rests with executive leadership,     |
|      Supervisory Boards, and Board Risk or Audit Committees.            |
|    * Includes full authority to override outputs, suspend workflows,    |
|      or decommission a tool upon legal, ethical, or safety risk.        |
+-------------------------------------------------------------------------+
```

---

## 2. Prohibition of Fully Automated High-Stakes Decisions

- **Non-ADM Boundary:** No prototype, rubric sandbox, spreadsheet template, or cloud workflow in this portfolio is designed or authorized for deployment as a sole automated decision-making (ADM) mechanism for candidate rejection, disciplinary action, contract termination, compensation determination, academic grade penalization, or statutory entitlement adjudication.
- **Advisory AI vs. Deterministic Accountability:**
  - **AI-Assisted Reference Prototypes** (e.g., *hk-employment-ordinance*, *StaffHandbookRAG*, *TalentScout*, *hk-mediator-copilot*) serve strictly as informational lookup or synthetic testing aids and explicitly preserve human judgment and mediator neutrality.
  - **Deterministic Non-AI Workflows & Tools** (e.g., *EnterpriseDemo-SpeakUp-Mediation*, *EnterpriseDemo-CBPA*, *EnterpriseDemo-SafeDoc-Handover*, *EnterpriseDemo-MeritCalibration*, *EnterpriseDemo-DailyStaffAppraisal*, *OrgDemo-SpeakUp-Mediation*, *OrgDemo-CouncilCOI*, *OrgDemo-PeerAppraisal-Mediation*) contain zero machine learning or profiling models and are formally documented as **Out of Scope** under EU AI Act Art. 3(1) & Recital 12 and ISO/IEC 42001:2023. Even outside AI scope, they embed mandatory human checkpoints:
    - Multi-tier human sign-off and raw-score preservation alongside deterministic overrides (e.g., `SupQ08` preserved beside `SupQ08_Eff = 0` in *CBPA*).
    - Small-sample calibration guardrails routing Tier 2 (`5 ≤ N ≤ 9`) A-grade candidates to a cross-team calibration pool and requiring written substantiation plus skip-level review for Tier 3 (`N ≤ 4`) extreme ratings (`A/B/E/F`), alongside human review of Rank Pay Cap overflow bonuses (*MeritCalibration*).
    - Programmatic bilateral due-process closure locks (*Audi Alteram Partem*) preventing unilateral penalty closure without a recorded respondent statement (*OrgDemo-PeerAppraisal-Mediation*).
  - **Downstream Modification Warning:** Grafting an external LLM onto any deterministic workflow (such as automated commentary analysis in *OrgDemo-PeerAppraisal-Mediation* or pay modeling in *MeritCalibration*) voids its Non-AI exclusion and places full high-risk human oversight duties on the modifying deployer.
  - **Accountability Principle:** Legal, fiduciary, and managerial accountability rests 100% with designated human decision-makers in the adopting organization.

---

## 3. Escalation, Blind Review & Conflict-of-Interest (COI) Protocol

```text
[ Advisory Triage / Deterministic Rule Check / Anomaly Detection ]
       |
       v (Low Confidence, Outlier, Small-Sample Extreme, or Audit Warning)
[ Tier 1: Independent Human Blind Review / Calibration Pool ]
       | (Primary source records inspected with system rationale masked;
       |  de-identified [Member-A/B/C] dossiers or cross-team calibration)
       |
       +--> [ COI Gate: Implicates Reviewing HR, Secretariat, or Council? ]
       |         |
       |         +--> YES --> [ Fail-Closed Isolation & Direct Bypass ]
       |                      (M365 Boss_Only_Cases / Google Workspace
       |                       Supervisory_Board_Only_Cases / Recursive
       |                       Drive v3 PRIVATE Lock to Executive / Board)
       |
       v (Contested Finding, Bilateral Disagreement, or Compliance Risk)
[ Tier 2: Governance, Skip-Level & Due-Process Review ]
       | (Audi Alteram Partem respondent statement + verification against
       |  HK PDPO, Cap. 57, Cap. 201, EOC Ordinances, PIPL & ISO 42001)
       |
       v (Unresolved Workplace, Academic, or Council Dispute)
[ Tier 3: Voluntary ADR & Neutral Mediation ] (HK Mediation Ordinance Cap. 620)
```

- **Threshold, Small-Sample & Operational Exception Escalation:**
  - *AI & RAG Prototypes:* Any advisory output falling below the configured retrieval confidence threshold (e.g., `cos θ < 0.82`) or flagging a protected-ground proxy halts synthesis and routes directly to manual inspection.
  - *Small-Sample & Outlier Triage:* Tier 2 (`5 ≤ N ≤ 9`) A-grade nominations route as a non-breach prompt to a 15–20 person cross-team calibration pool and Tier 3 (`N ≤ 4`) extreme ratings require skip-level sign-off (*MeritCalibration*); statistical dispersion outliers (within-rater centering, sample SD, MAD) trigger de-identified case dossiers rather than automated score deductions (*OrgDemo-PeerAppraisal-Mediation*).
  - *Point-of-No-Return Operational Escalation:* When a document handover fails *after* reviewer notification has been dispatched, *EnterpriseDemo-SafeDoc-Handover* escalates an `Audit Warning` to human administrators instead of performing an automated rollback that would trigger duplicate-notification storms.
- **De-Biased Blind Review:** To mitigate automation bias and anchoring bias, Tier 1 reviewers inspect primary source records, raw employee submissions, or de-identified dossiers (`[Member-A/B/C]`) before viewing system-generated summaries, statistical flags, or triage tags.
- **Cross-Ecosystem Conflict-of-Interest (COI) Isolation:**
  - *Microsoft 365 (`EnterpriseDemo-SpeakUp-Mediation`):* Cases implicating HR automatically bypass HR queues into a broken-inheritance list (`Boss_Only_Cases`) with direct Teams notification to executive leadership and `Secure Outputs` log redaction.
  - *Google Workspace (`OrgDemo-SpeakUp-Mediation` & `OrgDemo-CouncilCOI`):* Fail-closed COI regex whitelisting isolates management/secretariat cases into `Supervisory_Board_Only_Cases`, while council conflict recusals trigger verified-email checks and recursive Drive API v3 `PRIVATE` folder locking with 6-hour automated ACL drift remediation.

---

## 4. Individual Explanation, Due Process & Mediation Redress

To support procedural fairness across applicable jurisdictions — including **Hong Kong PDPO (Cap. 486, DPP1, DPP2, DPP6)** and **HK PCPD Model Framework (2024, Area 4)**, **PRC PIPL (Article 24)** for cross-border HR operations, and **EU AI Act Article 86 / GDPR Article 22** (where EU scope applies) — adopting organizations implementing these reference patterns should enforce four redress controls:

- **Clear Human Explanation:** Affected individuals should receive plain-language explanations of the evaluation criteria, deterministic rule weights (e.g., 2D merit matrices or appraisal formulas), written substantiation for extreme small-sample ratings, and statutory or policy clauses relied upon in any decision affecting them.
- **Right to Be Heard (*Audi Alteram Partem*):** Before finalizing any adverse anomaly, peer-dispute, or governance finding, affected parties must be afforded an opportunity to review de-identified facts and submit a formal response (modeled programmatically via the bilateral closure lock in *OrgDemo-PeerAppraisal-Mediation*).
- **Formal Human Re-Evaluation (Recommended Reference SLA):**
  - Organizations are recommended to provide a formal manual review window (e.g., within **14 calendar days** of receiving an assessed outcome).
  - Re-evaluation should be conducted by an independent human reviewer or calibration committee not involved in the initial assessment cycle.
- **Voluntary Mediation Pathway (ADR):**
  - For contested workplace, academic, or organizational governance matters, adopters should offer a voluntary, neutral mediation option prior to formal disciplinary or legal escalation.
  - Consistent with the **Hong Kong Mediation Ordinance (Cap. 620)**, mediation communications operate on a confidential, "without prejudice" basis and are institutionally segregated from formal HR personnel files.

---

## 5. Auditability & Four-Tier Logging Boundaries (ISO/IEC 27001 & ISO/IEC 42001)

Logging and retention of human oversight actions follow the portfolio's four-tier runtime architecture aligned with [`../SECURITY.md`](../SECURITY.md) and [`./DATA_LINEAGE.md`](./DATA_LINEAGE.md):

- **Tier 1 — Offline Zero-Data-Retention Client Sandboxes & Spreadsheets:** Static browser tools and macro-free workbooks (e.g., *Laboris*, *MeritCalibration* sandbox) execute strictly in local volatile memory or user-controlled local storage and retain zero server-side logs. Where corporate audit trails are required, reviewers export sanitized summaries (with CSV formula-injection neutralization) into internal enterprise risk or HR compliance registers under corporate retention schedules.
- **Tier 2 — Zero-Relay BYOK Client Connectors (*DeepGate-Zero*):** Enforces active client-side `safety_check` refusal retraction and RAM-only session state with zero local persistence and zero proxy logs. Because prompts transit directly to the upstream provider's official API under the user's own API key, **local zero-storage does not equal cloud zero-retention**; enterprise adopters requiring centralized oversight logs should deploy a tenant-controlled gateway instead.
- **Tier 3 — Customer-Managed Cloud Tenant Workflows (M365 & Google Workspace):**
  - *Microsoft 365:* Human overrides, Entra ID authenticated approvals, UTC timestamps, dual-version handover snapshots (`Governance_Delivery_Log`), optional read-only PDF archives (*MeritCalibration*), and escalation outcomes reside exclusively within the adopting organization's own tenant under broken-inheritance RBAC (`Boss_Only_Cases`, `7_Archived`), `Secure Outputs` redaction, and adopter-configured Microsoft Purview retention policies.
  - *Google Workspace:* Enforces `LockService` + `SpreadsheetApp.flush()` atomic commits, zero-plaintext cloud logs, Drive API v3 recursive isolation with 6-hour ACL drift remediation, daily out-of-band SHA-256 hash-chain witnessing (*tamper-evident* rather than *tamper-proof* against malicious global tenant administrators), and 90-day PDPO redaction with Drive v3 permanent deletion and `TERM_HMAC_KEY` crypto-shredding.
  - Adopting organizations are recommended to review override and escalation patterns semi-annually to detect rubric drift or recurring control gaps.
- **Tier 4 — Local Enterprise RAG & MCP Audit Gateways:** Air-gapped local RAG prototypes preserve source-grounding citations without caching raw uploads, while *mcd-privacy-audit-gateway* records runtime PII-masked tool calls in tenant-hosted SHA-256 hash-chained Azure audit logs.

---

## 6. Companion Portfolio Governance Baselines

- **Model & System Card:** [`../MODEL_CARD.md`](../MODEL_CARD.md)
- **Security & CVD Policy:** [`../SECURITY.md`](../SECURITY.md)
- **Algorithmic Risk Assessment:** [`./RISK_ASSESSMENT.md`](./RISK_ASSESSMENT.md)
- **Lifecycle & Change Control:** [`./LIFECYCLE_MANAGEMENT.md`](./LIFECYCLE_MANAGEMENT.md)
- **Data Lineage & Retention:** [`./DATA_LINEAGE.md`](./DATA_LINEAGE.md)
