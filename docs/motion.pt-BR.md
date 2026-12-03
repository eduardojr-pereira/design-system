<a id="readme-top"></a>

<div align="center">

| [English](./motion.md) · [Português](./motion.pt-BR.md) |

# Biblioteca de Movimento

*Animações de entrada, transições e preferências de movimento compartilhadas.*

</div>

---

Carregue os estilos e scripts compartilhados na ordem declarada em `config/ui.json`. O controlador de movimento é síncrono no head; sem JavaScript ou IntersectionObserver, o conteúdo permanece visível. Nenhum construtor de páginas separado é definido aqui.

Aplique `data-motion="fade|reveal-up|reveal-left|reveal-right|scale-in"` a um wrapper dedicado e `data-scroll-trigger="load|once|repeat"`. Left/right indicam a origem. `load` executa em DOMContentLoaded; `once` na entrada na área visível; `repeat` se rearma após sair da área visível. Não aninhe wrappers de movimento desnecessariamente nem aplique movimento a um elemento cujo transform seja controlado por um componente interativo. Use as propriedades personalizadas `--ui-motion-distance`, `--ui-motion-duration`, `--ui-motion-delay`, `--ui-motion-ease`, `--ui-motion-opacity`, `--ui-motion-scale` para parâmetros contextuais. O escalonamento das entradas é composto pela propriedade de atraso, não por um segundo sistema de animação.

Referência do Hero: as três linhas entram pela esquerda/direita/esquerda, a partir de 100vw, opacidade .15, duração de 1650ms, atrasos de 50/190/330ms; os detalhes aparecem gradualmente por 1350ms após 700ms. Esses são parâmetros contextuais do Hero integrado à Landing; não os aplique globalmente. A repetição explícita é `UI.motion.replay(hero)` após a alteração do conteúdo pelo controlador de idioma; o sequenciamento da transição de opacidade do idioma pertence à integração idioma/Hero. Não há repetição implícita do Hero durante a rolagem.

A rolagem suave global é uma primitiva de movimento opcional por meio de `data-ui-smooth-scroll`. Tempos compartilhados: 450ms para o movimento do link diagonal, 550ms para o sublinhado direcional, 550ms para o preenchimento radial, 420ms para a transição de peso/cor da navegação, 250ms para feedback, 20s para o rótulo giratório e 3370ms para o ciclo da seta; os atrasos do rastro orbital derivam desse ciclo. Os tempos dos slides e as velocidades da marquee são declarados nos mesmos tokens de movimento, preservando os valores aprovados. Efeitos de links, botões, comportamento orbital e movimento da marquee (incluindo sua lente contextual do cursor) são implementados pelos respectivos componentes canônicos, sem duplicação aqui. O Hero real da Landing e o movimento contextual estão integrados e aprovados localmente; a disponibilização pública ainda deve ser verificada. Os componentes de movimento contínuo devem respeitar independentemente as regras de movimento reduzido e pausa.

A duração padrão de revelação de 650ms, distância de 24px, escala .96 e limiar de área visível 0 são valores iniciais da implementação, sujeitos à verificação visual integrada. O movimento reduzido revela imediatamente o conteúdo. O retorno ao movimento normal preserva todo conteúdo já visível e restaura a repetição explícita e a repetição após uma entrada/saída efetiva da área visível. O foco por teclado revela os wrappers de movimento que contêm o elemento focado.

Execute `python3 tests/test_motion.py` em um ambiente com Python Playwright e um navegador compatível com Chromium instalado. O teste usa um documento isolado, não uma referência visual; a seleção do executável do navegador pode ser sobrescrita por `UI_TEST_BROWSER`. Aparência final, tempos, layout e disponibilização remota ainda devem ser conferidos na página integrada.

A declaração opcional `components/web/motion.html` habilita `data-motion-profile="editorial"` em um wrapper existente. O perfil usa o mesmo observador e keyframe: 1150ms, deslocamento de 30–52px e intervalos de escalonamento de 130ms (ordens 0–4). A adesão é opcional, não um novo padrão global. As transformações interativas existentes permanecem em seus próprios elementos. Use repeat nos grupos editoriais, once nos campos de contato; preserve as alternativas de movimento reduzido e foco por teclado.

Use `entry='in-view'` na declaração de movimento para uma entrada atrasada na área visível (25% de interseção), sem alterar o tempo padrão de entrada pela borda. `UI.motion.replay(scope, {visibleEditorial: true, top: headerHeight})` repete explicitamente os alvos editoriais repeat já alcançados e visíveis após uma atualização de conteúdo pelo chamador. Exclui alvos once/load, elementos fora da tela e elementos focados/alvejados; não altera a posição de rolagem nem gerencia a preferência de idioma.

