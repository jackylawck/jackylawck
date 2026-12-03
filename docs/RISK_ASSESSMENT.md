# Algorithmic Impact & Risk Assessment Baseline (AIA / RMF)

> **Control-Mapping & Scope Disclosure:** Maintained as a reference governance artifact mapped to **ISO/IEC 42001:2023 (AIMS)** (Clauses 6.1, 8.2, 8.3, 8.4, 9.1 & Annex A.5, A.6, A.7, A.8, A.9), **ISO/IEC 27001:2022** (Controls A.8.10, A.8.28, A.8.32), **ISO/IEC 27701** (2019 Annex A.7.4 / 2025 Privacy Controls), **NIST AI RMF 1.0 (GOVERN, MAP, MEASURE, MANAGE)**, **EU AI Act (Regulation (EU) 2024/1689)**, **PRC PIPL**, **Hong Kong PDPO (Cap. 486)**, **Hong Kong PCPD Model Personal Data Protection Framework (2024)**, and **IAPP AIGP Domains II, III & IV**.  
> *Scope Note: References to ISO standards and statutory provisions denote technical control mapping for open-source reference prototypes only; they do not constitute formal organizational certification, legal advice, or regulated actuarial advice.*

---

## 1. Context, Architectural Scope & Regulatory Classification (NIST MAP 1.1 / ISO/IEC 42001 Clauses 6.1 & 8.4)

- **In-Scope Portfolio:** AI-assisted regulatory lookup prototypes, local RAG knowledge prototypes, synthetic rubric-testing sandboxes, MCP security gateway prototypes, and direct-connect BYOK LLM clients — including *PCPD_ai_protection_framework_rag*, *hk-dpo-ai-governance_rag*, *hk-employment-ordinance*, *EnterpriseDemo-StaffHandbookRAG*, *EnterpriseDemo-ChargeCodeAssistant*, *EnterpriseDemo-eHRPAlign*, *hk-mediator-copilot*, *mcd-privacy-audit-gateway*, *TalentScout*, and *DeepGate-Zero*.
- **Deterministic Non-AI Portfolio Exclusion:** Purely rule-based software, media codecs, numerical physics sandboxes, and deterministic enterprise M365 reference workflows (including *SlimVid*, *KidsPrepDictate*, *SpeakFlow*, *Laboris*, *Talentbridge*, *Veracity*, *Veritas*, *NatureCompass*, *EnterpriseDemo-SpeakUp-Mediation*, *EnterpriseDemo-CBPA*, and *EnterpriseDemo-DailyStaffAppraisal*) contain zero machine learning or probabilistic inference models and are documented as **Out of Scope** under EU AI Act Article 3(1) and ISO/IEC 42001:2023, as detailed in `llms.txt`.
- **Core Technology Paradigms:**
  - *Air-Gapped / Local Retrieval:* Hybrid FAISS + BM25 (RRF) local RAG paired with deterministic addendum overrides and source-grounding checks.
  - *Zero-Relay BYOK Client (*DeepGate-Zero*):* Static, RAM-only frontend connecting directly to an allowlisted official API endpoint without proxy hosting or telemetry.
- **Regulatory Scope Assessment:**
  - **EU AI Act (Regulation (EU) 2024/1689):**
    - *Governance Lookup & Reference Sandboxes (e.g., PCPD / HK-DPO RAG, hk-employment-ordinance, StaffHandbookRAG):* Operate strictly as informational regulatory and policy lookup prototypes affecting no natural-person employment outcomes; outside **Annex III Point 4 (Employment)**.
    - *Synthetic HR Bias Sandboxes (e.g., TalentScout):* Restricted strictly to synthetic testing and fairness demonstration. Live enterprise deployment for candidate screening or natural-person profiling is explicitly prohibited; any real-world deployment performing natural-person recruitment scoring would constitute a **High-Risk AI System** under Annex III Point 4 and cannot rely on **Article 6(3)** procedural derogations.
    - *Zero-Relay BYOK Interfaces (*DeepGate-Zero*):* Functions solely as an independent, unofficial client interface rather than a GPAI model provider or deployer of an enterprise automated decision system; adopting organizations remain responsible for classifying their downstream use cases.
  - **Hong Kong PCPD (2024), HK DPO & Cross-Border PIPL Alignment:** Mapped against the four core areas of the 2024 PCPD Model Framework (Governance, Risk & Human Oversight, System Management, Stakeholder Communication), HK Digital Policy Office (DPO) risk-tiering principles, HK PDPO (Cap. 486), and PRC PIPL (including Art. 24 ADM safeguards where cross-border HR contexts apply).

