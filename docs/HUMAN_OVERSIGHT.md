# Human Oversight, Escalation & Redress Framework

> **Control-Mapping & Scope Disclosure:** Maintained as a reference governance artifact mapped to **ISO/IEC 42001:2023 (AIMS)** (Clauses 8.2, 8.4 & Annex A.6.2.6, A.8.2–A.8.4, A.9.2–A.9.4), **ISO 37002** (Whistleblowing Management), **EU AI Act (Regulation (EU) 2024/1689, Articles 14 & 86)**, **PRC PIPL (Article 24)**, **Hong Kong PCPD Model Personal Data Protection Framework (2024 — Areas 2 & 4)**, **Hong Kong PDPO (Cap. 486)**, **Hong Kong Mediation Ordinance (Cap. 620)**, and **IAPP AIGP Domain IV (Governing AI Deployment and Use)**.  
> *Scope Note: References to ISO standards and statutory provisions denote technical control mapping and reference design patterns for open-source prototypes only; they do not constitute organizational ISO certification or formal legal advice.*

---

## 1. Human Oversight Governance Tiers (HITL / HOTL / HIC)

All AI-assisted sandboxes, regulatory lookup prototypes, and deterministic workflow templates in this portfolio operate under non-autonomous boundaries. Human oversight is structured across three operational tiers:

```text
+------------------------------------------------------------------------+
|                 HUMAN OVERSIGHT GOVERNANCE HIERARCHY                   |
+------------------------------------------------------------------------+
| 1. Human-in-the-Loop (HITL) — Pre-Action Sign-Off                      |
|    * Prototypes generate draft risk triage tags, statutory citations,  |
|      or rubric bias indicators strictly as advisory inputs.            |
|    * No binding HR, legal, or governance action takes effect without   |
|      explicit human review and authenticated sign-off.                 |
|                                                                        |
| 2. Human-on-the-Loop (HOTL) — Operational Monitoring & Intervention    |
|    * Designated process owners monitor retrieval relevance, rule       |
|      override rates, and fairness indicators during ongoing operation. |
|    * Reviewers retain immediate authority to pause execution, trigger  |
|      manual fallback, or route edge cases to blind inspection.         |
|                                                                        |
| 3. Human-in-Command (HIC) — Executive Override & Decommissioning       |
|    * Ultimate governance authority rests with executive leadership     |
|      and Board Risk or Audit Committees.                               |
|    * Includes full authority to override outputs, suspend workflows,   |
|      or decommission a tool upon legal, ethical, or safety risk.       |
+------------------------------------------------------------------------+
```

---

## 2. Prohibition of Fully Automated High-Stakes Decisions

- **Non-ADM Boundary:** No prototype, rubric sandbox, or workflow template in this repository is designed or authorized for deployment as a sole automated decision-making (ADM) mechanism for candidate rejection, disciplinary action, contract termination, compensation adjustment, or statutory entitlement determination.
- **Advisory vs. Deterministic Accountability:**
  - **AI-Assisted Reference Prototypes** (e.g., *hk-employment-ordinance*, *StaffHandbookRAG*, *TalentScout*, *hk-mediator-copilot*) serve strictly as informational lookup or synthetic testing aids and explicitly preserve human judgment and mediator neutrality.
  - **Deterministic Non-AI Workflows** (e.g., *EnterpriseDemo-SpeakUp-Mediation*, *EnterpriseDemo-CBPA*, *EnterpriseDemo-DailyStaffAppraisal*) contain zero machine learning or profiling models and are documented as out of scope under EU AI Act Art. 3(1) and ISO/IEC 42001; they nevertheless embed mandatory multi-tier human sign-off, transparent arithmetic weights, and substantiation overrides (such as preserving raw `SupQ08` alongside `SupQ08_Eff = 0` in *CBPA*).
  - **Accountability Principle:** Legal, fiduciary, and managerial accountability rests 100% with designated human decision-makers in the adopting organization.

---

## 3. Escalation, Blind Review & Conflict-of-Interest (COI) Protocol

