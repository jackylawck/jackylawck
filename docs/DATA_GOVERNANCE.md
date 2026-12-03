# Data Lineage, Provenance & Retention Baseline

> **Control-Mapping & Scope Disclosure:** Maintained as a reference governance artifact mapped to **ISO/IEC 42001:2023** (Annex A.7: Data for AI Systems — Controls A.7.2 to A.7.6), **ISO/IEC 27701** (2019 Annex A.7.4 / 2025 Data Minimization, Retention & Disposal controls), **ISO/IEC 27001:2022** (Control A.8.10: Information Deletion), **IAPP AIGP Domain III (Governing AI Development — Data Governance)**, and **NIST AI RMF 1.0 (GOVERN, MAP & MEASURE)**.  
> *Scope Note: References to ISO standards denote technical control mapping for open-source reference prototypes only and do not constitute formal organizational certification or legal advice.*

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

**Corpus Exclusion & Synthetic Data Boundary:**
- No unverified web scrapes, crowdsourced forum posts, or unattributed third-party dumps are ingested into authoritative compliance or reference corpora.
- Synthetic training data is excluded from all statutory and regulatory reference corpora. Explicitly labeled **synthetic test fixtures** are permitted solely inside isolated evaluation sandboxes (e.g., *TalentScout* bias-testing rubric sandbox) and are strictly segregated from real personal data and production hiring workflows.

---

## 2. Deterministic Corpus Ingestion Pipeline (ISO/IEC 42001 Annex A.7.4 & A.7.6)

The pipeline below governs **static reference corpus preparation and public ledger ingestion** (distinct from runtime user inputs, which are governed by Section 3):

```text
+------------------------------------------------------------------------+
|                DETERMINISTIC CORPUS INGESTION PIPELINE                 |
+------------------------------------------------------------------------+
| 1. Authoritative Fetch (Official HTTPS Adapters / Reproducible ETL)    |
|         |                                                              |
|         v                                                              |
| 2. Deterministic Normalization (Schema Validation & Pattern Scrubbing) |
|         |                                                              |
|         v                                                              |
| 3. Layer-1 Bitstream Fixity (SHA-256 Digest & Checksum Verification)   |
|         |                                                              |
|         v                                                              |
| 4. Provenance Attestation (Sigstore Keyless Rekor — where applicable*) |
|         |                                                              |
|         v                                                              |
| 5. Static Artifact Publication / Client-Side In-Memory Consumption     |
+------------------------------------------------------------------------+

*Note: Sigstore keyless Rekor anchoring applies to cryptographic ledger pipelines (e.g., The Veracity, Veritas) and CI-attested release artifacts; static educational and reference datasets are integrity-verified via Git commit PGP signatures and SHA-256 checksums.
3. Tiered Runtime Data Boundaries, Retention & Disposal (ISO/IEC 27001 A.8.10 & ISO/IEC 27701)
Because jackylawck repositories span offline client utilities, direct-connect BYOK gateways, customer-managed M365 templates, and local RAG prototypes, runtime data retention and disposal controls are strictly partitioned into four architectural tiers:
| Architectural Tier | Representative Projects | Data Residency & Transit | Retention & Disposal Control |
|---|---|---|---|
| Tier 1: Zero-Backend Offline & Local-Only Client Tools | SlimVid, Prompt-Off, ClauseDiff, VeriZh, ScanSign, LeaveWell, PauseWell, KidsPrepDictate, SpeakFlow, Laboris | 100% client-side execution under strict CSP (default-src 'none' or 'self'); zero remote server upload or telemetry. | Volatile in-memory execution purged on tab close/reload; where local persistence is explicitly provided (e.g., KidsPrepDictate checkpoints, LeaveWell AES-GCM-256 encrypted vaults, SpeakFlow tab-scoped sessionStorage), users retain full local deletion control. |
| Tier 2: Zero-Relay BYOK Client Connectors | DeepGate Zero | Static frontend only; zero proxy or third-party relay. Prompts and inline local plain-text excerpts (512 KB cap) transit directly from browser to official endpoint (https://api.deepseek.com). | Local: Private JS closure key custody (zero localStorage/IndexedDB/Cookies/SW cache), bfcache disabled, 15-minute idle auto-wipe, sk- DLP scan.
Cloud Disclosure: Local zero-storage does not equal cloud zero-retention; API payloads are governed by the upstream provider's Terms of Service and Privacy Policy under the user's own API key. |
| Tier 3: Customer-Managed M365 Tenant Reference Workflows | EnterpriseDemo-SpeakUp-Mediation, CBPA, DailyStaffAppraisal, DOIS, NOTAS, SiteworksSafetyChecklist, TAP | Data resides exclusively within the deploying organization's own Microsoft 365 tenant (Forms, Power Automate, SharePoint, Teams). Repository maintainer has zero access. | Embeds bilingual PICS, Secure Outputs workflow log redaction, broken-inheritance RBAC isolation (Boss_Only_Cases, 7_Archived), institutional separation of Cap. 620 mediation records from HR personnel files, and affirmative cross-border transfer consent + internal PIPIA templates (PDPO / PIPL Art. 5(2)). Statutory retention and disposal schedules are enforced by the deploying organization's M365 Purview/SharePoint policies. |
| Tier 4: Local Enterprise RAG & Audit Gateway Prototypes | ChargeCodeAssistant, StaffHandbookRAG, eHRPAlign, MCD Privacy Audit Gateway, hk-employment-ordinance | Local FAISS/BM25 embeddings or volatile-memory parsing; optional organization-hosted Azure audit chain (MCD Privacy Audit Gateway). | Air-gapped local vector indexes prevent commercial IP leakage to external LLMs; runtime PII masking precedes logging in hash-chained audit trails; source-grounding metadata is retained without caching raw sensitive uploads. |
4. Data Quality, Drift Controls & Corpus Maintenance (ISO/IEC 42001 A.7.4 & A.7.6)
To mitigate regulatory staleness, silent schema drift, and hallucinated policy answers:
 * Deterministic Overrides Over Retraining: Internal policy prototypes (StaffHandbookRAG) enforce deterministic addendum override layers so updated HR circulars supersede base handbook chunks without silently mutating historical source embeddings.
 * Statutory Version Pinning: Legal and regulatory navigators (euAIact-faq, Laboris, PCPD & HK-DPO sandboxes) explicitly stamp legislative version dates and effective milestones (e.g., Cap. 57 "418" continuous contract revision parameters, EU AI Act phased applicability dates).
 * Anomaly & Circuit-Breaker Gates: Automated archive pipelines (The Veracity) apply deterministic schema validation and statistical anomaly circuit breakers prior to publication to halt malformed or truncated upstream feeds.
 * Input Sanitization & Size Guards: Client-side gateways and parsers (DeepGate Zero, Prompt-Off, PunchProblemDetector) enforce deterministic binary-file rejection, byte-size caps, and regex/pattern PII scrubbing prior to downstream processing.
5. Cryptographic Integrity & Provenance Verification
All baseline governance documentation, ETL scripts, and reference corpora in this ecosystem are verifiable through three independent provenance anchors:
 * Git Commit Signatures: Verified via GPG Key ID FFA3E47793F1CA32.
 * Cross-Platform Identity Proof: Domain, GitHub, and GPG binding published at keybase.io/jackylawck.
 * Release & Ledger Transparency: Keyless Sigstore attestation anchored on the public Rekor log for supported forensics and threat-intelligence pipelines (The Veracity and Veritas).

