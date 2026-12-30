<a id="readme-top"></a>

<a id="english"></a>

<div align="center">

# Motion Library

<p align="center"><a href="../README.md#technical-documentation">← Technical Documentation</a> | <a href="#portugues">Ler em português</a></p>

*Shared entrance animations and interaction transitions with reduced-motion support.*

</div>

---

<a id="overview"></a>

<a id="entry-contract"></a>

### Entry contract

Load the shared styles and scripts in the order declared in `config/ui.json`. The entry controller runs synchronously in the head; without JavaScript or IntersectionObserver, content remains visible. The shared Builder supplies these assets.

Use `data-motion="fade|reveal-up|reveal-left|reveal-right|scale-in|mask-line"` on dedicated wrappers and `data-scroll-trigger="load|once|repeat"`. `components/web/motion.html` declares origin, trigger and bounded order (0–4). Shared editorial entry uses 1400ms, 75px, 160ms stagger and `cubic-bezier(.16,1,.3,1)`. Selected slides reuse the entry keyframes, 900ms slide duration and shared 160ms editorial stagger; outgoing content reverses the keyframes with the shared 250ms feedback duration. The carousel owns the transition lifecycle. Its optional editorial visibility subscription enters at 25% of reachable area and exits below 20% (before complete departure); it reuses the same keyframes and durations on the vertical axis, including when returning from either direction.

`load` enters on DOMContentLoaded, `once` enters once, and `repeat` rearms only after a full viewport exit associated with scrolling. Vertical reveals follow scroll direction; horizontal origins follow composition. The observer targets 25% of reachable area; very large elements and rapid scroll use a visible fallback. Keyboard/programmatic focus and anchors reveal immediately.

A native pointer press pauses entry along its target path until activation or release, preventing a focus-triggered geometry jump from losing the click; cancellation, keyboard input, page hide and window blur release the hold.

Locale commits replay only visible editorial targets, except focused or targeted content; theme updates do not replay entry. Avoid nested wrappers or motion on a component-owned transform.

Shared entry, mask-line animation, pending opacity and smooth scrolling are enabled only under the normal-motion preference. Contact fields rely on the shared focus and pointer-held contract rather than overriding the wrapper transform during a native press.

---

<a id="component-motion"></a>

### Component motion

The Landing Hero uses line masks with 0/160/320ms offsets; the orbit and bottom details follow at 480/640ms. The independent specialty cycle retains its state and visibility subscription. Legal section headings use masks with no external displacement; legal navigation uses the shared header. Report headings and editorial groups share the same controller; editorial Plotly wrappers use directional repeat entry without animating their graph mounts or changing their data; Selected figures follow their owning component. The shared header uses the 250ms feedback duration and smooth easing for directional translation without changing layout; the shell controller owns visibility. Keyboard focus, an open menu and reduced motion suppress translation delay. The document, Header and Footer share the existing 200ms color duration for background, text and border transitions; chart and asset theme updates retain their own existing contracts. About retains native disclosure semantics, natural geometry and exclusive selection, with simultaneous panel, image and copy transitions using the shared interactive duration. Reduced motion disables these effects without hiding content.

---

<a id="interaction-timing"></a>

### Interaction timing

Global smooth scroll is an opt-in native primitive via `data-ui-smooth-scroll`. The canonical `--ui-duration-interactive` (1500ms) governs complete Hamburger, Checkbox and Search-to-X travel, native disclosure expansion and contraction, and content fade in/out. Interrupted reversible artwork continues at the same speed from its current frame. `--ui-duration-action` (450ms) preserves diagonal link movement and CTA reveal; `--ui-duration-reveal` (650ms) remains independent. Shared protected timings: 550ms underline and radial fill, 420ms navigation transition, 250ms feedback, 20s orbital label and 3370ms arrow cycle. Slide timings, marquee speeds, video CTA and other Lottie interactions are owned by their respective components. No scroll interception or continuously scroll-linked editorial effects.

---

<a id="validation"></a>

### Visibility and validation

`UI.motion.observeVisibility(element, listener, {editorial=false}={})` retains its independent observer and returns an unsubscribe function. The default reports intersection; editorial subscribers use reachable-area hysteresis and receive scroll direction as the second callback argument. Without IntersectionObserver it reports visible. Returning from reduced motion preserves already visible content and restores genuine scroll repeat. Test with `python3 tests/test_motion.py` and the integrated report and shell suites using the installed Chromium-compatible browser (`UI_TEST_BROWSER`); final visual appearance and performance are verified on actual built pages.

---

<a id="readme-top-pt-br"></a>

<a id="portugues"></a>

<div align="center">

# Biblioteca de Movimento

<p align="center"><a href="../README.pt-BR.md#technical-documentation">← Documentação Técnica</a> | <a href="#english">Read in English</a></p>

*Animações de entrada e transições de interação compartilhadas, com suporte a movimento reduzido.*

</div>

---

<a id="overview-pt-br"></a>

<a id="entry-contract-pt-br"></a>

### Contrato de entrada

Carregue os estilos e scripts compartilhados na ordem de `config/ui.json`. O controlador de entrada executa de forma síncrona no head; sem JavaScript ou IntersectionObserver, o conteúdo permanece visível. O Builder compartilhado fornece esses recursos.

