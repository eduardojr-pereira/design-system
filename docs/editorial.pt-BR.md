<a id="readme-top"></a>

<p align="center"><a href="../README.pt-BR.md#technical-documentation">← Documentação Técnica</a> | <a href="./editorial.md">Read in English</a></p>

<div align="center">

# Componentes editoriais

*Hierarquia editorial compartilhada, tipografia e composição da introdução de projetos.*

</div>

<div align="center">

[Visão Geral](#overview) · [Uso](#usage) · [Verificação](#verification) · [Hierarquia editorial aprovada](#approved-editorial-hierarchy)  
[Composição da introdução de projetos](#project-introduction-composition) · [Contato](#contact)

</div>

---

<a id="overview"></a>

### Visão Geral

`components/web/editorial.html` é responsável pelo título de seção compartilhado, eyebrow de categoria, título/subtítulo/descrição de projeto e título secundário. `styles/editorial.css` é responsável pela tipografia e geometria da introdução do relatório. `styles/motion.css` é responsável pelos tempos de entrada das seções. Todos os componentes usam os tokens canônicos de tema e vinculações de localização. Não se introduz tema, controlador de tradução ou script específico de página.

<p align="right"><sub><a href="#readme-top">↑ Voltar ao topo</a></sub></p>

---

<a id="usage"></a>

### Uso

```jinja
{% import 'components/web/editorial.html' as e %}
{% import 'components/web/hero_projects.html' as h %}
{{ e.section_heading(message('content.results'), message('content.results_intro'), 'results-heading') }}
{{ h.hero_projects(project, 'overview') }}
```

`section_heading(title, description=none, id=none, level=2, section_motion=false, align='start')` renderiza um título semântico (níveis 1–6, h2 como padrão e alternativa), descrição opcional em itálico e a divisória canônica de um pixel. O título usa Manrope 500, caixa alta, tracking -0.05em e line-height 1.05. O alinhamento opcional ao final se aplica a notebook e desktop; composições menores permanecem alinhadas ao início. O espaçamento título-descrição é de 8px, descrição-divisória de 12px e divisória-conteúdo de 24px. As vinculações de movimento existentes são preservadas.

`hero_projects(project, id='project-intro', navigable=true)` espera `category`, `title`, `description` e opcionalmente `subtitle`, `licenses`, `business_context`, `objectives` (lista de referências), `notebooks` (lista ordenada de descritores `{href,label}`), `documentation_href`, `documentation_href_pt`, `technologies`. Os valores textuais são referências `message(key)` a menos que sejam invariantes. O título é h1; use um ID correspondente à navegação do relatório e uma única introdução por página. A lista de licenças usa o [contrato compartilhado de badges](badges.pt-BR.md) com valores `href` reais; as tecnologias aparecem como texto. O consumidor resolve recursos e destinos legais/de fontes, fornece textos específicos do projeto e omite links indisponíveis e grupos opcionais. Não é necessária uma seção independente de reprodutibilidade; as instruções pertencem à documentação vinculada. Inventário e geração de badges seguem a biblioteca de badges; componentes analíticos e References são tratados separadamente. A introdução não possui abas, altura fixa ou controlador de idioma separado. Seus estilos de título, subtítulo, texto descritivo, categoria e título secundário são compartilhados com Selected Projects, cards e a estrutura existente quando aplicável.

Para dados preparados do relatório, `h.report_hero(report, section, business_context, objectives)` mapeia os campos existentes para o mesmo contrato Hero. Consumidores fornecem referências localizadas para contexto de negócio e objetivos. Use `e.paragraph(message(key))` para um parágrafo localizado sem estilo próprio; o projeto mantém a responsabilidade pelo namespace da mensagem.

<p align="right"><sub><a href="#readme-top">↑ Voltar ao topo</a></sub></p>

---

<a id="verification"></a>

### Verificação

`python tests/test_editorial.py` executa os templates, recursos e fontes compartilhados reais no cenário de teste de navegador: introdução completa/mínima, geometria do título, tipografia compartilhada, links e badges, ambos os temas/idiomas, área visível estreita/baixa, movimento e alternativa sem JS. `python tests/support.py` executa o contrato de arquitetura e todas as suítes de componentes. Verifique separadamente as composições integradas dos consumidores e a disponibilização no GitHub Pages.

<p align="right"><sub><a href="#readme-top">↑ Voltar ao topo</a></sub></p>

---

<a id="approved-editorial-hierarchy"></a>

### Hierarquia editorial aprovada

As dimensões responsivas de referência em 360, 768, 1280 e 1920 pixels CSS são:

| Papel | Mobile | Tablet | Notebook | Desktop |
| --- | ---: | ---: | ---: | ---: |
| Section Heading | 36 | 48 | 60 | 80 |
| Project Title | 32 | 42 | 52 | 72 |
| Project Subtitle | 18 | 20 | 22 | 24 |
| Editorial Heading | 24 | 28 | 32 | 40 |
| Analytical Subheading | 20 | 20 | 22 | 24 |

Os valores interpolam por meio dos tokens canônicos rem/vw.

O corpo e as descrições de projeto permanecem em 1rem. Small Text é .875rem, Caption .75rem e Eyebrow .625rem.

Os eyebrows usam Inter Italic genuíno, texto cinza quente, minúsculas, peso regular e um ponto cobre.

`content_heading()` renderiza um Editorial Heading ou um Analytical Subheading sem introduzir implementações de templates separadas.

O título secundário existente permanece disponível para os papéis estabelecidos de navegação, rodapé e utilitários.

Com largura de pelo menos 851px e altura de até 780px, `--ui-section-title-scale` reduz os títulos de seção da Landing e dos relatórios a 95% dos respectivos tamanhos sem alterar o espaçamento das seções.

As seções da Landing consomem as dimensões canônicas dos títulos em vez de sobrescritas tipográficas locais baseadas na altura da área visível. Os cards de projeto consomem a descrição canônica de projeto enquanto mantêm sua composição compacta de título de card.

Testes em cenários isolados não substituem o aceite do consumidor ou verificações de disponibilização pública.

<p align="right"><sub><a href="#readme-top">↑ Voltar ao topo</a></sub></p>

---

<a id="project-introduction-composition"></a>

### Composição da introdução de projetos

Selected Projects e as introduções de relatório compartilham as regras de espaçamento `ui-project-flow`. O título segue a categoria ou índice existente a 12px; o subtítulo segue o título a 8px. Grupos de conteúdo editorial são separados por 24px, e links após grupos de badges usam 32px.

Elementos opcionais não reservam espaço vazio. O relatório mantém seus detalhes contextuais e badges de licença.

Grupos de badges gráficos e metodológicos compartilham o espaçamento canônico de 8px sem modificar as artes dos badges.

`resolve_editorial()` em `tools/catalog.py` resolve o título localizado e o subtítulo opcional a partir das referências de tradução do projeto e deriva o nome completo em memória. A preparação da Landing e dos relatórios consome os metadados validados.

O componente de link diagonal oferece vinculações de destino localizadas por meio de `href_pt`. Links externos de Notebook e Documentation reutilizam esse componente sem introduzir nova implementação de seta ou controlador de idioma.

O conteúdo do relatório permanece responsável por fornecer os metadados do projeto e contexto analítico. Nenhuma ramificação do builder é específica para Bike Sharing.

O slot opcional do chamador de `section_heading` posiciona um acessório ao lado do título e descrição dentro da mesma divisória canônica; telas mais estreitas empilham o acessório abaixo. Uma dimensão contextual de título pode ser fornecida por `--ui-section-heading-size` sem duplicar a tipografia.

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
