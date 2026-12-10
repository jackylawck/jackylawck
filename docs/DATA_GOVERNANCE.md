# Data Lineage, Provenance & Retention Baseline

> **Control-Mapping & Scope Disclosure:** Maintained as a portfolio-wide reference governance artifact mapped to **ISO/IEC 42001:2023** (Annex A.7: Data for AI Systems — Controls A.7.2 to A.7.6), **ISO/IEC 27701** (2019 Annex A.7.4 / 2025 Data Minimization, Retention & Disposal controls), **ISO/IEC 27001:2022** (Controls A.8.10 Information Deletion & A.8.15 Logging), **ISO 37002**, **IAPP AIGP Domain III (Governing AI Development — Data Governance)**, and **NIST AI RMF 1.0 (GOVERN, MAP & MEASURE)**.  
> *Scope Note: References to ISO standards and statutory provisions denote technical control mapping for open-source reference implementations only and do not constitute formal organizational certification or legal advice.*

- **Baseline Version:** `v2.1.0` | **Last Reviewed:** `2026-12-10`
- **Portfolio Scope:** **84 open-source repositories** indexed via [`llms.txt`](https://jackylawck.github.io/llms.txt) (Concise Index), [`llms-full.txt`](https://jackylawck.github.io/llms-full.txt) (Full Technical Ledger), and [`sitemap.xml`](https://jackylawck.github.io/sitemap.xml)
- **Maintainer & PGP Identity:** Jacky Law (羅子淇) | GPG Key ID `FFA3E47793F1CA32` ([keybase.io/jackylawck](https://keybase.io/jackylawck))

---

## 1. Authoritative Data Sources & Provenance (ISO/IEC 42001 Annex A.7.3 & A.7.5)

All reference corpora, lexical datasets, and regulatory mappings used across `jackylawck` repositories are strictly partitioned by domain and sourced from verifiable public-domain or statutory authorities:

1. **Primary Legislation & Statutory Texts:**
   - **Hong Kong SAR:** Laws of Hong Kong (including Employment Ordinance Cap. 57, PDPO Cap. 486, Prevention of Bribery Ordinance Cap. 201, Mediation Ordinance Cap. 620, and EOC anti-discrimination ordinances Cap. 480, 487, 527, 602) retrieved from Hong Kong e-Legislation (HKeL).
   - **Cross-Border & International:** Regulation (EU) 2024/1689 (EU AI Act) via EUR-Lex; Mainland China Personal Information Protection Law (PIPL) and the 2024 Cyberspace Administration of China (CAC) *Provisions on Promoting and Regulating Cross-Border Data Flows* (including Art. 5(2) HR management exemption).
2. **Regulatory Frameworks & Professional References:**
   - Hong Kong PCPD *Artificial Intelligence: Model Personal Data Protection Framework* (2024).
   - Hong Kong Digital Policy Office (DPO) *Ethical Artificial Intelligence Framework* and *Hong Kong Generative Artificial Intelligence Technical and Application Guideline*.
   - Governance and management references informed by HKIHRM, HKIoD, ICPM, and CMI frameworks.
3. **Public Declassification & Forensics Archives (*The Veracity* & *The Veil*):**
   - Official public-domain releases across 74 national and international archives (including US NARA/FRUS, UK National Archives, UNTS, and Archives nationales de France), with *The Veracity* scoped specifically to the 1945–1996 historical declassification window and *The Veil* scoped to official public UAP disclosures.
4. **Regulator Enforcement & Threat Feeds (*Veritas*):**
   - Public scam and impersonation alerts issued by 20+ statutory authorities (including HKMA, SFC, HKPF CSTCB, MAS, FBI IC3, CFTC, and FCA), normalized into OASIS STIX 2.1 bundles.
5. **Clean-Room Lexical & Educational Datasets (*KidsPrepDictate* & *KidsWriteTC*):**
   - Precompiled stroke-order and character-vector datasets (1,464 Hong Kong primary standard characters) built via a reproducible offline ETL pipeline aligned with Hong Kong Education Bureau (EDB) lexical references.

**Corpus Exclusion & Synthetic Fixture Boundary:**
- No unverified web scrapes, crowdsourced forum posts, or unattributed third-party dumps are ingested into authoritative compliance or reference corpora.
- Synthetic training data is excluded from all statutory and regulatory reference corpora. Explicitly labeled **synthetic and de-identified fixtures** are permitted solely inside isolated evaluation and enterprise demonstration sandboxes—such as *TalentScout* bias-testing rubrics, the 45-staff synthetic SME dataset in *EnterpriseDemo-MeritCalibration*, sanitized tenant placeholders in *EnterpriseDemo-SafeDoc-Handover*, and de-identified `[Member-A/B/C]` dossiers in *OrgDemo-PeerAppraisal-Mediation*—and are strictly segregated from real personal data and production decision-making.

---

## 2. Deterministic Corpus Ingestion & Artifact Pipeline (ISO/IEC 42001 Annex A.7.4 & A.7.6)

The pipeline below governs **static reference corpus preparation, policy-parameter compilation, and public ledger ingestion** (distinct from runtime user inputs, which are governed by Section 3):

```text
+-------------------------------------------------------------------------+
|        DETERMINISTIC CORPUS & REFERENCE ARTIFACT PIPELINE               |
+-------------------------------------------------------------------------+
| 1. Authoritative Fetch / SSOT Parameter Definition                      |
|    (Official HTTPS Adapters, Reproducible ETL, or JSON SSOT Config)     |
|         |                                                               |
|         v                                                               |
| 2. Deterministic Normalization & Contract Validation                    |
|    (JSON Schema Validation, Pattern Scrubbing & Automated Parity Tests)  |
|         |                                                               |
|         v                                                               |
| 3. Layer-1 Bitstream Fixity                                             |
|    (SHA-256 Digest & Checksum Verification)                             |
|         |                                                               |
|         v                                                               |
| 4. Provenance Attestation                                               |
|    (GPG Commit Signatures + Sigstore Keyless Rekor — where applicable*) |
|         |                                                               |
|         v                                                               |
| 5. Static Artifact Publication / Client-Side In-Memory Consumption      |
+-------------------------------------------------------------------------+
```

*\*Note: Sigstore keyless Rekor anchoring applies to cryptographic ledger pipelines (e.g., The Veracity, Veritas) and CI-attested release artifacts; static educational datasets, schema-validated JSON SSOT artifacts (e.g., EnterpriseDemo-MeritCalibration `policy-params.json` → `build_template.py`), and workflow blueprints are integrity-verified via Git commit PGP signatures, automated parity tests, and SHA-256 checksums.*

---

## 3. Four-Tier Runtime Data Boundaries, Retention & Disposal (ISO/IEC 27001 A.8.10 & ISO/IEC 27701)

Aligned with [`../MODEL_CARD.md`](../MODEL_CARD.md) and [`../SECURITY.md`](../SECURITY.md), runtime data residency, retention, and disposal guarantees are strictly partitioned into four architectural tiers:

| Architectural Tier | Representative Projects | Data Residency & Transit | Retention & Disposal Control |
| :--- | :--- | :--- | :--- |
| **Tier 1: Zero-Backend Offline & Local-Only Client Tools** | *SlimVid*, *Prompt-Off*, *ClauseDiff*, *VeriZh*, *ScanSign*, *LeaveWell*, *PauseWell*, *KidsPrepDictate*, *SpeakFlow*, *Laboris*, *EnterpriseDemo-MeritCalibration* (sandbox & `.xlsx`) | 100% client-side execution or offline spreadsheet calculation under strict CSP (`default-src 'none'` / `'self'`, `connect-src 'none'`); zero remote server upload or telemetry. | Volatile in-memory execution purged on tab close/reload; where local persistence is explicitly provided (e.g., *KidsPrepDictate* checkpoints, *LeaveWell* PBKDF2 + AES-GCM-256 vaults, *SpeakFlow* tab-scoped `sessionStorage`), users retain full local deletion control. |
| **Tier 2: Zero-Relay BYOK Client Connectors** | *DeepGate-Zero* | Static frontend only; zero proxy or third-party relay. Prompts and inline local plain-text excerpts (512 KB cap) transit directly from browser to allowlisted endpoint (`https://api.deepseek.com`). | **Local:** Private JS closure key custody (zero `localStorage` / `sessionStorage` / `IndexedDB` / Cookies / SW cache), `bfcache` disabled, 15-min idle auto-wipe, `sk-` DLP scan.<br>**Cloud Boundary:** *Local zero-storage does not equal cloud zero-retention*; API payloads are governed by the upstream provider's terms under the user's own API key. |
| **Tier 3: Customer-Managed Cloud Tenant Workflows (M365 & Google Workspace)** | **M365:** *SpeakUp-Mediation*, *CBPA*, *SafeDoc-Handover*, *MeritCalibration* (optional flow), *DailyStaffAppraisal*, *DOIS*, *NOTAS*, *TAP*<br>**Google Workspace:** *OrgDemo-SpeakUp-Mediation*, *OrgDemo-CouncilCOI*, *OrgDemo-PeerAppraisal-Mediation* | Data resides exclusively within the adopting organization's own Microsoft 365 or Google Workspace tenant (personal `@gmail.com` / academic sandbox accounts prohibited in production). Maintainer has zero access. | **M365:** Embeds bilingual PICS, `Secure Outputs` redaction, broken-inheritance RBAC locks (`Boss_Only_Cases`, `7_Archived`, `Governance_Delivery_Log`), dual-version handover snapshots, Cap. 620 separation from HR files, and PDPO/PIPL cross-border consent + PIPIA templates; retention enforced via adopter's Microsoft Purview policies.<br>**Google Workspace:** Zero-plaintext cloud logs, Drive API v3 recursive `PRIVATE` isolation + 6-hour ACL drift repair, daily external SHA-256 Root Hash witnessing, and **90-day PDPO redaction with Drive API v3 permanent deletion and `TERM_HMAC_KEY` crypto-shredding** (ISO/IEC 27001 A.8.10). Adopting organizations remain sole Data Users / Controllers. |
| **Tier 4: Local Enterprise RAG & MCP Audit Gateways** | *ChargeCodeAssistant*, *StaffHandbookRAG*, *eHRPAlign*, *mcd-privacy-audit-gateway*, *hk-employment-ordinance* | Air-gapped local FAISS/BM25 embeddings or volatile-memory document normalization; optional organization-hosted Azure audit chain (*mcd-privacy-audit-gateway*). | Air-gapped local vector indexes prevent commercial IP leakage to external LLMs; runtime PII masking precedes logging in SHA-256 hash-chained audit trails; source-grounding metadata is retained without caching raw sensitive uploads. |

---

## 4. Data Quality, Drift Controls & Input Sanitization (ISO/IEC 42001 A.7.4 & A.7.6)

To mitigate regulatory staleness, silent schema drift, permission drift, and formula/prompt injection:

- **Single Source of Truth (SSOT) & Schema Parity:** Rule-driven enterprise prototypes centralize policy parameters in versioned JSON contracts validated by JSON Schema and zero-dependency parity tests (e.g., *EnterpriseDemo-MeritCalibration* `config/policy-params.json` `v1.2.0` + `schemas/*.schema.json` + `node:test` boundary suites; *EnterpriseDemo-SafeDoc-Handover* SharePoint JSON schemas) so web sandboxes, Excel templates, and workflows never silently diverge.
- **Deterministic Overrides Over Retraining:** Internal policy prototypes (*StaffHandbookRAG*) enforce deterministic addendum override layers so updated HR circulars supersede base handbook chunks without silently mutating historical source embeddings.
- **Statutory Version Pinning:** Legal and regulatory navigators (*euAIact-faq*, *Laboris*, PCPD & HK-DPO sandboxes) explicitly stamp legislative version dates and effective milestones (e.g., Cap. 57 "418" continuous contract revision parameters, EU AI Act phased applicability dates).
- **Anomaly, Version-Reconciliation & ACL Drift Gates:** Automated archive pipelines (*The Veracity*) apply schema validation and statistical anomaly circuit breakers prior to publication; cloud workflows pair dual-version metadata snapshots and Point-of-No-Return alerts (*SafeDoc-Handover*) with scheduled 6-hour ACL drift remediation (*OrgDemo-CouncilCOI*) to prevent silent integrity degradation.
- **Input & Export Sanitization Guards:** Client-side gateways, parsers, and export modules (*DeepGate-Zero*, *Prompt-Off*, *PunchProblemDetector*, *MeritCalibration*) enforce binary-file rejection, byte-size caps, regex/pattern PII scrubbing, and CSV formula-injection neutralization (`sanitizeCsvCell()` prefixing `= + - @ \t \r`).

---

## 5. Cryptographic Integrity & Provenance Verification

All baseline governance documentation, ETL scripts, reference corpora, and audit logs across the portfolio are verifiable through four complementary provenance anchors:

- **Git Commit Signatures:** Verified via GPG Key ID `FFA3E47793F1CA32`.
- **Cross-Platform Identity Proof:** Domain, GitHub, and GPG binding published at [keybase.io/jackylawck](https://keybase.io/jackylawck).
- **Release & Public Ledger Transparency:** Keyless Sigstore attestation anchored on the public Rekor transparency log for forensics and threat-intelligence pipelines (*The Veracity* and *Veritas*).
- **Tenant Audit Hash-Chain Witnessing:** Daily out-of-band SHA-256 hash-chain anchoring in Google Workspace workflows (*OrgDemo-CouncilCOI*, *OrgDemo-PeerAppraisal-Mediation*) and Azure MCP audit logs (*mcd-privacy-audit-gateway*), providing tamper-evident verification across operational logs.

---

## 6. Companion Portfolio Governance Baselines

- **Model & System Card:** [`../MODEL_CARD.md`](../MODEL_CARD.md)
- **Security & CVD Policy:** [`../SECURITY.md`](../SECURITY.md)
- **Algorithmic Risk Assessment:** [`./RISK_ASSESSMENT.md`](./RISK_ASSESSMENT.md)
- **Human Oversight & Redress:** [`./HUMAN_OVERSIGHT.md`](./HUMAN_OVERSIGHT.md)
- **Lifecycle & Change Control:** [`./LIFECYCLE_MANAGEMENT.md`](./LIFECYCLE_MANAGEMENT.md)

