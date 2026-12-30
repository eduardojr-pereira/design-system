<a id="readme-top"></a>

<a id="english"></a>

<div align="center">

# Buttons & Actions

<p align="center"><a href="../README.md#technical-documentation">← Technical Documentation</a> | <a href="#portugues">Ler em português</a></p>

*Shared action controls and localized notices.*

</div>

---

<a id="overview"></a>

<a id="contracts"></a>

### Contracts

Load assets in the order declared in `config/ui.json`. Import `components/web/buttons.html` using the canonical Jinja environment with HTML autoescaping enabled. Use the [builder](builder.md#english) to compose pages. Buttons and links share `styles/actions.css`; `scripts/buttons.js` owns action behavior, not navigation state.

- `radial_link(label, href)` supplies Learn More and equivalent actions. The arrow macro and diagonal movement classes are imported from Links & Navigation. The radial surface uses the common 550ms outCirc fill; it inverts black/white, with no duplicate arrow or underline rules.
- `carousel_arrow(label, direction='next', disabled=false)` supplies Previous/Next with horizontal SVG arrows, a circular border and the same radial surface, without magnetism. The carousel controller owns slide selection and disabled state; with multiple selected slides both arrows remain enabled. Read `data-ui-carousel-action` for the action. Default dimensions are 45px desktop, 40px at <=720px and 36px at <=420px, with contextual `--ui-carousel-size` available. Preserve the approved section geometry when composing the page.
- `orbit_link(id, label, ring_label, href, variant='hero')` supplies Explore My Work and Start a Conversation from one component. Pass unique safe IDs, destination and localized accessible/visible labels; use the `cta` variant for Start a Conversation.

  Hero and CTA use one orbit dimension (`clamp(156px, 16vw, 200px)`, `clamp(148px, 46vw, 180px)` through 720px), with no border or fill at rest. Both variants use the same shared circular fill on hover/focus. Ring uses Inter, 20s rotation and the 3.37s arrow cycle. Pointer displacement is 30% of the offset, capped at 12px per axis; disabled on coarse pointers or reduced motion.

  Trail delays are inputs to the trail animation via `--ui-trail-delay`. Interactive arrow and trail animations are enabled only for a fine pointer with hover and normal motion. Continuous motion starts when visible, without requiring document focus or a language change, and pauses when offscreen or the document is hidden when JS is available. Losing window focus resets pointer displacement without pausing the visible ring. Reduced motion disables rotation. Keyboard focus retains its visible outline; the animated arrow and trail follow the same input-capability and motion conditions. Native links remain navigable without JS.

  Pass `message(key)` references for accessible and full ring labels; the global `UI.i18n` binding updates both. The shared ring preserves whitespace after each separator, including the closing seam. Page composition owns the surrounding hero/CTA content and video reveal.
- `send_action(show_feedback=true)` renders a native submit button, reserved label/status geometry and accessible feedback. A consumer with its own live region may use `show_feedback=false`; it then owns all feedback. `UI.actions.setSendState(wrapper, 'pending')` disables repeat submission; `'error'` permits retry; `'idle'` resets.

  Only after the real transport confirms acceptance may the form controller call `UI.actions.setSendState(wrapper, 'success', {confirmed: true})`. This explicit flag is an integration contract, not a network verification mechanism; this library performs no network request, intercepts no native submit and does not simulate success on click.

  The success state uses the existing semantic success color, shows a check instead of the arrow and reveals the supplied live-region copy. The canonical message keys in `config/translations.json` and `UI.i18n` update the label and live-region feedback without resetting the state. The transport provider and form validation remain the Contact Form's responsibility. Success text: “Message sent” / “Mensagem enviada”; feedback: “We'll be in touch soon.” / “Entraremos em contato em breve.”

Contextual properties include `--ui-action-padding`, `--ui-action-gap`, `--ui-carousel-size`, `--ui-orbit-size`, `--ui-color-ink` and `--ui-color-on-ink`. Black/white radial ink values apply to the approved monochrome action variants; no changes to Foundations. The shared Follow & Connect component uses this radial surface for social icons with canonical Lottie artwork; the shared footer owns its placement; the Contact form does not render the social component. Pill sizing follows the shared tokens; all pill actions (CV, radial links, radial buttons and Send) use the canonical body family, base size, regular weight and uppercase visual labels, independently of their surrounding typography. The localized source labels, icons, existing 550ms radial fill and arrow behavior are preserved. Consumer placement and contextual geometry are not owned by the button primitive.

Run `python3 tests/test_buttons.py` with Jinja2, Playwright and Chromium (or set `UI_TEST_BROWSER`). The tests exercise the real shared templates and shared motion/link CSS in an isolated browser document. The fixtures do not send real messages. Verify consumer carousel content, provider responses when enabled, integrated layout and public delivery separately.

`radial_button(label, with_arrow=false, icon=none, disabled=false, notice=none)` provides a native type=button action with the same radial body as `radial_link`. Consumers own action behavior and accessible state; the label span supports the global translation service.

The optional `download` icon uses the canonical navigation SVG and shared link-layer downward hover/focus movement (static with reduced motion); the caller owns the action and enables it only when a real handler is available.

Pending actions use `data-ui-notice` and the shared action controller to resolve an existing i18n key at activation. When a CV download is unavailable, Hero and Footer use `shared.action.cv_pending`. When the Blog is unavailable, use `shared.action.blog_pending`, without a fabricated destination. Available CV downloads use the localized download links. Controls are disabled until enhanced.

---

<a id="readme-top-pt-br"></a>

<a id="portugues"></a>

<div align="center">

# Botões e Ações

<p align="center"><a href="../README.pt-BR.md#technical-documentation">← Documentação Técnica</a> | <a href="#english">Read in English</a></p>

*Controles de ação e avisos localizados compartilhados.*

</div>

---

<a id="overview-pt-br"></a>

<a id="contracts-pt-br"></a>

### Contratos

Carregue os recursos na ordem de `config/ui.json`. Importe `components/web/buttons.html` no ambiente canônico do Jinja, com escape automático de HTML. Use o [builder](builder.md#portugues) para compor páginas. Botões e links compartilham `styles/actions.css`; `scripts/buttons.js` controla o comportamento das ações, não o estado de navegação.

- `radial_link(label, href)` fornece Learn More e ações equivalentes. A macro da seta e as classes de deslocamento diagonal são importadas de Links e Navegação. A superfície radial utiliza o preenchimento comum de 550ms outCirc; inverte preto e branco, sem duplicar regras de seta ou sublinhado.
- `carousel_arrow(label, direction='next', disabled=false)` fornece Previous/Next com setas SVG horizontais, borda circular e a mesma superfície radial, sem magnetismo. O controlador do carrossel define o slide selecionado e o estado desabilitado; com múltiplos slides, ambas as setas permanecem habilitadas. Consulte `data-ui-carousel-action` para identificar a ação. As dimensões padrão são 45px no desktop, 40px até 720px e 36px até 420px, com `--ui-carousel-size` disponível para ajustes contextuais. Preserve a geometria aprovada da seção ao compor a página.
- `orbit_link(id, label, ring_label, href, variant='hero')` fornece Explore My Work e Start a Conversation a partir de um único componente. Forneça IDs únicos e seguros, destino e rótulos acessíveis/visíveis localizados; use a variante `cta` para Start a Conversation.

  Hero e CTA utilizam uma dimensão orbital comum (`clamp(156px, 16vw, 200px)`, `clamp(148px, 46vw, 180px)` até 720px), sem borda ou preenchimento em repouso. Ambas as variantes usam o mesmo preenchimento circular compartilhado em hover/foco. O anel utiliza Inter, rotação de 20s e ciclo da seta de 3.37s. O deslocamento pelo ponteiro corresponde a 30% do desvio, limitado a 12px por eixo; é desabilitado em dispositivos com ponteiros de baixa precisão ou movimento reduzido.

  Os atrasos do rastro são entradas da animação por `--ui-trail-delay`. A animação interativa da seta e do rastro é habilitada apenas para ponteiro preciso com hover e movimento normal. Quando há JS, o movimento contínuo inicia quando visível, sem exigir foco no documento ou troca de idioma, e pausa fora da tela ou quando o documento está oculto. A perda de foco da janela redefine o deslocamento do ponteiro sem pausar o anel visível. Movimento reduzido desabilita a rotação. O foco por teclado mantém o contorno visível; as animações da seta e do rastro obedecem às mesmas condições de capacidade de entrada e preferência de movimento. Os links nativos permanecem navegáveis sem JS.

  Forneça referências `message(key)` para os rótulos acessíveis e completos do anel; a vinculação global `UI.i18n` atualiza ambos. O anel compartilhado preserva o espaço após cada separador, inclusive na junção final. A composição da página é responsável pelo conteúdo ao redor do Hero/CTA e pela revelação do vídeo.
- `send_action(show_feedback=true)` renderiza um botão nativo de envio, geometria reservada para rótulo/estado e feedback acessível. Um consumidor com região dinâmica própria pode usar `show_feedback=false`; nesse caso, é responsável por todo o feedback. `UI.actions.setSendState(wrapper, 'pending')` impede envios repetidos; `'error'` permite tentar novamente; `'idle'` redefine o estado.

  Somente após a confirmação de recebimento pelo transporte real o controlador do formulário pode chamar `UI.actions.setSendState(wrapper, 'success', {confirmed: true})`. Essa sinalização explícita é um contrato de integração, não um mecanismo de verificação de rede; esta biblioteca não realiza requisições de rede, não intercepta o envio nativo nem simula sucesso ao clicar.

  O estado de sucesso usa a cor semântica de sucesso existente, apresenta um sinal de confirmação no lugar da seta e revela o texto fornecido para a região dinâmica acessível. As chaves canônicas de mensagens em `config/translations.json` e `UI.i18n` atualizam o rótulo e o feedback da região dinâmica sem redefinir o estado. O [serviço de contato](contact.md#portugues) controla o transporte e a validação do formulário. Texto de sucesso: “Message sent” / “Mensagem enviada”; feedback: “We'll be in touch soon.” / “Entraremos em contato em breve.”

As propriedades contextuais incluem `--ui-action-padding`, `--ui-action-gap`, `--ui-carousel-size`, `--ui-orbit-size`, `--ui-color-ink` e `--ui-color-on-ink`. Os valores preto/branco da superfície radial aplicam-se às variantes monocromáticas de ação aprovadas; sem alterações em Foundations. O componente compartilhado Follow & Connect usa essa superfície radial nos ícones sociais com as artes Lottie canônicas; o rodapé compartilhado é responsável pelo posicionamento; o formulário de contato não renderiza o componente social. As dimensões dos botões em formato de cápsula seguem os tokens compartilhados; todas as ações em cápsula (CV, links radiais, botões radiais e Enviar) utilizam a família de corpo canônica, o tamanho base, o peso regular e rótulos visuais em maiúsculas, independentemente da tipografia do contexto. Os rótulos localizados de origem, os ícones, o preenchimento radial de 550ms e o comportamento das setas permanecem preservados. O posicionamento pelo consumidor e a geometria contextual não são responsabilidades da primitiva de botão.

Execute `python3 tests/test_buttons.py` com Jinja2, Playwright e Chromium (ou defina `UI_TEST_BROWSER`). Os testes exercitam os templates compartilhados reais e o CSS compartilhado de movimento e links em um documento isolado no navegador. Os cenários não enviam mensagens reais. Verifique separadamente o conteúdo do carrossel, as respostas do provedor quando habilitado, o layout integrado e a disponibilização pública.

`radial_button(label, with_arrow=false, icon=none, disabled=false, notice=none)` fornece uma ação nativa type=button com o mesmo corpo radial de `radial_link`. Os consumidores são responsáveis pelo comportamento da ação e pelo estado acessível; o span do rótulo é compatível com o serviço global de tradução.

O ícone opcional `download` usa o SVG canônico de navegação e o movimento para baixo compartilhado pela camada de links em hover/foco (estático com movimento reduzido); o chamador é responsável pela ação e a habilita somente quando houver um manipulador real disponível.

Ações pendentes usam `data-ui-notice` e o controlador compartilhado de ações para resolver uma chave i18n existente na ativação. Quando o download do CV está indisponível, Hero e rodapé usam `shared.action.cv_pending`. Quando o Blog está indisponível, use `shared.action.blog_pending`, sem destino fictício. Os downloads disponíveis usam os links localizados. Os controles permanecem desabilitados até a inicialização do JavaScript.
