# System Lifecycle, Change Management & Ongoing Verification

> **Control-Mapping & Scope Disclosure:** Maintained as a reference governance artifact mapped to **ISO/IEC 42001:2023 (AIMS)** (Clauses 6.3, 8.1, 8.4, 9.1 & Annex A.6: AI System Life Cycle), **ISO/IEC 27001:2022** (Controls A.8.25, A.8.29 & A.8.32), **IAPP AIGP Domain III (Governing AI Development) & Domain IV (Governing AI Deployment and Use)**, and informed by robustness and post-market monitoring principles in **EU AI Act (Regulation (EU) 2024/1689, Articles 15 & 72)**.  
> *Scope Note: References to ISO standards and statutory provisions denote technical control mapping and reference engineering practices for open-source prototypes only; they do not constitute organizational ISO certification or formal legal advice.*

---

## 1. Lifecycle Architecture & Stage Gates (ISO/IEC 42001 Annex A.6)

Active governance sandboxes, AI-assisted lookup prototypes, zero-backend client utilities, and enterprise M365 reference templates follow a five-stage lifecycle baseline. Progression between phases is governed by defined exit criteria:

```text
+------------------------------------------------------------------------+
|                   SYSTEM LIFECYCLE QUALITY GATEWAYS                    |
+------------------------------------------------------------------------+
| [ Phase 1: Intake, Scoping & Regulatory Triage ]                       |
|   - Deliverables: Scope boundary, Non-AI check, MODEL_CARD.md draft    |
|   - Gate 1 Exit: Scope classification & impact baseline documented     |
|          |                                                             |
|          v                                                             |
| [ Phase 2: Design, Build & Deterministic Verification ]                |
|   - Deliverables: Source code, pinned/hashed deps, unit test suite     |
|   - Gate 2 Exit: Automated tests pass + CSP / XSS / checksum checks    |
|          |                                                             |
|          v                                                             |
| [ Phase 3: Governance Control Review & Boundary Testing ]              |
|   - Deliverables: Control mapping check, rubric & prompt red-teaming   |
|   - Gate 3 Exit: Control-alignment review & limitation disclosure      |
|          |                                                             |
|          v                                                             |
| [ Phase 4: Controlled Release & Cryptographic Provenance ]             |
|   - Deliverables: PGP-signed commits, SHA-256 manifest, Rekor log*     |
|   - Gate 4 Exit: CI/CD security gate pass & zero-telemetry check       |
|          |                                                             |
|          v                                                             |
| [ Phase 5: Ongoing Monitoring, Calibration & End-of-Life (EOL) ]       |
|   - Ongoing: Periodic statutory review, security patches, archival     |
+------------------------------------------------------------------------+
```

*\*Note: Sigstore keyless Rekor attestation applies to configured ledger pipelines (e.g., **The Veracity**, **Veritas**) and CI-attested release artifacts; all formal repository commits are signed via PGP Key ID `FFA3E47793F1CA32`.*

---

## 2. Stage-Gate Accountability & Exit Criteria

In open-source stewardship, the repository maintainer executes technical and governance verification directly. Where organizations adopt these reference architectures internally, accountability maps to the enterprise reference roles below:

| Lifecycle Phase | Enterprise Reference Role | Mandatory Exit Criteria |
| :--- | :--- | :--- |
| **Phase 1: Intake & Scoping** | Governance / Legal Owner | Clear intended-use and prohibited-use boundaries documented; deterministic non-AI scope-out assessment recorded under EU AI Act Art. 3(1) where applicable. |
| **Phase 2: Build & Verification** | Technical Lead | Exact pinned or self-hosted dependencies; domain-specific automated tests passing; zero inline scripts violating strict CSP (`default-src 'none'` / `'self'`). |
| **Phase 3: Control Review** | ISO Lead Auditor / Compliance | Control-alignment review against HK PCPD (2024), HK DPO, and statutory checklists; prompt-injection, DLP, or boundary testing completed for AI-assisted and BYOK prototypes. |
| **Phase 4: Controlled Release** | Security Lead | Automated CI/CD security gate passing; SHA-256 vendor/dataset checksums verified; PGP-signed release commits (Key ID `FFA3E47793F1CA32`) and Sigstore Rekor attestation where configured. |
| **Phase 5: Monitoring & EOL** | Risk / Audit Committee | Periodic statutory and dependency reviews; timely vulnerability handling per `SECURITY.md`; orderly read-only archival upon end-of-life. |

---

## 3. Change Control & Semantic Versioning (ISO/IEC 27001 A.8.32 & ISO/IEC 42001 Clause 6.3)

Versioned codebases, rule tables, statutory reference corpora, and enterprise workflow schemas follow semantic versioning (`vMAJOR.MINOR.PATCH`):

### 3.1 Modification Tiers

- **Major Releases (`vX.0.0` — Structural or Regulatory Shifts):**
  - *Triggers:* Enactment of new primary legislation (such as Hong Kong Cap. 57 continuous-contract threshold revisions or EU AI Act enforcement milestones), breaking schema migrations, or core engine replacements.
  - *Controls:* Full review and update of `MODEL_CARD.md`, scope boundaries, and regression test baselines prior to release.
