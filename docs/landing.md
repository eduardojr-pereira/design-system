<a id="readme-top"></a>

<a id="english"></a>

<div align="center">

# Landing integration

<p align="center"><a href="../README.md#technical-documentation">← Technical Documentation</a> | <a href="#portugues">Ler em português</a></p>

*Composition of the institutional landing page and its project catalog.*

</div>

---

<a id="overview"></a>

<a id="institutional-configuration-and-media-contracts"></a>

### Institutional configuration and media contracts

The derived registry plan selects the canonical institutional landing with `landing_content: true`. Without that field, technical fixtures retain their original contract. `config/brand.json` and `config/navigation.json` remain authoritative for identity and navigation. `tools/institutional.py` loads the content and validates institutional media; `tools/landing.py` maps authorized catalog records and project evidence into canonical component inputs. `templates/landing_content.html` composes the approved sections through `templates/landing.html`. `styles/landing.css` and `scripts/landing.js` own landing-specific layout and behavior, not global preference or motion state.

- **Responsibility — `config/institutional.json`:** schema v1 with editorial copy (`copy`), About panels (`about`), media references (`media`), CTA geometry (`outlines`), bilingual page title (`page_title`), `cv` and current legal page content (`legal`: privacy and terms, each title, subtitle, revision date, sections and references). Preserve bilingual values, navigation-owned IDs, and inert CTA paths. **Boundaries:** no project metrics, evidence, registry, deployment routes or runtime preferences.
- **Responsibility — `assets/media_provenance.json`:** schema v1, `assets` keyed by Design-System-root-relative resource paths with current SHA-256 and source/rights metadata. **Boundaries:** no claim of permission, no analytical evidence and no runtime data. The original hashes of optimized assets are retained in `derived_from_sha256`; academic crests are excluded from distribution. Landing images are WebP: About Approach and Knowledge 1024 × 1024, Journey 1600 × 899, portrait 1089 × 1445, Contact pair 1600 × 800, CTA poster 1440 × 1080. The CTA video remains H.264/MP4 at 1440 × 1080, 60 fps, 180 frames, 3 seconds (CRF 21, faststart). `assets/images/` owns portrait, backgrounds, poster and textures; `assets/videos/` owns video. Existing `assets/logos/` also owns the favicon and webclip; `icons/` is independent.
- The resource service publishes explicitly selected institutional media once under `shared/`, and the landing context resolves the same shared paths. Provenance is build documentation, not runtime content. The Portfolio registry owns routes and build inclusion; it does not own institutional copy. The approved editorial base of privacy/terms is rendered through `templates/legal.html` and `styles/legal.css` on the existing legal routes, using the canonical header, footer and localization. Legal references are resolved by `tools/institutional.py`; license links follow the active locale. The preview revision date is not an effective publication date. Final legal review must reflect the actual contact provider and data-processing practices before publication.
- Featured projects are selected by the registry's unique positive `featured_order`, independently of collection and catalog order; omission or null means not featured. When no eligible project exists, the section retains its heading, navigation and localized Coming soon message. Their required v5 `showcase.chart` selects one declared chart ID; the localized SVG derivatives and the existing chart label are resolved by `tools/project_evidence.py`.

  The original native chart specifications remain the scientific source. Only the selected bilingual SVG derivatives are published as Landing media; the Landing does not mount Plotly. Collection and filter labels are derived from the single `collections` registry.

