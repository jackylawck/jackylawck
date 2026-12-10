# Model & System Card: AI Governance, Local RAG & BYOK Reference Portfolio

> **Control-Mapping & Scope Disclosure:** Maintained as a portfolio-wide reference transparency artifact mapped to **ISO/IEC 42001:2023 (AIMS)** (Clauses 6.1, 8.2, 8.4, 9.1, 10.2 and Annex A.5, A.6, A.8, A.9), **ISO/IEC 27001:2022**, **ISO/IEC 27701**, **IAPP AIGP Domain III (Governing AI Development) & Domain IV (Governing AI Deployment and Use)**, the **EU AI Act (Regulation (EU) 2024/1689)**, **PRC PIPL (Article 24)**, **Hong Kong PDPO (Cap. 486)**, **Hong Kong PCPD Model Personal Data Protection Framework (2024)**, and **Hong Kong Digital Policy Office (DPO)** GenAI guidelines.  
> *Scope Note: All repositories documented here are control-mapped open-source reference prototypes and educational sandboxes. References to ISO standards and statutory provisions denote technical control alignment only and do not constitute organizational ISO certification, formal legal advice, or regulated actuarial advice.*

---

## 1. Portfolio Metadata & Architectural Taxonomy

- **Document Scope:** Portfolio-wide Model & System Card covering AI-assisted prototypes, BYOK LLM interfaces, MCP security gateways, and deterministic non-AI scope exclusions across **84 open-source repositories** under `github.com/jackylawck`
- **Version:** `v2.1.0` (Portfolio Reference Governance Baseline)
- **Maintainer:** Jacky Law (羅子淇) | F.I.H.R.M.(HK) · FHKIoD · MHKCS · GBA Mediator · Triple-ISO Lead Auditor (ISO 42001 / 27701 / 27001)
- **Last Reviewed:** `2026-12-10`
- **Machine-Readable Indexes:** [`llms.txt`](https://jackylawck.github.io/llms.txt) (Concise Index) · [`llms-full.txt`](https://jackylawck.github.io/llms-full.txt) (Full 84-Repo Technical Ledger)
- **Cryptographic Provenance:** Release commits signed via PGP Key ID `FFA3E47793F1CA32` ([keybase.io/jackylawck](https://keybase.io/jackylawck))
- **License:** Open-source reference artifacts (repository-specific licenses apply, primarily MIT / Apache 2.0)

### 1.1 Architectural Partitioning (In-Scope vs. Non-AI Excluded Systems)

| Architectural Category | Representative Repositories | Core Paradigm & Execution Boundary |
| :--- | :--- | :--- |
| **A. Local RAG & Document Prototypes (In-Scope)** | *EnterpriseDemo-ChargeCodeAssistant*, *EnterpriseDemo-StaffHandbookRAG*, *EnterpriseDemo-eHRPAlign*, *PCPD_ai_protection_framework_rag*, *hk-dpo-ai-governance_rag*, *hk-employment-ordinance* | Local FAISS + BM25 (RRF) semantic retrieval or volatile-memory multimodal normalization with deterministic addendum overrides and source-grounding checks. Air-gapped from external third-party LLM relays by design. |
| **B. Synthetic Evaluation & Assistive Sandboxes (In-Scope)** | *TalentScout*, *hk-mediator-copilot*, *ai-align*, *finbrief* | Controlled rubric bias-testing sandboxes, structured mediation prep aids, and governance triage prototypes. Strictly advisory; prohibited from autonomous employment, educational, or legal decision-making. |
| **C. Zero-Relay BYOK Client & MCP Audit Gateway (In-Scope)** | *DeepGate-Zero*, *mcd-privacy-audit-gateway* | *DeepGate-Zero*: RAM-only static frontend connecting directly to an allowlisted official API (`https://api.deepseek.com`) with zero proxy hosting. *MCD Privacy Audit Gateway*: Bidirectional MCP PII-masking proxy with SHA-256 hash-chained Azure audit logs. |
| **D. Deterministic Non-AI Tools, M365 & Google Workspace Workflows (Out of Scope)** | *EnterpriseDemo-SpeakUp-Mediation*, *EnterpriseDemo-CBPA*, *EnterpriseDemo-SafeDoc-Handover*, *EnterpriseDemo-MeritCalibration*, *EnterpriseDemo-DailyStaffAppraisal*, *EnterpriseDemo-DOIS*, *OrgDemo-SpeakUp-Mediation*, *OrgDemo-CouncilCOI*, *OrgDemo-PeerAppraisal-Mediation*, *SlimVid*, *KidsPrepDictate*, *SpeakFlow*, *Laboris*, *Talentbridge*, *NatureCompass*, *Lawgic*, *JAR-QubitLab* | Purely rule-based, media-codec, numerical-physics, macro-free spreadsheet, or low-code workflow architectures containing **zero machine learning or probabilistic inference models**. Formally documented as **Out of Scope** under EU AI Act Art. 3(1) & Recital 12, ISO/IEC 42001:2023, and PRC CAC GenAI rules (see [`llms-full.txt`](https://jackylawck.github.io/llms-full.txt)). |

---

## 2. Intended Use & Scope Boundaries (ISO/IEC 42001 Annex A.8.2 & A.9.4)

### 2.1 Intended Scope
- **Pre-Procurement & Governance Triage:** Demonstrating structured AI privacy pre-audits, risk tiering, and vendor due-diligence controls prior to commercial enterprise AI adoption.
- **Grounded Statutory & Policy Lookup:** Assisting HR, governance, and compliance practitioners in locating clauses across Hong Kong statutory frameworks, internal staff handbooks, and international AI standards with direct source citations.
- **Fairness & Control Demonstration:** Providing synthetic testing sandboxes (*TalentScout*) and privacy-preserving architecture patterns (*DeepGate-Zero*, *mcd-privacy-audit-gateway*) for executive education, auditing, and engineering reference.

### 2.2 Prohibited & Out-of-Scope Uses
- **No Autonomous Employment or High-Stakes Decisions:** Strictly prohibited from live candidate screening, CV ranking, automated rejections, employee surveillance, disciplinary determination, or statutory entitlement adjudication.
- **No Unassessed Downstream LLM Integration on Non-AI Workflows:** Grafting generative AI or LLMs onto deterministic workflows (such as analyzing student peer comments in *OrgDemo-PeerAppraisal-Mediation*, summarizing handovers in *SafeDoc-Handover*, or automating pay recommendations in *MeritCalibration*) invalidates their Non-AI scope exclusion and requires full high-risk re-assessment by the deployer.
- **No Unmasked Raw PII in Client/BYOK Prototypes:** Users are explicitly instructed not to input raw personal identifiers (such as HKID numbers, employee health records, or biometric data) into evaluation sandboxes or direct-connect BYOK sessions without prior sanitization.
- **No Production Use on Personal Cloud Accounts:** Customer-managed cloud templates (`EnterpriseDemo-*`, `OrgDemo-*`) must be deployed exclusively within organization-owned Microsoft 365 or Google Workspace tenants—never personal `@gmail.com` or academic sandbox accounts.
- **No Legal Advice or Conformity Certification:** Outputs serve solely as structured informational lookups and control references; they do not constitute formal legal advice, regulated actuarial advice, or accredited third-party conformity certification.

---

## 3. Regulatory Control Mapping & Risk Classification

| Standard / Legislation | Classification / Applicable Scope | Operational Control Pattern |
| :--- | :--- | :--- |
| **EU AI Act (Regulation (EU) 2024/1689)** | • *Deterministic Workflows & Tools:* **Out of Scope** (Art. 3(1) & Recital 12)<br>• *Lookup & Governance Sandboxes:* Outside **Annex III**<br>• *TalentScout (Synthetic Only):* Live natural-person screening prohibited<br>• *DeepGate-Zero:* Unofficial static BYOK interface (not a GPAI provider) | Lookup sandboxes affect no natural-person rights. Live deployment of *TalentScout* for candidate profiling would trigger **Annex III Point 4 (Employment)** High-Risk obligations (ineligible for Art. 6(3) derogations) and is prohibited. Downstream LLM integration into *OrgDemo-PeerAppraisal-Mediation* would similarly risk crossing into **Annex III Point 3 (Education)** scope. |
| **ISO/IEC 42001:2023 (AIMS)** | **Control-Mapped Reference:** Clauses 6.1, 8.2, 8.4, 9.1, 10.2 & Annex A.5, A.6, A.8.2, A.9.4 | Documents explicit intended/prohibited scope, risk tiering (`docs/RISK_ASSESSMENT.md`), human oversight tiers (`docs/HUMAN_OVERSIGHT.md`), lifecycle gates (`docs/LIFECYCLE_MANAGEMENT.md`), and corpus lineage (`docs/DATA_LINEAGE.md`). |
| **HK PCPD (2024) & HK DPO Guidelines** | **Four Core Areas** (Governance, Risk & Oversight, System Management, Stakeholder Communication) & **4-Tier Risk Triage** | Enforces deterministic input sanitization, mandatory Human-in-the-Loop sign-off, local-first execution where applicable, and explicit boundary disclosures. |
| **HK PDPO (Cap. 486) & PRC PIPL** | **PDPO DPP1–DPP6** & **PIPL Art. 24 (ADM Safeguards) / CAC 2024 Art. 5(2)** | Upholds data minimization, volatile in-memory execution, deterministic PII masking (*Talentbridge*, *Prompt-Off*), cross-border HR transfer consent controls (*CBPA*), and human explanation/re-evaluation pathways for adopting Data Users / Controllers. |
| **PRC CAC GenAI & Algorithm Rules** | **Not Applicable** (Non-public reference prototypes / Non-AI deterministic code) | Static sandboxes and deterministic workflows contain no generative AI or algorithmic recommendation and are not public Mainland services. Adopting multinational entities remain solely responsible for local compliance if deploying modified AI builds in Mainland China. |
| **HK EOC Statutory Ordinances** | **Cap. 480 (Sex), Cap. 487 (Disability), Cap. 527 (Family Status), Cap. 602 (Race)** | Strips demographic proxy fields and tests synthetic rubrics against the Four-Fifths Rule (Disparate Impact Ratio ≥ 0.80) during *TalentScout* fairness demonstrations. |

---

## 4. Technical Guardrails & Runtime Boundaries (ISO/IEC 42001 Clauses 8.2–8.4 & Annex A.6)

- **Mandatory Human-in-the-Loop (HITL) Sign-Off & Neutrality:** All generated risk classifications, draft summaries, and mediation preparation notes (*hk-mediator-copilot*) remain non-binding advisory drafts requiring independent human verification and preserving mediator neutrality under the Hong Kong Mediation Ordinance (Cap. 620).
- **Four-Tier Privacy & Runtime Isolation (Aligned with `SECURITY.md` & `docs/DATA_LINEAGE.md`):**
  - *Tier 1 — Offline & Local-Only Client Tools:* In-memory or user-controlled local execution under strict CSP (`default-src 'none'` / `'self'`, including zero-egress sandboxes and macro-free spreadsheets such as *MeritCalibration*), native Web Crypto encryption (PBKDF2/SHA-256/AES-GCM/ECDSA), and zero remote telemetry.
  - *Tier 2 — Zero-Relay BYOK Client (*DeepGate-Zero*):* Enforces private JS closure key custody (zero `localStorage`, `sessionStorage`, `IndexedDB`, Cookies, or Service Worker cache), `bfcache` disabled, 15-minute idle auto-wipe, 512 KB plain-text cap, `sk-` DLP blocking, and active `safety_check` refusal retraction. **Cloud Boundary Disclosure:** *Local zero-storage does not equal cloud zero-retention*; prompts transit directly from the user's browser to DeepSeek's official API under the user's own API key and provider terms.
  - *Tier 3 — Customer-Managed Cloud Tenant Workflows (`EnterpriseDemo-*` & `OrgDemo-*`):* Execute solely inside the adopting organization's Microsoft 365 or Google Workspace tenant with broken-inheritance RBAC isolation, `Secure Outputs` redaction, Point-of-No-Return handover guards, Drive API v3 6-hour ACL drift remediation, daily external SHA-256 hash-chain witnessing, and adopter-managed Purview / 90-day PDPO retention & crypto-shredding.
  - *Tier 4 — Air-Gapped Local RAG & MCP Audit Gateways:* Local FAISS/BM25 embeddings, volatile-memory document normalization, and optional tenant-hosted SHA-256 hash-chained audit logs (*mcd-privacy-audit-gateway*).
- **Configurable Confidence-Threshold Fallback & Addendum Overrides:** Local RAG prototypes support configurable similarity thresholds (e.g., `cos θ ≥ 0.82`) to suppress unsupported synthesis and link directly to primary legislation, paired with deterministic addendum override layers (*StaffHandbookRAG*) so updated policy circulars take precedence over static base embeddings.
- **Statutory Calibration Cadence:** In open-source stewardship, reference corpora and rule tables are updated on a trigger-based schedule upon major legislative or regulatory shifts (such as Cap. 57 revisions, EU AI Act milestones, or updated PCPD/DPO guidance). Enterprise adopters deploying these patterns internally are recommended to enforce scheduled quarterly statutory reviews.

---

## 5. Verification, Known Limitations & Incident Handling (ISO/IEC 42001 Clauses 9.1, 10.2 & Annex A.6.2)

### 5.1 Verification & Testing Controls
- **Deterministic Parity & Boundary Testing:** Rule-based engines are verified via zero-dependency automated test suites (e.g., `node:test` boundary suites in *EnterpriseDemo-MeritCalibration* validating small-sample tier transitions `N=4→5` and `N=9→10`, Rank Pay Cap clamping, rounding parity, and CSV formula-injection sanitization). *Scope Caveat:* Automated unit tests verify JavaScript rule engines and JSON SSOT parity—they do not validate uncached Excel cell recalculations or live upstream LLM behavior.
- **Fault-Injection Sandbox Validation:** Critical cloud tenant workflows undergo pre-sanitization fault-injection testing in isolated sandbox tenants (e.g., *EnterpriseDemo-SafeDoc-Handover* Tests 1–4 verifying SharePoint Shared Lock escalation, idempotent rollback, and Point-of-No-Return anti-duplication guards).
- **CI Security & Fairness Gates:** Static client tools incorporate automated CI checks enforcing strict CSP headers, absence of persistent storage calls, and `sk-` DLP patterns (*DeepGate-Zero*). *TalentScout* validates synthetic rubrics against the Four-Fifths Rule (Disparate Impact Ratio ≥ 0.80) using synthetic fixtures only.

### 5.2 Known Limitations & Residual Risks
- **Static Hosting HTTP Header Ceiling:** GitHub Pages does not support custom HTTP response headers (such as `Content-Security-Policy: frame-ancestors`, `Permissions-Policy`, or custom `HSTS` flags). Interactive demos compensate with strict `<meta>` CSP tags and zero external network calls; organizations self-hosting internally should enforce full HTTP security headers at the reverse-proxy layer.
- **RAG Retrieval Drift & Hallucination Residual Risk:** Local embeddings cannot reflect newly enacted statutory amendments or internal policy circulars until re-indexed. Similarity fallbacks and addendum override layers reduce—but never eliminate—misinterpretation risk; qualified human legal or HR review remains mandatory.
- **BYOK Upstream Provider Dependency:** While *DeepGate-Zero* prevents browser-side persistence and third-party proxy exposure, upstream API retention, safety filtering, and model updates remain governed strictly by the user's direct agreement with the model provider.
- **Privileged Tenant Admin Threat Model:** In Tier 3 cloud workflows, broken-inheritance permissions and daily external SHA-256 root hashes make unauthorized tampering *tamper-evident* rather than *tamper-proof* against a malicious global tenant administrator.
- **Downstream Modification Risk:** Because these repositories are released under permissive open-source licenses, downstream adopters who connect external LLMs, remove human sign-off gates, or feed live employee/student PII into sandboxes assume full legal and regulatory accountability as AI deployers and Data Controllers.

### 5.3 Vulnerability Disclosure, Incident Handling & Change Control
- **Coordinated Vulnerability Disclosure (CVD):** Security issues, privacy leaks, or governance-control bypasses across any repository may be reported following the channel, PGP encryption instructions (`FFA3E47793F1CA32`), and Safe Harbor terms in [`SECURITY.md`](./SECURITY.md).
- **Corrective Action & Lifecycle Gates:** Confirmed defects affecting privacy isolation, DLP filters, or statutory accuracy trigger stage-gated remediation, semantic version increments, and transparent changelog disclosures governed by [`docs/LIFECYCLE_MANAGEMENT.md`](./docs/LIFECYCLE_MANAGEMENT.md).
- **Human Redress & Escalation:** Operational escalation paths, COI bypass procedures, and Cap. 620 mediation redress principles for adopting organizations are detailed in [`docs/HUMAN_OVERSIGHT.md`](./docs/HUMAN_OVERSIGHT.md).

### 5.4 Companion Portfolio Governance Baselines
- **Security & CVD Policy:** [`SECURITY.md`](./SECURITY.md)
- **Algorithmic Risk Assessment:** [`docs/RISK_ASSESSMENT.md`](./docs/RISK_ASSESSMENT.md)
- **Human Oversight & Redress:** [`docs/HUMAN_OVERSIGHT.md`](./docs/HUMAN_OVERSIGHT.md)
- **Lifecycle & Change Control:** [`docs/LIFECYCLE_MANAGEMENT.md`](./docs/LIFECYCLE_MANAGEMENT.md)
- **Data Lineage & Retention:** [`docs/DATA_LINEAGE.md`](./docs/DATA_LINEAGE.md)