```text
[ Advisory Triage / Deterministic Rule Check ]
       |
       v (Below Retrieval Threshold, Borderline Margin, or Protected-Ground Flag)
[ Tier 1: Independent Human Blind Review ]
       | (Primary source records inspected with system rationale masked)
       |
       +--> [ COI Gate: Implicates Reviewing HR / Line Owner? ]
       |         |
       |         +--> YES --> [ Direct Bypass to Managing Director / Audit Committee ]
       |
       v (Contested Finding or Residual Compliance Risk)
[ Tier 2: Governance & Compliance Review ]
       | (Verification against HK PDPO, Cap. 57, EOC Cap. 480/487/527/602, PIPL & ISO 42001)
       |
       v (Unresolved Workplace or Governance Dispute)
[ Tier 3: Voluntary ADR & Workplace Mediation ] (HK Mediation Ordinance Cap. 620)
```

- **Threshold & Anomaly Escalation:** Any advisory output falling below the adopting team's configured retrieval confidence threshold (e.g., `0.82` cosine similarity in local RAG prototypes), landing within a borderline appraisal margin, or flagging a statutory protected-ground proxy halts automated synthesis and routes directly to manual inspection.
- **De-Biased Blind Review:** To mitigate automation bias and anchoring bias, Tier 1 reviewers inspect primary source documents or raw employee submissions before viewing system-generated summaries, citations, or triage tags.
- **Conflict-of-Interest (COI) Bypass:** Consistent with ISO 37002 and the *EnterpriseDemo-SpeakUp-Mediation* reference architecture, any escalated HR or whistleblowing case implicating the reviewing HR function automatically bypasses HR queues and routes into an isolated list (`Boss_Only_Cases`) with direct notification to executive leadership or an independent oversight committee.

---

## 4. Individual Explanation, Re-Evaluation & Mediation Redress

To support procedural fairness across applicable jurisdictions — including **Hong Kong PDPO (Cap. 486, DPP1, DPP2, DPP6)** and **HK PCPD Model Framework (2024, Area 4)**, **PRC PIPL (Article 24)** for cross-border HR operations, and **EU AI Act Article 86 / GDPR Article 22** (where EU scope applies) — adopting organizations implementing these reference patterns should enforce three redress controls:

- **Clear Human Explanation:** Affected individuals should receive plain-language explanations of the evaluation criteria, deterministic rule weights, and statutory or policy clauses relied upon in any decision affecting them.
- **Formal Human Re-Evaluation (Recommended Reference SLA):**
  - Organizations are recommended to provide a formal manual review window (e.g., within **14 calendar days** of receiving an assessed outcome).
  - Re-evaluation should be conducted by an independent human reviewer who was not involved in the initial assessment cycle.
- **Voluntary Mediation Pathway (ADR):**
  - For contested workplace or governance matters, organizations adopting these reference frameworks should offer a voluntary, neutral workplace mediation option prior to formal disciplinary or legal escalation.
  - Consistent with the **Hong Kong Mediation Ordinance (Cap. 620)**, mediation communications operate on a confidential, "without prejudice" basis and are institutionally segregated from formal HR personnel files.

---

## 5. Auditability & Execution-Tier Logging Boundaries (ISO/IEC 27001 & ISO/IEC 42001)

Logging and retention of human oversight actions follow each project's architectural boundary, aligned with `SECURITY.md` and `docs/DATA_LINEAGE.md`:

- **Enterprise Tenant Deployments (M365 Reference Workflows & Azure Audit Gateways):** Human overrides, Entra ID authenticated approvals, UTC timestamps, and escalation outcomes are recorded exclusively within the adopting organization's own tenant using tamper-evident controls (read-only SharePoint archival locks such as `7_Archived` in *CBPA*, broken-inheritance RBAC, Power Automate `Secure Outputs` log redaction, and SHA-256 hash-chained logs in *MCD Privacy Audit Gateway*). Adopting organizations are recommended to review override patterns semi-annually to detect rubric drift or recurring control gaps.
- **Zero-Relay BYOK Client Connectors (*DeepGate Zero*):** Enforces active client-side `safety_check` refusal retraction and RAM-only session state with zero local persistence and zero proxy logs. Because prompts transit directly to the upstream provider's official API under the user's own API key, **local zero-storage does not equal cloud zero-retention**; enterprise adopters requiring centralized prompt governance should route through a tenant-controlled gateway instead.
- **Offline Zero-Data-Retention Client Sandboxes:** Static browser tools execute strictly in local volatile memory or user-controlled local storage and retain zero server-side logs. Where corporate audit trails are required, reviewers export sanitized assessment summaries into their internal enterprise risk or compliance registers under corporate retention schedules.
