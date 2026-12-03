# Security Policy & Coordinated Vulnerability Disclosure (CVD)

> **Control-Mapping & Scope Disclosure:** Maintained as a reference security and disclosure baseline mapped to **ISO/IEC 27001:2022** (Controls A.5.24–A.5.28, A.8.8, A.8.10), **ISO/IEC 27701** (2019 Annex A.7.4 / 2025 Privacy by Design and Default controls), **ISO/IEC 42001:2023** (Control A.8.4), **IAPP AIGP Domains III & IV**, and the **OWASP Top 10 for LLM Applications**.  
> *Scope Note: All repositories maintained under `github.com/jackylawck` are control-mapped open-source reference prototypes and client-side tools. References to ISO standards and statutory provisions denote technical control alignment only and do not constitute formal organizational ISO certification or legal advice.*

---

## 1. Tiered Privacy Architecture & Retention Boundaries

To maintain consistency across `MODEL_CARD.md`, `docs/DATA_LINEAGE.md`, and `docs/LIFECYCLE_MANAGEMENT.md`, security and data-retention guarantees are strictly partitioned into four architectural tiers:

- **Tier 1 — Zero-Backend Offline & Local-Only Client Tools:**
  - *Volatile In-Memory Tools* (e.g., *SlimVid*, *Prompt-Off*, *ClauseDiff*, *VeriZh*, *SpeakFlow* audio VAD, *Laboris*): Process inputs strictly within browser runtime memory under strict Content Security Policies (`default-src 'none'` or `'self'`). Closing the tab or terminating the worker immediately purges session state.
  - *Local-First Browser Storage PWAs* (e.g., *KidsPrepDictate*, *PauseWell*, *LeaveWell*, *ScanSign*): Persist user-initiated progress or encrypted vaults exclusively inside user-controlled local browser storage (`localStorage` / `sessionStorage`) using native Web Crypto APIs (`crypto.subtle` — PBKDF2, AES-GCM-256, ECDSA P-256, SHA-256), with zero remote synchronization or server uploads.
- **Tier 2 — Zero-Relay BYOK Client Connectors (*DeepGate-Zero*):**
  - Static, zero-dependency frontend enforcing private JS closure key custody (no `localStorage`, `sessionStorage`, `IndexedDB`, Cookies, or Service Worker caches), `bfcache` disabled, 15-minute idle auto-wipe, strict `default-src 'none'` CSP, local plain-text reading (512 KB cap), `sk-` DLP scanning, and active `safety_check` refusal retraction.
  - **Honest Cloud Boundary:** *Local zero-storage does not equal cloud zero-retention.* Prompts and inline plain-text excerpts transit directly from the user's browser to the allowlisted official endpoint (`https://api.deepseek.com`) under the user's own API key and are governed by the upstream provider's Terms of Service and Privacy Policy.
- **Tier 3 — Customer-Managed M365 Tenant Reference Workflows:**
  - Reference architectures (e.g., *EnterpriseDemo-SpeakUp-Mediation*, *EnterpriseDemo-CBPA*, *EnterpriseDemo-DailyStaffAppraisal*, *DOIS*, *NOTAS*, *TAP*) execute entirely within the adopting organization's own Microsoft 365 tenant. They embed broken-inheritance SharePoint RBAC isolation (`Boss_Only_Cases`, `7_Archived`), Power Automate `Secure Outputs` log redaction, institutional separation of Cap. 620 mediation records from HR personnel files, and cross-border consent/PIPIA templates. The repository maintainer has zero access to tenant data.
- **Tier 4 — Local Enterprise RAG & Audit Gateway Prototypes:**
  - Local retrieval and gateway prototypes (e.g., *EnterpriseDemo-ChargeCodeAssistant*, *EnterpriseDemo-StaffHandbookRAG*, *EnterpriseDemo-eHRPAlign*, *mcd-privacy-audit-gateway*, *hk-employment-ordinance*) operate via air-gapped local FAISS/BM25 embeddings, volatile-memory document normalization, or organization-hosted Azure SHA-256 hash-chained audit logs with runtime PII sanitization.
- **Zero Remote Telemetry & Cryptographic Integrity:** Static hubs and tools deploy zero tracking cookies, analytics beacons, or external logging databases. Release provenance is anchored via GPG commit signatures (Key ID `FFA3E47793F1CA32`), Keybase cross-platform proofs, and Sigstore keyless Rekor attestations where configured (e.g., *Veracity*, *Veritas*).
- **Regulatory Control Mapping:** Informed by the **Hong Kong PDPO (Cap. 486)**, **PRC PIPL** (including cross-border HR controls where applicable), **EU GDPR Articles 5 & 25**, and the **Hong Kong PCPD Model Personal Data Protection Framework (2024)**.

---

## 2. Supported Versions