- **Minor Releases (`vX.Y.0` — Regulatory Calibration & Feature Additions):**
  - *Triggers:* Updated regulatory guidance (HK PCPD advisories, HK DPO guidelines, CAC cross-border rules), new archival adapters (*The Veracity* / *Veritas*), expanded lexical sets (*KidsPrepDictate*), or additional enterprise workflow controls (*SpeakUp-Mediation*, *CBPA*, *DeepGate Zero*).
  - *Controls:* Automated test pass, bilingual parity verification, and synchronized updates across `README.md`, `llms.txt`, and `sitemap.xml`.
- **Patch Releases (`vX.Y.Z` — Security Hardening & Defect Fixes):**
  - *Triggers:* Security or CSP hardening, prompt-injection or DLP mitigations, UI defects, dependency checksum refreshes, or documentation corrections.
  - *Controls:* Expedited review and best-effort patch deployment aligned with target response timelines in `SECURITY.md`.

---

## 4. Automated CI/CD Verification & Regression Gates (ISO/IEC 27001 A.8.29)

Before merging changes into `main` or publishing to GitHub Pages, repository workflows enforce verification checks tailored to each project's architectural tier and test maturity:

- **Domain-Specific Functional Regression:**
  - *HR & Statutory Prototypes (e.g., Laboris, Cap. 57 Lookup Prototypes):* Deterministic calculation checks covering statutory leave, continuous-contract thresholds, and rule citations to prevent silent calculation drift.
  - *Offline Client-Side PWAs (e.g., SlimVid, KidsPrepDictate, SpeakFlow):* Automated unit tests (`node --test` / Vitest), strict TypeScript or ES module syntax checks, bilingual i18n key-parity checks, and zero-`innerHTML` XSS guards.
  - *Zero-Relay BYOK Client Connectors (e.g., DeepGate Zero):* Automated CI security gate verifying strict `default-src 'none'` CSP headers, official upstream endpoint allowlisting (`https://api.deepseek.com`), absence of browser persistence APIs (`localStorage`, `sessionStorage`, `IndexedDB`, Service Worker cache), and `sk-` DLP scanner coverage.
  - *Enterprise M365 Reference Templates (e.g., SpeakUp-Mediation, CBPA, DailyStaffAppraisal):* JSON schema validation, Conflict-of-Interest (COI) bypass and dual-evidence override verification, and sanitized placeholder audits ensuring zero live tenant credentials, personal data, or production GUIDs enter source control.
- **Non-AI Scope-Out & Zero-Telemetry Guard:** Verifies that deterministic repositories introduce no unapproved machine learning runtimes, external analytics beacons, or unauthorized outbound network requests.
- **Supply-Chain & Cryptographic Integrity:** Verifies SHA-256 checksums for self-hosted vendor bundles and precompiled datasets, alongside PGP commit signatures and Sigstore Rekor attestations where configured.

---

## 5. Decommissioning & End-of-Life (EOL) Protocol (ISO/IEC 42001 Clause 8.1)

When a prototype or reference architecture reaches end-of-life, retirement follows an orderly wind-down protocol aligned with the four execution tiers in `docs/DATA_LINEAGE.md`:

- **Target Deprecation Notice:** Active web portals slated for retirement display an on-screen deprecation banner and repository notice for a target window of **60 calendar days** prior to archival (except where immediate takedown is required to mitigate a critical security risk).
- **Tiered Data Wind-Down:**
  - *Tier 1 — Offline & Local-First Client Tools:* Volatile in-memory tools hold zero server-side data and require no backend purge. For PWAs using user-controlled local browser storage (e.g., *KidsPrepDictate*, *LeaveWell*, *PauseWell*), deprecation notices remind users to export or clear local data prior to retirement.
  - *Tier 2 — Zero-Relay BYOK Client Connectors (*DeepGate Zero*):* No local credentials or remote proxy logs exist to purge; deprecation notices remind users they may rotate or revoke their upstream API keys directly with the API provider, whose cloud retention remains governed by provider terms.
  - *Tier 3 — Customer-Managed M365 Reference Templates:* Adopting organizations retain full responsibility for exporting audit records and decommissioning SharePoint lists, Teams webhooks, and Power Automate flows inside their own tenants under corporate retention and disposal schedules (mapped to HK PDPO DPP2 and PRC PIPL Art. 47 where applicable).
  - *Tier 4 — Local Enterprise RAG & Audit Gateway Prototypes:* Adopting teams decommission local FAISS/BM25 vector indexes and archive or purge tenant-hosted audit chains (e.g., Azure hash-chained logs) in accordance with organizational ISO/IEC 27001 A.8.10 disposal procedures.
- **Read-Only Archival:** Upon formal EOL, the repository is marked archived (read-only) with its final commit history, signed tags, release manifest, and transparency log proofs preserved for retrospective audit reference.
