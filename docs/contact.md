<a id="readme-top"></a>

<a id="english"></a>

<div align="center">

# Contact service

<p align="center"><a href="../README.md#technical-documentation">← Technical Documentation</a> | <a href="#portugues">Ler em português</a></p>

*Architecture, security, deployment and maintenance.*

</div>

<div align="center">

[Architecture and responsibilities](#architecture-and-responsibilities) · [Configuration and deployment](#configuration-and-deployment) · [Security and limits](#security-and-limits) · [Privacy and operations](#privacy-and-operations) · [Testing and release](#testing-and-release) · [References](#references)

</div>

---

<a id="architecture-and-responsibilities"></a>

### Architecture and responsibilities

The public form remains disabled. Activation depends on the technical, contractual and legal controls described in this document.

The static Landing uses the canonical contact controller. The browser obtains a challenge token from Turnstile and submits JSON to the Worker; Turnstile is not a message relay. The Worker verifies the token with Siteverify, validates input and signs an envelope for Apps Script. MailApp sends to a fixed recipient. The service has no separate message database.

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

The service sources, credentials and deployment settings are not public site resources. See [Landing integration](./landing.md#english).

---

<a id="configuration-and-deployment"></a>

### Configuration and deployment

1. Keep `contact.ready` and the Apps Script `CONTACT_ENABLED` property false. Retain a backup of deployed versions and verify candidate hashes before editing.
2. In Cloudflare, use a Managed Turnstile widget for `eduardojr-pereira.github.io`, with action `contact` and no pre-clearance. The site key is public; the secret is not. Hostname checks are not path restrictions.
3. Deploy the Apps Script source and manifest as a web app executing as the owner, accessible to anyone. Its only OAuth scope is `script.send_mail`. In Script Properties set `CONTACT_RECIPIENT` to the controlled mailbox, `CONTACT_SHARED_SECRET` to a random 64-character hexadecimal string, and `CONTACT_ENABLED` to `false`. The shared secret is used as UTF-8 text. Never commit property values or the web-app URL. Save a new deployment version and preserve the previous version for rollback.
4. Configure Worker `ep-portfolio-contact` on the Free plan, using `worker.js` and `wrangler.jsonc` as the configuration contract. Set secrets `TURNSTILE_SECRET_KEY`, `CONTACT_SHARED_SECRET` (same value), `CONTACT_MAIL_ENDPOINT` (Apps Script `/exec` URL). Bind `CONTACT_RATE_LIMITER`, namespace `1001`, five requests per 60 seconds. Disable observability and preview URLs; verify actual dashboard settings. The public route is `/contact`. No automatic deployment is configured. Do not run a deployment command without explicit approval.
5. Confirm the live Worker and Apps Script match the reviewed sources and preserve the disabled state until controlled acceptance. Publish legal notices before accepting real messages. Only after privacy, account security and release gates are satisfied, enable transport in a controlled test and verify delivery using synthetic data. Disable again if any check fails.

---

<a id="security-and-limits"></a>

### Security and limits

The browser, Worker and Apps Script independently enforce limits: name 120, email 254, subject 160, message 4,000 characters (JavaScript string units). The Worker caps the body at 32,768 bytes; Apps Script caps the envelope at 32,768 characters and its payload at 24,000 characters. The Worker checks origin, method, content type, exact fields, Turnstile hostname and action; CORS is not authentication. Rate limiting uses a keyed IP derivative, not anonymous data, and is approximate and location-dependent. HMAC-SHA256 authenticates `v1`, timestamp, nonce and payload joined with newline characters. Apps Script validates the exact envelope, ±120-second age, nonce replay, switch and quota under a lock. Nonces expire logically at timestamp + 120 seconds and may remain in properties until a later eligible request cleans them up. Daily counters reserve attempts before sending; failed attempts can consume quota. No automatic retry is performed; an ambiguous response may still correspond to a sent message.

The application cap is 80 attempts per São Paulo calendar day, subject also to MailApp remaining quota. The recorded Google quota for consumer accounts is 100 recipients/day; verify the current limits and reset periods before activation. Cloudflare Free limits are provider-dependent. Target cost is zero within free quotas, not guaranteed uninterrupted availability. The public Apps Script endpoint can still consume execution resources when unauthenticated requests are rejected. HMAC protects authenticity, not confidentiality by itself; HTTPS protects transport. No custom logging of personal data is intended; provider technical records may persist. MailApp acceptance does not guarantee inbox delivery or response.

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

---

<a id="testing-and-release"></a>

### Testing and release

Run the canonical suite with `python -B tests/support.py --contact-site PATH_TO_BUILT_SITE` after an isolated complete build. The runner reports missing Node.js explicitly without installing it. For targeted checks, run `node tests/test_contact_runtime.cjs` and `node tests/test_contact_backend.cjs` where Node is already available; no dependency installation is required for these mocks. Run `python -B tests/test_contact_layout.py PATH_TO_BUILT_SITE` after an isolated complete build. Tests use synthetic data and do not prove live delivery. Verify the build excludes service sources, secrets and provisional CV assets; validate legal and button regressions. Direct backend checks and local layout validation do not replace tests of the deployed code. Revalidate affected negative cases, valid HMAC, replay, quota and switch; then test the real Turnstile on the authorized hostname, bilingual feedback, responsive CAPTCHA geometry and one synthetic email with correct Reply-To. Record evidence without personal data or secrets. Do not enable public transport until all gates are approved.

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

---

<a id="readme-top-pt-br"></a>

<a id="portugues"></a>

<div align="center">

# Serviço de contato

<p align="center"><a href="../README.pt-BR.md#technical-documentation">← Documentação Técnica</a> | <a href="#english">Read in English</a></p>

*Arquitetura, segurança, implantação e manutenção.*

</div>

<div align="center">

[Arquitetura e responsabilidades](#architecture-and-responsibilities-pt-br) · [Configuração e implantação](#configuration-and-deployment-pt-br) · [Segurança e limites](#security-and-limits-pt-br) · [Privacidade e operação](#privacy-and-operations-pt-br) · [Testes e liberação](#testing-and-release-pt-br) · [Referências](#references-pt-br)

</div>

---

<a id="architecture-and-responsibilities-pt-br"></a>

### Arquitetura e responsabilidades

O formulário público permanece desabilitado. A ativação depende dos controles técnicos, contratuais e jurídicos descritos neste documento.

A Landing estática usa o controlador canônico de contato. O navegador obtém um token do Turnstile e envia JSON ao Worker; o Turnstile não encaminha mensagens. O Worker verifica o token com Siteverify, valida os dados e assina um envelope para o Apps Script. O MailApp envia a um destinatário fixo. Não existe banco separado de mensagens.

```mermaid
flowchart LR
    B[Navegador Landing] -->|Desafio| T[Turnstile]
    T -->|Token| B
    B -->|JSON e token| W[Worker]
    W -->|Siteverify| T
    W -->|Envelope assinado| A[Apps Script]
    A -->|MailApp| G[Gmail]
```

| Fonte | Responsabilidade |
|---|---|
| `scripts/contact.js` | Validação local, desafio sob demanda, transporte e estados canônicos do botão |
| `config/institutional.json` | Origem, endpoint, chave pública, limites e chave de liberação |
| `services/contact/cloudflare/` | Validação no servidor, verificação do desafio, rate limiting e encaminhamento HMAC |
| `services/contact/apps_script/` | Autenticação, proteção contra repetição, cota e envio |
| `tests/test_contact_*.{py,cjs}` | Testes de layout e simulação de runtime/backend |

As fontes dos serviços, credenciais e configurações de implantação não são recursos públicos do site. Consulte a [integração da Landing](./landing.md#portugues).

---

<a id="configuration-and-deployment-pt-br"></a>

### Configuração e implantação

1. Mantenha `contact.ready` e a propriedade `CONTACT_ENABLED` do Apps Script como false. Preserve cópias das versões implantadas e confira os hashes do candidato antes de editar.
2. Na Cloudflare, utilize um widget Turnstile Managed para `eduardojr-pereira.github.io`, com ação `contact` e sem pre-clearance. A chave do site é pública; a chave secreta não. A verificação de hostname não restringe caminhos.
3. Implante o código e manifesto do Apps Script como aplicativo web executado pelo proprietário e acessível a qualquer pessoa. Seu único escopo OAuth é `script.send_mail`. Nas propriedades do script, configure `CONTACT_RECIPIENT` com a caixa postal controlada, `CONTACT_SHARED_SECRET` com uma sequência hexadecimal aleatória de 64 caracteres e `CONTACT_ENABLED` com `false`. O segredo compartilhado é usado como texto UTF-8. Nunca versione os valores das propriedades ou a URL do aplicativo web. Salve uma nova versão de implantação e preserve a anterior para recuperação.
4. Configure o Worker `ep-portfolio-contact` no plano Free, utilizando `worker.js` e `wrangler.jsonc` como contrato de configuração. Defina os secrets `TURNSTILE_SECRET_KEY`, `CONTACT_SHARED_SECRET` (mesmo valor) e `CONTACT_MAIL_ENDPOINT` (URL `/exec` do Apps Script). Vincule `CONTACT_RATE_LIMITER`, namespace `1001`, cinco solicitações por 60 segundos. Desative observabilidade e URLs de prévia; confira as configurações reais no painel. A rota pública é `/contact`. Não há implantação automática. Não execute comandos de implantação sem aprovação explícita.
5. Confirme que Worker e Apps Script ativos correspondem às fontes revisadas e preserve o estado desabilitado até o aceite controlado. Publique os avisos legais antes de aceitar mensagens reais. Somente após atender às condições de privacidade, segurança das contas e liberação, habilite o transporte em teste controlado e verifique a entrega com dados sintéticos. Desabilite novamente se qualquer verificação falhar.

---

<a id="security-and-limits-pt-br"></a>

### Segurança e limites

Navegador, Worker e Apps Script validam limites de forma independente: nome 120, e-mail 254, assunto 160, mensagem 4.000 caracteres (unidades de string JavaScript). O Worker limita o corpo a 32.768 bytes; o Apps Script limita o envelope a 32.768 caracteres e o payload a 24.000 caracteres. O Worker verifica origem, método, tipo de conteúdo, campos exatos, hostname e ação do Turnstile; CORS não é autenticação. O rate limiting usa derivado do IP com chave, não dado anônimo, e é aproximado e dependente da localização. HMAC-SHA256 autentica `v1`, timestamp, nonce e payload unidos por quebras de linha. O Apps Script verifica o envelope exato, idade de ±120 segundos, repetição do nonce, interruptor e cota sob bloqueio. Nonces expiram logicamente em timestamp + 120 segundos e podem permanecer nas propriedades até que nova solicitação elegível acione a limpeza. Contadores diários reservam tentativas antes do envio; falhas podem consumir cota. Não há repetição automática; resposta ambígua pode corresponder a mensagem já enviada.

O limite da aplicação é de 80 tentativas por dia civil de São Paulo, condicionado também à cota restante do MailApp. A cota registrada do Google para contas pessoais é de 100 destinatários por dia; confirme os limites e períodos de renovação vigentes antes da ativação. Limites Cloudflare Free dependem do provedor. O custo pretendido é zero dentro das cotas gratuitas, sem garantia de disponibilidade ininterrupta. O endpoint público do Apps Script ainda pode consumir recursos de execução ao rejeitar solicitações sem autenticação. HMAC protege autenticidade, não confidencialidade por si só; HTTPS protege o transporte. Não se pretende registrar dados pessoais em logs próprios; registros técnicos dos provedores podem permanecer. Aceitação pelo MailApp não garante entrega na caixa postal nem resposta.

---

<a id="privacy-and-operations-pt-br"></a>

### Privacidade e operação

<a id="governance-and-legal-bases-j01j03-pt-br"></a>

#### Governança e bases legais

Este é o registro operacional proposto para o responsável individual pelo portfólio, conforme a LGPD (arts. 6º, 7º, 10, 18, 33, 37, 46 e 48). O responsável deverá adotá-lo e mantê-lo antes da ativação pública. Não presuma enquadramento no regime de pequeno porte (Resolução ANPD 2/2022); documente a elegibilidade antes de invocar dispensas ou prazos ampliados. O serviço comum de contato não solicita dados sensíveis ou documentos, nem realiza marketing ou perfilamento. Não utilize legítimo interesse para dados sensíveis.

| Operação e dados | Finalidade e base proposta | Destinatários e retenção |
|---|---|---|
| Hospedagem: IP e metadados técnicos | Operação e segurança do website; legítimo interesse nas operações sob controle do responsável | GitHub Pages; política do provedor |
| Preferências: idioma e tema | Personalização solicitada; legítimo interesse | Somente navegador até exclusão ou substituição |
| Contato: nome, e-mail, assunto, mensagem | Responder consultas comuns; legítimo interesse. Medidas pré-contratuais a pedido do visitante: art. 7º V, quando aplicável | Worker, Apps Script, Gmail; cronograma da caixa postal abaixo |
| Verificação: token, IP e sinais de dispositivo/navegador; derivado do IP com chave | Prevenção de abuso; legítimo interesse nas operações do responsável | Cloudflare; processamento transitório e retenção do provedor; IP derivado é pseudonimizado, não anônimo |
| Autenticação: nonce, timestamp, contador diário | Prevenir replay e controlar cotas; legítimo interesse | Propriedades Apps Script; expiração lógica e limpeza de nonces descritas acima; contador diário substituído em dia posterior de uso |
| Solicitações de direitos, conservação legal e incidentes | Obrigações legais ou exercício regular de direitos, conforme o caso | Responsável e autoridades ou assessores necessários; conservação legal ou justificada |

**Avaliação preliminar de legítimo interesse.** Finalidade: responder ao contato profissional iniciado voluntariamente e prevenir abuso automatizado do endpoint público. Necessidade: e-mail e mensagem permitem responder; nome e assunto auxiliam identificação e triagem; verificação e limitação por chave reduzem abuso sem novo banco de mensagens. Reavaliar se nome e assunto obrigatórios continuam proporcionais; não ampliar a coleta sem revisão. Balanceamento: o visitante espera razoavelmente resposta e controles de segurança, mas pode não esperar tratamento internacional, sinais do dispositivo ou retenção em caixa postal. Riscos incluem uso indevido, bloqueio incorreto, exposição e conteúdo sensível inesperado. Salvaguardas: avisos claros, alternativa por e-mail, limites de entrada, sem anexos ou publicidade pelo responsável, sem logs próprios de dados pessoais, HTTPS, HMAC, permissões limitadas, retenção e procedimentos de direitos. Conclusão: legítimo interesse é base plausível para contato comum não sensível e segurança, condicionado às salvaguardas e à verificação dos fornecedores. Reavaliar mudanças de finalidade, campos, fornecedores, riscos ou legislação; esta avaliação não substitui a avaliação de transferências.

<a id="provider-roles-and-international-transfers-j04j05-pt-br"></a>

#### Papéis dos fornecedores e transferências internacionais

O responsável determina as finalidades do portfólio. A Cloudflare trata requisições no Worker e a verificação; seu adendo Turnstile também identifica finalidades próprias de controladora para aprimorar a detecção de bots. O Google processa execução do script e e-mail, inclusive armazenamento na caixa postal; não presuma termos empresariais na conta pessoal. O GitHub trata metadados de hospedagem sob seus termos. Confirme papéis, entidades contratantes, locais, suboperadores, retenção, transferências subsequentes e assistência em incidentes e direitos para as contas e operações efetivas.

| Fluxo | Evidência ainda necessária antes da liberação pública |
|---|---|
| Navegador para Turnstile / Worker | Distinguir coleta internacional direta de transferência entre agentes; verificar termos e mecanismo aplicável se houver transferência |
| Worker para Apps Script | Identificar exportador, importador, destino e transferências subsequentes; documentar mecanismo aplicável do art. 33 |
| Apps Script para Gmail / acesso à caixa postal | Verificar cobertura da conta pessoal Google, papéis, locais, transferências subsequentes e retenção |
| Hospedagem GitHub e e-mail direto | Revisar separadamente as operações existentes e garantias aplicáveis; desabilitar o formulário não as isenta |

Pela Resolução ANPD 19/2024, coleta internacional direta distingue-se de transferência entre agentes; permanecem os deveres aplicáveis da LGPD. Para transferência regulamentada, registrar a base legal e mecanismo aplicável do art. 33 (por exemplo, adequação dentro de seu escopo ou cláusulas-padrão brasileiras validamente incorporadas). Não equiparar cláusulas europeias, aviso de privacidade ou declaração genérica do fornecedor a comprovação de garantias brasileiras. Preservar evidências contratuais datadas das contas em ambiente privado; divulgar no aviso público informações exigidas sobre transferências e exercício de direitos. Se utilizado consentimento específico, cumprir os requisitos distintos do art. 33 VIII, sem presumir consentimento pelo envio do formulário. Não incluir checkbox genérico. Se não for possível estabelecer mecanismo válido nos planos gratuitos, manter formulário desabilitado e reavaliar arquitetura; não contratar ou trocar fornecedores sem aprovação.

<a id="retention-rights-and-incidents-j06j08-pt-br"></a>

#### Retenção, direitos e incidentes

Adotar revisão mensal da caixa postal: excluir spam e mensagens irrelevantes ao identificá-los; excluir correspondência encerrada em até 180 dias do encerramento ou antes, se desnecessária; conservar assuntos ativos somente enquanto necessários. Documentar exceções por obrigação legal ou exercício de direitos com motivo e data de revisão. Incluir enviados, arquivados, duplicatas e lixeira; esvaziar itens pertinentes da lixeira quando lícito. Backups e registros técnicos dos fornecedores seguem seus próprios instrumentos, não esse cronograma da caixa postal. Não manter mensagens pessoais no Git, logs, armazenamento do navegador ou artefatos de teste. Manter evidências operacionais em ambiente privado com acesso restrito, não neste repositório público.

Receber solicitações de titulares pelo e-mail institucional mesmo com formulário desabilitado. Registrar recebimento e escopo privadamente; verificar identidade de forma proporcional, sem pedir rotineiramente documentos de identidade; localizar registros pertinentes; responder por meio seguro e registrar resultado. Para confirmação/acesso, oferecer resposta simplificada imediata ou completa em até 15 dias, conforme aplicável (art. 19 da LGPD); avaliar demais direitos e prazos conforme o caso. Explicar exceções de conservação legal, acionar fornecedores quando necessário e indicar canal da ANPD se não resolvido. Não presumir prazos ampliados sem elegibilidade documentada.

Em suspeita de incidente: conter prontamente, desabilitar envios públicos e `CONTACT_ENABLED`, revogar acessos comprometidos, preservar evidências necessárias privadamente, identificar dados/categorias, pessoas afetadas, datas, consequências e mitigação, e registrar decisão sobre comunicação. Se houver possibilidade de risco ou dano relevante, comunicar ANPD e titulares no prazo aplicável (normalmente três dias úteis da ciência de que dados pessoais foram afetados, salvo regra legal distinta). Registrar todos os incidentes, inclusive não comunicados, por pelo menos cinco anos conforme Resolução 15/2024; restringir acesso e minimizar evidências. Revisar correções antes da reativação. Rotacionar segredo compartilhado nos dois serviços enquanto desabilitados e conferir autenticação; rotacionar credenciais Turnstile na Cloudflare e atualizar secret do Worker. Restaurar versões revisadas se necessário, mantendo envio desabilitado.

<a id="account-security-and-release-conditions-j09j10-pt-br"></a>

#### Segurança das contas e condições de liberação

Confirmar MFA em Google, Cloudflare e GitHub, meios de recuperação, sessões ativas, permissões mínimas, ausência de encaminhamentos ou delegações desnecessários na caixa postal, proteção dos códigos de recuperação e observabilidade desnecessária desabilitada. Guardar evidências privadamente; nunca versionar capturas de contas, segredos, mensagens reais ou códigos de recuperação. Verificações pendentes até comprovação pelo titular das contas. Manter ambas as páginas legais em `config/institutional.json`, preservando paridade bilíngue. Antes da ativação pública, adotar este procedimento, resolver transferências internacionais, verificar contas, atualizar aviso público para refletir estado habilitado e garantias aplicáveis, e obter aceite técnico e jurídico. Não se declara certificação jurídica; ambos os interruptores permanecem falsos até autorização.

---

<a id="testing-and-release-pt-br"></a>

### Testes e liberação

Após um build completo isolado, execute a suíte canônica com `python -B tests/support.py --contact-site CAMINHO_DO_SITE_GERADO`. O executor informa explicitamente a ausência do Node.js, sem instalá-lo. Para verificações específicas:

Execute `node tests/test_contact_runtime.cjs` e `node tests/test_contact_backend.cjs` onde Node já estiver disponível; não há instalação de dependências para essas simulações. Execute `python -B tests/test_contact_layout.py CAMINHO_DO_SITE_GERADO` após build completo isolado. Testes utilizam dados sintéticos e não comprovam entrega real. Confirme que o build exclui fontes dos serviços, segredos e currículos provisórios; valide regressões legais e dos botões. Teste também o código implantado: as verificações locais do backend e do layout não o substituem. Revalide casos negativos afetados, HMAC válido, repetição, cota e interruptor; depois teste o Turnstile real no hostname autorizado, feedback bilíngue, geometria responsiva do CAPTCHA e um e-mail sintético com Reply-To correto. Registre evidências sem dados pessoais ou segredos. Não habilite transporte público até aprovação de todas as condições.

---

<a id="references-pt-br"></a>

### Referências

- [Documentação Turnstile](https://developers.cloudflare.com/turnstile/) · [Adendo de privacidade](https://www.cloudflare.com/turnstile-privacy-policy/)
- [Limites do Worker](https://developers.cloudflare.com/workers/platform/limits/) · [Rate limiting](https://developers.cloudflare.com/workers/runtime-apis/bindings/rate-limit/)
- [Cotas Apps Script](https://developers.google.com/apps-script/guides/services/quotas?hl=pt-BR) · [MailApp](https://developers.google.com/apps-script/reference/mail/mail-app)
- [Privacidade Google](https://policies.google.com/privacy) · [Privacidade Cloudflare](https://www.cloudflare.com/privacypolicy/)
- [ANPD — Transferência internacional](https://www.gov.br/anpd/pt-br/assuntos/assuntos-internacionais/transferencia-internacional-de-dados)

- [LGPD](https://planalto.gov.br/ccivil_03/_ato2015-2018/2018/lei/l13709compilado.htm)
- [ANPD — Resolution 19/2024 / Resolução 19/2024](https://www.gov.br/anpd/pt-br/acesso-a-informacao/institucional/atos-normativos/regulamentacoes_anpd/resolucao-cd-anpd-no-19-de-23-de-agosto-de-2024)
- [ANPD — Resolution 2/2022 / Resolução 2/2022](https://www.gov.br/anpd/pt-br/acesso-a-informacao/institucional/atos-normativos/regulamentacoes_anpd/resolucao-cd-anpd-no-2-de-27-de-janeiro-de-2022)
- [ANPD — Resolution 15/2024 / Resolução 15/2024](https://bibliotecadigital.mj.gov.br/bitstream/1/12879/2/RES_ANPD_2024_15.html)
- [ANPD — Legitimate interest / Legítimo interesse](https://www.gov.br/anpd/pt-br/centrais-de-conteudo/materiais-educativos-e-publicacoes/guia_orientativo_hipoteses_legais_tratamento_de_dados_pessoais_legitimo_interesse)
- [ANPD — Incident notification / Comunicação de incidentes](https://www.gov.br/anpd/pt-br/canais_atendimento/agente-de-tratamento/comunicado-de-incidente-de-seguranca-cis)
- [Cloudflare — DPA](https://www.cloudflare.com/cloudflare-customer-dpa/)
- [Google — Data transfer frameworks / Transferências](https://policies.google.com/privacy/frameworks?hl=pt-BR)
- [Google — Apps Script terms](https://developers.google.com/apps-script/terms)
