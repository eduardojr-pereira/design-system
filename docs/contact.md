<a id="readme-top"></a>

<p align="center"><a href="../README.md#technical-documentation">← Technical Documentation</a> | <a href="./contact.pt-BR.md">Ler em português</a></p>

<div align="center">

# Contact service

*Architecture, security, deployment and maintenance.*

</div>

<div align="center">

[Architecture and responsibilities](#architecture-and-responsibilities) · [Configuration and deployment](#configuration-and-deployment) · [Security and limits](#security-and-limits) · [Privacy and operations](#privacy-and-operations) · [Testing and release](#testing-and-release) · [References](#references) · [Contact](#contact)

</div>

---

<a id="architecture-and-responsibilities"></a>

### Architecture and responsibilities

The public form remains disabled. Activation depends on the technical, contractual and legal controls described in this document.

The static Landing consumes the canonical contact controller. The browser obtains a challenge token from Turnstile and submits JSON to the Worker; Turnstile is not a message relay. The Worker verifies the token with Siteverify, validates input and signs an envelope for Apps Script. MailApp sends to a fixed recipient. The service has no separate message database.

```mermaid
flowchart LR
    B[Landing browser] -->|Challenge| T[Turnstile]
    T -->|Token| B
    B -->|JSON and token| W[Worker]
    W -->|Siteverify| T
    W -->|Signed envelope| A[Apps Script]
    A -->|MailApp| G[Gmail]
```

| Source | Responsibility |
|---|---|
| `scripts/contact.js` | Local validation, deferred challenge, transport, canonical button states |
| `config/institutional.json` | Public origin, endpoint, site key, field limits and release switch |
| `services/contact/cloudflare/` | Server validation, challenge verification, rate limiting, HMAC forwarding |
| `services/contact/apps_script/` | Authentication, replay protection, quota and email delivery |
| `tests/test_contact_*.{py,cjs}` | Layout and simulated runtime/backend checks |

The service sources, credentials and deployment settings are not public site resources. See [Landing integration](./landing.md).

<p align="right"><sub><a href="#readme-top">↑ Back to top</a></sub></p>

---

<a id="configuration-and-deployment"></a>

### Configuration and deployment

1. Keep `contact.ready` and the Apps Script `CONTACT_ENABLED` property false. Retain a backup of deployed versions and verify candidate hashes before editing.
2. In Cloudflare, use a Managed Turnstile widget for `eduardojr-pereira.github.io`, with action `contact` and no pre-clearance. The site key is public; the secret is not. Hostname checks are not path restrictions.
3. Deploy the Apps Script source and manifest as a web app executing as the owner, accessible to anyone. Its only OAuth scope is `script.send_mail`. In Script Properties set `CONTACT_RECIPIENT` to the controlled mailbox, `CONTACT_SHARED_SECRET` to a random 64-character hexadecimal string, and `CONTACT_ENABLED` to `false`. The shared secret is used as UTF-8 text. Never commit property values or the web-app URL. Save a new deployment version and preserve the previous version for rollback.
4. Configure Worker `ep-portfolio-contact` on the Free plan, using `worker.js` and `wrangler.jsonc` as the configuration contract. Set secrets `TURNSTILE_SECRET_KEY`, `CONTACT_SHARED_SECRET` (same value), `CONTACT_MAIL_ENDPOINT` (Apps Script `/exec` URL). Bind `CONTACT_RATE_LIMITER`, namespace `1001`, five requests per 60 seconds. Disable observability and preview URLs; verify actual dashboard settings. The public route is `/contact`. No automatic deployment is configured. Do not run a deployment command without explicit approval.
5. Confirm the live Worker and Apps Script match the reviewed sources and preserve the disabled state until controlled acceptance. Publish legal notices before accepting real messages. Only after privacy, account security and release gates are satisfied, enable transport in a controlled test and verify delivery using synthetic data. Disable again if any check fails.

<p align="right"><sub><a href="#readme-top">↑ Back to top</a></sub></p>

---

<a id="security-and-limits"></a>

### Security and limits

The browser, Worker and Apps Script independently enforce limits: name 120, email 254, subject 160, message 4,000 characters (JavaScript string units). The Worker caps the body at 32,768 bytes; Apps Script caps the envelope at 32,768 characters and its payload at 24,000 characters. The Worker checks origin, method, content type, exact fields, Turnstile hostname and action; CORS is not authentication. Rate limiting uses a keyed IP derivative, not anonymous data, and is approximate and location-dependent. HMAC-SHA256 authenticates `v1`, timestamp, nonce and payload joined with newline characters. Apps Script validates the exact envelope, ±120-second age, nonce replay, switch and quota under a lock. Nonces expire logically at timestamp + 120 seconds and may remain in properties until a later eligible request cleans them up. Daily counters reserve attempts before sending; failed attempts can consume quota. No automatic retry is performed; an ambiguous response may still correspond to a sent message.

The application cap is 80 attempts per São Paulo calendar day, subject also to MailApp remaining quota. Google currently lists 100 recipients/day for consumer accounts; limits and reset periods can change. Cloudflare Free limits are provider-dependent. Target cost is zero within free quotas, not guaranteed uninterrupted availability. The public Apps Script endpoint can still consume execution resources when unauthenticated requests are rejected. HMAC protects authenticity, not confidentiality by itself; HTTPS protects transport. No custom logging of personal data is intended; provider technical records may persist. MailApp acceptance does not guarantee inbox delivery or response.

<p align="right"><sub><a href="#readme-top">↑ Back to top</a></sub></p>

---

<a id="privacy-and-operations"></a>

### Privacy and operations

<a id="governance-and-legal-bases-j01j03"></a>

#### Governance and legal bases

This is the proposed operational record for the individual portfolio controller under the LGPD (arts. 6, 7, 10, 18, 33, 37, 46 and 48). The controller must adopt and maintain it before public activation. Do not assume eligibility for the small-agent regime (ANPD Resolution 2/2022); document eligibility before relying on exemptions or extended deadlines. The ordinary contact service does not request sensitive data or documents, and does not perform marketing or profiling. Do not use legitimate interest for sensitive data.

| Operation and data | Purpose and proposed basis | Recipients and retention |
|---|---|---|
| Hosting: IP and technical metadata | Website operation and security; legitimate interest for operations under the controller's control | GitHub Pages; provider policy |
| Interface preferences: language and theme | Requested interface personalization; legitimate interest | Browser only until cleared or replaced |
| Contact: name, email, subject, message | Reply to ordinary enquiries; legitimate interest. Steps towards a contract at the visitor's request: art. 7 V, where applicable | Worker, Apps Script, Gmail; mailbox schedule below |
| Challenge: token, IP and device/browser signals; keyed IP derivative | Abuse prevention; legitimate interest for the controller's operations | Cloudflare; transient request processing and provider retention; keyed IP is pseudonymous, not anonymous |
| Authentication: nonce, timestamp, daily counter | Replay prevention and quota control; legitimate interest | Apps Script properties; nonce logical expiry as described above, cleanup on eligible requests; current daily counter replaced on subsequent day of use |
| Rights requests, legal holds and incident records | Legal obligations or regular exercise of rights as applicable | Controller and necessary authorities or advisers; statutory or justified retention |

**Preliminary legitimate-interest assessment.** Purpose: respond to voluntarily initiated professional contact and prevent automated abuse of a public endpoint. Necessity: email and message permit a response; name and subject aid identification and triage; the challenge and keyed rate limit reduce abuse without a new message database. Reassess whether mandatory name and subject remain proportionate; do not expand collection without review. Balance: a visitor reasonably expects a response and security checks, but may not expect cross-border processing, device signals or mailbox retention. Risks include misuse, false blocking, disclosure and unexpected sensitive content. Safeguards: clear notices, email alternative, bounded input, no attachments or advertising use by the controller, no custom personal-data logging, HTTPS, HMAC, limited permissions, retention and rights procedures. Conclusion: legitimate interest is a plausible basis for ordinary non-sensitive contact and security, conditional on safeguards and verified provider arrangements. Reassess on changes in purpose, fields, providers, risks or law; this assessment is not a completed transfer assessment.

<a id="provider-roles-and-international-transfers-j04j05"></a>

#### Provider roles and international transfers

The controller determines the portfolio purposes. Cloudflare handles Worker processing and verification; its Turnstile addendum also identifies its own controller purposes for improving bot detection. Google handles script execution and email, including mailbox storage; do not assume the consumer account has enterprise processing terms. GitHub processes hosting metadata under its own terms. Confirm the roles, contracting entities, locations, subprocessors, retention, onward transfers and incident/rights assistance for the actual accounts and each operation.

| Flow | Evidence still needed before public release |
|---|---|
| Browser to Turnstile / Worker | Identify direct international collection versus an export between agents; verify the applicable terms and transfer basis if a transfer occurs |
| Worker to Apps Script | Identify exporter, importer, destination and onward transfers; document an applicable art. 33 mechanism |
| Apps Script to Gmail / mailbox access | Verify Google consumer-account coverage, roles, locations, onward transfers and retention |
| GitHub hosting and direct email | Separately review existing operations and applicable safeguards; a disabled form does not exempt them |

Under ANPD Resolution 19/2024, direct international collection is distinct from a transfer between agents; applicable LGPD duties remain. For a regulated transfer, record its legal basis and an applicable art. 33 mechanism (e.g. adequacy within its scope or Brazilian standard clauses validly incorporated). Do not equate EU clauses, a privacy notice, or a provider's generic compliance statement with proof of Brazilian safeguards. Preserve dated account-specific contractual evidence privately; disclose required transfer information and rights mechanisms in the public notice. If relying on specific consent, it must satisfy the distinct requirements of art. 33 VIII and cannot be assumed from submitting the form. No blanket consent checkbox is introduced. If a valid mechanism cannot be established under free plans, leave the form disabled and reassess the architecture; do not pay or change providers without approval.

<a id="retention-rights-and-incidents-j06j08"></a>

#### Retention, rights and incidents

Adopt a monthly mailbox review: remove spam and irrelevant messages on identification; delete closed correspondence within 180 days of closure or sooner if unnecessary; retain active matters only while necessary. Document exceptions for legal obligations or rights with reason and review date. Include sent mail, archived messages, duplicates and trash; empty relevant trash where lawful. Provider backups and technical records follow provider arrangements, not this mailbox schedule. Do not keep personal messages in Git, logs, browser storage or test artifacts. Keep operational evidence privately with restricted access, not in this public repository.

Accept rights requests at the institutional email even when the form is disabled. Register receipt and scope privately; verify identity proportionately without routinely requesting identity documents; search relevant records; respond securely and record the outcome. For confirmation/access, offer a simplified response immediately or a complete response within 15 days as applicable (LGPD art. 19); assess other rights and deadlines case by case. Explain legal retention exceptions, contact providers when necessary and give the ANPD channel if unresolved. Do not assume extended deadlines without documented eligibility.

On suspected incidents: contain promptly, disable public submissions and `CONTACT_ENABLED`, revoke compromised access, preserve necessary evidence privately, determine data/categories, affected people, dates, consequences and mitigation, and document the decision on notification. If relevant risk or damage may occur, notify ANPD and affected individuals within the applicable deadline (normally three business days from knowledge that personal data were affected, unless a different legal rule applies). Record all incidents, including non-notified ones, for at least five years under Resolution 15/2024; restrict access and minimize evidence. Review corrective actions before reactivation. Rotate the shared secret on both services while disabled and verify authentication; rotate Turnstile credentials through Cloudflare and update the Worker secret. Roll back reviewed versions if needed, keeping sending disabled.

<a id="account-security-and-release-conditions-j09j10"></a>

#### Account security and release conditions

Confirm MFA on Google, Cloudflare and GitHub, recovery methods, active sessions, minimum permissions, no unnecessary mailbox forwarding or delegation, protected recovery codes and disabled unnecessary observability. Store evidence privately; never commit account screenshots, secrets, real messages or recovery codes. These checks are pending until verified by the account owner. Maintain both legal pages in `config/institutional.json`, retaining bilingual parity. Before public activation, adopt this procedure, resolve international transfers, verify accounts, update the public notice to reflect the enabled state and applicable guarantees, and obtain technical and legal acceptance. No legal certification is claimed; both release switches remain false until authorized.

<p align="right"><sub><a href="#readme-top">↑ Back to top</a></sub></p>

---

<a id="testing-and-release"></a>

### Testing and release

Run the canonical suite with `python -B tests/support.py --contact-site PATH_TO_BUILT_SITE` after an isolated complete build. The runner reports missing Node.js explicitly without installing it. For targeted checks, run `node tests/test_contact_runtime.cjs` and `node tests/test_contact_backend.cjs` where Node is already available; no dependency installation is required for these mocks. Run `python -B tests/test_contact_layout.py PATH_TO_BUILT_SITE` after an isolated complete build. Tests use synthetic data and do not prove live delivery. Verify the build excludes service sources, secrets and provisional CV assets; validate legal and button regressions. Direct backend checks and local layout validation do not replace tests of the deployed code. Revalidate affected negative cases, valid HMAC, replay, quota and switch; then test the real Turnstile on the authorized hostname, bilingual feedback, responsive CAPTCHA geometry and one synthetic email with correct Reply-To. Record evidence without personal data or secrets. Do not enable public transport until all gates are approved.

<p align="right"><sub><a href="#readme-top">↑ Back to top</a></sub></p>

---

<a id="references"></a>

### References

- [Turnstile documentation](https://developers.cloudflare.com/turnstile/) · [Privacy addendum](https://www.cloudflare.com/turnstile-privacy-policy/)
- [Worker limits](https://developers.cloudflare.com/workers/platform/limits/) · [Rate limiting](https://developers.cloudflare.com/workers/runtime-apis/bindings/rate-limit/)
- [Apps Script quotas](https://developers.google.com/apps-script/guides/services/quotas) · [MailApp](https://developers.google.com/apps-script/reference/mail/mail-app)
- [Google privacy](https://policies.google.com/privacy) · [Cloudflare privacy](https://www.cloudflare.com/privacypolicy/)
- [ANPD international transfers](https://www.gov.br/anpd/pt-br/assuntos/assuntos-internacionais/transferencia-internacional-de-dados)

- [LGPD](https://planalto.gov.br/ccivil_03/_ato2015-2018/2018/lei/l13709compilado.htm)
- [ANPD — Resolution 19/2024 / Resolução 19/2024](https://www.gov.br/anpd/pt-br/acesso-a-informacao/institucional/atos-normativos/regulamentacoes_anpd/resolucao-cd-anpd-no-19-de-23-de-agosto-de-2024)
- [ANPD — Resolution 2/2022 / Resolução 2/2022](https://www.gov.br/anpd/pt-br/acesso-a-informacao/institucional/atos-normativos/regulamentacoes_anpd/resolucao-cd-anpd-no-2-de-27-de-janeiro-de-2022)
- [ANPD — Resolution 15/2024 / Resolução 15/2024](https://bibliotecadigital.mj.gov.br/bitstream/1/12879/2/RES_ANPD_2024_15.html)
- [ANPD — Legitimate interest / Legítimo interesse](https://www.gov.br/anpd/pt-br/centrais-de-conteudo/materiais-educativos-e-publicacoes/guia_orientativo_hipoteses_legais_tratamento_de_dados_pessoais_legitimo_interesse)
- [ANPD — Incident notification / Comunicação de incidentes](https://www.gov.br/anpd/pt-br/canais_atendimento/agente-de-tratamento/comunicado-de-incidente-de-seguranca-cis)
- [Cloudflare — DPA](https://www.cloudflare.com/cloudflare-customer-dpa/)
- [Google — Data transfer frameworks / Transferências](https://policies.google.com/privacy/frameworks?hl=pt-BR)
- [Google — Apps Script terms](https://developers.google.com/apps-script/terms)

<p align="right"><sub><a href="#readme-top">↑ Back to top</a></sub></p>

---

<a id="contact"></a>

<!-- EP-FOOTER:START -->
### Contact

<div align="center">

<a href="https://eduardojr-pereira.github.io/data-science-portfolio/"><img src="https://raw.githubusercontent.com/eduardojr-pereira/ep-brand-assets/main/assets/logos/logo_initials.png" alt="EP logo" height="90"></a>

Let's connect and exchange ideas and opportunities.

<a href="mailto:eduardojr.pereira@gmail.com"><img src="https://raw.githubusercontent.com/eduardojr-pereira/ep-brand-assets/main/assets/icons/gmail_icon.svg" alt="Email" height="27"></a>&nbsp;&nbsp;
<a href="https://www.linkedin.com/in/eduardo-jr-pereira/"><img src="https://raw.githubusercontent.com/eduardojr-pereira/ep-brand-assets/main/assets/icons/linkedin_icon.svg" alt="LinkedIn" height="27"></a>&nbsp;&nbsp;
<a href="https://github.com/eduardojr-pereira"><img src="https://raw.githubusercontent.com/eduardojr-pereira/ep-brand-assets/main/assets/icons/github_icon.svg" alt="GitHub" height="27"></a>&nbsp;&nbsp;
<a href="https://discord.com/users/533043855122235393"><img src="https://raw.githubusercontent.com/eduardojr-pereira/ep-brand-assets/main/assets/icons/discord_icon.svg" alt="Discord" height="27"></a>

</div>

<!-- EP-FOOTER:END -->
