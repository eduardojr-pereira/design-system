<a id="readme-top"></a>

<a id="english"></a>

<div align="center">

# Canonical editorial layout

<p align="center"><a href="../README.md#technical-documentation">← Technical Documentation</a> | <a href="#portugues">Ler em português</a></p>

*Responsive editorial layouts, grids and typography.*

</div>

---

<a id="overview"></a>

<a id="composition"></a>

### Composition

`styles/foundations.css` owns typography, semantic colours and
spacing tokens. `styles/layout.css` owns all responsive layout
tokens, editorial containers, grid and equal-column span variants. Page-specific styles compose these primitives.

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

Primary sections use the shared 4rem block padding (in both directions); component-internal spacing remains independent. Sections retain ownership of backgrounds and
content-dependent height. No fixed viewport height is imposed by
the shared layout primitives.

The initial responsive thresholds are 48rem, 64rem and 90rem.
The 80rem interpolation boundary adjusts margins only.
Verify responsive composition in each consumer and validate public delivery separately.

No page-specific styles or independent theme tokens belong here.

The shared Foundations stylesheet owns the semantic `hidden` guard. It prevents author display rules from exposing ordinary hidden elements and deliberately excludes `hidden="until-found"`. Use `ui-visually-hidden` for nonvisual accessible text such as a search label, live result count or table caption; it retains the native semantics and must not replace the hidden attribute. Component-specific caption padding remains local.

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

The Web font inventory is flat in `assets/fonts/`. Foundations owns the five local faces and the four semantic family tokens.

| Token | File(s) | Native weight/style | Role |
| --- | --- | --- | --- |
| `--ui-font-heading` | Manrope.ttf | 200–800, normal | Headings |
| `--ui-font-body` | Inter.ttf, Inter-Italic.ttf | 100–900, normal and italic | Interface and body |
| `--ui-font-editorial` | SourceSerif4.ttf | 200–900, normal | Editorial accents |
| `--ui-font-mono` | IBMPlexMono-Regular.ttf | 400, normal | Code and technical metadata |

