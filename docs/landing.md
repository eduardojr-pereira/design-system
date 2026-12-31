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

The derived registry plan selects the canonical institutional landing with `landing_content: true`. Without that field, technical fixtures retain their original contract. `config/brand.json` and `config/navigation.json` remain authoritative for identity and navigation. `tools/institutional.py` loads the content and validates institutional media; `tools/landing.py` maps authorized catalog records and project evidence into canonical component inputs. `templates/landing_content.html` composes the approved sections through `templates/landing.html`. `styles/landing.css` and `scripts/landing.js` own landing-specific layout and behavior, not global preference or motion state. The All Projects section has a minimum block size of 100svh, including its section padding: filtering to few or zero results does not pull the next section upwards, while larger result sets can expand naturally. The heading and toolbar are transparent and contiguous, over the active theme background. The toolbar retains its height with equal 8px block padding and vertically centered controls. The full-width vertical gradient begins immediately below the toolbar and runs to the shared Marquee background token at the section end, retaining the canonical wide content box and 4rem external rhythm. A single padded translucent list surface and the empty state use the theme background (80% Dark, 98% Light) to preserve contrast; individual rows are transparent and card surfaces remain unchanged. The Light search placeholder uses full opacity to maintain contrast. Forced colors suppress the gradient.

- **Responsibility — `config/institutional.json`:** schema v1 with editorial copy (`copy`), About panels (`about`), media references (`media`), CTA geometry (`outlines`), bilingual page title (`page_title`), `cv` and current legal page content (`legal`: privacy and terms, each title, subtitle, revision date, sections and references). Preserve bilingual values, navigation-owned IDs, and inert CTA paths. **Boundaries:** no project metrics, evidence, registry, deployment routes or runtime preferences.
- **Responsibility — `assets/media_provenance.json`:** schema v1, `assets` keyed by Design-System-root-relative resource paths with current SHA-256 and source/rights metadata. **Boundaries:** no claim of permission, no analytical evidence and no runtime data. The original hashes of optimized assets are retained in `derived_from_sha256`; academic crests are excluded from distribution. Landing images are WebP: About Approach and Knowledge 1024 × 1024, Journey 1600 × 899, portrait 1089 × 1445, Contact pair 1600 × 800, CTA poster 1440 × 1080. The CTA video remains H.264/MP4 at 1440 × 1080, 60 fps, 180 frames, 3 seconds (CRF 21, faststart). `assets/images/` owns portrait, backgrounds, poster and textures; `assets/videos/` owns video. Existing `assets/logos/` also owns the favicon and webclip; `icons/` is independent.
- The resource service publishes explicitly selected institutional media once under `shared/`, and the landing context resolves the same shared paths. Provenance is build documentation, not runtime content. The Portfolio registry owns routes and build inclusion; it does not own institutional copy. The approved editorial base of privacy/terms is rendered through `templates/legal.html` and `styles/legal.css` on the existing legal routes, using the canonical header, footer and localization. Legal references are resolved by `tools/institutional.py`; license links follow the active locale. The preview revision date is not an effective publication date. Final legal review must reflect the actual contact provider and data-processing practices before publication.
- Featured projects are selected by the registry's unique positive `featured_order`, independently of catalog order; omission or null means not featured. When no eligible project exists, the section retains its heading, navigation and localized Coming soon message. Their required v5 `showcase.chart` selects one declared chart ID; the localized SVG derivatives and the existing chart label are resolved by `tools/project_evidence.py`.

  The original native chart specifications remain the scientific source. Only the selected bilingual SVG derivatives are published as Landing media; the Landing does not mount Plotly. Primary domain labels and Areas options come from the canonical registry domains.