A Landing adota rolagem suave nativa por âncoras e os perfis de entrada compartilhados subtle (12px/450ms/60ms), editorial (24px/650ms/90ms) e emphasis (40px/850ms/120ms). O retrato usa o limiar in-view existente de 25% em vez do acionamento antecipado pela borda; permanece estático após a entrada. Os cards do catálogo recebem entradas individuais escalonadas. Contact usa once/subtle e não repete na mudança de idioma. Os alvos load do Hero repetem na mudança efetiva de idioma, delegando os alvos fora da tela ao observador existente; o ciclo independente de especialidades preserva seu índice e pausa fora da tela/em aba inativa usando o mesmo observador. A tradução permanece atômica, com repetição de entrada em vez de uma transição global de opacidade atrasada. Não há interceptação de roda do mouse, toque, trackpad ou teclado.

O shell de relatório também ativa a rolagem suave nativa e o mesmo perfil editorial da Landing. Títulos, contêineres Plotly editoriais, grupos de prosa/métricas, disclosures agrupados pelo consumidor, resumos de validação, conclusão, artefatos, referências e rodapé reutilizam esse perfil. Não animar separadamente o mount Plotly nem as prévias aninhadas.

O parallax é opcional por meio de `data-ui-parallax="hero|media|background"`. Um único frame passivo acionado por rolagem/redimensionamento no controlador compartilhado de movimento escreve `--ui-parallax-y` dentro de limites somente para alvos visíveis. Os tokens de distância são 28px (Hero), 24px (mídia), 20px (fundo). O título do Hero se desloca como um grupo durante a saída para preservar o espaçamento entre linhas e o ciclo independente de especialidades; a mídia reserva deslocamento dentro de sua janela, preservando os gráficos analíticos completos; somente os fundos expandidos de About se movem, recortados por seus painéis. Sem parallax no retrato/brasão. Desabilite em ponteiros de baixa precisão, telas estreitas, movimento reduzido e abas ocultas. O progresso existente do CTA, marquee, carrosséis e interações continuam sob responsabilidade de seus controladores atuais. Preserve intensidades, tempos e legibilidade aprovados localmente; verifique desempenho e disponibilização pública no consumidor publicado.

As inscrições de visibilidade utilizam um observador separado dentro de `UI.motion` e permanecem ativas quando as animações de entrada são desabilitadas por movimento reduzido. `observeVisibility(element, listener)` retorna uma função de cancelamento da inscrição; sem IntersectionObserver, o callback recebe uma alternativa de visibilidade positiva. Os tempos e distâncias de entrada de Selected Projects pertencem aos tokens de movimento; seus valores numéricos aprovados permanecem inalterados.

<p align="right"><sub><a href="#readme-top">↑ Voltar ao topo</a></sub></p>

---

<a id="contact"></a>

<!-- EP-FOOTER:START -->
## Contato

<div align="center">

<a href="https://eduardojr-pereira.github.io/data-science-portfolio/"><img src="https://raw.githubusercontent.com/eduardojr-pereira/ep-brand-assets/main/assets/logos/logo_initials.png" alt="EP logo" height="90"></a>

Vamos nos conectar e trocar ideias e oportunidades.

<a href="mailto:eduardojr.pereira@gmail.com"><img src="https://raw.githubusercontent.com/eduardojr-pereira/ep-brand-assets/main/assets/icons/gmail_icon.svg" alt="Email" height="27"></a>&nbsp;&nbsp;
<a href="https://www.linkedin.com/in/eduardo-jr-pereira/"><img src="https://raw.githubusercontent.com/eduardojr-pereira/ep-brand-assets/main/assets/icons/linkedin_icon.svg" alt="LinkedIn" height="27"></a>&nbsp;&nbsp;
<a href="https://github.com/eduardojr-pereira"><img src="https://raw.githubusercontent.com/eduardojr-pereira/ep-brand-assets/main/assets/icons/github_icon.svg" alt="GitHub" height="27"></a>&nbsp;&nbsp;
<a href="https://discord.com/users/533043855122235393"><img src="https://raw.githubusercontent.com/eduardojr-pereira/ep-brand-assets/main/assets/icons/discord_icon.svg" alt="Discord" height="27"></a>

</div>

<!-- EP-FOOTER:END -->