Source Serif 4 is the unmodified variable Roman face (optical-size axis 8–60); IBM Plex Mono is the unmodified static Regular face. These resources follow the editorial identity of the approved academic guides A00-01 and A00-02 without creating a dependency on the independent PDF Builder. Their original notices are in [LICENSE.md](../LICENSE.md#sil-ofl-1-1).

The compact control scale is `--ui-text-control-compact` (.8125rem). The fluid summary scale is `--ui-text-summary` (from `--ui-text-sm` to `--ui-text-base`, with 1.1vw interpolation). Both respond to the root font size; they leave the existing typography tokens unchanged. Use `--ui-line-body` for continuous copy and `--ui-line-small` for compact summaries.

The Web builder copies CSS-referenced assets once; the browser requests font faces as used. New tokens are available for incremental component adoption without changing existing heading or body defaults. Do not assume unavailable native weights or italic variants; STIX Two Math remains outside the Web inventory.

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

*Layouts editoriais responsivos, grids e tipografia.*

</div>

---

<a id="overview-pt-br"></a>

<a id="composition-pt-br"></a>

### Composição

`styles/foundations.css` é responsável pela tipografia, pelas cores semânticas e pelos tokens de espaçamento. `styles/layout.css` é responsável por todos os tokens de layout responsivo, contêineres editoriais, grid e variantes de extensão em colunas iguais. Os estilos específicos de cada página compõem essas primitivas.

Seção → Contêiner → Grid → Componentes.

- Full bleed: largura irrestrita.
- Wide: até 120rem de conteúdo útil, com margens laterais responsivas.
- Reading: até 70ch, alinhado à composição ao redor.
- Grade editorial: 4 colunas em dispositivos móveis, 8 em tablets, 12 em notebooks e desktops. Os espaços entre colunas seguem os tokens canônicos de espaçamento.

Defina a extensão de colunas usando `--ui-span-tablet` e `--ui-span-desktop` nos filhos diretos do grid. Cada filho direto ocupa inicialmente toda a largura, para que grids aninhados não herdem extensões da composição externa. A variante aplicável ou a composição do consumidor define extensões mais estreitas.

As seções principais usam o padding de bloco compartilhado de 4rem em cada extremidade; o espaçamento interno dos componentes permanece independente. As seções permanecem responsáveis por fundos e altura dependente do conteúdo. As primitivas de layout não impõem altura fixa à área visível.

Os limiares responsivos iniciais são 48rem, 64rem e 90rem. O limite de interpolação de 80rem ajusta apenas as margens. Verifique a composição responsiva em cada consumidor e valide separadamente a disponibilização pública.

Estilos específicos de páginas e tokens independentes de tema não pertencem a este módulo.

A folha compartilhada Foundations é responsável pela proteção semântica de `hidden`. Ela impede que regras de exibição revelem elementos ocultos comuns e exclui deliberadamente `hidden="until-found"`. Use `ui-visually-hidden` para texto não visual acessível, como rótulo de busca, contagem anunciada ou legenda de tabela; a classe preserva a semântica nativa e não substitui o atributo hidden. O padding específico da legenda permanece local.

---

<a id="consumer-integration-pt-br"></a>

### Integração dos consumidores

As seções editoriais da Landing e as seções de relatórios utilizam o contêiner Wide. As composições imersivas da Landing utilizam o layout contextual do consumidor, em vez de impor a geometria da viewport às primitivas compartilhadas.

Os grids analíticos e o catálogo All Projects utilizam o mesmo mecanismo `ui-editorial-grid` e as variantes de extensão `ui-grid--two` / `ui-grid--three`. A composição das evidências analíticas permanece em `styles/analytical.css`. Os contêineres Reading limitam a largura do texto sem restringir gráficos e tabelas.

Contêineres Wide aninhados não acrescentam outra margem lateral à página.

---

<a id="typography-resources-pt-br"></a>

### Recursos tipográficos

O inventário Web é plano em `assets/fonts/`. Foundations é responsável pelas cinco faces locais e pelos quatro tokens semânticos de família.

| Token | Arquivo(s) | Peso/estilo nativo | Função |
| --- | --- | --- | --- |
| `--ui-font-heading` | Manrope.ttf | 200–800, normal | Títulos |
| `--ui-font-body` | Inter.ttf, Inter-Italic.ttf | 100–900, normal e itálico | Interface e corpo textual |
| `--ui-font-editorial` | SourceSerif4.ttf | 200–900, normal | Destaques editoriais |
| `--ui-font-mono` | IBMPlexMono-Regular.ttf | 400, normal | Código e metadados técnicos |

Source Serif 4 utiliza a face romana variável inalterada (eixo de tamanho óptico 8–60); IBM Plex Mono utiliza a face Regular estática inalterada. Esses recursos seguem a identidade editorial dos guias acadêmicos homologados A00-01 e A00-02 sem criar dependência do PDF Builder independente. Os avisos originais constam em [LICENSE.md](../LICENSE.md#sil-ofl-1-1-pt-br).

A escala de controles compactos é `--ui-text-control-compact` (.8125rem). A escala fluida de resumos é `--ui-text-summary` (de `--ui-text-sm` a `--ui-text-base`, com interpolação de 1.1vw). Ambas acompanham o tamanho de fonte raiz e preservam os tokens tipográficos existentes. Use `--ui-line-body` para texto contínuo e `--ui-line-small` para resumos compactos.

O builder Web copia uma única vez os recursos referenciados pelo CSS; o navegador solicita as faces conforme o uso. Os novos tokens ficam disponíveis para adoção incremental pelos componentes, sem alterar os padrões existentes de título e corpo. Não pressuponha pesos ou variantes itálicas nativas indisponíveis; STIX Two Math permanece fora do inventário Web.

Inter Regular e Inter Italic utilizam recursos de fontes variáveis correspondentes da versão 4.001 de Inter. A variante itálica é distribuída sob o aviso OFL existente de Inter.

Fonte: https://github.com/google/fonts/tree/e1d6480102fed30739fead0faee463101f892c8f/ofl/inter

Blob Git da variante itálica: c177578428248f08eedcc60e292acc6f414c2167

A família canônica Inter seleciona a face itálica genuína por meio de font-style: italic. Os consumidores não devem registrar famílias de fontes independentes nem duplicar recursos tipográficos.