Static images retain a fixed source and localized alternative text. Routing validation rejects unsupported URL attributes. The navigation primitive supports explicitly localized documentation links, whose destinations are validated by `tools/routing.py`; no per-page preference controller is added. The builder copies selected institutional media, declared report artifacts and allowed shared resources. Follow the [badge guide](badges.md#website-integration) for report badge selection and technology labels.

Validate institutional media, browser delivery and public routes independently of component tests. Contact transport remains disabled until technical, legal and third-party rights requirements are satisfied. The institutional composition does not own scientific evidence.

The shared CV action uses `config/institutional.json` (`cv.ready`, `cv.files`). The canonical paths are `assets/cv/eduardo_pereira_cv_en.pdf` and `assets/cv/eduardo_pereira_cv_pt_br.pdf`. While `ready` is false, the existing localized notice is preserved and neither PDF is copied into the site. Both approved CVs are enabled (`ready: true`), allowing download of the PDF for the active language; update their contents at the same canonical paths. The institutional validator rejects the generated placeholder marker. The builder resolves localized relative download links for the Hero and shared Footer, using the existing navigation service.

---

<a id="section-composition"></a>


### Section composition

Landing section titles have no short decorative rule above the text. The canonical structural section divider and the Hero bottom divider are preserved. Each Landing section, marquee and shared footer uses the canonical 4rem top and bottom padding, with no additional responsive outer padding. The CTA stage is the exception and retains no outer padding; internal gaps and control geometry remain independent.

#### Hero

The two fixed lines and first specialty derive in lowercase from the institutional signature; four additional specialties and editorial copy come from institutional content. Both title lines use Manrope and capitalize words visually without changing the localized source. Independently composed line sizes occupy a clipped headline column, with a separate orbit column on wide screens. Through 850px, the headline retains its intrinsic height and the orbit is centered horizontally and vertically in the remaining space between the specialty row and the bottom divider. The hero retains the minimum viewport height and grows naturally when content requires additional space. The fixed title lines enter from alternating left and right origins; the specialty line and CV enter from the left, while the orbit and editorial copy enter from the right. All use the shared 1400ms editorial profile and bounded order. The third line uses a fixed copper slash and a stable grid of lowercase, upright IBM Plex Mono specialties at 75% of the third-line font size, with a five-second shared motion cycle. The line itself is a native persistent pause/resume action (`aria-pressed`), with static fallback and reduced-motion support; rotations are not individually announced.

The Hero and Footer CV actions use the canonical radial button typography and download icon. Uppercase visual labels follow the shared pill contract in [Buttons](buttons.md#english), with no Hero-specific override. The editorial description retains Inter. Both follow the existing content and CV configuration.

#### Selected Projects and catalog

The selected project navigation is in normal flow above the project title; the section heading is not sticky. The section uses a 100svh minimum with the shared 4rem section padding, centered navigation and slide composition, and natural growth only when its content requires more space. Each equally tall slide uses a single localized static figure, aligned with the project title and action on wide screens and stacked below the copy on smaller screens. Catalog search stays open at the existing 650px mobile breakpoint. The marquee remains the shared interactive component and a neutral scroll-navigation region.

Areas reuses the existing navigation with primary and secondary domains, OR multi-selection, and combination with search. Search includes domains, topics, technologies and existing text. Generated project and metric value keys use stable identities; historical chart mounts are preserved.

Catalog cards use registry-owned bilingual landing titles and one-sentence subtitles, retain technology labels in search without rendering badges, and expose only the right-aligned report CTA. Areas, original metadata and topics remain searchable. The primary domain eyebrow keeps the canonical size and copper dot, with upright uppercase text. The Light hero uses an extended slate gradient; Dark and the orbit action are unchanged. The single slate marquee retains the native contact link with the centered collaboration caption and clockwise rotating accent arrow, and reveals the pause control on hover or keyboard focus (always visible on touch); on precise mouse hover, a 180px circular mask reveals synchronized outlined typography with the native link pointer visible and no rotating label. Touch and reduced motion retain the ordinary link without a mask.

#### About

The portrait is centered horizontally and anchored at the bottom. The four panels share a 16px outer radius. Background opens first and contains two academic credentials and a linked professional certification without artwork. The certification spans the credential grid and shows only its localized eyebrow and linked title. The other panels use decorative images with a gradient mask. The final panel links to the Knowledge Base. Each panel has a summary label, an identifier and bilingual paragraphs. Manrope is used for labels and degrees, Inter for body copy and IBM Plex Mono Regular (400) for numbers, identifiers and years. Paragraphs use the fluid summary scale and body line height; credential metadata uses the small text and compact line-height tokens.

Above 760px, the panel number and identifier align at the top, with the toggle below the number and the vertical label at the bottom. The remaining copy, including credentials or links, is vertically centered. A stable content width prevents reflow during expansion. Closed rails include their borders. The calculation subtracts the open rail’s border once. JavaScript measures the tallest panel and counts the rails, with four rails as the CSS fallback. The portrait moves above the panels at 1000px and below. At 760px and below, panels expand vertically, the horizontal labels use the shared disclosure scale and credentials stack. Above that threshold, the labels use the contextual rail size; their semibold weight is retained in both orientations.

Selecting a panel closes the previous one. JavaScript keeps one panel open. Without it, native controls allow closing the last open panel. Images fade in after 200ms and scale from 1.20 to 1 over the [shared 1500ms duration](motion.md#interaction-timing), reaching 50% opacity in Light and 25% in Dark. Reduced motion disables these transitions.

About measurement excludes the measurement clone from the live panel floor. Its offscreen copy suppresses transitions, including the native `::details-content` pseudo-element, to measure settled geometry. Reduced motion also suppresses all panel transitions, including independently timed descendants. The wide layout uses the same strict width > 760px boundary in CSS and JavaScript; the intermediate composition ends at 1000px without a fractional gap. Contact uses the same compact-viewport boundary independently of pointer capability.

#### Methodology

The Methodology descriptions and identifiers use the existing body and extra-small text scales, respectively. The display scales of the Hero, Methodology titles, CTA and Contact remain contextual.

#### CTA

The four bilingual mask outlines are generated from the local variable font `assets/fonts/Manrope.ttf` at weight 800 (ExtraBold), using unadjusted glyph advances, with zero additional tracking, normalized to 2048 units per em. The HTML fallback uses the same family, weight and letter spacing. The zoom targets the center of the uninterrupted vertical stem of the first T in the lower line. Its focus and maximum scale use the measured stem geometry of this font; regenerating the vectors with a different font or weight requires recalculating these values. FontTools is used only for offline outline generation and is not a runtime or builder dependency.

The CTA uses the full viewport video stage, scroll runway, reversible mask geometry and a contrast-protected radial action after reveal, without an extra caption strip or scroll cue. Start a Conversation is a repeated localized ring label; the orbit is centered independently of playback. Hero and CTA use the same borderless orbit sizing, transparent rest state and canonical expanding hover fill. The video surface is a native pause/resume button with a localized tooltip and visible keyboard-focus label; there is no separate persistent pause button. Source and poster belong to institutional media. Reduced motion retains the static poster unless playback is explicitly requested; short viewports retain the unmasked stage. Autoplay failure is distinct from user pause and may be retried.

<a id="contact-and-footer-the-enhanced-lateral-panel-width-derives-from-the-number-of-direct-disclosures-the-current-four-panel-native-layout-remains-the-fallback"></a>

<a id="contact-and-footer"></a>

#### Contact and footer

Contact uses shared focus-only underlines, high-contrast text selection, contextual invalid states, local validation, illustration and scrims. The form grows naturally beyond the minimum viewport, with compact internal field spacing on short notebooks, one-column fields at form content widths of 430px or less, and full-section background illustration behind the centered form through 760px. Illustration measurement uses the same 760px breakpoint. Only the decorative plates clip overflow. The common landing rhythm is compact on short desktop viewports, with a 5% heading reduction and no fixed content heights. The public contact endpoint is declared but disabled pending release; the institutional email remains in `config/brand.json` and remains accessible through the footer email link, not in the form. Feedback never claims delivery without confirmed transport acceptance. The shared footer owns social links and the same localized CV download action used by the Hero. No landing-local notice copy or handler is required.

The `scripts/contact.js` controller owns validation, deferred Turnstile verification and transport; `scripts/landing.js` retains illustration behavior. Reserved error and feedback areas preserve geometry. Turnstile temporarily replaces the send action in a shared grid cell sized for normal or compact verification; the action is inert while the widget is visible. Contact places a bilingual privacy notice with the shared footer link immediately below the send action and uses one live region for verification, errors and confirmed success. See the [contact service documentation](./contact.md#english) for configuration, security, tests and release.

---

<a id="motion-and-localization"></a>

### Motion and localization

The landing consumes the shared editorial scroll-motion profile for headings, Selected heading, catalog controls/grid, marquee, About portrait/panels, contact fields and footer content. Editorial repeat targets re-enter on scroll; Contact entry runs once. The About portrait uses the shared in-view gate; only About decorative backgrounds move within clipped panels. The Hero specialty loop remains independent of title entry. Locale changes replay visible editorial entry without changing scroll or component state; ordinary scroll retains the Contact once-only contract. Form state, CTA scroll progress and playback, and other interactive state are preserved. Selected slide navigation, disclosure transitions and CTA mask use their existing component behavior. There is no duplicated editorial observer or locale controller. Manual scrolling has no automatic section alignment. CTA and Contact measurements use the full viewport, without header compensation. Section padding remains unchanged.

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

O plano derivado do registro seleciona a Landing institucional canônica com `landing_content: true`. Sem esse campo, cenários técnicos de teste mantêm seu contrato original. `config/brand.json` e `config/navigation.json` permanecem fontes de autoridade para identidade e navegação. `tools/institutional.py` carrega o conteúdo e valida a mídia institucional; `tools/landing.py` mapeia registros autorizados do catálogo e evidências de projetos para entradas dos componentes canônicos. `templates/landing_content.html` compõe as seções aprovadas por meio de `templates/landing.html`. `styles/landing.css` e `scripts/landing.js` são responsáveis pelo layout e comportamento específicos da Landing, não pelo estado global de preferências ou movimento. A seção Todos os Projetos tem altura mínima de 100svh, incluindo o espaçamento interno da seção: resultados reduzidos ou vazios não antecipam a próxima seção, enquanto conjuntos maiores podem crescer naturalmente. O título e a barra de controles são transparentes e contíguos, sobre o fundo do tema ativo. A barra mantém sua altura com 8px de espaçamento interno vertical em cada extremidade e controles centralizados verticalmente. O degradê vertical de largura integral começa imediatamente abaixo da barra e chega ao token de fundo compartilhado do Marquee no final da seção, preservando a área de conteúdo ampla canônica e o ritmo externo de 4rem. Uma única superfície translúcida da lista, com espaçamento interno, e o estado vazio usam o fundo do tema (80% Dark, 98% Light) para preservar o contraste; as linhas individuais são transparentes e as superfícies dos cards permanecem inalteradas. O placeholder de busca no tema Light usa opacidade integral para manter o contraste. O modo de cores forçadas suprime o degradê.

- **Responsabilidade — `config/institutional.json`:** schema v1 com texto editorial (`copy`), painéis About (`about`), referências de mídia (`media`), geometria do CTA (`outlines`), título bilíngue da página (`page_title`), `cv` e conteúdo atual das páginas legais (`legal`: privacy e terms, cada um com título, subtítulo, data de revisão, seções e referências). Preserve valores bilíngues, IDs de responsabilidade da navegação e caminhos inertes de CTA. **Limites:** sem métricas de projetos, evidências, registro, rotas de deploy ou preferências de runtime.
- **Responsabilidade — `assets/media_provenance.json`:** schema v1, `assets` indexado por caminhos de recursos relativos à raiz do Design System com SHA-256 atual e metadados de origem/direitos. **Limites:** sem declaração de permissão, evidência analítica ou dados de runtime. Os hashes originais dos recursos otimizados são preservados em `derived_from_sha256`; os brasões acadêmicos ficam fora da distribuição. Imagens da Landing em WebP: About Approach e Knowledge 1024 × 1024, Journey 1600 × 899, retrato 1089 × 1445, par Contact 1600 × 800, poster CTA 1440 × 1080. O vídeo CTA permanece H.264/MP4 em 1440 × 1080, 60 fps, 180 quadros, 3 segundos (CRF 21, faststart). `assets/images/` é responsável por retrato, fundos, poster e texturas; `assets/videos/` pelo vídeo. O `assets/logos/` existente também é responsável pelo favicon e webclip; `icons/` é independente.
- O serviço de recursos publica mídia institucional explicitamente selecionada uma vez em `shared/`, e o contexto da Landing resolve os mesmos caminhos compartilhados. A proveniência é documentação de build, não conteúdo de runtime. O registro do Portfolio é responsável pelas rotas e inclusão no build; não pelo texto institucional. O conteúdo-base editorial aprovado de privacy/terms é renderizado por `templates/legal.html` e `styles/legal.css` nas rotas legais existentes, com Header, Footer e localização canônicos. As referências são resolvidas por `tools/institutional.py`; os links de licença acompanham o idioma ativo. A data de revisão da prévia não é a data de vigência pública. A revisão jurídica final deve refletir o provedor real de contato e as práticas de tratamento de dados antes da publicação.
- Destaques são selecionados pela ordem positiva e única `featured_order` do registro, independentemente da ordem do catálogo; omissão ou null indica ausência de destaque. Quando não há projeto elegível, a seção preserva seu título, navegação e mensagem localizada Em breve. Nos projetos em destaque, `showcase.chart` obrigatório no schema v5 seleciona um ID de gráfico declarado; `tools/project_evidence.py` resolve os SVGs localizados e o rótulo existente do gráfico.

  As especificações nativas originais permanecem como fonte científica. Somente os SVGs bilíngues selecionados são publicados como mídia da Landing; a Landing não monta Plotly. Os rótulos dos domínios principais e as opções de Areas vêm dos domínios do registro canônico.


Imagens estáticas mantêm sua origem e o texto alternativo localizado. A validação de roteamento rejeita atributos de URL não suportados. A primitiva de navegação suporta links de documentação explicitamente localizados, cujos destinos são validados por `tools/routing.py`; não se adiciona controlador de preferências por página. O builder copia a mídia institucional selecionada, os artefatos declarados dos relatórios e os recursos compartilhados autorizados. Siga o [guia de badges](badges.md#website-integration-pt-br) para a seleção de badges dos relatórios e os rótulos de tecnologias.

Valide a mídia institucional, a entrega no navegador e as rotas públicas independentemente dos testes de componentes. O transporte de contato permanece desabilitado até o atendimento dos requisitos técnicos, jurídicos e de direitos de terceiros. A composição institucional não é responsável pelas evidências científicas.

A ação compartilhada de currículo usa `config/institutional.json` (`cv.ready`, `cv.files`). Os caminhos canônicos são `assets/cv/eduardo_pereira_cv_en.pdf` e `assets/cv/eduardo_pereira_cv_pt_br.pdf`. Enquanto `ready` for falso, o aviso localizado existente é preservado e nenhum PDF é copiado para o site. Os dois currículos aprovados estão habilitados (`ready: true`), permitindo baixar o PDF no idioma ativo; atualize seu conteúdo nos mesmos caminhos canônicos. O validador institucional rejeita o marcador provisório gerado. O builder resolve os links relativos de download por idioma para o Hero e o rodapé compartilhado, usando o serviço de navegação existente.

---

<a id="section-composition-pt-br"></a>


### Composição das seções

Os títulos das seções da Landing não possuem o traço decorativo curto acima do texto. A divisória estrutural canônica das seções e a divisória inferior do Hero permanecem preservadas. Cada seção da Landing, marquee e rodapé compartilhado utiliza o padding canônico de 4rem em cima e embaixo, sem padding externo responsivo adicional. O palco CTA é a exceção e permanece sem padding externo; espaçamentos internos e geometria dos controles são independentes.

#### Hero

As duas linhas fixas e a primeira especialidade derivam em minúsculas da assinatura institucional; quatro especialidades adicionais e o texto editorial vêm do conteúdo institucional. As duas linhas do título utilizam Manrope e exibem a inicial de cada palavra em maiúscula sem alterar a origem localizada. As dimensões das linhas, compostas independentemente, ocupam uma coluna de título recortada, com uma coluna orbital separada em telas largas. Até 850px, o título preserva sua altura intrínseca e a órbita fica centralizada horizontal e verticalmente no espaço restante entre a linha de especialidades e a divisória inferior. O Hero preserva a altura mínima da viewport e cresce naturalmente quando o conteúdo exige espaço adicional. As linhas fixas do título entram alternadamente pela esquerda e pela direita; a linha de especialidade e o CV entram pela esquerda, enquanto a órbita e o texto editorial entram pela direita. Todos utilizam o perfil editorial compartilhado de 1400ms e a ordem limitada. A terceira linha combina uma barra diagonal cobre fixa e uma grade estável de especialidades em IBM Plex Mono, sem itálico, em minúsculas e com 75% do tamanho da fonte da terceira linha, mantendo o ciclo compartilhado de movimento de cinco segundos. A própria linha é uma ação nativa persistente de pausa/retomada (`aria-pressed`), com alternativa estática e suporte a movimento reduzido; rotações não são anunciadas individualmente.

As ações de CV no Hero e no rodapé utilizam a tipografia do botão radial canônico e o ícone de download. Os rótulos visuais em maiúsculas seguem o contrato compartilhado de cápsulas em [Botões](buttons.md#portugues), sem sobrescrita específica do Hero. O texto editorial mantém Inter. Ambos seguem a configuração existente de conteúdo e currículo.

#### Selected Projects e catálogo

A navegação dos projetos selecionados está no fluxo normal acima do título do projeto; o título da seção não é sticky. A seção utiliza altura mínima de 100svh com o padding compartilhado de 4rem, composição de navegação e slide centralizada, e cresce naturalmente apenas quando o conteúdo exige mais espaço. Cada slide de mesma altura apresenta uma figura estática localizada, alinhada ao título e à ação do projeto em telas largas e abaixo do texto nas menores. A busca do catálogo permanece aberta no breakpoint mobile existente de 650px. A marquee permanece o componente interativo compartilhado e uma região neutra de navegação por rolagem.

O filtro Areas reutiliza a navegação existente, com domínios principais e secundários, seleção múltipla OR e combinação com busca. A busca contém domínios, temas, tecnologias e demais textos existentes. As chaves geradas de projeto e valor de métrica usam identidade estável; os mounts históricos dos gráficos permanecem intactos.

Os cards do catálogo usam títulos bilíngues e subtítulos de uma frase definidos no registro, preservam os rótulos das tecnologias na busca sem renderizar badges e exibem apenas o CTA para o relatório alinhado à direita. Áreas, metadados originais e tópicos continuam pesquisáveis. O eyebrow do domínio principal mantém o tamanho canônico e o círculo cobre, com texto em maiúsculas e sem itálico. A Hero Light usa um degradê ardósia mais abrangente; Dark e o botão orbital permanecem inalterados. A faixa única em ardósia preserva o link nativo de contato com chamada de colaboração centralizada e seta na cor dos asteriscos com rotação horária, exibindo o controle de pausa no hover ou foco por teclado (sempre visível no toque); no hover com mouse de alta precisão, uma máscara circular de 180px revela a tipografia em contorno sincronizada, com o ponteiro nativo do link visível e sem texto giratório. Toque e movimento reduzido preservam o link comum sem máscara.

#### About

O retrato fica centralizado horizontalmente e alinhado à base. Os quatro painéis compartilham cantos externos de 16px. Formação abre primeiro e reúne duas credenciais acadêmicas e uma certificação profissional vinculada à credencial oficial, sem imagem de fundo. A certificação ocupa toda a largura da grade de credenciais e apresenta apenas o eyebrow localizado e o título com link. Os demais painéis usam imagens decorativas com máscara em degradê. O último inclui o link para a Base de Conhecimento. Cada painel tem rótulo, identificador e parágrafos bilíngues. Os rótulos e cursos usam Manrope, os parágrafos usam Inter e a numeração, os identificadores e os anos usam IBM Plex Mono Regular (400). Os parágrafos usam a escala fluida de resumos e a entrelinha de corpo; os metadados das credenciais usam os tokens de texto pequeno e entrelinha compacta.

Acima de 760px, o número e o identificador se alinham no topo, com o controle abaixo do número e o rótulo vertical na base. Os parágrafos e as credenciais ou o link formam um grupo centralizado verticalmente. A largura estável evita novas quebras de linha durante a expansão. As faixas fechadas já incluem suas bordas. O cálculo desconta uma única vez a borda da faixa aberta. O JavaScript mede o painel mais alto e conta as faixas. O CSS prevê quatro faixas na ausência de JavaScript. Até 1000px, o retrato fica acima dos painéis. Até 760px, os painéis se expandem verticalmente, os rótulos horizontais usam a escala compartilhada dos expansíveis e as credenciais ficam empilhadas. Acima desse limite, os rótulos usam o tamanho contextual das faixas; o peso semibold é preservado nas duas orientações.

Ao selecionar outro painel, o anterior se fecha. O JavaScript mantém um painel aberto. Sem ele, os controles nativos permitem fechar o último painel aberto. Após 200ms, as imagens passam da escala 1,20 para 1 e atingem 50% de opacidade no tema claro e 25% no escuro durante a [transição compartilhada de 1500ms](motion.md#interaction-timing-pt-br). A preferência por movimento reduzido desativa essas transições.

A medição de About exclui a cópia de medição do piso de altura dos painéis reais. A cópia fora da tela suprime transições, inclusive no pseudoelemento nativo `::details-content`, para medir a geometria estabilizada. O movimento reduzido também suprime todas as transições dos painéis, incluindo descendentes com temporização independente. O layout largo usa o mesmo limite estrito de largura > 760px em CSS e JavaScript; a composição intermediária termina em 1000px sem lacuna fracionária. Contact usa o mesmo limite de janela compacta independentemente da capacidade do ponteiro.

#### Metodologia

As descrições e os identificadores de Metodologia usam as escalas existentes de corpo e texto extrapequeno, respectivamente. As escalas de destaque da Hero, dos títulos de Metodologia, do CTA e de Contact permanecem contextuais.

#### CTA

Os quatro contornos bilíngues da máscara são gerados a partir da fonte variável local `assets/fonts/Manrope.ttf`, no peso 800 (ExtraBold), com os avanços originais dos glifos, sem espaçamento adicional entre letras e normalizados para 2048 unidades por em. O título HTML alternativo utiliza a mesma família, peso e espaçamento. O zoom tem como alvo o centro da haste vertical contínua do primeiro T da linha inferior. Seu foco e escala máxima utilizam a geometria medida da haste nessa fonte. Regenerar os vetores com outra fonte ou peso requer recalcular esses valores. FontTools é utilizado apenas na geração local dos contornos, sem ser uma dependência do runtime ou do builder.

O CTA usa o palco de vídeo com toda a viewport, percurso de rolagem, geometria de máscara reversível e ação radial com contraste protegido após a revelação, sem faixa adicional de legenda ou indicação de rolagem. Start a Conversation é um rótulo localizado repetido no anel; a órbita é centralizada independentemente da reprodução. Hero e CTA usam as mesmas dimensões orbitais sem borda, estado transparente em repouso e preenchimento expansivo canônico em hover. A superfície de vídeo é um botão nativo de pausa/retomada com tooltip localizado e rótulo visível de foco por teclado; não há botão persistente separado de pausa. Fonte e poster pertencem à mídia institucional. Movimento reduzido mantém o poster estático a menos que a reprodução seja solicitada explicitamente; áreas visíveis baixas mantêm o palco sem máscara. Falha de autoplay é distinta da pausa pelo usuário e pode ser objeto de nova tentativa.

<a id="contact-and-footer-the-enhanced-lateral-panel-width-derives-from-the-number-of-direct-disclosures-the-current-four-panel-native-layout-remains-the-fallback-pt-br"></a>

<a id="contact-and-footer-pt-br"></a>

#### Contact e rodapé

Contact usa sublinhados compartilhados exclusivos de foco, seleção de texto de alto contraste, estados inválidos contextuais, validação local, ilustração e camadas de proteção de contraste. O formulário cresce naturalmente além da altura mínima da viewport, com espaçamento interno compacto entre campos em notebooks baixos, campos de uma coluna quando a largura do conteúdo do formulário é de 430px ou menos, e ilustração de fundo em toda a seção atrás do formulário centralizado até 760px. A medição da ilustração usa o mesmo breakpoint de 760px. Somente as placas decorativas recortam o transbordamento. O ritmo comum da Landing é compacto em áreas visíveis desktop baixas, com redução de 5% nos títulos e sem alturas fixas de conteúdo. O endpoint público está declarado, mas desabilitado até a liberação; o e-mail institucional permanece em `config/brand.json` e permanece acessível pelo link de e-mail do rodapé, não no formulário. O feedback nunca alega entrega sem confirmação de aceitação pelo transporte. O rodapé compartilhado é responsável pelos links sociais e pela mesma ação localizada de download do CV usada pelo Hero. Nenhum texto ou manipulador de aviso local à Landing é necessário.

O controlador `scripts/contact.js` possui a validação, a verificação Turnstile sob demanda e o transporte; `scripts/landing.js` mantém a ilustração. Os espaços de erro e feedback preservam a geometria. O Turnstile substitui temporariamente a ação de envio em uma célula de grid compartilhada dimensionada para verificação normal ou compacta; a ação fica inerte enquanto o widget estiver visível. Contact posiciona um aviso bilíngue de privacidade com o link compartilhado do rodapé logo abaixo da ação de envio e usa uma única região dinâmica para verificação, erros e sucesso confirmado. Consulte a [documentação do serviço de contato](./contact.md#portugues) para configuração, segurança, testes e liberação.

---

<a id="motion-and-localization-pt-br"></a>

### Movimento e localização

A Landing consome o perfil compartilhado de movimento editorial por rolagem para títulos, título de Selected, controles/grade do catálogo, marquee, retrato/painéis de About, campos de contato e conteúdo do rodapé. Alvos editoriais repeat retornam na rolagem; a entrada de Contact executa uma vez. O retrato de About usa o limiar compartilhado in-view; somente os fundos decorativos de About se movem dentro de painéis recortados. O loop de especialidades do Hero permanece independente da entrada do título. Mudanças de idioma repetem a entrada editorial visível sem alterar rolagem ou estado dos componentes; a rolagem ordinária preserva o contrato de entrada única de Contact. Estado do formulário, progresso de rolagem e reprodução do CTA e outros estados interativos são preservados. Navegação dos slides de Selected, transições dos expansíveis e máscara do CTA usam o comportamento de seus componentes existentes. Não há duplicação do observador editorial nem do controlador de idioma. A rolagem manual não realiza alinhamento automático de seções. As medições do CTA e Contact usam a janela inteira, sem compensação do cabeçalho. O padding das seções permanece inalterado.
