<a id="readme-top"></a>

<p align="center"><a href="../README.pt-BR.md#technical-documentation">← Documentação Técnica</a> | <a href="./contact.md">Read in English</a></p>

<div align="center">

# Serviço de contato

*Arquitetura, segurança, implantação e manutenção.*

</div>

<div align="center">

[Arquitetura e responsabilidades](#architecture-and-responsibilities) · [Configuração e implantação](#configuration-and-deployment) · [Segurança e limites](#security-and-limits) · [Privacidade e operação](#privacy-and-operations) · [Testes e liberação](#testing-and-release) · [Referências](#references) · [Contato](#contact)

</div>

---

<a id="architecture-and-responsibilities"></a>

### Arquitetura e responsabilidades

O formulário público permanece desabilitado. A ativação depende dos controles técnicos, contratuais e jurídicos descritos neste documento.

A Landing estática consome o controlador canônico de contato. O navegador obtém um token do Turnstile e envia JSON ao Worker; o Turnstile não encaminha mensagens. O Worker verifica o token com Siteverify, valida os dados e assina um envelope para o Apps Script. O MailApp envia a um destinatário fixo. Não existe banco separado de mensagens.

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
| `config/institutional.json` | Origem, endpoint, chave pública, limites e interruptor de liberação |
| `services/contact/cloudflare/` | Validação no servidor, verificação do desafio, rate limiting e encaminhamento HMAC |
| `services/contact/apps_script/` | Autenticação, proteção contra repetição, cota e envio |
| `tests/test_contact_*.{py,cjs}` | Testes de layout e simulação de runtime/backend |

As fontes dos serviços, credenciais e configurações de implantação não são recursos públicos do site. Consulte a [integração da Landing](./landing.pt-BR.md).

<p align="right"><sub><a href="#readme-top">↑ Voltar ao topo</a></sub></p>

---

<a id="configuration-and-deployment"></a>

### Configuração e implantação

1. Mantenha `contact.ready` e a propriedade `CONTACT_ENABLED` do Apps Script como false. Preserve cópias das versões implantadas e confira os hashes do candidato antes de editar.
2. Na Cloudflare, utilize um widget Turnstile Managed para `eduardojr-pereira.github.io`, com ação `contact` e sem pre-clearance. A chave do site é pública; a chave secreta não. A verificação de hostname não restringe caminhos.
3. Implante o código e manifesto do Apps Script como aplicativo web executado pelo proprietário e acessível a qualquer pessoa. Seu único escopo OAuth é `script.send_mail`. Nas propriedades do script, configure `CONTACT_RECIPIENT` com a caixa postal controlada, `CONTACT_SHARED_SECRET` com uma sequência hexadecimal aleatória de 64 caracteres e `CONTACT_ENABLED` com `false`. O segredo compartilhado é usado como texto UTF-8. Nunca versione os valores das propriedades ou a URL do aplicativo web. Salve uma nova versão de implantação e preserve a anterior para recuperação.
4. Configure o Worker `ep-portfolio-contact` no plano Free, utilizando `worker.js` e `wrangler.jsonc` como contrato de configuração. Defina os secrets `TURNSTILE_SECRET_KEY`, `CONTACT_SHARED_SECRET` (mesmo valor) e `CONTACT_MAIL_ENDPOINT` (URL `/exec` do Apps Script). Vincule `CONTACT_RATE_LIMITER`, namespace `1001`, cinco solicitações por 60 segundos. Desative observabilidade e URLs de prévia; confira as configurações reais no painel. A rota pública é `/contact`. Não há implantação automática. Não execute comandos de implantação sem aprovação explícita.
5. Confirme que Worker e Apps Script ativos correspondem às fontes revisadas e preserve o estado desabilitado até o aceite controlado. Publique os avisos legais antes de aceitar mensagens reais. Somente após atender às condições de privacidade, segurança das contas e liberação, habilite o transporte em teste controlado e verifique a entrega com dados sintéticos. Desabilite novamente se qualquer verificação falhar.

<p align="right"><sub><a href="#readme-top">↑ Voltar ao topo</a></sub></p>

---

<a id="security-and-limits"></a>

### Segurança e limites

Navegador, Worker e Apps Script validam limites de forma independente: nome 120, e-mail 254, assunto 160, mensagem 4.000 caracteres (unidades de string JavaScript). O Worker limita o corpo a 32.768 bytes; o Apps Script limita o envelope a 32.768 caracteres e o payload a 24.000 caracteres. O Worker verifica origem, método, tipo de conteúdo, campos exatos, hostname e ação do Turnstile; CORS não é autenticação. O rate limiting usa derivado do IP com chave, não dado anônimo, e é aproximado e dependente da localização. HMAC-SHA256 autentica `v1`, timestamp, nonce e payload unidos por quebras de linha. O Apps Script verifica o envelope exato, idade de ±120 segundos, repetição do nonce, interruptor e cota sob bloqueio. Nonces expiram logicamente em timestamp + 120 segundos e podem permanecer nas propriedades até que nova solicitação elegível acione a limpeza. Contadores diários reservam tentativas antes do envio; falhas podem consumir cota. Não há repetição automática; resposta ambígua pode corresponder a mensagem já enviada.

O limite da aplicação é de 80 tentativas por dia civil de São Paulo, condicionado também à cota restante do MailApp. O Google lista atualmente 100 destinatários/dia para contas pessoais; limites e períodos de renovação podem mudar. Limites Cloudflare Free dependem do provedor. O custo pretendido é zero dentro das cotas gratuitas, sem garantia de disponibilidade ininterrupta. O endpoint público do Apps Script ainda pode consumir recursos de execução ao rejeitar solicitações sem autenticação. HMAC protege autenticidade, não confidencialidade por si só; HTTPS protege o transporte. Não se pretende registrar dados pessoais em logs próprios; registros técnicos dos provedores podem permanecer. Aceitação pelo MailApp não garante entrega na caixa postal nem resposta.

<p align="right"><sub><a href="#readme-top">↑ Voltar ao topo</a></sub></p>

---

<a id="privacy-and-operations"></a>

### Privacidade e operação

<a id="governança-e-bases-legais-j01j03"></a>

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

<a id="papéis-dos-fornecedores-e-transferências-internacionais-j04j05"></a>

#### Papéis dos fornecedores e transferências internacionais

O responsável determina as finalidades do portfólio. A Cloudflare trata requisições no Worker e a verificação; seu adendo Turnstile também identifica finalidades próprias de controladora para aprimorar a detecção de bots. O Google processa execução do script e e-mail, inclusive armazenamento na caixa postal; não presuma termos empresariais na conta pessoal. O GitHub trata metadados de hospedagem sob seus termos. Confirme papéis, entidades contratantes, locais, suboperadores, retenção, transferências subsequentes e assistência em incidentes e direitos para as contas e operações efetivas.

| Fluxo | Evidência ainda necessária antes da liberação pública |
|---|---|
| Navegador para Turnstile / Worker | Distinguir coleta internacional direta de transferência entre agentes; verificar termos e mecanismo aplicável se houver transferência |
| Worker para Apps Script | Identificar exportador, importador, destino e transferências subsequentes; documentar mecanismo aplicável do art. 33 |
| Apps Script para Gmail / acesso à caixa postal | Verificar cobertura da conta pessoal Google, papéis, locais, transferências subsequentes e retenção |
| Hospedagem GitHub e e-mail direto | Revisar separadamente as operações existentes e garantias aplicáveis; desabilitar o formulário não as isenta |

Pela Resolução ANPD 19/2024, coleta internacional direta distingue-se de transferência entre agentes; permanecem os deveres aplicáveis da LGPD. Para transferência regulamentada, registrar a base legal e mecanismo aplicável do art. 33 (por exemplo, adequação dentro de seu escopo ou cláusulas-padrão brasileiras validamente incorporadas). Não equiparar cláusulas europeias, aviso de privacidade ou declaração genérica do fornecedor a comprovação de garantias brasileiras. Preservar evidências contratuais datadas das contas em ambiente privado; divulgar no aviso público informações exigidas sobre transferências e exercício de direitos. Se utilizado consentimento específico, cumprir os requisitos distintos do art. 33 VIII, sem presumir consentimento pelo envio do formulário. Não incluir checkbox genérico. Se não for possível estabelecer mecanismo válido nos planos gratuitos, manter formulário desabilitado e reavaliar arquitetura; não contratar ou trocar fornecedores sem aprovação.

<a id="retenção-direitos-e-incidentes-j06j08"></a>

#### Retenção, direitos e incidentes

Adotar revisão mensal da caixa postal: excluir spam e mensagens irrelevantes ao identificá-los; excluir correspondência encerrada em até 180 dias do encerramento ou antes, se desnecessária; conservar assuntos ativos somente enquanto necessários. Documentar exceções por obrigação legal ou exercício de direitos com motivo e data de revisão. Incluir enviados, arquivados, duplicatas e lixeira; esvaziar itens pertinentes da lixeira quando lícito. Backups e registros técnicos dos fornecedores seguem seus próprios instrumentos, não esse cronograma da caixa postal. Não manter mensagens pessoais no Git, logs, armazenamento do navegador ou artefatos de teste. Manter evidências operacionais em ambiente privado com acesso restrito, não neste repositório público.

Receber solicitações de titulares pelo e-mail institucional mesmo com formulário desabilitado. Registrar recebimento e escopo privadamente; verificar identidade de forma proporcional, sem pedir rotineiramente documentos de identidade; localizar registros pertinentes; responder por meio seguro e registrar resultado. Para confirmação/acesso, oferecer resposta simplificada imediata ou completa em até 15 dias, conforme aplicável (art. 19 da LGPD); avaliar demais direitos e prazos conforme o caso. Explicar exceções de conservação legal, acionar fornecedores quando necessário e indicar canal da ANPD se não resolvido. Não presumir prazos ampliados sem elegibilidade documentada.

Em suspeita de incidente: conter prontamente, desabilitar envios públicos e `CONTACT_ENABLED`, revogar acessos comprometidos, preservar evidências necessárias privadamente, identificar dados/categorias, pessoas afetadas, datas, consequências e mitigação, e registrar decisão sobre comunicação. Se houver possibilidade de risco ou dano relevante, comunicar ANPD e titulares no prazo aplicável (normalmente três dias úteis da ciência de que dados pessoais foram afetados, salvo regra legal distinta). Registrar todos os incidentes, inclusive não comunicados, por pelo menos cinco anos conforme Resolução 15/2024; restringir acesso e minimizar evidências. Revisar correções antes da reativação. Rotacionar segredo compartilhado nos dois serviços enquanto desabilitados e conferir autenticação; rotacionar credenciais Turnstile na Cloudflare e atualizar secret do Worker. Restaurar versões revisadas se necessário, mantendo envio desabilitado.

<a id="segurança-das-contas-e-condições-de-liberação-j09j10"></a>

#### Segurança das contas e condições de liberação

Confirmar MFA em Google, Cloudflare e GitHub, meios de recuperação, sessões ativas, permissões mínimas, ausência de encaminhamentos ou delegações desnecessários na caixa postal, proteção dos códigos de recuperação e observabilidade desnecessária desabilitada. Guardar evidências privadamente; nunca versionar capturas de contas, segredos, mensagens reais ou códigos de recuperação. Verificações pendentes até comprovação pelo titular das contas. Manter ambas as páginas legais em `config/institutional.json`, preservando paridade bilíngue. Antes da ativação pública, adotar este procedimento, resolver transferências internacionais, verificar contas, atualizar aviso público para refletir estado habilitado e garantias aplicáveis, e obter aceite técnico e jurídico. Não se declara certificação jurídica; ambos os interruptores permanecem falsos até autorização.

<p align="right"><sub><a href="#readme-top">↑ Voltar ao topo</a></sub></p>

---

<a id="testing-and-release"></a>

### Testes e liberação

Após um build completo isolado, execute a suíte canônica com `python -B tests/support.py --contact-site CAMINHO_DO_SITE_GERADO`. O executor informa explicitamente a ausência do Node.js, sem instalá-lo. Para verificações específicas:

Execute `node tests/test_contact_runtime.cjs` e `node tests/test_contact_backend.cjs` onde Node já estiver disponível; não há instalação de dependências para essas simulações. Execute `python -B tests/test_contact_layout.py CAMINHO_DO_SITE_GERADO` após build completo isolado. Testes utilizam dados sintéticos e não comprovam entrega real. Confirme que o build exclui fontes dos serviços, segredos e currículos provisórios; valide regressões legais e dos botões. Verificações diretas do backend e validação visual local não substituem testes do código implantado. Revalide casos negativos afetados, HMAC válido, repetição, cota e interruptor; depois teste o Turnstile real no hostname autorizado, feedback bilíngue, geometria responsiva do CAPTCHA e um e-mail sintético com Reply-To correto. Registre evidências sem dados pessoais ou segredos. Não habilite transporte público até aprovação de todas as condições.

<p align="right"><sub><a href="#readme-top">↑ Voltar ao topo</a></sub></p>

---

<a id="references"></a>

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

<p align="right"><sub><a href="#readme-top">↑ Voltar ao topo</a></sub></p>

---

<a id="contact"></a>

<!-- EP-FOOTER:START -->
### Contato

<div align="center">

<a href="https://eduardojr-pereira.github.io/data-science-portfolio/"><img src="https://raw.githubusercontent.com/eduardojr-pereira/ep-brand-assets/main/assets/logos/logo_initials.png" alt="EP logo" height="90"></a>

Vamos nos conectar e trocar ideias e oportunidades.

<a href="mailto:eduardojr.pereira@gmail.com"><img src="https://raw.githubusercontent.com/eduardojr-pereira/ep-brand-assets/main/assets/icons/gmail_icon.svg" alt="Email" height="27"></a>&nbsp;&nbsp;
<a href="https://www.linkedin.com/in/eduardo-jr-pereira/"><img src="https://raw.githubusercontent.com/eduardojr-pereira/ep-brand-assets/main/assets/icons/linkedin_icon.svg" alt="LinkedIn" height="27"></a>&nbsp;&nbsp;
<a href="https://github.com/eduardojr-pereira"><img src="https://raw.githubusercontent.com/eduardojr-pereira/ep-brand-assets/main/assets/icons/github_icon.svg" alt="GitHub" height="27"></a>&nbsp;&nbsp;
<a href="https://discord.com/users/533043855122235393"><img src="https://raw.githubusercontent.com/eduardojr-pereira/ep-brand-assets/main/assets/icons/discord_icon.svg" alt="Discord" height="27"></a>

</div>

<!-- EP-FOOTER:END -->