Use `data-motion="fade|reveal-up|reveal-left|reveal-right|scale-in|mask-line"` em wrappers dedicados e `data-scroll-trigger="load|once|repeat"`. `components/web/motion.html` declara origem, gatilho e ordem limitada (0–4). A entrada editorial compartilhada usa 1400ms, 75px, escalonamento de 160ms e `cubic-bezier(.16,1,.3,1)`. Os slides de Selected reutilizam os keyframes de entrada, a duração de slide de 900ms e o escalonamento editorial compartilhado de 160ms; a saída inverte os keyframes com a duração compartilhada de feedback de 250ms. O carrossel controla o ciclo da transição. A inscrição editorial opcional do carrossel inicia a entrada com 25% da área alcançável e a saída abaixo de 20%, antes da saída completa; reutiliza as mesmas durações e keyframes no eixo vertical, inclusive ao retornar nas duas direções.

`load` entra em DOMContentLoaded, `once` entra uma vez e `repeat` rearma somente após saída completa da área visível associada à rolagem. Revelações verticais acompanham o sentido da rolagem; origens horizontais seguem a composição. O observador considera 25% da área alcançável, com alternativa visível para elementos muito grandes ou rolagem rápida. Foco e âncoras revelam imediatamente.

Durante um pressionamento nativo, a entrada no caminho do alvo é pausada até a ativação ou soltura, evitando perda do clique por deslocamento; cancelamento, teclado, saída de página e perda de foco da janela liberam a pausa.

Mudanças efetivas de idioma repetem somente os alvos editoriais visíveis, exceto conteúdo com foco ou alvo de âncora; mudanças de tema não repetem a entrada. Evite contêineres de animação aninhados. Não anime transformações controladas por outro componente.

A entrada compartilhada, a animação de máscara, a opacidade de espera e a rolagem suave são habilitadas apenas com a preferência normal de movimento. Os campos de Contact consomem o contrato compartilhado de foco e retenção do ponteiro, sem sobrescrever a transformação do envoltório durante uma pressão nativa.

---

<a id="component-motion-pt-br"></a>

### Movimento dos componentes

O Hero da Landing usa máscaras por linha com atrasos de 0/160/320ms; a órbita e os detalhes inferiores seguem com 480/640ms. O ciclo independente de especialidades mantém estado e inscrição de visibilidade. Os títulos das seções legais usam máscaras sem deslocamento externo; a navegação legal usa o cabeçalho compartilhado. Títulos e grupos editoriais dos relatórios compartilham o controlador; wrappers Plotly editoriais usam entrada direcional repetível sem animar os pontos de montagem ou alterar os dados; figuras de Selected acompanham seu componente. O cabeçalho compartilhado usa a duração de feedback de 250ms e a suavização canônica para translação direcional sem alterar o layout; o controlador da estrutura define a visibilidade. Foco por teclado, menu aberto e movimento reduzido suprimem o atraso de translação. Documento, Header e Footer compartilham a duração cromática existente de 200ms para transições de fundo, texto e borda; as atualizações de tema dos gráficos e recursos mantêm seus contratos existentes. About preserva disclosure nativo, geometria natural e seleção exclusiva, com transições simultâneas dos painéis, imagens e texto que utilizam a duração interativa compartilhada. Movimento reduzido desativa esses efeitos sem ocultar conteúdo.

---

<a id="interaction-timing-pt-br"></a>

### Tempos de interação

A rolagem suave global é uma primitiva nativa opcional por `data-ui-smooth-scroll`. O token canônico `--ui-duration-interactive` (1500ms) define o percurso completo de Hamburger, Checkbox e Search-to-X, a expansão e contração nativas e o fade in/out do conteúdo. A arte reversível interrompida continua à mesma velocidade a partir do frame atual. `--ui-duration-action` (450ms) preserva o movimento dos links diagonais e a revelação do CTA; `--ui-duration-reveal` (650ms) permanece independente. Tempos protegidos: 550ms para sublinhado e preenchimento radial, 420ms para navegação, 250ms para feedback, 20s para rótulo orbital e 3370ms para ciclo da seta. Tempos de slides, velocidades da marquee, vídeo CTA e demais interações Lottie pertencem aos respectivos componentes. Sem interceptação da rolagem ou efeitos editoriais continuamente vinculados a ela.

---

<a id="validation-pt-br"></a>

### Visibilidade e validação

`UI.motion.observeVisibility(element, listener, {editorial=false}={})` mantém observador independente e retorna função de cancelamento. O padrão informa interseção; consumidores editoriais usam histerese da área alcançável e recebem a direção da rolagem como segundo argumento. Sem IntersectionObserver, informa visibilidade positiva. Ao desativar a preferência de movimento reduzido, preserve o conteúdo já visível; repita a entrada apenas após nova saída e entrada por rolagem. Execute `python3 tests/test_motion.py` e as suítes integradas de relatório e shell com o navegador compatível com Chromium instalado (`UI_TEST_BROWSER`); aparência e desempenho finais são verificados nas páginas reais do build.
