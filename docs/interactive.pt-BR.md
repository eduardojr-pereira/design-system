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

- Badges gráficos de licença são renderizados pela [biblioteca de badges](badges.pt-BR.md) compartilhada.
- `project_card(project, section_motion=false, order=0, editorial=false)` aceita `title`, `subtitle`, `description` original e `search_title` opcional para indexação, `collection`, `collection_label`, `areas`, `topics`, `domains`, `badges`, `search` opcional e `links`. Apenas o link primário do relatório é renderizado; metadados originais e Areas permanecem pesquisáveis. O subtítulo usa a descrição como fallback para consumidores anteriores. A variante opcional `editorial`, usada pelo catálogo da Landing, omite badges renderizados (rótulos continuam indexados), mantém tamanho e círculo canônicos do eyebrow com texto em maiúsculas e sem itálico, e alinha o link primário à direita. A variante padrão e o carrossel de destaques exibem tecnologias como texto.
- `catalog(id, projects, areas, collections, section_motion=false, editorial=false)` envolve os cards na grade compartilhada (uma coluna abaixo de 48rem, duas a partir de 48rem e três a partir de 64rem). A regra de 650px ajusta os controles separadamente. `areas` e `collections` contêm entradas `{value,label}`; as coleções são fornecidas pelo Registry. Collection usa seleção única; Areas usa o filtro canônico de seleção múltipla de Navigation, permanece aberto durante a seleção e disponibiliza chips localizados removíveis. Uma seleção vazia de áreas corresponde a todas as áreas; áreas selecionadas se combinam com OR. Search utiliza o expansível editorial compartilhado Search-to-X e a primitiva de campo; realiza correspondência com um índice bilíngue gerado (título, descrição, coleção, tópicos, domínios, rótulos de badges, links e palavras-chave fornecidas), sem distinção de maiúsculas/minúsculas ou acentos; todas as palavras da consulta e ambos os filtros devem corresponder. Limpeza, contagem e estado vazio são fornecidos; nenhum projeto é criado ou publicado por este componente. Rótulos compartilhados e pluralização da contagem vêm de `config/translations.json`; consumidores fornecem referências `message(key)` para o conteúdo dos projetos. Os metadados de busca são gerados por `tools/presentation.py` a partir dos mesmos dicionários compartilhados/locais. Uma mudança de idioma traduz a contagem e a interface sem alterar os projetos correspondentes, refazer a seleção ou limpar a consulta.
- `selected_projects(projects, section_motion=false, title=none, description=none, heading_id=none)` aceita `title`, `subtitle` (opcional), `description`, `badges`, `href`, `frames` (possivelmente vazio) e `metrics` (possivelmente vazio, `{value,label}`). Forneça somente projetos destinados ao carrossel de destaque pelo plano do site; a coleção por si só não determina o destaque. O cenário de teste inclui dois slides sintéticos para exercitar a navegação. São suportados rolagem/snap horizontal nativos, setas/Home/End do teclado e arraste do mouse. Previous/next usam a macro canônica de Buttons; um único item desabilita ambos os controles mantendo a contagem e o progresso. Quando um título é fornecido, permanece no fluxo normal; a navegação independente do projeto precede a trilha com ou sem título. View Project usa a ação de link radial canônica. O carrossel de evidências avança usando `--ui-duration-evidence-cycle` (4500ms), possui indicadores manuais e pausa centralizados abaixo da mídia, seguidos das métricas do projeto, suspende fora da tela, quando oculto, em hover, foco, inatividade ou movimento reduzido, e aceita frames de gráficos compactos preparados ou frames de imagem fornecidos `{src,alt,caption}`. Somente as legendas dos gráficos ocupam a margem superior. As legendas das imagens permanecem no fluxo normal abaixo dos controles. As origens das imagens estáticas permanecem fixas; o controlador de evidências é responsável somente pelo frame e estado de reprodução. Contagens, métricas e figuras são fornecidas pelo consumidor e não são geradas a partir de dados de teste. O componente não impõe uma altura fixa de área visível; a Landing usa uma altura mínima de área visível utilizável e permite transbordamento natural do conteúdo. O texto se estende até a coluna de evidências e a ação do projeto ocupa sua borda inferior. A animação de entrada reutiliza `ui-motion-enter`; os tempos contextuais seguem o contrato compartilhado de movimento. Verifique separadamente a composição no consumidor e a disponibilização pública.
- `marquee(email, href, section_motion=false, ring_label=none)` renderiza uma faixa única em ardósia, tipografia marfim, asteriscos cobre e âncora nativa de contato com controle de reprodução. O loop canônico preserva velocidades, rampa de rolagem, desaceleração no hover, foco por teclado, pausa e suspensão fora da tela. O anel transparente reutiliza geometria e animação orbital; o mouse de alta precisão movimenta o indicador sem ocultar o cursor nativo. Movimento reduzido e ausência de JavaScript preservam o link. O e-mail continua acessível no rodapé; o argumento anterior permanece por compatibilidade.

