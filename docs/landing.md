<a id="readme-top"></a>

<a id="english"></a>

<div align="center">

# Landing integration

<p align="center"><a href="../README.md#technical-documentation">← Technical Documentation</a> | <a href="#portugues">Ler em português</a></p>

*Institutional page composition, configuration and shared interaction contracts.*

</div>

<div align="center">

[Overview](#overview) · [Institutional configuration and media contracts](#institutional-configuration-and-media-contracts) · [Section composition](#section-composition) · [Motion and localization](#motion-and-localization)

</div>

---

<a id="overview"></a>

### Overview

The derived registry plan selects the canonical institutional landing with `landing_content: true`. Without that field, technical fixtures retain their original contract. `config/institutional.json` owns the bilingual page title, editorial copy, About panels, media references, CTA geometry and current legal page content; `config/brand.json` and `config/navigation.json` remain authoritative for identity and navigation. `tools/institutional.py` loads the content and validates institutional media; `tools/landing.py` maps authorized catalog records and project evidence into canonical component inputs. `templates/landing_content.html` composes the approved sections through `templates/landing.html`. `styles/landing.css` and `scripts/landing.js` own landing-specific layout and behavior, not global preference or motion state.

---

<a id="institutional-configuration-and-media-contracts"></a>

### Institutional configuration and media contracts

- **Responsibility — `config/institutional.json`:** schema v1 with `copy`, `about`, `media`, `outlines`, `page_title`, `cv` and `legal` (privacy and terms, each title, subtitle, revision date, sections and references). Preserve bilingual values, navigation-owned IDs, and inert CTA paths. **Boundaries:** no project metrics, evidence, registry, deployment routes or runtime preferences.
- **Responsibility — `assets/media_provenance.json`:** schema v1, `assets` keyed by Design-System-root-relative resource paths with current SHA-256 and source/rights metadata. **Boundaries:** no claim of permission, no analytical evidence and no runtime data. The original hashes of optimized assets are retained in `derived_from_sha256`; academic crests are excluded from distribution. Landing images are WebP: About Approach and Knowledge 1024 × 1024, Journey 1600 × 899, portrait 1089 × 1445, Contact pair 1600 × 800, CTA poster 1440 × 1080. The CTA video remains H.264/MP4 at 1440 × 1080, 60 fps, 180 frames, 3 seconds (CRF 21, faststart). `assets/images/` owns portrait, backgrounds, poster and textures; `assets/videos/` owns video. Existing `assets/logos/` also owns the favicon and webclip; `icons/` is independent.
- The resource service publishes explicitly selected institutional media once under `shared/`, and the landing context resolves the same shared paths. Provenance is build documentation, not runtime content. The Portfolio registry owns routes and build inclusion; it does not own institutional copy. The approved editorial base of privacy/terms is rendered through `templates/legal.html` and `styles/legal.css` on the existing legal routes, using the canonical header, footer and localization. Legal references are resolved by `tools/institutional.py`; license links follow the active locale. The preview revision date is not an effective publication date. Final legal review must reflect the actual contact provider and data-processing practices before publication.
- Featured projects are selected by the registry's unique positive `featured_order`, independently of collection and catalog order; omission or null means not featured. When no eligible project exists, the section retains its heading, navigation and localized Coming soon message. Their required v4 `project.json` `showcase` declaration selects chart IDs from `report.charts`, captions from project translations and references to canonical numeric definitions in `report.metrics`. `tools/project_evidence.py` loads the same original chart inputs and translations for both consumers in one build.

  The original chart specifications and canonical metric values are the evidence sources. The compact chart mount uses the existing Plotly runtime and language/theme state, static presentation and the existing slideshow controls. Original chart specifications stay private to build inputs; the per-page inert payload is a rendering representation, not a second source. Collection and filter labels are derived from the single `collections` registry.

Static images retain a fixed source and localized alternative text. Routing validation rejects unsupported URL attributes. The navigation primitive supports explicitly localized documentation links, whose destinations are validated by `tools/routing.py`; no per-page preference controller is added. The builder copies selected institutional media, declared report artifacts and allowed shared resources. Graphical report badges are limited to explicitly selected license assets; technology labels remain text. See the [badge guide](badges.md#english).

Validate institutional media, browser delivery and public routes independently of component tests. Contact transport remains disabled until technical, legal and third-party rights requirements are satisfied. The institutional composition does not own scientific evidence.

The shared CV action uses `config/institutional.json` (`cv.ready`, `cv.files`). The canonical paths are `assets/cv/eduardo_pereira_cv_en.pdf` and `assets/cv/eduardo_pereira_cv_pt_br.pdf`. While `ready` is false, the existing localized notice is preserved and neither PDF is copied into the site. Both approved CVs are enabled (`ready: true`); update their contents at the same canonical paths. The institutional validator rejects the generated placeholder marker. The builder resolves localized relative download links for the Hero and shared Footer, using the existing navigation service.

---

<a id="section-composition"></a>


### Section composition

#### Hero

The two fixed lines and first specialty derive in lowercase from the institutional signature; four additional specialties and editorial copy come from institutional content. Independently composed line sizes occupy a clipped headline column, with a separate orbit column on wide screens and a flexible orbit row on mobile. The fixed title lines enter from alternating left and right origins; the specialty line and CV enter from the left, while the orbit and editorial copy enter from the right. All use the shared 1400ms editorial profile and bounded order. The third line is a stable grid with a fixed copper slash and a five-second shared motion cycle. The line itself is a native persistent pause/resume action (`aria-pressed`), with static fallback and reduced-motion support; rotations are not individually announced.

The CV action uses the canonical radial button and download icon. With `cv.ready: true`, it downloads the approved PDF for the active language; when disabled, it displays the shared localized pending notice.

#### Selected Projects and catalog

The selected project navigation is in normal flow above the project title; the section heading is not sticky. The section uses minimum usable viewport height only in wide landscape compositions and flows naturally on constrained screens. Evidence uses the shared analytical media presentation, preserves the complete chart frame and uses the existing slideshow controls. Catalog search stays open at the existing 650px mobile breakpoint. The marquee remains the shared interactive component and a neutral scroll-navigation region.

Areas reuses the existing navigation with primary and secondary domains, OR multi-selection, and combination with collection and search. Search includes domains, topics, technologies and existing text. Generated project and metric value keys use stable identities; historical chart mounts are preserved.

Catalog cards use registry-owned bilingual landing titles and one-sentence subtitles, retain technology labels in search without rendering badges, and expose only the right-aligned report CTA. Areas, original metadata and topics remain searchable. The collection eyebrow keeps the canonical size and copper dot, with upright uppercase text. The Light hero uses an extended slate gradient; Dark and the orbit action are unchanged. The single slate marquee retains the native contact link and pause control; its transparent circular hover indicator follows the native pointer, with no arrow or motion under reduced motion.

#### About

At every width, the first panel (Background) opens by default. With JavaScript, one panel stays open. Selecting another panel closes the previous one. At intermediate widths the portrait sits above the lateral panels, retaining reading width. The lateral layout keeps a stable-width asymmetrical copy area, delayed reveal and the contextual shared disclosure duration. The active rail uses copper; inactive rails use theme ink. The closing caption aligns right. Only the three non-academic panels use decorative backgrounds. Decorative panel artwork uses 40% opacity in light and 25% in dark. Panel numbers appear only on the disclosure summaries. At 760px and below, panels expand vertically and credentials stack. Without JavaScript, the browser lets users close the active panel. Institutional bilingual paragraphs, identifiers, credentials and media references are validated by `tools/landing.py`.

The enhanced lateral panel width derives from the number of direct disclosures; the current four-panel native layout remains the fallback.

#### CTA

The CTA uses the full usable viewport video stage, scroll runway, reversible mask geometry and a contrast-protected radial action after reveal, without an extra caption strip or scroll cue. Start a Conversation is a repeated localized ring label; the orbit is centered independently of playback. Hero and CTA use the same borderless orbit sizing, transparent rest state and canonical expanding hover fill. The video surface is a native pause/resume button with a localized tooltip and visible keyboard-focus label; there is no separate persistent pause button. Source and poster belong to institutional media. Reduced motion retains the static poster unless playback is explicitly requested; short viewports retain the unmasked stage. Autoplay failure is distinct from user pause and may be retried.

<a id="contact-and-footer-the-enhanced-lateral-panel-width-derives-from-the-number-of-direct-disclosures-the-current-four-panel-native-layout-remains-the-fallback"></a>

<a id="contact-and-footer"></a>

#### Contact and footer

Contact uses shared focus-only underlines, high-contrast text selection, contextual invalid states, local validation, illustration and scrims. The form grows naturally beyond the minimum usable viewport, with compact vertical spacing on short notebooks, one-column fields at form content widths of 430px or less, and stacked art/form layout through 760px. Illustration measurement uses the same 760px breakpoint. Only the decorative plates clip overflow. The common landing rhythm is compact on short desktop viewports, with a 5% heading reduction and no fixed content heights. The public contact endpoint is declared but disabled pending release; the institutional email remains in `config/brand.json` and remains accessible through the footer email link, not in the form. Feedback never claims delivery without confirmed transport acceptance. The shared footer owns social links and the same localized CV download action used by the Hero. No landing-local notice copy or handler is required.

The `scripts/contact.js` controller owns validation, deferred Turnstile verification and transport; `scripts/landing.js` retains illustration behavior. Reserved error, feedback and CAPTCHA slots preserve the approved geometry. See the [contact service documentation](./contact.md#english) for configuration, security, tests and release.

---

<a id="motion-and-localization"></a>

### Motion and localization

The landing consumes the shared editorial scroll-motion profile for headings, Selected copy/evidence/metrics/controls, catalog controls/grid, marquee, About portrait/panels, contact fields and footer content. Editorial repeat targets re-enter on scroll; Contact entry runs once. The About portrait uses the shared in-view gate; only About decorative backgrounds move within clipped panels. The Hero specialty loop remains independent of title entry. Locale changes replay visible editorial entry without changing scroll or component state; ordinary scroll retains the Contact once-only contract. Form state, CTA scroll progress and playback, and other interactive state are preserved. Slide/evidence changes, disclosure transitions and CTA mask use their existing component behavior. There is no second observer, locale controller or landing-specific scroll engine.

---

<a id="readme-top-pt-br"></a>

<a id="portugues"></a>

<div align="center">

# Integração da Landing

<p align="center"><a href="../README.pt-BR.md#technical-documentation">← Documentação Técnica</a> | <a href="#english">Read in English</a></p>

*Composição da página institucional, configuração e contratos compartilhados de interação.*

</div>

<div align="center">

[Visão Geral](#overview-pt-br) · [Configuração institucional e contratos de mídia](#institutional-configuration-and-media-contracts-pt-br) · [Composição das seções](#section-composition-pt-br) · [Movimento e localização](#motion-and-localization-pt-br)

</div>

---

<a id="overview-pt-br"></a>

### Visão Geral

O plano derivado do registro seleciona a Landing institucional canônica com `landing_content: true`. Sem esse campo, cenários técnicos de teste mantêm seu contrato original. `config/institutional.json` é responsável pelo título bilíngue da página, texto editorial, painéis About, referências de mídia, geometria do CTA e conteúdo atual das páginas legais; `config/brand.json` e `config/navigation.json` permanecem fontes de autoridade para identidade e navegação. `tools/institutional.py` carrega o conteúdo e valida a mídia institucional; `tools/landing.py` mapeia registros autorizados do catálogo e evidências de projetos para entradas dos componentes canônicos. `templates/landing_content.html` compõe as seções aprovadas por meio de `templates/landing.html`. `styles/landing.css` e `scripts/landing.js` são responsáveis pelo layout e comportamento específicos da Landing, não pelo estado global de preferências ou movimento.

---

<a id="institutional-configuration-and-media-contracts-pt-br"></a>

### Configuração institucional e contratos de mídia

- **Responsabilidade — `config/institutional.json`:** schema v1 com `copy`, `about`, `media`, `outlines`, `page_title`, `cv` e `legal` (privacy e terms, cada um com título, subtítulo, data de revisão, seções e referências). Preserve valores bilíngues, IDs de responsabilidade da navegação e caminhos inertes de CTA. **Limites:** sem métricas de projetos, evidências, registro, rotas de deploy ou preferências de runtime.
- **Responsabilidade — `assets/media_provenance.json`:** schema v1, `assets` indexado por caminhos de recursos relativos à raiz do Design System com SHA-256 atual e metadados de origem/direitos. **Limites:** sem declaração de permissão, evidência analítica ou dados de runtime. Os hashes originais dos recursos otimizados são preservados em `derived_from_sha256`; os brasões acadêmicos ficam fora da distribuição. Imagens da Landing em WebP: About Approach e Knowledge 1024 × 1024, Journey 1600 × 899, retrato 1089 × 1445, par Contact 1600 × 800, poster CTA 1440 × 1080. O vídeo CTA permanece H.264/MP4 em 1440 × 1080, 60 fps, 180 quadros, 3 segundos (CRF 21, faststart). `assets/images/` é responsável por retrato, fundos, poster e texturas; `assets/videos/` pelo vídeo. O `assets/logos/` existente também é responsável pelo favicon e webclip; `icons/` é independente.
- O serviço de recursos publica mídia institucional explicitamente selecionada uma vez em `shared/`, e o contexto da Landing resolve os mesmos caminhos compartilhados. A proveniência é documentação de build, não conteúdo de runtime. O registro do Portfolio é responsável pelas rotas e inclusão no build; não pelo texto institucional. O conteúdo-base editorial aprovado de privacy/terms é renderizado por `templates/legal.html` e `styles/legal.css` nas rotas legais existentes, com Header, Footer e localização canônicos. As referências são resolvidas por `tools/institutional.py`; os links de licença acompanham o idioma ativo. A data de revisão da prévia não é a data de vigência pública. A revisão jurídica final deve refletir o provedor real de contato e as práticas de tratamento de dados antes da publicação.
- Destaques são selecionados pela ordem positiva e única `featured_order` do registro, independentemente da coleção e da ordem do catálogo; omissão ou null indica ausência de destaque. Quando não há projeto elegível, a seção preserva seu título, navegação e mensagem localizada Em breve. Nos projetos em destaque, a declaração obrigatória `showcase` no `project.json` v4 seleciona IDs de gráficos de `report.charts`, legendas das traduções do projeto e referências às definições numéricas canônicas em `report.metrics`. `tools/project_evidence.py` carrega as mesmas entradas originais de gráficos e traduções para ambos os consumidores em um build.

  As especificações originais de gráficos e os valores canônicos das métricas são as fontes de evidência. A montagem compacta de gráficos usa o runtime Plotly existente e o estado de idioma/tema, apresentação estática e os controles existentes de slideshow.

  As especificações originais de gráficos permanecem privadas às entradas do build; o payload inerte por página é uma representação de renderização, não uma segunda fonte. Os rótulos de coleção e filtros são derivados do único registro `collections`.

Imagens estáticas mantêm sua origem e o texto alternativo localizado. A validação de roteamento rejeita atributos de URL não suportados. A primitiva de navegação suporta links de documentação explicitamente localizados, cujos destinos são validados por `tools/routing.py`; não se adiciona controlador de preferências por página. O builder copia a mídia institucional selecionada, os artefatos declarados dos relatórios e os recursos compartilhados autorizados. Os badges gráficos dos relatórios se limitam às licenças selecionadas explicitamente; os rótulos tecnológicos permanecem textuais. Consulte o [guia de badges](badges.md#portugues).

Valide a mídia institucional, a entrega no navegador e as rotas públicas independentemente dos testes de componentes. O transporte de contato permanece desabilitado até o atendimento dos requisitos técnicos, jurídicos e de direitos de terceiros. A composição institucional não é responsável pelas evidências científicas.

A ação compartilhada de currículo usa `config/institutional.json` (`cv.ready`, `cv.files`). Os caminhos canônicos são `assets/cv/eduardo_pereira_cv_en.pdf` e `assets/cv/eduardo_pereira_cv_pt_br.pdf`. Enquanto `ready` for falso, o aviso localizado existente é preservado e nenhum PDF é copiado para o site. Os dois currículos aprovados estão habilitados (`ready: true`); atualize seu conteúdo nos mesmos caminhos canônicos. O validador institucional rejeita o marcador provisório gerado. O builder resolve os links relativos de download por idioma para o Hero e o rodapé compartilhado, usando o serviço de navegação existente.

---

<a id="section-composition-pt-br"></a>


### Composição das seções

#### Hero

As duas linhas fixas e a primeira especialidade derivam em minúsculas da assinatura institucional; quatro especialidades adicionais e o texto editorial vêm do conteúdo institucional. Dimensões de linhas compostas independentemente ocupam uma coluna de título recortada, com uma coluna orbital separada em telas largas e uma linha orbital flexível em mobile. As linhas fixas do título entram alternadamente pela esquerda e pela direita; a linha de especialidade e o CV entram pela esquerda, enquanto a órbita e o texto editorial entram pela direita. Todos utilizam o perfil editorial compartilhado de 1400ms e a ordem limitada. A terceira linha é uma grade estável com uma barra diagonal cobre fixa e um ciclo compartilhado de movimento de cinco segundos. A própria linha é uma ação nativa persistente de pausa/retomada (`aria-pressed`), com alternativa estática e suporte a movimento reduzido; rotações não são anunciadas individualmente.

A ação do CV usa o botão radial canônico e o ícone de download. Com `cv.ready: true`, baixa o PDF aprovado para o idioma ativo; quando desabilitada, exibe o aviso localizado compartilhado de pendência.

#### Selected Projects e catálogo

A navegação dos projetos selecionados está no fluxo normal acima do título do projeto; o título da seção não é sticky. A seção utiliza altura mínima de área visível utilizável somente em composições largas horizontais e flui naturalmente em telas limitadas. Evidence usa a apresentação compartilhada de mídia analítica, preserva o frame completo do gráfico e usa os controles existentes de slideshow. A busca do catálogo permanece aberta no breakpoint mobile existente de 650px. A marquee permanece o componente interativo compartilhado e uma região neutra de navegação por rolagem.

O filtro Areas reutiliza a navegação existente, com domínios principais e secundários, seleção múltipla OR e combinação com coleção e busca. A busca contém domínios, temas, tecnologias e demais textos existentes. As chaves geradas de projeto e valor de métrica usam identidade estável; os mounts históricos dos gráficos permanecem intactos.

Os cards do catálogo usam títulos bilíngues e subtítulos de uma frase definidos no registro, preservam os rótulos das tecnologias na busca sem renderizar badges e exibem apenas o CTA para o relatório alinhado à direita. Áreas, metadados originais e tópicos continuam pesquisáveis. O eyebrow da coleção mantém o tamanho canônico e o círculo cobre, com texto em maiúsculas e sem itálico. A Hero Light usa um degradê ardósia mais abrangente; Dark e o botão orbital permanecem inalterados. A faixa única em ardósia preserva o link nativo de contato e a pausa; o indicador circular transparente acompanha o cursor nativo no hover, sem seta ou movimento sob preferência de movimento reduzido.

#### About

Em todas as larguras, o primeiro painel (Formação) começa aberto. Com JavaScript, o grupo mantém um painel aberto. Selecionar outro painel fecha o anterior. Em larguras intermediárias, o retrato fica acima dos painéis laterais, preservando largura de leitura. O layout lateral mantém uma área assimétrica de texto de largura estável, revelação atrasada e duração contextual compartilhada do expansível. A linha indicadora ativa usa cobre; as inativas usam a cor de texto do tema. A legenda de fechamento se alinha à direita. Somente os três painéis não acadêmicos usam fundos decorativos. As artes decorativas dos painéis usam opacidade de 40% no tema claro e 25% no escuro. A numeração dos painéis aparece apenas nos resumos dos expansíveis. Até 760 px, os painéis se expandem na vertical e as credenciais ficam empilhadas. Sem JavaScript, o navegador permite fechar o painel ativo. Parágrafos institucionais bilíngues, identificadores, credenciais e referências de mídia são validados por `tools/landing.py`.

A largura lateral aprimorada deriva da quantidade de expansíveis diretos; o layout nativo atual de quatro painéis permanece como fallback.

#### CTA

O CTA usa o palco de vídeo com toda a área visível utilizável, percurso de rolagem, geometria de máscara reversível e ação radial com contraste protegido após a revelação, sem faixa adicional de legenda ou indicação de rolagem. Start a Conversation é um rótulo localizado repetido no anel; a órbita é centralizada independentemente da reprodução. Hero e CTA usam as mesmas dimensões orbitais sem borda, estado transparente em repouso e preenchimento expansivo canônico em hover. A superfície de vídeo é um botão nativo de pausa/retomada com tooltip localizado e rótulo visível de foco por teclado; não há botão persistente separado de pausa. Fonte e poster pertencem à mídia institucional. Movimento reduzido mantém o poster estático a menos que a reprodução seja solicitada explicitamente; áreas visíveis baixas mantêm o palco sem máscara. Falha de autoplay é distinta da pausa pelo usuário e pode ser objeto de nova tentativa.

<a id="contact-and-footer-the-enhanced-lateral-panel-width-derives-from-the-number-of-direct-disclosures-the-current-four-panel-native-layout-remains-the-fallback-pt-br"></a>

<a id="contact-and-footer-pt-br"></a>

#### Contact e rodapé

Contact usa sublinhados compartilhados exclusivos de foco, seleção de texto de alto contraste, estados inválidos contextuais, validação local, ilustração e camadas de proteção de contraste. O formulário cresce naturalmente além da área visível utilizável mínima, com espaçamento vertical compacto em notebooks baixos, campos de uma coluna quando a largura do conteúdo do formulário é de 430px ou menos, e layout de arte/formulário empilhado até 760px. A medição da ilustração usa o mesmo breakpoint de 760px. Somente as placas decorativas recortam o transbordamento. O ritmo comum da Landing é compacto em áreas visíveis desktop baixas, com redução de 5% nos títulos e sem alturas fixas de conteúdo. O endpoint público está declarado, mas desabilitado até a liberação; o e-mail institucional permanece em `config/brand.json` e permanece acessível pelo link de e-mail do rodapé, não no formulário. O feedback nunca alega entrega sem confirmação de aceitação pelo transporte. O rodapé compartilhado é responsável pelos links sociais e pela mesma ação localizada de download do CV usada pelo Hero. Nenhum texto ou manipulador de aviso local à Landing é necessário.

O controlador `scripts/contact.js` possui a validação, a verificação Turnstile sob demanda e o transporte; `scripts/landing.js` mantém a ilustração. Os espaços de erro, feedback e CAPTCHA preservam a geometria aprovada. Consulte a [documentação do serviço de contato](./contact.md#portugues) para configuração, segurança, testes e liberação.

---

<a id="motion-and-localization-pt-br"></a>

### Movimento e localização

A Landing consome o perfil compartilhado de movimento editorial por rolagem para títulos, texto/evidências/métricas/controles de Selected, controles/grade do catálogo, marquee, retrato/painéis de About, campos de contato e conteúdo do rodapé. Alvos editoriais repeat retornam na rolagem; a entrada de Contact executa uma vez. O retrato de About usa o limiar compartilhado in-view; somente os fundos decorativos de About se movem dentro de painéis recortados. O loop de especialidades do Hero permanece independente da entrada do título. Mudanças de idioma repetem a entrada editorial visível sem alterar rolagem ou estado dos componentes; a rolagem ordinária preserva o contrato de entrada única de Contact. Estado do formulário, progresso de rolagem e reprodução do CTA e outros estados interativos são preservados. Mudanças de slide/evidência, transições dos expansíveis e máscara do CTA usam o comportamento de seus componentes existentes. Não há segundo observador, controlador de idioma ou mecanismo de rolagem específico da Landing.
