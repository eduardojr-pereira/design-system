<a id="readme-top"></a>

<p align="center"><a href="../README.pt-BR.md#technical-documentation">← Documentação Técnica</a> | <a href="./navigation.md">Read in English</a></p>

<div align="center">

# Links e Navegação

*Links compartilhados, controles de navegação e estados contextuais de interação.*

</div>

<div align="center">

[Visão Geral](#overview) · [Contratos](#contracts) · [Contato](#contact)

</div>

---

<a id="overview"></a>

### Visão Geral

Carregue os estilos e scripts compartilhados na ordem declarada em `config/ui.json`. Use as macros canônicas do Jinja com escape automático de HTML habilitado. Nenhum construtor de páginas separado é definido aqui.

<p align="right"><sub><a href="#readme-top">↑ Voltar ao topo</a></sub></p>

---

<a id="contracts"></a>

### Contratos

- `diagonal(label, href, accent=true, spread=false, underline=true, href_pt=none, muted=false, notice=none, wrap_arrow=false)` fornece a seta diagonal compartilhada, o sublinhado direcional e o deslocamento simultâneo do texto. Cards, links de projetos e links da Knowledge Base usam essa mesma primitiva. Os botões radiais reutilizam sua seta e classes de movimento; consulte [botões](buttons.pt-BR.md).
- `text_link(label, href, muted=true, href_pt=none)` é o link sublinhado compartilhado comum, sem seta.
- `nav_link(label, href, current=false, muted=true, menu_arrow=false)` e `filter_button(label, value, selected=false, count=none)` usam um rótulo de duas camadas, regular/semibold, com um único nome acessível e largura estável. Privacy/Terms podem usar `nav_link` com dimensões contextuais. Use referências `message(key)` para rótulos traduzíveis; ambas as camadas e os links de retorno se vinculam à mesma chave. A seleção do dropdown espelha a chave da opção selecionada por `UI.i18n.bindFrom`, nunca por um dicionário local de tradução.
- `editorial(label, description, href)` é uma macro de bloco call: forneça o ícone decorativo/host Lottie no chamador. Título e descrição permanecem separados e se movem como um bloco alinhado, com a descrição abaixo do título. A linha compartilhada possui uma divisória inferior estável e sublinhado de destaque. Dimensões, espaçamentos, ícones e escalas ópticas específicos do rodapé pertencem ao componente Footer.
- `return_link(label, href, vertical=false)` realiza substituição horizontal (Back to Portfolio) ou substituição vertical com sublinhado persistente (Back to Top). Inclua o glifo direcional no rótulo localizado. Destinos e posicionamento dos links pertencem aos consumidores.
- `disclosure(label, filter_name='', align_end=false, default_value='all', chevron=false, multiple=false)` é uma macro de bloco call: forneça `menu_link` para links do GitHub, `area_option` para filtragem por área e um `<hr class="ui-dropdown__divider">` opcional. Details/summary nativos fornecem expansão por clique e teclado, enquanto o controlador compartilhado fecha outros menus e responde a cliques externos e Escape. Os itens do GitHub apresentam movimento de texto e seta sem sublinhado interno, conforme o design aprovado. Alinhe os menus ao final próximo à borda direita da área visível.
- Para um grupo de filtros fora de um expansível, envolva os itens `filter_button` em um elemento com `data-ui-filter="collection"` (ou outro nome estável). Defina um `aria-pressed="true"` inicial por grupo. O controlador atualiza a seleção e emite `ui:filterchange` com propagação e `{name, value}`. Os consumidores filtram os dados reais dos projetos, não a biblioteca de navegação. `UI.navigation.select(group, value, false)` define uma seleção sem notificar. Um expansível também atualiza seu summary e estado persistente de filtragem.
- A marcação de área usa o arquivo original `assets/animations/lottie_checkbox_v1_orange.json` inalterado. `UI.assets` carrega e armazena em cache o player e a fonte fixados, monta o SVG e recolore uma cópia usando o token de destaque. Navigation é responsável pelo estado selecionado e pelos segmentos de animação (0–44 / 85–119 ao longo da duração compartilhada do link), não pelo ciclo de vida do player. Na mudança de tema, o carregador compartilhado remonta o recurso e restaura o frame selecionado. A alternativa estática permanece visível quando player/recursos estão indisponíveis; movimento reduzido posiciona diretamente no frame correto. O player real é exercitado pela suíte local de regressão.
- Para navegação por seções, marque cada grupo com `data-ui-scroll-nav` e os alvos com `data-ui-section`, com IDs únicos. Defina `--ui-sticky-offset` no nível da página/cabeçalho. Habilite opcionalmente a rolagem suave por âncoras com `data-ui-smooth-scroll` na raiz do documento. A seleção acompanha a seção que atravessa o deslocamento fixo, com bloqueio da seleção durante o movimento por clique na âncora. O movimento reduzido desabilita a rolagem suave. O mesmo controlador recalcula em mudanças de idioma/tema e redimensionamento do corpo/seção. Layout compacto e dimensões específicos do cabeçalho pertencem ao [componente Header](shell.pt-BR.md). Não adicione outro monitor de rolagem.

As propriedades CSS contextuais incluem `--ui-link-gap`, `--ui-link-padding`, `--ui-link-arrow-size`, `--ui-link-rule-size`, `--ui-link-rule-offset` e `--ui-link-color`. Somente variantes de layout e semânticas devem sobrescrevê-las. O movimento do texto (8px), da seta e as durações vêm de `styles/motion.css`. Não implemente hover ou sublinhado localmente nas páginas consumidoras.

Execute `python3 tests/test_navigation.py` com Jinja2, Playwright e um navegador compatível com Chromium instalados. Os testes renderizam as macros canônicas em um cenário de teste, não em uma nova prévia de design. A suíte local exercita o runtime Lottie e as fontes reais. Verifique separadamente a composição dos consumidores e a disponibilização pública.

Header consome o mesmo controlador de navegação por rolagem e macros de expansão. `nav_link(..., menu_arrow=true)` inclui a seta diagonal canônica para posicionamento compacto; Header seleciona classes de links existentes conforme o layout, sem duplicar o link ou seus efeitos. Os menus independentes Seções (compacto) e GitHub usam `disclosure(..., chevron=true)`, com a mesma rotação e animação de abertura. A ativação de um link interno fecha os expansíveis que o contêm. Consulte [Cabeçalho e Rodapé](shell.pt-BR.md).

Uma área de transição sem link pode declarar `data-ui-nav-neutral`; a mesma regra de maioria estrita da área visível utilizável do rodapé limpa a seção ativa. `ui-underline[data-ui-focus-within]` reutiliza a primitiva de sublinhado para um descendente focalizável; essa opção ativa o efeito no foco do descendente, não em hover do ponteiro.

Um expansível de filtros pode optar por `multiple=true`: seu summary permanece estático, as opções continuam abertas na seleção, e `UI.navigation.select(group, values, notify)` aceita um array de chaves estáveis de opções. `data-ui-value` armazena as chaves selecionadas como JSON; o controlador é responsável pelos estados pressionados e pela arte do checkbox, não pela filtragem do consumidor. Um array vazio limpa a seleção. O comportamento de seleção única permanece inalterado.

Para `diagonal` e `text_link`, `href_pt` declara o destino em português enquanto `href` permanece como alternativa em inglês. `diagonal` oferece uma variante atenuada sem destaque e `wrap_arrow` para um espaço não separável antes da seta. O link compacto com arte consome o sublinhado canônico e o serviço de ícones animados sem descrições, setas ou bordas. `diagonal` aceita uma chave de aviso para um destino pendente; renderiza um botão nativo com o mesmo movimento de texto/seta e usa o controlador compartilhado de ações.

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