---

## 2. Risk Appetite & Scoring Methodology (NIST GOVERN 1.2 / ISO/IEC 42001 Clause 8.2)

Risk is evaluated across a standard 5×5 matrix as the product of **Severity (1–5)** and **Likelihood (1–5)**:

$$\text{Risk Score} = \text{Severity} \times \text{Likelihood}$$

| Risk Rating | Score Band | Governance Action & Acceptance Criteria |
| :--- | :---: | :--- |
| **Low** | **1–4** | Acceptable under baseline technical controls; reviewed during periodic governance checks. |
| **Medium** | **5–9** | Tolerable only with documented procedural controls, clear boundary disclosures, and human verification. |
| **High** | **10–14** | Requires active risk-treatment controls, pre-action HITL gatekeeping, and targeted control testing. |
| **Critical** | **15–25** | Unacceptable for deployment; triggers fail-closed halt until architectural controls reduce residual risk. |

---

## 3. Risk Assessment & Control Matrix (ISO/IEC 42001 Clauses 8.2–8.4, Annex A.5 & NIST MEASURE / MANAGE)

| Risk ID | Hazard / Failure Mode | Inherent Risk (S × L) | Control Mechanism & Technical Guardrail | Standard & Statutory Mapping | Residual Risk (S × L) |
| :--- | :--- | :---: | :--- | :--- | :---: |
| **R-01** | **Rubric & Proxy Bias:** Disproportionate scoring patterns disadvantaging protected groups across HK EOC statutory grounds (Sex, Disability, Family Status, Race) or broader fairness proxies (such as age). | **Critical**<br>(4 × 4 = 16) | • Explicitly prohibits live autonomous candidate screening or profiling.<br>• Strips demographic proxy fields during synthetic rubric testing (*TalentScout*).<br>• Runs pre-release Four-Fifths Rule (Disparate Impact Ratio ≥ 0.80) checks on synthetic benchmark sets.<br>• Requires blind human review for borderline cases. | ISO 42001 A.5.2, A.5.4, A.7.4<br>NIST MEASURE 2.11<br>HK EOC (Cap. 480, 487, 527, 602) | **Low**<br>(2 × 2 = 4) |
| **R-02** | **Statutory Hallucination & Citation Error:** Unsupported or inaccurate lookup summaries on Hong Kong labor law (e.g., Cap. 57 continuous contract rules) or AI regulations. | **High**<br>(4 × 3 = 12) | • Local RAG grounded exclusively in authoritative statutory corpora; explicitly marked informational only (not legal advice).<br>• Configurable retrieval threshold (e.g., cos θ ≥ 0.82 in local RAG prototypes); suppresses synthesis below threshold and links directly to primary legislation.<br>• Mandatory clause-level citations for independent human verification. | ISO 42001 A.6.2.4, A.8.2<br>NIST MANAGE 2.2 | **Low**<br>(2 × 2 = 4) |
| **R-03** | **Prompt Injection & Guardrail Bypass:** Crafted inputs attempting to override system instructions, extract prompts, or bypass deterministic rule checks. | **High**<br>(4 × 3 = 12) | • Deterministic input sanitization and binary-file rejection prior to retrieval or API dispatch.<br>• Structural separation between system instructions and user inputs.<br>• Strict CSP (`default-src 'none'` / `'self'`): zero outbound APIs for offline sandboxes; strict endpoint allowlist (`https://api.deepseek.com`) and active `safety_check` refusal retraction for *DeepGate-Zero*.<br>• Pre-release adversarial testing against OWASP Top 10 for LLM Applications. | ISO 42001 A.6.2.5, A.6.2.6<br>ISO 27001 A.8.28<br>OWASP LLM01<br>NIST MANAGE 1.3 | **Medium**<br>(3 × 2 = 6)<br>*Inherent LLM limitation; mitigated via HITL & non-ADM scope.* |
| **R-04** | **Local PII Exposure & Unintended Persistence:** Accidental entry or local retention of raw personal identifiers or confidential corporate records. | **Critical**<br>(5 × 3 = 15) | • Volatile in-memory client execution with zero backend servers or analytics telemetry.<br>• Deterministic regex/pattern PII masking (*Prompt-Off*, *Talentbridge*, *MCD Privacy Audit Gateway*) and `sk-` secret DLP scanning (*DeepGate-Zero*), paired with explicit warnings against inputting raw PII.<br>• Fail-closed error handling without writing raw memory dumps to disk. | ISO 27001 A.8.10<br>ISO 27701 A.7.4<br>HK PDPO (Cap. 486 DPP2, DPP4)<br>PRC PIPL | **Low**<br>(2 × 2 = 4) |
| **R-05** | **Automation Bias & Uncritical Reliance:** Reviewers rubber-stamping prototype risk tags, draft summaries, or mediation prep notes without independent human judgment. | **High**<br>(3 × 4 = 12) | • Outputs clearly labeled as provisional advisory drafts with confidence or scope disclaimers.<br>• Tier 1 blind review of primary documents prior to viewing system tags.<br>• Mandatory human rationale and sign-off before entry into corporate risk registers.<br>• COI bypass routing mapped to ISO 37002 where reviewing HR owners are implicated. | ISO 42001 A.9.2, A.9.3<br>EU AI Act Art. 14<br>PRC PIPL Art. 24<br>HK PCPD 2024 Area 2<br>NIST GOVERN 3.1 | **Medium**<br>(3 × 2 = 6)<br>*Human-factor risk; requires ongoing reviewer training.* |
| **R-06** | **Statutory & Regulatory Drift:** Legislative amendments (e.g., Cap. 57 revisions, EU AI Act enforcement milestones, updated PCPD/DPO/CAC guidance) rendering local corpora stale. | **Medium**<br>(3 × 3 = 9) | • Explicit legislative version pinning and deterministic addendum override layers (*StaffHandbookRAG*).<br>• Periodic corpus checks against HKeL, EUR-Lex, PCPD, and DPO updates alongside automated CI regression checks.<br>• Semantic versioning (`vMAJOR.MINOR.PATCH`) and target 60-day deprecation notices for obsolete prototypes. | ISO 42001 Clause 9.1, A.6.2.6<br>ISO 27001 A.8.32<br>NIST MEASURE 2.6 | **Low**<br>(2 × 2 = 4) |
| **R-07** | **BYOK Upstream Transit & Cloud Retention Misconception (*DeepGate-Zero*):** Users assuming local zero-storage equals cloud zero-retention, or pasting sensitive files into external API calls. | **High**<br>(4 × 3 = 12) | • Prominent architectural disclosure: *local zero-storage does not equal cloud zero-retention*.<br>• RAM-only private JS closure key custody, `bfcache` disabled, 15-minute idle auto-wipe, 512 KB plain-text cap (no persistent cloud Files API), and `sk-` DLP blocking.<br>• Adopting enterprises requiring centralized prompt retention control are advised to route via a tenant-managed gateway instead. | ISO 42001 A.8.2, A.10.2<br>ISO 27001 A.5.19<br>HK PCPD 2024 Area 3 & 4 | **Medium**<br>(3 × 2 = 6)<br>*Upstream API retention is governed by provider terms.* |

