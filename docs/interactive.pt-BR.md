<a id="readme-top"></a>

<p align="center"><a href="../README.pt-BR.md#technical-documentation">← Documentação Técnica</a> | <a href="./interactive.md">Read in English</a></p>

<div align="center">

# Cards e Componentes Interativos

*Cards de projetos, interações do catálogo e integração dos consumidores.*

</div>

<div align="center">

[Visão Geral](#overview) · [Contratos](#contracts) · [Verificação](#verification) · [Contato](#contact)

</div>

---

<a id="overview"></a>

### Visão Geral

Carregue os estilos e scripts compartilhados na ordem declarada em `config/ui.json`. Use as macros canônicas do Jinja com escape automático de HTML habilitado. Nenhum construtor de páginas separado é definido aqui.

<p align="right"><sub><a href="#readme-top">↑ Voltar ao topo</a></sub></p>

---

<a id="contracts"></a>

### Contratos

- Badges gráficos são renderizados pela [biblioteca de badges](badges.pt-BR.md) compartilhada.
- `project_card(project, section_motion=false, order=0)` aceita `title`, `description`, `collection` (ID de coleção registrada: `selected`, `learning` ou `independent`), `collection_label`, `areas` (chaves estáveis sem espaços), `topics`, `badges`, palavras-chave opcionais `search` e `links` (`label`, `href`, `primary`). Forneça somente destinos e dados aprovados. Um link primário chama a macro diagonal de Navigation; outros links usam sua primitiva de sublinhado. Sem animações de texto/seta específicas de cards.
- `catalog(id, projects, areas, collections, section_motion=false)` envolve os cards na grade aprovada de 3/2/1 colunas (breakpoints de 1050px e 650px). `areas` e `collections` contêm entradas `{value,label}`; as coleções são fornecidas pelo Registry. Collection usa seleção única; Areas usa o filtro canônico de seleção múltipla de Navigation, permanece aberto durante a seleção e disponibiliza chips localizados removíveis. Uma seleção vazia de áreas corresponde a todas as áreas; áreas selecionadas se combinam com OR. Search utiliza o expansível editorial compartilhado Search-to-X e a primitiva de campo; realiza correspondência com um índice bilíngue gerado (título, descrição, coleção, tópicos, domínios, rótulos de badges, links e palavras-chave fornecidas), sem distinção de maiúsculas/minúsculas ou acentos; todas as palavras da consulta e ambos os filtros devem corresponder. Limpeza, contagem e estado vazio são fornecidos; nenhum projeto é criado ou publicado por este componente. Rótulos compartilhados e pluralização da contagem vêm de `config/translations.json`; consumidores fornecem referências `message(key)` para o conteúdo dos projetos. Os metadados de busca são gerados por `tools/presentation.py` a partir dos mesmos dicionários compartilhados/locais. Uma mudança de idioma traduz a contagem e a interface sem alterar os projetos correspondentes, refazer a seleção ou limpar a consulta.
- `selected_projects(projects, section_motion=false, title=none, description=none, heading_id=none)` aceita `title`, `subtitle` (opcional), `description`, `badges`, `href`, `frames` (possivelmente vazio) e `metrics` (possivelmente vazio, `{value,label}`). Forneça somente projetos destinados ao carrossel de destaque pelo plano do site; a coleção por si só não determina o destaque. O cenário de teste inclui dois slides sintéticos para exercitar a navegação. São suportados rolagem/snap horizontal nativos, setas/Home/End do teclado e arraste do mouse. Previous/next usam a macro canônica de Buttons; um único item desabilita ambos os controles mantendo a contagem e o progresso. Quando um título é fornecido, permanece no fluxo normal; a navegação independente do projeto precede a trilha com ou sem título. View Project usa a ação de link radial canônica. O carrossel de evidências avança usando `--ui-duration-evidence-cycle` (4500ms), possui indicadores manuais e pausa centralizados abaixo da mídia, seguidos de legenda e métricas do projeto, suspende fora da tela, quando oculto, em hover, foco, inatividade ou movimento reduzido, e aceita frames de gráficos compactos preparados ou frames de imagem fornecidos `{src,alt,caption}` com variantes opcionais `light`/`dark` e `en_src`/`pt_br_src` (consulte [variantes de recursos](presentation.pt-BR.md)). O serviço de recursos aplica as variantes de imagem; o controlador de evidências é responsável somente pelo frame e estado de reprodução. Contagens, métricas e figuras são fornecidas pelo consumidor e não são geradas a partir de dados de teste. O componente não impõe uma altura fixa de área visível; a Landing usa uma altura mínima de área visível utilizável e permite transbordamento natural do conteúdo. O texto se estende até a coluna de evidências e a ação do projeto ocupa sua borda inferior. A animação de entrada reutiliza `ui-motion-enter`; os tempos contextuais seguem o contrato compartilhado de movimento. Verifique separadamente a composição no consumidor e a disponibilização pública.
- `marquee(email, href, section_motion=false)` renderiza o convite monocromático Solid × Outline usando a fonte canônica de título e uma âncora de contato, além de um botão de reprodução nativo. As faixas se movem em sentidos opostos a 66px/s e a 65% desse ritmo (base de 42px/s abaixo de 640px). O mesmo loop de frames amostra a velocidade de rolagem, adiciona no máximo 55% à velocidade base e suaviza a aceleração e a desaceleração em hover do ponteiro até 35% da velocidade base com o token compartilhado de transição gradual. Somente o foco por teclado interrompe o movimento; hover do ponteiro não. A pausa explícita interrompe imediatamente; documentos fora da tela e ocultos suspendem a animação. A lente decorativa copia os deslocamentos exatos e utiliza tinta invertida, preenchendo o e-mail contornado apenas dentro de sua máscara de referência de 112px; as setas giram passando pela horizontal em direção a baixo. Somente ponteiros de mouse de alta precisão ativam a máscara de cursor outCirc; toque e teclado mantêm o link nativo, e movimento reduzido usa um convite estático. `UI.i18n` atualiza o texto original e os rótulos acessíveis antes de uma reconstrução decorativa sincronizada, sem controlador separado de tradução ou animação. Use o e-mail canônico da configuração de marca. O espaçamento responsivo das faixas (56–144px por extremidade, limitado pela altura e largura da viewport) oferece respiro vertical generoso, e um único espaçamento horizontal responsivo separa textos e setas em diferentes larguras de tela. A marquee não possui bordas externas próprias; as divisórias pertencem à composição da página.

Superfícies de cards, grades de catálogo e métricas de Selected Projects reutilizam [primitivas analíticas](analytical.pt-BR.md). Interações de hover e carrossel permanecem contextuais a este componente. A tipografia de título, subtítulo, descrição e categoria do projeto usa [primitivas editoriais](editorial.pt-BR.md). A introdução do relatório consome o mesmo renderizador de badges. O [serviço de contato](contact.pt-BR.md) é responsável pelo transporte do formulário, desabilitado na configuração vigente; as [seções de relatório](report_sections.pt-BR.md) fornecem o Artifact Explorer e os [expansíveis compartilhados](disclosure.pt-BR.md) são responsáveis pelos controles reutilizáveis de busca; a [estrutura](shell.pt-BR.md) está disponível. Abas de relatório ou slider de referências não são exigidos pelo contrato de layout atual.

<p align="right"><sub><a href="#readme-top">↑ Voltar ao topo</a></sub></p>

---

<a id="verification"></a>

### Verificação

Execute `python3 tests/test_interactive.py` com Jinja2, Playwright e Chromium (sobrescreva o caminho do navegador por `UI_TEST_BROWSER`). Os testes compõem as macros e CSS/JS compartilhados reais da biblioteca atual; figuras sintéticas isolam o comportamento; o carregamento das fontes canônicas é exigido pelo cenário de teste compartilhado. A suíte verifica ambos os temas, filtros combinados e redefinição, deslocamento de texto/seta do link primário, previous/next e evidências manuais, sincronização da lente monocromática, pausa/retomada, mobile/movimento reduzido e alternativa estática. Não certifica dados reais dos projetos, composição responsiva da página, cobertura completa de traduções dos consumidores ou publicação no Pages.

Um carrossel de um único slide não possui contêiner de rolagem aninhado ou snap. O catálogo pode optar pela busca persistente em um breakpoint responsivo; a ação de limpeza mantém o campo aberto.

Estilos exclusivos de hover usam o marcador de capacidade do dispositivo primário de entrada fornecido por navigation; focus-visible e estados selecionados explícitos permanecem independentes.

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
