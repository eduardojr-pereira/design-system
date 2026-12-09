<a id="readme-top"></a>

<p align="center"><a href="../README.pt-BR.md#technical-documentation">← Documentação Técnica</a> | <a href="./motion.md">Read in English</a></p>

<div align="center">

# Biblioteca de Movimento

*Animações de entrada, transições e preferências de movimento compartilhadas.*

</div>

<div align="center">

[Visão Geral](#overview) · [Contrato de entrada](#entry-contract) · [Movimento dos componentes](#component-motion) · [Tempos de interação](#interaction-timing) · [Visibilidade e validação](#validation) · [Contato](#contact)

</div>

---

<a id="overview"></a>

### Visão Geral

Carregue os estilos e scripts compartilhados na ordem de `config/ui.json`. O controlador de entrada executa de forma síncrona no head; sem JavaScript ou IntersectionObserver, o conteúdo permanece visível. O Builder compartilhado fornece esses recursos.

<p align="right"><sub><a href="#readme-top">↑ Voltar ao topo</a></sub></p>

---

<a id="entry-contract"></a>

### Contrato de entrada

Use `data-motion="fade|reveal-up|reveal-left|reveal-right|scale-in|mask-line"` em wrappers dedicados e `data-scroll-trigger="load|once|repeat"`. `components/web/motion.html` declara origem, gatilho e ordem limitada (0–4). A entrada editorial compartilhada usa 1400ms, 75px, escalonamento de 160ms e `cubic-bezier(.16,1,.3,1)`. `load` entra em DOMContentLoaded, `once` entra uma vez e `repeat` rearma somente após saída completa da área visível associada à rolagem. Revelações verticais acompanham o sentido da rolagem; origens horizontais seguem a composição. O observador considera 25% da área alcançável, com alternativa visível para elementos muito grandes ou rolagem rápida. Foco e âncoras revelam imediatamente. Durante um pressionamento nativo, a entrada no caminho do alvo é pausada até a ativação ou soltura, evitando perda do clique por deslocamento; cancelamento, teclado, saída de página e perda de foco da janela liberam a pausa. Mudanças efetivas de idioma repetem somente os alvos editoriais visíveis, exceto conteúdo com foco ou alvo de âncora; mudanças de tema não repetem a entrada. Evite wrappers aninhados e movimento em transformações de responsabilidade de outro componente.

<p align="right"><sub><a href="#readme-top">↑ Voltar ao topo</a></sub></p>

---

<a id="component-motion"></a>

### Movimento dos componentes

O Hero da Landing usa máscaras por linha com atrasos de 0/160/320ms; a órbita e os detalhes inferiores seguem com 480/640ms. O ciclo independente de especialidades mantém estado e inscrição de visibilidade. Os títulos das seções legais usam máscaras sem deslocamento externo; o índice permanece estático. Títulos e grupos editoriais dos relatórios compartilham o controlador; wrappers Plotly editoriais usam entrada direcional repetível sem animar os pontos de montagem ou alterar os dados; evidências compactas acompanham seu componente. O Header oculta após 28px de deslocamento descendente contínuo e retorna após 12px de subida; topo, foco, menus abertos, âncoras e movimento reduzido têm prioridade. A transformação dura 400ms, exceto nas páginas legais, onde o ajuste imediato evita recálculos contínuos da área de leitura. Documento, Header e Footer compartilham a duração cromática existente de 200ms para transições de fundo, texto e borda; as atualizações de tema dos gráficos e recursos mantêm seus contratos existentes. About preserva disclosure nativo, geometria natural e seleção exclusiva, com 1100ms de transições coordenadas dos painéis e imagens e defasagem de 160ms do texto dentro dessa duração. Movimento reduzido desativa esses efeitos sem ocultar conteúdo.

<p align="right"><sub><a href="#readme-top">↑ Voltar ao topo</a></sub></p>

---

<a id="interaction-timing"></a>

### Tempos de interação

A rolagem suave global é uma primitiva nativa opcional por `data-ui-smooth-scroll`. Tempos protegidos: 450ms para link diagonal, 550ms para sublinhado e preenchimento radial, 420ms para navegação, 250ms para feedback, 20s para rótulo orbital e 3370ms para ciclo da seta. Tempos de slides, velocidades da marquee, vídeo CTA e interações Lottie pertencem aos respectivos componentes. Sem interceptação da rolagem ou efeitos editoriais continuamente vinculados a ela.

<p align="right"><sub><a href="#readme-top">↑ Voltar ao topo</a></sub></p>

---

<a id="validation"></a>

### Visibilidade e validação

`UI.motion.observeVisibility(element, listener)` mantém observador independente e retorna função de cancelamento; sem IntersectionObserver, informa visibilidade positiva. `UI.motion.subscribeScroll(listener)` compartilha observações direcionais com o Header, inclusive a raiz interna das páginas legais. O retorno do movimento reduzido preserva conteúdo já visível e restaura repetição genuína por rolagem. Execute `python3 tests/test_motion.py` e as suítes integradas de relatório e shell com o navegador Chromium-compatible instalado (`UI_TEST_BROWSER`); aparência e desempenho finais são verificados nas páginas reais do build.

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