---

## 4. Ongoing Monitoring, Benchmarking & Escalation (ISO/IEC 42001 Clause 9.1)

1. **Pre-Release & Periodic Bias Benchmarking:** Because client-side tools do not collect live demographic attributes, fairness checks (including the Four-Fifths Rule ≥ 0.80 reference threshold across synthetic cohorts in *TalentScout*) are run during pre-release verification in open-source maintenance (with quarterly regression cycles recommended for enterprise adopters). Any benchmark failure halts release promotion until root-cause remediation is verified.
2. **Tiered Auditability & Evidence Boundaries (Aligned with `docs/DATA_LINEAGE.md`):**
   - *Enterprise Tenant Deployments (M365 Reference Workflows & Azure Audit Gateways):* Risk overrides, Entra ID authenticated approvals, and gateway checks are logged inside the adopting organization's own tenant using tamper-evident mechanisms (read-only SharePoint archival locks, SHA-256 hash chains in *MCD Privacy Audit Gateway*, and Power Automate `Secure Outputs`).
   - *Zero-Relay BYOK Client Connectors (*DeepGate-Zero*):* Enforces RAM-only session custody and zero proxy logging; upstream API activity remains under the user's own provider account and Terms of Service.
   - *Offline Zero-Retention Browser Sandboxes:* Retain zero server-side telemetry or logs; reviewers export sanitized assessment briefs into internal corporate risk registers where audit preservation is required.
3. **Residual Risk Escalation:** Any confirmed High or Critical residual risk finding, guardrail bypass, or statutory discrepancy halts system use immediately and escalates to the repository maintainer (in open-source stewardship) or the adopting organization's Risk Committee and Lead Governance Auditor, following the disclosure and oversight protocols in `SECURITY.md` and `docs/HUMAN_OVERSIGHT.md`.