Security maintenance tracks the `main` branch across the five canonical portfolio pillars synchronized with `llms.txt` and `sitemap.xml`:

| Portfolio Pillar | Representative Repositories | Release Branch | Security Support Status |
| :--- | :--- | :---: | :--- |
| **Pillar I: Enterprise Automation & Zero-License M365 Workflows** | *SpeakUp-Mediation, CBPA, DailyStaffAppraisal, DOIS, NOTAS, SiteworksSafetyChecklist, TAP, ChargeCodeAssistant, StaffHandbookRAG* | `main` | Actively Maintained (Best-Effort) |
| **Pillar II: AI Governance, Regulatory Ledgers & Decision Support** | *Veracity, Veritas, Veil, mcd-privacy-audit-gateway, euAIact-faq, PCPD/HK-DPO Sandboxes, Talentbridge, Laboris, TalentScout* | `main` | Actively Maintained (Best-Effort) |
| **Pillar III: Zero-Trust & Privacy-by-Design Client Tools** | *DeepGate-Zero, Prompt-Off, ClauseDiff, ScanSign, VeriZh, SlimVid, SpeakFlow, KidsPrepDictate, LeaveWell, PauseWell, Safe-Off* | `main` | Actively Maintained (Best-Effort) |
| **Pillar IV: Organizational Agility, P2P & Cognitive Tools** | *Lawgic, NatureCompass, Spatial-Deductive-Reasoning-Test, DISC-Assessment, SocialTag, BX-Score-Keeper* | `main` | Actively Maintained (Best-Effort) |
| **Pillar V: J.A.R. · Joint Applied Research** | *JAR-QubitLab, JAR-Black-Hole, JAR-fusion-core, JAR-Above-Tiangong, JAR-Skybound, JarAscent, Jayblade* | `main` | Actively Maintained (Best-Effort) |
| Archived / Deprecated Prototypes | Archived Repositories & EOL Tags | Archived | Unsupported |

---

## 3. Vulnerability Scope & Eligible Risks

Coordinated disclosure is welcomed for verifiable security, privacy, or governance-control defects within repositories owned by `jackylawck`:

- **Cryptographic & Supply-Chain Integrity:** Weak entropy, PBKDF2/AES-GCM/ECDSA implementation flaws, Sigstore/Rekor attestation bypasses, or vendor bundle / dataset SHA-256 checksum mismatches.
- **Client-Side & CSP Controls:** DOM-based Cross-Site Scripting (XSS), Content Security Policy (CSP) bypasses, `innerHTML` injection sinks, or unintended outbound network requests violating offline zero-upload guarantees.
- **BYOK Boundary & State Leakage (*DeepGate-Zero* & Volatile Tools):** Unintended cross-session data persistence (unexpected writes to `localStorage`, `sessionStorage`, `IndexedDB`, or Service Worker caches), `bfcache` state retention, `sk-` DLP scanner bypasses, or requests escaping the allowlisted API endpoint (`https://api.deepseek.com`).
- **Governance & AI Guardrail Failures:** Prompt-injection bypasses in local RAG prototypes, deterministic rule-engine logic bypasses, or unintended RBAC/COI bypass flaws and unredacted sensitive outputs in M365 reference workflow definitions.

**Out of Scope:** Volumetric DoS/DDoS testing, social engineering, theoretical findings lacking a reproducible Proof-of-Concept (PoC), and vulnerabilities belonging to third-party infrastructure or upstream service providers (including GitHub Pages, Cloudflare, Microsoft 365 cloud infrastructure, or upstream LLM API providers such as DeepSeek).

---

## 4. Coordinated Disclosure Procedure

If you identify a verifiable security defect or governance control bypass:

1. **Keep Reports Private:** Do not open public GitHub Issues, Discussions, or pull requests containing exploit payloads or unpatched vulnerability details.
2. **Primary Channel (GitHub Private Vulnerability Reporting):** Submit a confidential report via the affected repository's **Security → Advisories → Report a vulnerability** tab.
3. **Encrypted Alternative (PGP / Keybase):** For cross-repository issues or encrypted correspondence, contact via [keybase.io/jackylawck](https://keybase.io/jackylawck) encrypted to GPG Key ID `FFA3E47793F1CA32`. For initial non-sensitive coordination only, you may reach out via [LinkedIn](https://www.linkedin.com/in/jackylawck) with the subject `[SECURITY DISCLOSURE]`.
4. **Recommended Report Contents:**
   - Affected repository name, commit hash or live URL, and component.
   - Clear reproduction steps or a minimal Proof-of-Concept (PoC).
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
- This safe harbor applies solely to `jackylawck` project assets and does not authorize testing against third-party platforms or upstream providers (including GitHub, Cloudflare, external Microsoft 365 tenants, or upstream LLM API infrastructure).
- Public credit will be acknowledged in release notes or advisories upon remediation unless the researcher prefers to remain anonymous.