Static images retain a fixed source and localized alternative text. Routing validation rejects unsupported URL attributes. The navigation primitive supports explicitly localized documentation links, whose destinations are validated by `tools/routing.py`; no per-page preference controller is added. The builder copies selected institutional media, declared report artifacts and allowed shared resources. Follow the [badge guide](badges.md#website-integration) for report badge selection and technology labels.

Validate institutional media, browser delivery and public routes independently of component tests. Contact transport remains disabled until technical, legal and third-party rights requirements are satisfied. The institutional composition does not own scientific evidence.

The shared CV action uses `config/institutional.json` (`cv.ready`, `cv.files`). The canonical paths are `assets/cv/eduardo_pereira_cv_en.pdf` and `assets/cv/eduardo_pereira_cv_pt_br.pdf`. While `ready` is false, the existing localized notice is preserved and neither PDF is copied into the site. Both approved CVs are enabled (`ready: true`), allowing download of the PDF for the active language; update their contents at the same canonical paths. The institutional validator rejects the generated placeholder marker. The builder resolves localized relative download links for the Hero and shared Footer, using the existing navigation service.

---

<a id="section-composition"></a>


### Section composition

Landing section titles have no short decorative rule above the text. The canonical structural section divider and the Hero bottom divider are preserved. Each Landing section, marquee and shared footer uses the canonical 4rem top and bottom padding, with no additional responsive outer padding. The CTA stage is the exception and retains no outer padding; internal gaps and control geometry remain independent.

#### Hero

The two fixed lines and first specialty derive in lowercase from the institutional signature; four additional specialties and editorial copy come from institutional content. Both title lines use Manrope and capitalize words visually without changing the localized source. Independently composed line sizes occupy a clipped headline column, with a separate orbit column on wide screens. Through 850px, the headline retains its intrinsic height and the orbit is centered horizontally and vertically in the remaining space between the specialty row and the bottom divider. The hero retains the minimum usable viewport height and grows naturally when content requires additional space. The fixed title lines enter from alternating left and right origins; the specialty line and CV enter from the left, while the orbit and editorial copy enter from the right. All use the shared 1400ms editorial profile and bounded order. The third line uses a fixed copper slash and a stable grid of lowercase, upright IBM Plex Mono specialties at 75% of the third-line font size, with a five-second shared motion cycle. The line itself is a native persistent pause/resume action (`aria-pressed`), with static fallback and reduced-motion support; rotations are not individually announced.

The Hero and Footer CV actions use the canonical radial button typography and download icon. Uppercase visual labels follow the shared pill contract in [Buttons](buttons.md#english), with no Hero-specific override. The editorial description retains Inter. Both follow the existing content and CV configuration.

#### Selected Projects and catalog

The selected project navigation is in normal flow above the project title; the section heading is not sticky. The section uses a 100svh minimum with the shared 4rem section padding, centered navigation and slide composition, and natural growth only when its content requires more space. Each equally tall slide uses a single localized static figure, aligned with the project title and action on wide screens and stacked below the copy on smaller screens. Catalog search stays open at the existing 650px mobile breakpoint. The marquee remains the shared interactive component and a neutral scroll-navigation region.

Areas reuses the existing navigation with primary and secondary domains, OR multi-selection, and combination with collection and search. Search includes domains, topics, technologies and existing text. Generated project and metric value keys use stable identities; historical chart mounts are preserved.

Catalog cards use registry-owned bilingual landing titles and one-sentence subtitles, retain technology labels in search without rendering badges, and expose only the right-aligned report CTA. Areas, original metadata and topics remain searchable. The collection eyebrow keeps the canonical size and copper dot, with upright uppercase text. The Light hero uses an extended slate gradient; Dark and the orbit action are unchanged. The single slate marquee retains the native contact link and pause control; its transparent circular hover indicator follows the native pointer, with no arrow or motion under reduced motion.

#### About

At every width, the first panel (Background) opens by default. With JavaScript, one panel stays open. Selecting another panel closes the previous one. At intermediate widths the portrait sits above the lateral panels, retaining reading width. The lateral layout keeps a stable-width asymmetrical copy area, synchronized reveal and the shared interactive duration (see [motion](motion.md#interaction-timing)). The active rail uses copper; inactive rails use theme ink. The closing caption aligns right. Only the three non-academic panels use decorative backgrounds. Decorative panel artwork uses 40% opacity in light and 25% in dark. Panel numbers appear only on the disclosure summaries. At 760px and below, panels expand vertically and credentials stack. Without JavaScript, the browser lets users close the active panel. Institutional bilingual paragraphs, identifiers, credentials and media references are validated by `tools/landing.py`.

The enhanced lateral panel width derives from the number of direct disclosures; the current four-panel native layout remains the fallback.

#### CTA

The CTA uses the full usable viewport video stage, scroll runway, reversible mask geometry and a contrast-protected radial action after reveal, without an extra caption strip or scroll cue. Start a Conversation is a repeated localized ring label; the orbit is centered independently of playback. Hero and CTA use the same borderless orbit sizing, transparent rest state and canonical expanding hover fill. The video surface is a native pause/resume button with a localized tooltip and visible keyboard-focus label; there is no separate persistent pause button. Source and poster belong to institutional media. Reduced motion retains the static poster unless playback is explicitly requested; short viewports retain the unmasked stage. Autoplay failure is distinct from user pause and may be retried.

<a id="contact-and-footer-the-enhanced-lateral-panel-width-derives-from-the-number-of-direct-disclosures-the-current-four-panel-native-layout-remains-the-fallback"></a>

<a id="contact-and-footer"></a>

#### Contact and footer

Contact uses shared focus-only underlines, high-contrast text selection, contextual invalid states, local validation, illustration and scrims. The form grows naturally beyond the minimum usable viewport, with compact internal field spacing on short notebooks, one-column fields at form content widths of 430px or less, and stacked art/form layout through 760px. Illustration measurement uses the same 760px breakpoint. Only the decorative plates clip overflow. The common landing rhythm is compact on short desktop viewports, with a 5% heading reduction and no fixed content heights. The public contact endpoint is declared but disabled pending release; the institutional email remains in `config/brand.json` and remains accessible through the footer email link, not in the form. Feedback never claims delivery without confirmed transport acceptance. The shared footer owns social links and the same localized CV download action used by the Hero. No landing-local notice copy or handler is required.

The `scripts/contact.js` controller owns validation, deferred Turnstile verification and transport; `scripts/landing.js` retains illustration behavior. Reserved error, feedback and CAPTCHA slots preserve the approved geometry. See the [contact service documentation](./contact.md#english) for configuration, security, tests and release.

---

<a id="motion-and-localization"></a>

### Motion and localization

The landing consumes the shared editorial scroll-motion profile for headings, Selected heading, catalog controls/grid, marquee, About portrait/panels, contact fields and footer content. Editorial repeat targets re-enter on scroll; Contact entry runs once. The About portrait uses the shared in-view gate; only About decorative backgrounds move within clipped panels. The Hero specialty loop remains independent of title entry. Locale changes replay visible editorial entry without changing scroll or component state; ordinary scroll retains the Contact once-only contract. Form state, CTA scroll progress and playback, and other interactive state are preserved. Selected slide navigation, disclosure transitions and CTA mask use their existing component behavior. There is no duplicated editorial observer or locale controller. The existing optional wheel-only section alignment uses the stable closed-header offset (maximum correction 32px, duration 180ms, 150ms wheel inactivity); CTA and Contact measurements use the same offset. Alignment is interruptible and does not run with reduced motion, nested scroll consumption or an open header menu.

---

<a id="readme-top-pt-br"></a>

<a id="portugues"></a>

<div align="center">

# Integração da Landing

<p align="center"><a href="../README.pt-BR.md#technical-documentation">← Documentação Técnica</a> | <a href="#english">Read in English</a></p>

*Composição da página inicial institucional e de seu catálogo de projetos.*

</div>

---

<a id="overview-pt-br"></a>

<a id="institutional-configuration-and-media-contracts-pt-br"></a>

### Configuração institucional e contratos de mídia

O plano derivado do registro seleciona a Landing institucional canônica com `landing_content: true`. Sem esse campo, cenários técnicos de teste mantêm seu contrato original. `config/brand.json` e `config/navigation.json` permanecem fontes de autoridade para identidade e navegação. `tools/institutional.py` carrega o conteúdo e valida a mídia institucional; `tools/landing.py` mapeia registros autorizados do catálogo e evidências de projetos para entradas dos componentes canônicos. `templates/landing_content.html` compõe as seções aprovadas por meio de `templates/landing.html`. `styles/landing.css` e `scripts/landing.js` são responsáveis pelo layout e comportamento específicos da Landing, não pelo estado global de preferências ou movimento.

- **Responsabilidade — `config/institutional.json`:** schema v1 com texto editorial (`copy`), painéis About (`about`), referências de mídia (`media`), geometria do CTA (`outlines`), título bilíngue da página (`page_title`), `cv` e conteúdo atual das páginas legais (`legal`: privacy e terms, cada um com título, subtítulo, data de revisão, seções e referências). Preserve valores bilíngues, IDs de responsabilidade da navegação e caminhos inertes de CTA. **Limites:** sem métricas de projetos, evidências, registro, rotas de deploy ou preferências de runtime.
- **Responsabilidade — `assets/media_provenance.json`:** schema v1, `assets` indexado por caminhos de recursos relativos à raiz do Design System com SHA-256 atual e metadados de origem/direitos. **Limites:** sem declaração de permissão, evidência analítica ou dados de runtime. Os hashes originais dos recursos otimizados são preservados em `derived_from_sha256`; os brasões acadêmicos ficam fora da distribuição. Imagens da Landing em WebP: About Approach e Knowledge 1024 × 1024, Journey 1600 × 899, retrato 1089 × 1445, par Contact 1600 × 800, poster CTA 1440 × 1080. O vídeo CTA permanece H.264/MP4 em 1440 × 1080, 60 fps, 180 quadros, 3 segundos (CRF 21, faststart). `assets/images/` é responsável por retrato, fundos, poster e texturas; `assets/videos/` pelo vídeo. O `assets/logos/` existente também é responsável pelo favicon e webclip; `icons/` é independente.
- O serviço de recursos publica mídia institucional explicitamente selecionada uma vez em `shared/`, e o contexto da Landing resolve os mesmos caminhos compartilhados. A proveniência é documentação de build, não conteúdo de runtime. O registro do Portfolio é responsável pelas rotas e inclusão no build; não pelo texto institucional. O conteúdo-base editorial aprovado de privacy/terms é renderizado por `templates/legal.html` e `styles/legal.css` nas rotas legais existentes, com Header, Footer e localização canônicos. As referências são resolvidas por `tools/institutional.py`; os links de licença acompanham o idioma ativo. A data de revisão da prévia não é a data de vigência pública. A revisão jurídica final deve refletir o provedor real de contato e as práticas de tratamento de dados antes da publicação.
- Destaques são selecionados pela ordem positiva e única `featured_order` do registro, independentemente da coleção e da ordem do catálogo; omissão ou null indica ausência de destaque. Quando não há projeto elegível, a seção preserva seu título, navegação e mensagem localizada Em breve. Nos projetos em destaque, `showcase.chart` obrigatório no schema v5 seleciona um ID de gráfico declarado; `tools/project_evidence.py` resolve os SVGs localizados e o rótulo existente do gráfico.

  As especificações nativas originais permanecem como fonte científica. Somente os SVGs bilíngues selecionados são publicados como mídia da Landing; a Landing não monta Plotly. Os rótulos de coleções e filtros são derivados do registro único `collections`.


Imagens estáticas mantêm sua origem e o texto alternativo localizado. A validação de roteamento rejeita atributos de URL não suportados. A primitiva de navegação suporta links de documentação explicitamente localizados, cujos destinos são validados por `tools/routing.py`; não se adiciona controlador de preferências por página. O builder copia a mídia institucional selecionada, os artefatos declarados dos relatórios e os recursos compartilhados autorizados. Siga o [guia de badges](badges.md#website-integration-pt-br) para a seleção de badges dos relatórios e os rótulos de tecnologias.

Valide a mídia institucional, a entrega no navegador e as rotas públicas independentemente dos testes de componentes. O transporte de contato permanece desabilitado até o atendimento dos requisitos técnicos, jurídicos e de direitos de terceiros. A composição institucional não é responsável pelas evidências científicas.

A ação compartilhada de currículo usa `config/institutional.json` (`cv.ready`, `cv.files`). Os caminhos canônicos são `assets/cv/eduardo_pereira_cv_en.pdf` e `assets/cv/eduardo_pereira_cv_pt_br.pdf`. Enquanto `ready` for falso, o aviso localizado existente é preservado e nenhum PDF é copiado para o site. Os dois currículos aprovados estão habilitados (`ready: true`), permitindo baixar o PDF no idioma ativo; atualize seu conteúdo nos mesmos caminhos canônicos. O validador institucional rejeita o marcador provisório gerado. O builder resolve os links relativos de download por idioma para o Hero e o rodapé compartilhado, usando o serviço de navegação existente.

---

<a id="section-composition-pt-br"></a>


### Composição das seções

Os títulos das seções da Landing não possuem o traço decorativo curto acima do texto. A divisória estrutural canônica das seções e a divisória inferior do Hero permanecem preservadas. Cada seção da Landing, marquee e rodapé compartilhado utiliza o padding canônico de 4rem em cima e embaixo, sem padding externo responsivo adicional. O palco CTA é a exceção e permanece sem padding externo; espaçamentos internos e geometria dos controles são independentes.

#### Hero

As duas linhas fixas e a primeira especialidade derivam em minúsculas da assinatura institucional; quatro especialidades adicionais e o texto editorial vêm do conteúdo institucional. As duas linhas do título utilizam Manrope e exibem a inicial de cada palavra em maiúscula sem alterar a origem localizada. As dimensões das linhas, compostas independentemente, ocupam uma coluna de título recortada, com uma coluna orbital separada em telas largas. Até 850px, o título preserva sua altura intrínseca e a órbita fica centralizada horizontal e verticalmente no espaço restante entre a linha de especialidades e a divisória inferior. O Hero preserva a altura mínima útil da viewport e cresce naturalmente quando o conteúdo exige espaço adicional. As linhas fixas do título entram alternadamente pela esquerda e pela direita; a linha de especialidade e o CV entram pela esquerda, enquanto a órbita e o texto editorial entram pela direita. Todos utilizam o perfil editorial compartilhado de 1400ms e a ordem limitada. A terceira linha combina uma barra diagonal cobre fixa e uma grade estável de especialidades em IBM Plex Mono, sem itálico, em minúsculas e com 75% do tamanho da fonte da terceira linha, mantendo o ciclo compartilhado de movimento de cinco segundos. A própria linha é uma ação nativa persistente de pausa/retomada (`aria-pressed`), com alternativa estática e suporte a movimento reduzido; rotações não são anunciadas individualmente.

As ações de CV no Hero e no rodapé utilizam a tipografia do botão radial canônico e o ícone de download. Os rótulos visuais em maiúsculas seguem o contrato compartilhado de cápsulas em [Botões](buttons.md#portugues), sem sobrescrita específica do Hero. O texto editorial mantém Inter. Ambos seguem a configuração existente de conteúdo e currículo.

#### Selected Projects e catálogo

A navegação dos projetos selecionados está no fluxo normal acima do título do projeto; o título da seção não é sticky. A seção utiliza altura mínima de 100svh com o padding compartilhado de 4rem, composição de navegação e slide centralizada, e cresce naturalmente apenas quando o conteúdo exige mais espaço. Cada slide de mesma altura apresenta uma figura estática localizada, alinhada ao título e à ação do projeto em telas largas e abaixo do texto nas menores. A busca do catálogo permanece aberta no breakpoint mobile existente de 650px. A marquee permanece o componente interativo compartilhado e uma região neutra de navegação por rolagem.

O filtro Areas reutiliza a navegação existente, com domínios principais e secundários, seleção múltipla OR e combinação com coleção e busca. A busca contém domínios, temas, tecnologias e demais textos existentes. As chaves geradas de projeto e valor de métrica usam identidade estável; os mounts históricos dos gráficos permanecem intactos.

Os cards do catálogo usam títulos bilíngues e subtítulos de uma frase definidos no registro, preservam os rótulos das tecnologias na busca sem renderizar badges e exibem apenas o CTA para o relatório alinhado à direita. Áreas, metadados originais e tópicos continuam pesquisáveis. O eyebrow da coleção mantém o tamanho canônico e o círculo cobre, com texto em maiúsculas e sem itálico. A Hero Light usa um degradê ardósia mais abrangente; Dark e o botão orbital permanecem inalterados. A faixa única em ardósia preserva o link nativo de contato e a pausa; o indicador circular transparente acompanha o cursor nativo no hover, sem seta ou movimento sob preferência de movimento reduzido.

#### About

Em todas as larguras, o primeiro painel (Formação) começa aberto. Com JavaScript, o grupo mantém um painel aberto. Selecionar outro painel fecha o anterior. Em larguras intermediárias, o retrato fica acima dos painéis laterais, preservando largura de leitura. O layout lateral mantém uma área assimétrica de texto de largura estável, revelação sincronizada e a duração interativa compartilhada (consulte [movimento](motion.md#interaction-timing-pt-br)). A linha indicadora ativa usa cobre; as inativas usam a cor de texto do tema. A legenda de fechamento se alinha à direita. Somente os três painéis não acadêmicos usam fundos decorativos. As artes decorativas dos painéis usam opacidade de 40% no tema claro e 25% no escuro. A numeração dos painéis aparece apenas nos resumos dos expansíveis. Até 760 px, os painéis se expandem na vertical e as credenciais ficam empilhadas. Sem JavaScript, o navegador permite fechar o painel ativo. Parágrafos institucionais bilíngues, identificadores, credenciais e referências de mídia são validados por `tools/landing.py`.

A largura lateral aprimorada deriva da quantidade de expansíveis diretos; o layout nativo atual de quatro painéis permanece como fallback.

#### CTA

O CTA usa o palco de vídeo com toda a área visível utilizável, percurso de rolagem, geometria de máscara reversível e ação radial com contraste protegido após a revelação, sem faixa adicional de legenda ou indicação de rolagem. Start a Conversation é um rótulo localizado repetido no anel; a órbita é centralizada independentemente da reprodução. Hero e CTA usam as mesmas dimensões orbitais sem borda, estado transparente em repouso e preenchimento expansivo canônico em hover. A superfície de vídeo é um botão nativo de pausa/retomada com tooltip localizado e rótulo visível de foco por teclado; não há botão persistente separado de pausa. Fonte e poster pertencem à mídia institucional. Movimento reduzido mantém o poster estático a menos que a reprodução seja solicitada explicitamente; áreas visíveis baixas mantêm o palco sem máscara. Falha de autoplay é distinta da pausa pelo usuário e pode ser objeto de nova tentativa.

<a id="contact-and-footer-the-enhanced-lateral-panel-width-derives-from-the-number-of-direct-disclosures-the-current-four-panel-native-layout-remains-the-fallback-pt-br"></a>

<a id="contact-and-footer-pt-br"></a>

#### Contact e rodapé

Contact usa sublinhados compartilhados exclusivos de foco, seleção de texto de alto contraste, estados inválidos contextuais, validação local, ilustração e camadas de proteção de contraste. O formulário cresce naturalmente além da área visível utilizável mínima, com espaçamento interno compacto entre campos em notebooks baixos, campos de uma coluna quando a largura do conteúdo do formulário é de 430px ou menos, e layout de arte/formulário empilhado até 760px. A medição da ilustração usa o mesmo breakpoint de 760px. Somente as placas decorativas recortam o transbordamento. O ritmo comum da Landing é compacto em áreas visíveis desktop baixas, com redução de 5% nos títulos e sem alturas fixas de conteúdo. O endpoint público está declarado, mas desabilitado até a liberação; o e-mail institucional permanece em `config/brand.json` e permanece acessível pelo link de e-mail do rodapé, não no formulário. O feedback nunca alega entrega sem confirmação de aceitação pelo transporte. O rodapé compartilhado é responsável pelos links sociais e pela mesma ação localizada de download do CV usada pelo Hero. Nenhum texto ou manipulador de aviso local à Landing é necessário.

O controlador `scripts/contact.js` possui a validação, a verificação Turnstile sob demanda e o transporte; `scripts/landing.js` mantém a ilustração. Os espaços de erro, feedback e CAPTCHA preservam a geometria aprovada. Consulte a [documentação do serviço de contato](./contact.md#portugues) para configuração, segurança, testes e liberação.

---

<a id="motion-and-localization-pt-br"></a>

### Movimento e localização

A Landing consome o perfil compartilhado de movimento editorial por rolagem para títulos, título de Selected, controles/grade do catálogo, marquee, retrato/painéis de About, campos de contato e conteúdo do rodapé. Alvos editoriais repeat retornam na rolagem; a entrada de Contact executa uma vez. O retrato de About usa o limiar compartilhado in-view; somente os fundos decorativos de About se movem dentro de painéis recortados. O loop de especialidades do Hero permanece independente da entrada do título. Mudanças de idioma repetem a entrada editorial visível sem alterar rolagem ou estado dos componentes; a rolagem ordinária preserva o contrato de entrada única de Contact. Estado do formulário, progresso de rolagem e reprodução do CTA e outros estados interativos são preservados. Navegação dos slides de Selected, transições dos expansíveis e máscara do CTA usam o comportamento de seus componentes existentes. Não há duplicação do observador editorial nem do controlador de idioma. O alinhamento opcional existente das seções por roda do mouse utiliza o offset estável do cabeçalho fechado (correção máxima de 32px, duração de 180ms, 150ms de inatividade da roda); as medições do CTA e Contact usam o mesmo offset. O alinhamento pode ser interrompido e não atua com movimento reduzido, consumo da rolagem por área interna ou menu do cabeçalho aberto.
