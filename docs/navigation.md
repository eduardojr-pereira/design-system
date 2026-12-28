<a id="readme-top"></a>

<a id="english"></a>

<div align="center">

# Links & Navigation

<p align="center"><a href="../README.md#technical-documentation">← Technical Documentation</a> | <a href="#portugues">Ler em português</a></p>

*Shared links and navigation controls.*

</div>

---

<a id="overview"></a>

<a id="contracts"></a>

### Contracts

Load assets in the order declared in `config/ui.json`. Import `components/web/navigation.html` using the canonical Jinja environment with HTML autoescaping enabled. Use the [builder](builder.md#english) to compose pages. Shared link, field, navigation and action styling resides in `styles/actions.css`; `scripts/navigation.js` independently owns navigation state.

- `diagonal(label, href, accent=true, spread=false, underline=true, href_pt=none, muted=false, notice=none, wrap_arrow=false)` supplies the shared diagonal arrow, directional underline and simultaneous text displacement. Cards, project links and Knowledge Base links use this same primitive. Radial buttons reuse its arrow and movement classes; see [buttons](buttons.md#english).
- `text_link(label, href, muted=true, href_pt=none)` is the ordinary shared underlined link without an arrow.
- `nav_link(label, href, current=false, muted=true, menu_arrow=false)` and `filter_button(label, value, selected=false, count=none)` use a regular/semibold two-layer label with one accessible name and stable width. Privacy/Terms can use `nav_link` with contextual sizing. Use `message(key)` references for translatable labels; both layers and return links bind to the same key. The dropdown selection mirrors the key of the selected option through `UI.i18n.bindFrom`, never a local translation dictionary.
- `return_link(label, href, vertical=false)` performs horizontal replacement (Back to Portfolio) or vertical replacement with a persistent underline (Back to Top). Include the directional glyph in the localized label. Link destinations and placement belong to consumers.
- `disclosure(label, filter_name='', align_end=false, default_value='all', chevron=false, multiple=false)` is a call-block macro: pass `menu_link` for GitHub links, `area_option` for area filtering, and an optional `<hr class="ui-dropdown__divider">`. Menus are flat; nested disclosures are not supported. Native details/summary supplies click and keyboard disclosure, while the shared controller closes other menus, outside clicks and Escape. GitHub items have text and arrow movement without an internal underline, as in the approved design. End-align menus near the right viewport edge.
- For a filter group outside a disclosure, wrap `filter_button` items in an element with `data-ui-filter="collection"` (or another stable name). Set one initial `aria-pressed="true"` per group.

  The controller updates selection and emits bubbling `ui:filterchange` with `{name, value}`. Consumers filter actual project data, not the navigation library. `UI.navigation.select(group, value, false)` sets a selection without notifying. A disclosure also updates its summary and persistent filtered state.
- Area check uses `assets/animations/lottie_checkbox_v1_orange.json`. `UI.assets` loads and caches the pinned player and source, mounts the SVG and recolors a copy using the accent token. Navigation owns the selected state and animation segments (0–44 / 85–119 over the shared interactive duration), not the player lifecycle. On theme change the shared loader remounts and the selected frame is restored. Static fallback remains visible on unavailable player/assets; reduced motion snaps to the correct frame. The actual player is exercised by the local regression suite.
- For section navigation, mark each group `data-ui-scroll-nav` and targets `data-ui-section` with unique IDs. Set `--ui-sticky-offset` at the page/header level to the closed header height; do not change it when the header is visually concealed. Opt into smooth anchor scrolling with `data-ui-smooth-scroll` on the document root. Selection follows the section crossing the sticky offset, with click-lock during anchor movement. Reduced motion disables smooth scrolling. The same controller recalculates on locale/theme changes and body/section resize. Header-specific compact layout and sizing belong to the [Header component](shell.md#english). Do not add another scroll spy.

Contextual CSS properties include `--ui-link-gap`, `--ui-link-padding`, `--ui-link-arrow-size`, `--ui-link-rule-size`, `--ui-link-rule-offset`, and `--ui-link-color`. Only layout and semantic variants should override these. Text movement (8px), arrow movement and durations come from `styles/motion.css`. No local hover or underline implementations in consuming pages.

Run `python3 tests/test_navigation.py` with Jinja2, Playwright and a Chromium-compatible browser installed. Tests render the canonical macros in a fixture, not a new design preview. The local suite exercises the actual Lottie runtime and fonts. Verify consumer composition and public delivery separately.

Header consumes the scroll-navigation controller and a single native disclosure at every viewport. Section links use `nav_link(..., menu_arrow=true)`, while contextual and GitHub destinations use `menu_link`. Internal link activation closes the disclosure. See [Header and Footer](shell.md#english).

An unlinked transition area may declare `data-ui-nav-neutral`; the same strict majority-of-usable-viewport rule as the footer clears the active section. Measure against the group’s scroll root or the window below the reserved sticky offset, even when the header is visually concealed. A neutral area covering more than half that space overrides the click lock. Otherwise the locked target takes precedence over scroll position. `ui-underline[data-ui-focus-within]` reuses the underline primitive for a focusable descendant; this opt-in activates on descendant focus, not pointer hover.

A filter disclosure can opt into `multiple=true`: its summary stays static, choices stay open on selection, and `UI.navigation.select(group, values, notify)` accepts an array of stable option keys. `data-ui-value` stores the selected keys as JSON; the controller owns pressed states and checkbox artwork, not consumer filtering. An empty array clears the selection. Single-selection retains the existing brief feedback window (460ms) before closing; selection and filtering are immediate and do not wait for full artwork travel.

For `diagonal` and `text_link`, `href_pt` declares the Portuguese destination while `href` remains the English fallback. `diagonal` supports a muted non-accent variant and `wrap_arrow` for a nonbreaking space before the arrow. The compact artwork link consumes the canonical underline and animated icon service without descriptions, arrows or borders. `diagonal` accepts a notice key for a pending destination; it renders a native button with the same text/arrow motion and uses the shared action controller.

---

<a id="readme-top-pt-br"></a>

<a id="portugues"></a>

<div align="center">

# Links e Navegação

<p align="center"><a href="../README.pt-BR.md#technical-documentation">← Documentação Técnica</a> | <a href="#english">Read in English</a></p>

*Links e controles de navegação compartilhados.*

</div>

---

<a id="overview-pt-br"></a>

<a id="contracts-pt-br"></a>

### Contratos

Carregue os recursos na ordem de `config/ui.json`. Importe `components/web/navigation.html` no ambiente canônico do Jinja, com escape automático de HTML. Use o [builder](builder.md#portugues) para compor páginas. Os estilos compartilhados de links, campos, navegação e ações ficam em `styles/actions.css`; `scripts/navigation.js` mantém a responsabilidade independente pelo estado de navegação.

- `diagonal(label, href, accent=true, spread=false, underline=true, href_pt=none, muted=false, notice=none, wrap_arrow=false)` fornece a seta diagonal compartilhada, o sublinhado direcional e o deslocamento simultâneo do texto. Cards, links de projetos e links da Knowledge Base usam essa mesma primitiva. Os botões radiais reutilizam sua seta e classes de movimento; consulte [botões](buttons.md#portugues).
- `text_link(label, href, muted=true, href_pt=none)` é o link sublinhado compartilhado comum, sem seta.
- `nav_link(label, href, current=false, muted=true, menu_arrow=false)` e `filter_button(label, value, selected=false, count=none)` usam um rótulo de duas camadas, regular/semibold, com um único nome acessível e largura estável. Privacy/Terms podem usar `nav_link` com dimensões contextuais. Use referências `message(key)` para rótulos traduzíveis; ambas as camadas e os links de retorno se vinculam à mesma chave. A seleção do dropdown espelha a chave da opção selecionada por `UI.i18n.bindFrom`, nunca por um dicionário local de tradução.
- `return_link(label, href, vertical=false)` realiza substituição horizontal (Back to Portfolio) ou substituição vertical com sublinhado persistente (Back to Top). Inclua o glifo direcional no rótulo localizado. Destinos e posicionamento dos links pertencem aos consumidores.
- `disclosure(label, filter_name='', align_end=false, default_value='all', chevron=false, multiple=false)` é uma macro de bloco call: forneça `menu_link` para links do GitHub, `area_option` para filtragem por área e um `<hr class="ui-dropdown__divider">` opcional. Os menus são planos; expansíveis aninhados não são suportados. Details/summary nativos fornecem expansão por clique e teclado, enquanto o controlador compartilhado fecha outros menus e responde a cliques externos e Escape. Os itens do GitHub apresentam movimento de texto e seta sem sublinhado interno, conforme o design aprovado. Alinhe os menus ao final próximo à borda direita da área visível.
- Para um grupo de filtros fora de um expansível, envolva os itens `filter_button` em um elemento com `data-ui-filter="collection"` (ou outro nome estável). Defina um `aria-pressed="true"` inicial por grupo.

  O controlador atualiza a seleção e emite `ui:filterchange` com propagação e `{name, value}`. Os consumidores filtram os dados reais dos projetos, não a biblioteca de navegação. `UI.navigation.select(group, value, false)` define uma seleção sem notificar. Um expansível também atualiza seu summary e estado persistente de filtragem.
- A marcação de área usa o arquivo original `assets/animations/lottie_checkbox_v1_orange.json` inalterado. `UI.assets` carrega e armazena em cache o player e a fonte fixados, monta o SVG e recolore uma cópia usando o token de destaque. Navigation é responsável pelo estado selecionado e pelos segmentos de animação (0–44 / 85–119 ao longo da duração interativa compartilhada), não pelo ciclo de vida do player. Na mudança de tema, o carregador compartilhado remonta o recurso e restaura o frame selecionado. A alternativa estática permanece visível quando player/recursos estão indisponíveis; movimento reduzido posiciona diretamente no frame correto. O player real é exercitado pela suíte local de regressão.
- Para navegação por seções, marque cada grupo com `data-ui-scroll-nav` e os alvos com `data-ui-section`, com IDs únicos. Defina `--ui-sticky-offset` no nível da página/cabeçalho com a altura fechada do cabeçalho; não altere o valor quando o cabeçalho estiver visualmente oculto. Habilite opcionalmente a rolagem suave por âncoras com `data-ui-smooth-scroll` na raiz do documento. A seleção acompanha a seção que cruza o limite definido pelo cabeçalho fixo, com bloqueio da seleção durante o movimento por clique na âncora. O movimento reduzido desabilita a rolagem suave. O mesmo controlador recalcula em mudanças de idioma/tema e redimensionamento do corpo/seção. O layout compacto e as dimensões específicos do cabeçalho pertencem ao [componente Header](shell.md#portugues). Não adicione outro monitor de rolagem.

As propriedades CSS contextuais incluem `--ui-link-gap`, `--ui-link-padding`, `--ui-link-arrow-size`, `--ui-link-rule-size`, `--ui-link-rule-offset` e `--ui-link-color`. Somente variantes de layout e semânticas devem sobrescrevê-las. O movimento do texto (8px), da seta e as durações vêm de `styles/motion.css`. Não implemente hover ou sublinhado localmente nas páginas consumidoras.

Execute `python3 tests/test_navigation.py` com Jinja2, Playwright e um navegador compatível com Chromium instalados. Os testes renderizam as macros canônicas em um cenário de teste, não em uma nova prévia de design. A suíte local exercita o runtime Lottie e as fontes reais. Verifique separadamente a composição dos consumidores e a disponibilização pública.

Header consome o controlador de navegação por rolagem e um expansível nativo único em todas as larguras. Links de seção usam `nav_link(..., menu_arrow=true)`, e os destinos contextuais e GitHub usam `menu_link`. A ativação de um link interno fecha o expansível. Consulte [Cabeçalho e Rodapé](shell.md#portugues).

Uma área de transição sem link pode declarar `data-ui-nav-neutral`; a mesma regra de maioria estrita da área visível utilizável do rodapé limpa a seção ativa. A medição usa a raiz de rolagem do grupo ou a altura da janela abaixo do offset reservado do cabeçalho, mesmo quando ele estiver visualmente oculto. Uma área neutra que ocupa mais da metade desse espaço prevalece sobre o clique. Caso contrário, o destino temporariamente fixado pelo clique tem prioridade sobre a posição de rolagem. `ui-underline[data-ui-focus-within]` reutiliza a primitiva de sublinhado para um descendente que pode receber foco; essa opção ativa o efeito no foco do descendente, não em hover do ponteiro.

Um expansível de filtros pode optar por `multiple=true`: seu summary permanece estático, as opções continuam abertas na seleção, e `UI.navigation.select(group, values, notify)` aceita um array de chaves estáveis de opções. `data-ui-value` armazena as chaves selecionadas como JSON; o controlador é responsável pelos estados pressionados e pela arte do checkbox, não pela filtragem do consumidor. Um array vazio limpa a seleção. A seleção única mantém a breve janela de feedback existente (460ms) antes do fechamento; a seleção e a filtragem são imediatas e não aguardam o percurso integral da arte.

Para `diagonal` e `text_link`, `href_pt` declara o destino em português enquanto `href` permanece como alternativa em inglês. `diagonal` oferece uma variante atenuada sem destaque e `wrap_arrow` para um espaço não separável antes da seta. O link compacto com arte consome o sublinhado canônico e o serviço de ícones animados sem descrições, setas ou bordas. `diagonal` aceita uma chave de aviso para um destino pendente; renderiza um botão nativo com o mesmo movimento de texto/seta e usa o controlador compartilhado de ações.
