<a id="readme-top"></a>

<a id="english"></a>

<div align="center">

# Canonical editorial layout

<p align="center"><a href="../README.md#technical-documentation">← Technical Documentation</a> | <a href="#portugues">Ler em português</a></p>

*Responsive editorial containers, grids and typography resources.*

</div>

<div align="center">

[Overview](#overview) · [Composition](#composition) · [Consumer integration](#consumer-integration) · [Typography resources](#typography-resources)

</div>

---

<a id="overview"></a>

### Overview

`styles/foundations.css` owns typography, semantic colours and
spacing tokens. `styles/layout.css` owns all responsive layout
tokens, editorial containers, grid and equal-column span variants. Page-specific styles compose these primitives.

---

<a id="composition"></a>

### Composition

Section → Container → Grid → Components.

- Full bleed: unrestricted width.
- Wide: up to 120rem of usable content with responsive gutters.
- Reading: up to 70ch, aligned with the surrounding composition.
- Editorial grid: 4 columns on mobile, 8 on tablet, 12 on notebook
  and desktop. Grid gaps follow the canonical spacing tokens.

Consumers select spans using `--ui-span-tablet` and
`--ui-span-desktop` on direct grid children. Each direct grid
child starts with full-width spans so nested grids do not inherit
outer composition spans. The applicable variant or consumer
composition supplies any narrower span.

Sections retain ownership of vertical rhythm, backgrounds and
content-dependent height. No fixed viewport height is imposed by
the shared layout primitives.

The initial responsive thresholds are 48rem, 64rem and 90rem.
The 80rem interpolation boundary adjusts margins only.
Verify responsive composition in each consumer and validate public delivery separately.

No page-specific styles or independent theme tokens belong here.

---

<a id="consumer-integration"></a>

### Consumer integration

Landing editorial sections and report
sections consume the Wide container. Immersive Landing compositions use contextual consumer layout rather than imposing viewport geometry on shared primitives.

Analytical grids and the All Projects catalogue use the same
`ui-editorial-grid` engine and `ui-grid--two` / `ui-grid--three`
span variants. Analytical evidence composition remains in
`styles/analytical.css`. Reading containers
limit prose width without restricting charts and tables.

Nested Wide containers do not introduce a second page gutter.

---

<a id="typography-resources"></a>

### Typography resources

Inter Regular and Inter Italic use matching variable-font
resources from Inter version 4.001. The italic variant is
distributed under the existing Inter OFL notice.

Source: https://github.com/google/fonts/tree/e1d6480102fed30739fead0faee463101f892c8f/ofl/inter

Italic Git blob: c177578428248f08eedcc60e292acc6f414c2167

The canonical Inter family selects the genuine italic face
through font-style: italic. Consumers must not register
independent font families or duplicate font resources.

---

<a id="readme-top-pt-br"></a>

<a id="portugues"></a>

<div align="center">

# Layout editorial canônico

<p align="center"><a href="../README.pt-BR.md#technical-documentation">← Documentação Técnica</a> | <a href="#english">Read in English</a></p>

*Contêineres editoriais responsivos, grids e recursos tipográficos.*

</div>

<div align="center">

[Visão Geral](#overview-pt-br) · [Composição](#composition-pt-br) · [Integração dos consumidores](#consumer-integration-pt-br) · [Recursos tipográficos](#typography-resources-pt-br)

</div>

---

<a id="overview-pt-br"></a>

### Visão Geral

`styles/foundations.css` é responsável pela tipografia, pelas cores semânticas e pelos tokens de espaçamento. `styles/layout.css` é responsável por todos os tokens de layout responsivo, contêineres editoriais, grid e variantes de extensão em colunas iguais. Os estilos específicos de cada página compõem essas primitivas.

---

<a id="composition-pt-br"></a>

### Composição

Seção → Contêiner → Grid → Componentes.

- Full bleed: largura irrestrita.
- Wide: até 120rem de conteúdo útil, com margens laterais responsivas.
- Reading: até 70ch, alinhado à composição ao redor.
- Grid editorial: 4 colunas em dispositivos móveis, 8 em tablets, 12 em notebooks e desktops. Os espaços entre colunas seguem os tokens canônicos de espaçamento.

Os consumidores selecionam extensões utilizando `--ui-span-tablet` e `--ui-span-desktop` nos filhos diretos do grid. Cada filho direto começa com extensão de largura total, para que grids aninhados não herdem extensões da composição externa. A variante aplicável ou a composição do consumidor define extensões mais estreitas.

As seções permanecem responsáveis pelo ritmo vertical, fundos e altura dependente do conteúdo. As primitivas compartilhadas de layout não impõem altura fixa da viewport.

Os limiares responsivos iniciais são 48rem, 64rem e 90rem. O limite de interpolação de 80rem ajusta apenas as margens. Verifique a composição responsiva em cada consumidor e valide separadamente a disponibilização pública.

Estilos específicos de páginas e tokens independentes de tema não pertencem a este módulo.

---

<a id="consumer-integration-pt-br"></a>

### Integração dos consumidores

As seções editoriais da Landing e as seções de relatórios utilizam o contêiner Wide. As composições imersivas da Landing utilizam o layout contextual do consumidor, em vez de impor a geometria da viewport às primitivas compartilhadas.

Os grids analíticos e o catálogo All Projects utilizam o mesmo mecanismo `ui-editorial-grid` e as variantes de extensão `ui-grid--two` / `ui-grid--three`. A composição das evidências analíticas permanece em `styles/analytical.css`. Os contêineres Reading limitam a largura do texto sem restringir gráficos e tabelas.

Contêineres Wide aninhados não introduzem uma segunda margem lateral de página.

---

<a id="typography-resources-pt-br"></a>

### Recursos tipográficos

Inter Regular e Inter Italic utilizam recursos de fontes variáveis correspondentes da versão 4.001 de Inter. A variante itálica é distribuída sob o aviso OFL existente de Inter.

Fonte: https://github.com/google/fonts/tree/e1d6480102fed30739fead0faee463101f892c8f/ofl/inter

Blob Git da variante itálica: c177578428248f08eedcc60e292acc6f414c2167

A família canônica Inter seleciona a face itálica genuína por meio de font-style: italic. Os consumidores não devem registrar famílias de fontes independentes nem duplicar recursos tipográficos.