Superfícies de cards, grades de catálogo e métricas de Selected Projects reutilizam [primitivas analíticas](analytical.pt-BR.md). Interações de hover e carrossel permanecem contextuais a este componente. A tipografia de título, subtítulo, descrição e categoria do projeto usa [primitivas editoriais](editorial.pt-BR.md). A introdução do relatório usa badges gráficos apenas para licenças. O [serviço de contato](contact.pt-BR.md) é responsável pelo transporte do formulário, desabilitado na configuração vigente; as [seções de relatório](report_sections.pt-BR.md) documentam os downloads contextuais e os [expansíveis compartilhados](disclosure.pt-BR.md) são responsáveis pelos controles reutilizáveis de busca; a [estrutura](shell.pt-BR.md) está disponível. Abas de relatório ou slider de referências não são exigidos pelo contrato de layout atual.

<p align="right"><sub><a href="#readme-top">↑ Voltar ao topo</a></sub></p>

---

<a id="verification"></a>

### Verificação

Execute `python3 tests/test_interactive.py` com Jinja2, Playwright e Chromium (sobrescreva o caminho do navegador por `UI_TEST_BROWSER`). Os testes compõem as macros e CSS/JS compartilhados reais da biblioteca atual; figuras sintéticas isolam o comportamento; o carregamento das fontes canônicas é exigido pelo cenário de teste compartilhado. A suíte verifica ambos os temas, filtros combinados e redefinição, deslocamento de texto/seta do link primário, previous/next e evidências manuais, faixa única em ardósia e cursor transparente, pausa/retomada, mobile/movimento reduzido e alternativa estática. Não certifica dados reais dos projetos, composição responsiva da página, cobertura completa de traduções dos consumidores ou publicação no Pages.

Um carrossel de um único slide não possui contêiner de rolagem aninhado ou snap. O catálogo pode optar pela busca persistente em um breakpoint responsivo; a ação de limpeza mantém o campo aberto.

Estilos exclusivos de hover usam o marcador de capacidade do dispositivo primário de entrada fornecido por navigation; focus-visible e estados selecionados explícitos permanecem independentes.

<p align="right"><sub><a href="#readme-top">↑ Voltar ao topo</a></sub></p>

---

<a id="contact"></a>

<!-- EP-FOOTER:START -->
### Contato

<div align="center">

<a href="https://eduardojr-pereira.github.io/data-science-portfolio/"><img src="https://raw.githubusercontent.com/eduardojr-pereira/design-system/main/assets/logos/logo_initials.png" alt="EP logo" height="90"></a>

Vamos nos conectar e trocar ideias e oportunidades.

<a href="mailto:eduardojr.pereira@gmail.com"><img src="https://raw.githubusercontent.com/eduardojr-pereira/design-system/main/assets/icons/gmail_icon.svg" alt="Email" height="27"></a>&nbsp;&nbsp;
<a href="https://www.linkedin.com/in/eduardo-jr-pereira/"><img src="https://raw.githubusercontent.com/eduardojr-pereira/design-system/main/assets/icons/linkedin_icon.svg" alt="LinkedIn" height="27"></a>&nbsp;&nbsp;
<a href="https://github.com/eduardojr-pereira"><img src="https://raw.githubusercontent.com/eduardojr-pereira/design-system/main/assets/icons/github_icon.svg" alt="GitHub" height="27"></a>&nbsp;&nbsp;
<a href="https://discord.com/users/533043855122235393"><img src="https://raw.githubusercontent.com/eduardojr-pereira/design-system/main/assets/icons/discord_icon.svg" alt="Discord" height="27"></a>

</div>

<!-- EP-FOOTER:END -->
