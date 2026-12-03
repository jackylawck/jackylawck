# Model & System Card: AI Governance, Local RAG & BYOK Reference Portfolio

> **Control-Mapping & Scope Disclosure:** Maintained as a portfolio-wide reference transparency artifact mapped to **ISO/IEC 42001:2023 (AIMS)** (Clauses 6.1, 8.2, 8.4, 9.1 and Annex A.5, A.6, A.8, A.9), **ISO/IEC 27001:2022**, **ISO/IEC 27701**, **IAPP AIGP Domain III (Governing AI Development) & Domain IV (Governing AI Deployment and Use)**, the **EU AI Act (Regulation (EU) 2024/1689)**, **PRC PIPL (Article 24)**, **Hong Kong PDPO (Cap. 486)**, **Hong Kong PCPD Model Personal Data Protection Framework (2024)**, and **Hong Kong Digital Policy Office (DPO)** GenAI guidelines.  
> *Scope Note: All repositories documented here are control-mapped open-source reference prototypes and educational sandboxes. References to ISO standards and statutory provisions denote technical control alignment only and do not constitute organizational ISO certification, formal legal advice, or regulated actuarial advice.*

---

## 1. Portfolio Metadata & Architectural Taxonomy

- **Document Scope:** Portfolio-wide Model & System Card covering AI-assisted prototypes, BYOK LLM interfaces, and MCP security gateways under `github.com/jackylawck`
- **Version:** `v2.0.0` (Portfolio Reference Governance Baseline)
- **Maintainer:** Jacky Law (羅子淇) | F.I.H.R.M.(HK) · FHKIoD · MHKCS · GBA Mediator · Triple-ISO Lead Auditor (ISO 42001 / 27701 / 27001)
- **Last Reviewed:** December 2026
- **Cryptographic Provenance:** Release commits signed via PGP Key ID `FFA3E47793F1CA32` ([keybase.io/jackylawck](https://keybase.io/jackylawck))
- **License:** Open-source reference artifacts (repository-specific licenses apply, primarily MIT / Apache 2.0)

### 1.1 Architectural Partitioning (In-Scope vs. Non-AI Excluded Systems)

| Architectural Category | Representative Repositories | Core Paradigm & Execution Boundary |
| :--- | :--- | :--- |
| **A. Local RAG & Document Prototypes (In-Scope)** | *EnterpriseDemo-ChargeCodeAssistant*, *EnterpriseDemo-StaffHandbookRAG*, *EnterpriseDemo-eHRPAlign*, *PCPD_ai_protection_framework_rag*, *hk-dpo-ai-governance_rag*, *hk-employment-ordinance* | Local FAISS + BM25 (RRF) semantic retrieval or volatile-memory multimodal normalization with deterministic addendum overrides and source-grounding checks. Air-gapped from external third-party LLM relays by design. |
| **B. Synthetic Evaluation & Assistive Sandboxes (In-Scope)** | *TalentScout*, *hk-mediator-copilot*, *ai-align*, *finbrief* | Controlled rubric bias-testing sandboxes, structured mediation prep aids, and governance triage prototypes. Strictly advisory; prohibited from autonomous employment or legal decision-making. |
| **C. Zero-Relay BYOK Client & MCP Audit Gateway (In-Scope)** | *DeepGate-Zero*, *mcd-privacy-audit-gateway* | *DeepGate-Zero*: RAM-only static frontend connecting directly to an allowlisted official API (`https://api.deepseek.com`) with zero proxy hosting. *MCD Privacy Audit Gateway*: Bidirectional MCP PII-masking proxy with SHA-256 hash-chained Azure audit logs. |
| **D. Deterministic Non-AI Tools & M365 Workflows (Out of Scope)** | *EnterpriseDemo-SpeakUp-Mediation*, *EnterpriseDemo-CBPA*, *EnterpriseDemo-DailyStaffAppraisal*, *SlimVid*, *KidsPrepDictate*, *SpeakFlow*, *Laboris*, *Talentbridge*, *NatureCompass*, *Lawgic*, *JAR-QubitLab* | Purely rule-based, media-codec, numerical-physics, or low-code workflow architectures containing **zero machine learning or probabilistic inference models**. Formally documented as **Out of Scope** under EU AI Act Art. 3(1) and ISO/IEC 42001:2023 (see `llms.txt`). |

---

## 2. Intended Use & Scope Boundaries (ISO/IEC 42001 Annex A.8.2 & A.9.4)

### 2.1 Intended Scope
- **Pre-Procurement & Governance Triage:** Demonstrating structured AI privacy pre-audits, risk tiering, and vendor due-diligence controls prior to commercial enterprise AI adoption.
- **Grounded Statutory & Policy Lookup:** Assisting HR, governance, and compliance practitioners in locating clauses across Hong Kong statutory frameworks, internal staff handbooks, and international AI standards with direct source citations.
- **Fairness & Control Demonstration:** Providing synthetic testing sandboxes (*TalentScout*) and privacy-preserving architecture patterns (*DeepGate-Zero*, *mcd-privacy-audit-gateway*) for executive education, auditing, and engineering reference.

### 2.2 Prohibited & Out-of-Scope Uses
- **No Autonomous Employment or High-Stakes Decisions:** Strictly prohibited from live candidate screening, CV ranking, automated rejections, employee surveillance, disciplinary determination, or statutory entitlement adjudication.
- **No Unmasked Raw PII in Client/BYOK Prototypes:** Users are explicitly instructed not to input raw personal identifiers (such as HKID numbers, employee health records, or biometric data) into evaluation sandboxes or direct-connect BYOK sessions without prior sanitization.
- **No Legal Advice or Conformity Certification:** Outputs serve solely as structured informational lookups and control references; they do not constitute formal legal advice, regulated actuarial advice, or accredited third-party conformity certification.

---

## 3. Regulatory Control Mapping & Risk Classification

| Standard / Legislation | Classification / Applicable Scope | Operational Control Pattern |
| :--- | :--- | :--- |
| **EU AI Act (Regulation (EU) 2024/1689)** | • *Lookup & Governance Sandboxes:* Outside **Annex III Point 4 (Employment)**<br>• *TalentScout (Synthetic Only):* Live natural-person screening explicitly prohibited<br>• *DeepGate-Zero:* Unofficial static client interface (not a GPAI provider) | Lookup sandboxes affect no natural-person employment outcomes. Any real-world deployment of *TalentScout* for candidate profiling would constitute a **High-Risk AI System** under Annex III Point 4 (ineligible for **Article 6(3)** derogations) and is therefore strictly prohibited. |
| **ISO/IEC 42001:2023 (AIMS)** | **Control-Mapped Reference:** Clauses 6.1, 8.2, 8.4, 9.1 & Annex A.5, A.6, A.8.2, A.9.4 | Documents explicit intended/prohibited scope, risk tiering (`docs/RISK_ASSESSMENT.md`), human oversight tiers (`docs/HUMAN_OVERSIGHT.md`), and corpus lineage (`docs/DATA_LINEAGE.md`). |
| **HK PCPD (2024) & HK DPO Guidelines** | **Four Core Areas** (Governance, Risk & Oversight, System Management, Stakeholder Communication) & **4-Tier Risk Triage** | Enforces deterministic input sanitization, mandatory Human-in-the-Loop sign-off, local-first execution where applicable, and explicit boundary disclosures. |
| **HK PDPO (Cap. 486) & PRC PIPL** | **PDPO DPP1–DPP6** & **PIPL Art. 24 (ADM Safeguards)** | Upholds data minimization, volatile in-memory execution, deterministic PII masking (*Talentbridge*, *Prompt-Off*), and human explanation/re-evaluation pathways for adopting organizations. |
| **HK EOC Statutory Ordinances** | **Cap. 480 (Sex), Cap. 487 (Disability), Cap. 527 (Family Status), Cap. 602 (Race)** | Strips demographic proxy fields and tests synthetic rubrics against the Four-Fifths Rule (Disparate Impact Ratio ≥ 0.80) during *TalentScout* fairness demonstrations. |

---

## 4. Technical Guardrails & Runtime Boundaries (ISO/IEC 42001 Clauses 8.2–8.4 & Annex A.6)

- **Mandatory Human-in-the-Loop (HITL) Sign-Off & Neutrality:** All generated risk classifications, draft summaries, and mediation preparation notes (*hk-mediator-copilot*) remain non-binding advisory drafts requiring independent human verification and preserving mediator neutrality under Cap. 620.
- **Tiered Privacy & Execution Isolation (Aligned with `SECURITY.md` & `docs/DATA_LINEAGE.md`):**
  - *Air-Gapped Local RAG & Offline Sandboxes:* Vector lookups and rule checks execute locally in volatile memory with zero remote servers, zero analytics telemetry, and strict CSP (`default-src 'none'` / `'self'`).
  - *Zero-Relay BYOK Client (*DeepGate-Zero*):* Enforces private JS closure key custody (zero `localStorage`, `sessionStorage`, `IndexedDB`, Cookies, or Service Worker cache), `bfcache` disabled, 15-minute idle auto-wipe, 512 KB plain-text cap, `sk-` DLP blocking, and active `safety_check` refusal retraction. **Cloud Boundary Disclosure:** *Local zero-storage does not equal cloud zero-retention*; prompts transit directly from the user's browser to DeepSeek's official API under the user's own API key and provider terms.
- **Configurable Confidence-Threshold Fallback & Addendum Overrides:** Local RAG prototypes support configurable similarity thresholds (e.g., `cos θ ≥ 0.82`) to suppress unsupported synthesis and link directly to primary legislation, paired with deterministic addendum override layers (*StaffHandbookRAG*) so updated policy circulars take precedence over static base embeddings.
- **Statutory Calibration Cadence:** In open-source stewardship, reference corpora and rule tables are updated on a trigger-based schedule upon major legislative or regulatory shifts (such as Cap. 57 revisions, EU AI Act milestones, or updated PCPD/DPO guidance). Enterprise adopters deploying these patterns internally are recommended to enforce scheduled quarterly statutory reviews.

---

## 5. Verification, Known Limitations & Incident Handling (ISO/IEC 42001 Clause 9.
