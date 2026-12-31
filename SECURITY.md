# Security Policy & Coordinated Vulnerability Disclosure (CVD)

> **Control-Mapping & Scope Disclosure:** Maintained as a portfolio-wide reference security and disclosure baseline mapped to **ISO/IEC 27001:2022** (Controls A.5.15, A.5.24–A.5.28, A.8.8, A.8.10, A.8.15), **ISO/IEC 27701:2025** (Privacy by Design and Default controls), **ISO/IEC 42001:2023** (Control A.8.4), **ISO 37002**, **IAPP AIGP Domains III & IV**, and the **OWASP Top 10 (Web & LLM Applications)**.  
> *Scope Note: All 87 repositories maintained under `github.com/jackylawck` are control-mapped open-source reference implementations and client-side tools. References to ISO standards and statutory provisions denote technical control alignment only and do not constitute formal organizational ISO certification or legal advice (the maintainer holds an LL.M. and is a GBA Mediator, not a practicing lawyer).*

- **Baseline Version:** `v2.2.0` | **Last Reviewed:** `2026-12-31`
- **Portfolio Scope:** **87 open-source repositories** indexed via [`llms.txt`](https://jackylawck.github.io/llms.txt) (Concise Index), [`llms-full.txt`](https://jackylawck.github.io/llms-full.txt) (Full Profile & Portfolio · 87 Repos), and [`sitemap.xml`](https://jackylawck.github.io/sitemap.xml)
- **Maintainer & PGP Identity:** Jacky Law (羅子淇) | GPG Key ID `FFA3E47793F1CA32` ([keybase.io/jackylawck](https://keybase.io/jackylawck) · [Raw PGP Public Key](https://keybase.io/jackylawck/pgp_keys.asc))

---

## 1. Four-Tier Privacy Architecture, Retention & Hosting Boundaries

To maintain strict consistency across [`MODEL_CARD.md`](./MODEL_CARD.md), [`docs/DATA_LINEAGE.md`](./docs/DATA_LINEAGE.md), and [`docs/LIFECYCLE_MANAGEMENT.md`](./docs/LIFECYCLE_MANAGEMENT.md), security and data-retention controls are partitioned into four architectural tiers:

- **Tier 1 — Zero-Backend Offline & Local-Only Client Tools:**
  - *Volatile In-Memory Tools & Zero-Egress Sandboxes* (e.g., *SlimVid*, *Prompt-Off*, *ClauseDiff*, *VeriZh*, *SpeakFlow* audio VAD, *LeadWell*, *Laboris*, *EnterpriseDemo-AppraisalTracker*, *EnterpriseDemo-MeritCalibration*, and *EnterpriseDemo-TurnoverBI* sandboxes plus macro-free `.xlsx` templates and client-side WASM OCR in *KidsDictate*): Process inputs strictly within browser runtime memory or offline workbooks under strict Content Security Policies (`default-src 'none'` or `'self'`, `connect-src 'none'`), `Object.freeze` read-only dictionaries, `textContent`-only DOM rendering, and CSV formula-injection sanitization (including leading-whitespace vectors) where exports apply. Closing the tab or terminating the worker immediately purges session state (*AskIf* uses zero-persistence ephemeral Cloudflare Workers for live Q&A).
  - *Local-First Browser Storage PWAs* (e.g., *KidsPrepDictate*, *PauseWell*, *LeaveWell*, *ScanSign*): Persist user-initiated progress or encrypted vaults exclusively inside user-controlled local browser storage (`localStorage` / `sessionStorage`) using native Web Crypto APIs (`crypto.subtle` — PBKDF2, AES-GCM-256, ECDSA P-256, SHA-256), with zero remote synchronization or server uploads.
- **Tier 2 — Zero-Relay BYOK Client Connectors (*DeepGate-Zero*):**
  - Static, zero-dependency frontend enforcing private JS closure key custody (no `localStorage`, `sessionStorage`, `IndexedDB`, Cookies, or Service Worker caches), `bfcache` disabled, 15-minute idle auto-wipe, strict `default-src 'none'` CSP, local plain-text reading (512 KB cap), `sk-` DLP scanning, and active `safety_check` refusal retraction.
  - **Honest Cloud Boundary:** *Local zero-storage does not equal cloud zero-retention.* Prompts and inline plain-text excerpts transit directly from the user's browser to the allowlisted official endpoint (`https://api.deepseek.com`) under the user's own API key and are governed by the upstream provider's Terms of Service and Privacy Policy.
- **Tier 3 — Customer-Managed Cloud Tenant Workflows & Desktop BI Prototypes (Microsoft 365 & Google Workspace):**
  - Execute entirely within the adopting organization's own **Microsoft 365** (`EnterpriseDemo-*`) or **Google Workspace** (`OrgDemo-*`) tenant; live production deployments must use organization-owned tenancy (never personal `@gmail.com` or academic sandbox accounts). The repository maintainer has zero access to adopter tenant data.
  - *Microsoft 365 & Power BI Reference Controls* (e.g., *SpeakUp-Mediation*, *CBPA*, *SafeDoc-Handover*, *AppraisalTracker*, *MeritCalibration*, *TurnoverBI*, *DailyStaffAppraisal*, *DOIS*, *NOTAS*, *TAP*): Embed broken-inheritance SharePoint RBAC isolation (`Boss_Only_Cases`, `7_Archived`, `Governance_Delivery_Log` with adopter-configured Microsoft Purview retention), dual-version handover snapshots with Point-of-No-Return anti-duplication guards and idempotent rollback (*SafeDoc-Handover*), offline 12-column Flow contracts with `C01–C03` contradiction exclusion and 7-day cooldowns (*AppraisalTracker*), Power BI Desktop `k=5` small-cell protection with static RLS testing and offline refresh-alert templates (`connectedToLiveTenant: false` in *TurnoverBI*, where production requires separate executive/manager semantic models or Apps and Entra ID dynamic RLS), Power Automate `Secure Outputs` log redaction, institutional separation of Cap. 620 mediation records from HR files, and bilingual PICS / cross-border transfer consent and PIPIA templates.
  - *Google Workspace Reference Controls* (e.g., *OrgDemo-SpeakUp-Mediation*, *OrgDemo-CouncilCOI*, *OrgDemo-PeerAppraisal-Mediation*): Enforce fail-closed `VERIFIED` email checks and COI regex vaulting (`Supervisory_Board_Only_Cases`), `LockService` + `SpreadsheetApp.flush()` atomic commits, Drive API v3 recursive `PRIVATE` folder isolation with 6-hour automated ACL drift remediation, bilateral *Audi Alteram Partem* closure locks, 90-day PDPO redaction with Drive v3 permanent deletion and `TERM_HMAC_KEY` crypto-shredding, and daily out-of-band SHA-256 hash-chain anchoring (*tamper-evident* rather than *tamper-proof* against malicious global tenant administrators).
- **Tier 4 — Local Enterprise RAG, Python Apps & MCP Audit Gateways:**
  - Local retrieval, operational Streamlit, and gateway prototypes (e.g., *EnterpriseDemo-ChargeCodeAssistant*, *EnterpriseDemo-StaffHandbookRAG*, *EnterpriseDemo-eHRPAlign*, *mcd-privacy-audit-gateway*, *hk-employment-ordinance*) operate via air-gapped local FAISS/BM25 embeddings, volatile-memory document normalization, or organization-hosted Azure SHA-256 hash-chained audit logs with runtime PII sanitization.
- **Static Hosting HTTP Header Boundary:** GitHub Pages does not support custom HTTP response headers (such as `Content-Security-Policy: frame-ancestors`, `Permissions-Policy`, or custom `HSTS` flags). Interactive demos enforce strict `<meta>` CSP directives and zero third-party network requests; organizations self-hosting internally should apply full HTTP security headers at the reverse-proxy layer.
- **Zero Remote Telemetry & Cryptographic Integrity:** Static hubs and client tools deploy zero tracking cookies, analytics beacons, or external logging databases. Release provenance is anchored via GPG commit signatures (Key ID `FFA3E47793F1CA32`), Keybase cross-platform proofs, and Sigstore keyless Rekor attestations where configured (e.g., *Veracity*, *Veritas*).
- **Regulatory Control Mapping:** Informed by the **Hong Kong PDPO (Cap. 486)**, **PRC PIPL & DSL** (including CAC 2024 Art. 5(2) cross-border HR controls where applicable), **EU GDPR Articles 5 & 25**, and the **Hong Kong PCPD Model Personal Data Protection Framework (2024)**.

---

## 2. Supported Versions

Security maintenance tracks the `main` branch across the five canonical portfolio pillars synchronized with `llms.txt`, `llms-full.txt`, and `sitemap.xml` (**87 repositories**):

| Portfolio Pillar | Repos | Representative Repositories | Release Branch | Security Support Status |
| :--- | :---: | :--- | :---: | :--- |
| **Pillar I: Zero-License Enterprise & Organizational Workflows (M365 & Google Workspace)** | 22 | *EnterpriseDemo-SpeakUp-Mediation, CBPA, SafeDoc-Handover, AppraisalTracker, MeritCalibration, TurnoverBI, DailyStaffAppraisal, DOIS, NOTAS, TAP, ChargeCodeAssistant, StaffHandbookRAG; OrgDemo-SpeakUp-Mediation, OrgDemo-CouncilCOI, OrgDemo-PeerAppraisal-Mediation* | `main` | Actively Maintained (Best-Effort) |
| **Pillar II: AI Governance, Regulatory Ledgers & Decision Support** | 20 | *Veracity, Veritas, Veil, mcd-privacy-audit-gateway, euAIact-faq, PCPD/HK-DPO Sandboxes, Talentbridge, Laboris, TalentScout* | `main` | Actively Maintained (Best-Effort) |
| **Pillar III: Zero-Trust & Privacy-by-Design Client Tools** | 27 | *DeepGate-Zero, Prompt-Off, ClauseDiff, ScanSign, VeriZh, SlimVid, SpeakFlow, KidsPrepDictate, KidsDictate, LeaveWell, PauseWell, Safe-Off* | `main` | Actively Maintained (Best-Effort) |
| **Pillar IV: Organizational Agility, Leadership, P2P & Cognitive Tools** | 10 | *LeadWell, Lawgic, NatureCompass, Spatial-Deductive-Reasoning-Test, DISC-Assessment, SocialTag, BX-Score-Keeper* | `main` | Actively Maintained (Best-Effort) |
| **Pillar V: J.A.R. · Joint Applied Research** | 8 | *JAR-QubitLab, JAR-Black-Hole, JAR-fusion-core, JAR-Above-Tiangong, JAR-Skybound, JarAscent, Jayblade* | `main` | Actively Maintained (Best-Effort) |
| Archived / Deprecated Prototypes | — | Archived Repositories & EOL Tags | Archived | Unsupported |

---

## 3. Vulnerability Scope & Eligible Risks

Coordinated disclosure is welcomed for verifiable security, privacy, or governance-control defects within repositories owned by `jackylawck`:

- **Cryptographic & Supply-Chain Integrity:** Weak entropy, PBKDF2/AES-GCM/ECDSA implementation flaws, SHA-256 hash-chain verification bugs, Sigstore/Rekor attestation bypasses, or vendor bundle / dataset checksum mismatches.
- **Client-Side, CSP & Export Sanitization Controls:** DOM-based Cross-Site Scripting (XSS), `<meta>` Content Security Policy (CSP) bypasses, `innerHTML` injection sinks, URL-hash state-injection bugs (*LeadWell*), CSV/spreadsheet formula-injection sanitization bypasses (including leading-whitespace vectors before `= + - @ \t \r`), or unintended outbound network requests violating offline zero-upload guarantees.
- **BYOK Boundary & State Leakage (*DeepGate-Zero* & Volatile Tools):** Unintended cross-session data persistence (unexpected writes to `localStorage`, `sessionStorage`, `IndexedDB`, or Service Worker caches), `bfcache` state retention, `sk-` DLP scanner bypasses, or requests escaping the allowlisted API endpoint (`https://api.deepseek.com`).
- **Governance, Workflow, BI Rule-Engine & AI Guardrail Failures:** Prompt-injection bypasses in local RAG prototypes, deterministic rule-engine logic bypasses (including `C01–C03` contradiction gates in *AppraisalTracker* and `k=5` primary/secondary suppression logic in *TurnoverBI* JS sandboxes), M365 Power Automate RBAC/COI bypasses, unredacted sensitive outputs, idempotent rollback / Point-of-No-Return defects, or Google Workspace Apps Script / Drive API v3 identity-verification, ACL drift-remediation, and COI vault isolation flaws.

**Out of Scope:** Volumetric DoS/DDoS testing, social engineering, theoretical findings lacking a reproducible Proof-of-Concept (PoC), known GitHub Pages static-hosting HTTP header limitations (such as platform-level `frame-ancestors` or `Permissions-Policy`), already-documented architectural limitations in single-file BI prototypes (specifically single-`.pbix` cross-page disclosure under static RLS and interval-narrowing under basic secondary suppression documented in *EnterpriseDemo-TurnoverBI*), and vulnerabilities belonging to third-party infrastructure or upstream service providers (including GitHub Pages, Cloudflare, Microsoft 365 / Power BI Service, Google Workspace / Apps Script cloud infrastructure, or upstream LLM API providers such as DeepSeek).

---

## 4. Coordinated Disclosure Procedure

If you identify a verifiable security defect or governance control bypass:

1. **Keep Reports Private & Never Submit Real PII:** Do not open public GitHub Issues, Discussions, or pull requests containing exploit payloads or unpatched vulnerability details, and **never submit real employee, student, or personal data** in public threads or PoCs (use synthetic fixtures only).
2. **Primary Channel (GitHub Private Vulnerability Reporting):** Submit a confidential report via the affected repository's **Security → Advisories → Report a vulnerability** tab.
3. **Encrypted Alternative (PGP / Keybase):** For cross-repository issues or encrypted correspondence, contact via [keybase.io/jackylawck](https://keybase.io/jackylawck) encrypted to GPG Key ID `FFA3E47793F1CA32` ([raw public key](https://keybase.io/jackylawck/pgp_keys.asc)). For initial non-sensitive coordination only, you may reach out via [LinkedIn](https://www.linkedin.com/in/jackylawck) with the subject `[SECURITY DISCLOSURE]`.
4. **Recommended Report Contents:**
    - Affected repository name, commit hash or live URL, and component.
    - Clear reproduction steps or a minimal synthetic Proof-of-Concept (PoC).
    - Assessment of potential impact on confidentiality, integrity, or governance boundaries.

---

## 5. Target Response & Remediation Timelines

Following ISO/IEC 27001 incident-handling practices on a **best-effort basis** for independent open-source stewardship (please note that these repositories do not operate a paid bug bounty program):

- **Initial Acknowledgment:** Target within **48–72 hours** of receipt.
- **Triage & Remediation Plan:** Target within **5 business days**.
- **Patch Release & Coordinated Advisory:** Target **7–14 calendar days** after fix verification, depending on severity and scope.

---

## 6. Safe Harbor

Good-faith security research conducted in accordance with this policy is considered authorized with respect to repositories and static pages maintained under `github.com/jackylawck` and `jackylawck.github.io`:

- No legal action or law enforcement complaint will be initiated against researchers conducting good-faith, non-destructive testing strictly within the scope defined above.
- Researchers must avoid privacy violations, data destruction, or service disruption during testing.
- This safe harbor applies solely to `jackylawck` project assets and does not authorize testing against third-party platforms or upstream providers (including GitHub, Cloudflare, external Microsoft 365 tenants, external Google Workspace tenants, or upstream LLM API infrastructure).
- Public credit will be acknowledged in release notes or advisories upon remediation unless the researcher prefers to remain anonymous.

---

## 7. Companion Portfolio Governance Baselines

- **Model & System Card:** [`MODEL_CARD.md`](./MODEL_CARD.md)
- **Algorithmic Risk Assessment:** [`docs/RISK_ASSESSMENT.md`](./docs/RISK_ASSESSMENT.md)
- **Human Oversight & Redress:** [`docs/HUMAN_OVERSIGHT.md`](./docs/HUMAN_OVERSIGHT.md)
- **Lifecycle & Change Control:** [`docs/LIFECYCLE_MANAGEMENT.md`](./docs/LIFECYCLE_MANAGEMENT.md)
- **Data Lineage & Retention:** [`docs/DATA_LINEAGE.md`](./docs/DATA_LINEAGE.md)
