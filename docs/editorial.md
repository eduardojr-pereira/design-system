<a id="readme-top"></a>

<a id="english"></a>

<div align="center">

# Editorial components

<p align="center"><a href="../README.md#technical-documentation">← Technical Documentation</a> | <a href="#portugues">Ler em português</a></p>

*Shared editorial hierarchy, typography and project introduction composition.*

</div>

<div align="center">

[Overview](#overview) · [Usage](#usage) · [Verification](#verification) · [Approved editorial hierarchy](#approved-editorial-hierarchy) · [Project introduction composition](#project-introduction-composition)

</div>

---

<a id="overview"></a>

### Overview

`components/web/editorial.html` owns the shared section heading, category eyebrow, project title/subtitle/description and minor heading. `styles/editorial.css` owns their typography and report introduction geometry. `styles/motion.css` owns the section entry timings. All components use the canonical theme tokens and localization bindings. No page-specific theme, translation controller or script is introduced.

---

<a id="usage"></a>

### Usage

```jinja
{% import 'components/web/editorial.html' as e %}
{% import 'components/web/hero_projects.html' as h %}
{{ e.section_heading(message('content.results'), message('content.results_intro'), 'results-heading') }}
{{ h.hero_projects(project, 'overview') }}
```

`section_heading(title, description=none, id=none, level=2, section_motion=false, align='start')` renders one semantic heading (levels 1–6, default and fallback h2), optional italic description and the canonical one-pixel divider. The heading uses Manrope 500, uppercase, tracking -0.05em and line-height 1.05. The optional end alignment applies on notebook and desktop; smaller compositions remain start-aligned. Title-to-description spacing is 8px, description-to-divider 12px and divider-to-content 24px. Existing motion bindings are preserved.

`hero_projects(project, id='project-intro', navigable=true)` expects `category`, `title`, `description` and optionally `subtitle`, `licenses`, `business_context`, `objectives` (list of references), `notebooks` (ordered list of `{href,label}` descriptors), `documentation_href`, `documentation_href_pt`, `technologies`. Text values are `message(key)` references unless invariant. The title is h1; use an ID matching the report navigation and a single intro per page. The license list uses the [shared badge contract](badges.md#english) with actual `href` values; technologies appear as text. The consumer resolves assets and legal/source destinations, supplies project-specific text and omits unavailable links and optional groups. No independent reproducibility section is needed; instructions belong in the linked documentation. Badge inventory and generation follow the badge library; analytical components and References are handled separately. The intro has no tabs, fixed height or separate language handler. Its title, subtitle, descriptive text, category and minor heading styles are shared with the existing Selected Projects, cards and shell where applicable.

For prepared report data, `h.report_hero(report, section, business_context, objectives)` maps the existing report fields into the same Hero contract. Consumers supply localized references for the business context and objectives. Use `e.paragraph(message(key))` for an unstyled localized paragraph; the project retains ownership of the message namespace.

---

<a id="verification"></a>

### Verification

`python tests/test_editorial.py` runs the actual shared templates, resources and fonts through the browser fixture: full/minimal intro, heading geometry, shared typography, links and badges, both themes/locales, narrow/short viewport, motion and no-JS fallback. `python tests/support.py` runs the architecture contract and all component suites. Verify integrated consumer compositions and GitHub Pages delivery separately.

---

<a id="approved-editorial-hierarchy"></a>

### Approved editorial hierarchy

The responsive reference sizes at 360, 768, 1280 and 1920 CSS
pixels are:

| Role | Mobile | Tablet | Notebook | Desktop |
| --- | ---: | ---: | ---: | ---: |
| Section Heading | 36 | 48 | 60 | 80 |
| Project Title | 32 | 42 | 52 | 72 |
| Project Subtitle | 18 | 20 | 22 | 24 |
| Editorial Heading | 24 | 28 | 32 | 40 |
| Analytical Subheading | 20 | 20 | 22 | 24 |

The values interpolate through canonical rem/vw tokens.

Body and project descriptions remain 1rem. Small Text is
.875rem, Caption .75rem and Eyebrow .625rem.

Eyebrows use genuine Inter Italic, warm-grey text, lowercase,
regular weight and one copper dot.

`content_heading()` renders either an Editorial Heading or an
Analytical Subheading without introducing separate template
implementations.

The existing minor heading remains available for established
navigation, footer and utility roles.

At widths of at least 851px and heights up to 780px, `--ui-section-title-scale` scales Landing and report section headings to 95% of their respective sizes without changing section spacing.

Landing sections consume the canonical heading sizes instead of
local viewport-height typography overrides. Project cards consume
the canonical project description while retaining their compact
card-title composition.

Fixture tests do not substitute for consumer acceptance or public delivery checks.

---

<a id="project-introduction-composition"></a>

### Project introduction composition

Selected Projects and report introductions share the
`ui-project-flow` spacing rules. The title follows the
category or existing index at 12px; the subtitle follows
the title at 8px. Editorial content groups are separated
by 24px, and links following badge groups use 32px.

Optional elements do not reserve empty space. The report
retains its contextual details and license badges.

Graphical and methodological badge groups share the
canonical 8px gap without modifying badge artwork.

`resolve_editorial()` in `tools/catalog.py` resolves the localized title and optional subtitle from project-owned translation references and derives the full name in memory. Landing and report preparation consume the validated metadata.

The diagonal link component supports localized destination
bindings through `href_pt`. External Notebook and Documentation
links reuse this component without introducing a new arrow
implementation or language controller.

Report content remains responsible for supplying project
metadata and analytical context. No builder branch is
specific to Bike Sharing.

The optional `section_heading` caller slot places an accessory alongside its title and description within the same canonical divider; narrower screens stack the accessory below. A contextual heading size can be supplied through `--ui-section-heading-size` without duplicating typography.

---

<a id="readme-top-pt-br"></a>

<a id="portugues"></a>

<div align="center">

# Componentes editoriais

<p align="center"><a href="../README.pt-BR.md#technical-documentation">← Documentação Técnica</a> | <a href="#english">Read in English</a></p>

*Hierarquia editorial compartilhada, tipografia e composição da introdução de projetos.*

</div>

<div align="center">

[Visão Geral](#overview-pt-br) · [Uso](#usage-pt-br) · [Verificação](#verification-pt-br) · [Hierarquia editorial aprovada](#approved-editorial-hierarchy-pt-br) · [Composição da introdução de projetos](#project-introduction-composition-pt-br)

</div>

---

<a id="overview-pt-br"></a>

### Visão Geral

`components/web/editorial.html` é responsável pelo título de seção compartilhado, eyebrow de categoria, título/subtítulo/descrição de projeto e título secundário. `styles/editorial.css` é responsável pela tipografia e geometria da introdução do relatório. `styles/motion.css` é responsável pelos tempos de entrada das seções. Todos os componentes usam os tokens canônicos de tema e vinculações de localização. Não se introduz tema, controlador de tradução ou script específico de página.

---

<a id="usage-pt-br"></a>

### Uso

```jinja
{% import 'components/web/editorial.html' as e %}
{% import 'components/web/hero_projects.html' as h %}
{{ e.section_heading(message('content.results'), message('content.results_intro'), 'results-heading') }}
{{ h.hero_projects(project, 'overview') }}
```

`section_heading(title, description=none, id=none, level=2, section_motion=false, align='start')` renderiza um título semântico (níveis 1–6, h2 como padrão e alternativa), descrição opcional em itálico e a divisória canônica de um pixel. O título usa Manrope 500, caixa alta, tracking -0.05em e line-height 1.05. O alinhamento opcional ao final se aplica a notebook e desktop; composições menores permanecem alinhadas ao início. O espaçamento título-descrição é de 8px, descrição-divisória de 12px e divisória-conteúdo de 24px. As vinculações de movimento existentes são preservadas.

`hero_projects(project, id='project-intro', navigable=true)` espera `category`, `title`, `description` e opcionalmente `subtitle`, `licenses`, `business_context`, `objectives` (lista de referências), `notebooks` (lista ordenada de descritores `{href,label}`), `documentation_href`, `documentation_href_pt`, `technologies`. Os valores textuais são referências `message(key)` a menos que sejam invariantes. O título é h1; use um ID correspondente à navegação do relatório e uma única introdução por página. A lista de licenças usa o [contrato compartilhado de badges](badges.md#portugues) com valores `href` reais; as tecnologias aparecem como texto. O consumidor resolve recursos e destinos legais/de fontes, fornece textos específicos do projeto e omite links indisponíveis e grupos opcionais. Não é necessária uma seção independente de reprodutibilidade; as instruções pertencem à documentação vinculada. Inventário e geração de badges seguem a biblioteca de badges; componentes analíticos e References são tratados separadamente. A introdução não possui abas, altura fixa ou controlador de idioma separado. Seus estilos de título, subtítulo, texto descritivo, categoria e título secundário são compartilhados com Selected Projects, cards e a estrutura existente quando aplicável.

Para dados preparados do relatório, `h.report_hero(report, section, business_context, objectives)` mapeia os campos existentes para o mesmo contrato Hero. Consumidores fornecem referências localizadas para contexto de negócio e objetivos. Use `e.paragraph(message(key))` para um parágrafo localizado sem estilo próprio; o projeto mantém a responsabilidade pelo namespace da mensagem.

---

<a id="verification-pt-br"></a>

### Verificação

`python tests/test_editorial.py` executa os templates, recursos e fontes compartilhados reais no cenário de teste de navegador: introdução completa/mínima, geometria do título, tipografia compartilhada, links e badges, ambos os temas/idiomas, área visível estreita/baixa, movimento e alternativa sem JS. `python tests/support.py` executa o contrato de arquitetura e todas as suítes de componentes. Verifique separadamente as composições integradas dos consumidores e a disponibilização no GitHub Pages.

---

<a id="approved-editorial-hierarchy-pt-br"></a>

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

---

<a id="project-introduction-composition-pt-br"></a>

### Composição da introdução de projetos

Selected Projects e as introduções de relatório compartilham as regras de espaçamento `ui-project-flow`. O título segue a categoria ou índice existente a 12px; o subtítulo segue o título a 8px. Grupos de conteúdo editorial são separados por 24px, e links após grupos de badges usam 32px.

Elementos opcionais não reservam espaço vazio. O relatório mantém seus detalhes contextuais e badges de licença.

Grupos de badges gráficos e metodológicos compartilham o espaçamento canônico de 8px sem modificar as artes dos badges.

`resolve_editorial()` em `tools/catalog.py` resolve o título localizado e o subtítulo opcional a partir das referências de tradução do projeto e deriva o nome completo em memória. A preparação da Landing e dos relatórios consome os metadados validados.

O componente de link diagonal oferece vinculações de destino localizadas por meio de `href_pt`. Links externos de Notebook e Documentation reutilizam esse componente sem introduzir nova implementação de seta ou controlador de idioma.

O conteúdo do relatório permanece responsável por fornecer os metadados do projeto e contexto analítico. Nenhuma ramificação do builder é específica para Bike Sharing.

O slot opcional do chamador de `section_heading` posiciona um acessório ao lado do título e descrição dentro da mesma divisória canônica; telas mais estreitas empilham o acessório abaixo. Uma dimensão contextual de título pode ser fornecida por `--ui-section-heading-size` sem duplicar a tipografia.
