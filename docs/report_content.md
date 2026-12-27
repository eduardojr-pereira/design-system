<a id="readme-top"></a>

<a id="english"></a>

<div align="center">

# Generic report consumer contract (schema v4)

<p align="center"><a href="../README.md#technical-documentation">← Technical Documentation</a> | <a href="#portugues">Ler em português</a></p>

*Project-owned report content, metadata and authorized evidence resources.*

</div>

<div align="center">

[Ownership](#ownership) · [Metadata and site plan](#metadata-and-site-plan) · [Trusted content slot](#trusted-content-slot) · [Authorized files and charts](#authorized-files-and-charts) · [Acceptance](#acceptance) · [Selected-project evidence contract](#selected-project-evidence-contract)

</div>

---

<a id="ownership"></a>

### Ownership

`project.json` owns metadata, ordered section IDs/labels/titles/descriptions and explicit resource declarations. `translations.json` owns the project-only locale dictionaries. `content/project_content.html` owns the composition of the report body using trusted Jinja and existing EP components. Project-specific Python may prepare evidence or JSON figure specifications before a build; the builder never imports or executes it. Project-specific browser code may implement an application in the declared content slot; it must use the canonical `UI.i18n` and `UI.theme` services and events, not redefine preference storage, navigation, component behavior or shared styles. Source analysis, datasets, notebooks and Python code remain outside the published artifact.

`tools/catalog.py` validates the project metadata and section structure. `tools/report_content.py` prepares one project context, validates its declared files, composes the trusted macro and checks rendered section order and chart identity. `tools/project_evidence.py` loads native chart pairs and declared evidence. `tools/routing.py` supplies source links and local route validation; `tools/resources.py` selects shared runtime files; `tools/builder.py` orchestrates a single atomic build. The existing report shell remains the only owner of the page head, header, main and footer. No project name, collection-specific rendering rule, secondary builder or template replacement is required.

---

<a id="metadata-and-site-plan"></a>

### Metadata and site plan

Schema v4 uses `title`, `subtitle` (optional; omission or null), and `description` as static references into the project namespace in `translations.json`. The full name is derived in memory; `sections` contains label, title, and description references. `topic_ids`, technologies and evidence declarations remain explicit in `project.json`. Optional `notebooks` is an ordered array of unique project-relative notebook paths; omission normalizes to `[]`, null is invalid. Every path must resolve to an existing notebook. Only native GitHub links are generated; notebook contents never enter the build. Documentation paths default to the bilingual README convention; declare both paths only for an explicit override (see [catalog](catalog.md#english)). Partial example (synthetic data):

<details>
<summary><strong>Metadata example</strong></summary>

```json
{
  "schema_version": 4,
  "translation_namespace": "example",
  "title": "content.example.metadata.title",
  "description": "content.example.metadata.description",
  "sections": [
    {"id":"overview","label":"content.example.metadata.overview.label","title":"content.example.metadata.overview.title"},
    {"id":"results","label":"content.example.metadata.results"}
  ],
  "report": {
    "files": [
      {"path":"outputs/summary.csv","role":"artifact","label":"content.example.summary.label","title":"content.example.summary.title","type":"content.example.artifact.tables","category":"content.example.artifact.observations"}
    ],
    "chart_fallback": "content.example.chart.fallback",
    "charts": [
      {"id":"observations","path":"outputs/figures/observations.json","label":"content.example.chart.label"}
    ],
    "badges": []
  }
}
```

</details>

`sections` is nonempty and ordered. Optional boolean `navigable` defaults to `true`; `false` excludes only the local menu destination, not the report section. The `content(sections, report)` macro receives an ordered mapping by ID; use `sections["id"]` or iterate over `sections.values()`. Composition follows declared order, and `data-ui-section` markers represent only the navigable subset. Authored semantic IDs and generated `content.section.<id>.` keys use strict snake_case. The prepared descriptor contains the internal `id` and public `fragment`, derived by replacing underscores with hyphens; use `section.fragment` for links. The fragment is not a second authored field. Invalid and duplicate IDs and destination collisions are rejected; Explicit fragment links use the prepared public fragment. A null `title` is permitted only on the first section and derives its value from the project `name`; its navigation label stays explicit. `label` is navigation copy; omitting `title` reuses the localized label as the heading. Declare an explicit reference for a distinct heading; explicit null remains reserved for the first section. `description` is an optional static project-owned translation reference; omission and explicit null are equivalent. `id` is unique, lowercase and portable; `top` is reserved. `report.files`, `report.charts` and `report.badges` are explicit lists (empty is valid). `report.metrics` is an optional map of generated numeric translation keys to the numeric selector contract below. It must not collide with static or generated message keys. Technologies are inherited from the existing metadata, not repeated in `report.badges`; `report.badges` accepts only active license IDs and `report_badges` only their catalog paths. Authorized SVG evidence remains independent. A badge declaration is not license or trademark clearance. A derived plan report entry uses `project` equal to the immutable registered project ID, `title: null`, and `sections: []`; the latter prevents a second section source. The registry owns the public route, not report copy; source locations are independent. Project metadata requires schema v4. Version 1 applies to the derived site plan only. The authorial registry uses schema v3; the internal plan is derived in memory.

---

<a id="trusted-content-slot"></a>

### Trusted content slot

The file is `content/project_content.html`, relative to the project. Its top-level output must be empty. Define a `content(sections, report)` macro; imports and other macros are allowed. The slot is rendered once within the canonical `<main>`; the ordered declared section IDs must match metadata exactly; `data-ui-section` marks only the navigable subset. The canonical `report_sections.section(section, level=2)` caller macro supplies a localized heading and optional description. Hero has its dedicated introduction composition. Conclusion and References accept the same prepared section descriptor and delegate to the canonical report section wrapper. The declared title is the heading source; Do not nest another document shell, inject inline JS/CSS or duplicate component markup. This is a trusted first-party authoring contract, not a sandbox for untrusted Jinja, JS, CSS or arbitrary uploaded data.

<details>
<summary><strong>Jinja content example</strong></summary>

```jinja
{# Responsibility: Compose project-owned report content.
   Boundaries: No shared UI, page shell, or preference implementation. #}
{% import 'components/web/report_sections.html' as r %}
{% import 'components/web/plotly.html' as p %}
{% import 'components/web/localization.html' as t %}
{% macro content(sections, report) %}
  {% call r.section(sections["overview"], 1) %}
    <p{{ t.binding(report.description) }}>{{ t.value(report.description) }}</p>
  {% endcall %}
  {% call r.section(sections["results"]) %}
    {{ p.prepared_chart(report.charts.observations) }}
    {% for file in report.artifacts %}<a href="{{ file.href }}" download>{{ file.name }}</a>{% endfor %}
  {% endcall %}
{% endmacro %}
```

</details>

The context supplies `report.title`, `report.description` (shared message-reference format), `report.technologies` (ordered technology labels), `report.badges` (map by ID), `report.links` (repository source, ordered notebook link descriptors (`href`, `label`), bilingual documentation destinations from the same resolver as the Landing), `report.files` (map of publishable project-relative paths to report-relative URLs), `report.artifacts` (prepared download metadata), and `report.charts` (map by declared chart ID). Section heading/label/description values in `sections` are translation keys; call `message(...)` to obtain a reference. `translations.json` uses the existing locale-first `{"en": {"content.example.key": "..."}, "pt-BR": {"content.example.key": "..."}}` format, including existing argument/plural rules. Generated section and page keys may not be overridden. Shared messages remain in EP. Use stable data identifiers and localized display copy separately.

---

<a id="authorized-files-and-charts"></a>

### Authorized files and charts

`report.files` entries require `path` and `role`. The optional `label` is a description translation key for artifacts only; omission and explicit null are equivalent. Artifacts may additionally declare `title` and `type` together as nonempty message keys, with an optional `category` key for an independent thematic dimension. Omit categories that merely repeat artifact types. Omit `label` when a description adds no information beyond the title; keep meaningful scientific or contextual descriptions. Reuse the shared artifact type keys where applicable; project-specific title and category copy remains consumer-owned. A figure and a table presenting the same analytical topic may reuse a format-neutral title key; their paths, types, accessibility bindings and download identities remain independent. The report service resolves these into localized references; type/category keys identify groups without interpreting filenames or project names. Original paths remain invariant. Place authorized downloads in the relevant scientific sections. Explicit allowlists, regular non-symlink files and portable paths are mandatory. The output preserves the project-relative directory structure; no entire directory is copied. Roles:

- `artifact`: explicitly publishable evidence under `outputs/`; PNG/JPG/JPEG/SVG/CSV/JSON/TXT/PDF/XLSX. Use native download links; no inline preview is generated. The author must review formats, provenance, private data and active content before approval.
- `evidence`: declared build-only CSV/JSON under `outputs/`, without a description or display metadata. Available to numeric selectors but never copied or exposed as a preview or download. Derived metric values remain public when rendered. Unreferenced technical files may remain undeclared.
- `asset`: intentionally publishable files under `content/`; PNG/JPG/JPEG/WEBP/SVG/GIF/MP4/JSON/CSV/TXT. An application may use `report.files[...]` for a declared lexicon URL, not a guessed path. Dynamic JS fetch and CSS dependencies require explicit declarations and browser review; the static HTML link checker does not analyze arbitrary JS/CSS.
- `script` / `style`: project-specific `.js` / `.css` under `content/` only. Loaded once, in declaration order, after the canonical head resources. No inline JS/CSS, external runtime, shared style copy or independent locale/theme service. Scope app-specific selectors to its own root. This contract allows local client-side applications; it does not provide a backend or general form transport.

Native figure inputs stay under `outputs/figures/` (English) and its `pt-BR/` subdirectory (Portuguese); they are build-only JSON files with `data` and `layout`, loaded by `ProjectEvidence`. `report.chart_fallback` is an optional static project or shared message reference, resolved in both locales. A chart without an explicit `fallback` inherits that reference. A chart-specific reference overrides it; `fallback: null` retains the behavior without a specific message. Without a report default, each chart must declare `fallback` explicitly. `p.prepared_chart(spec)` composes the existing mount and canonical inert payload. Each declared chart must occur exactly once; undeclared, missing, altered and duplicate specs/mounts fail. Only pages with declared charts load the pinned Plotly bundle (including compact Selected Projects). The bundle and shared badges appear once in the artifact. No data generation, training or figure recreation occurs inside the builder. Prepared chart data is published in the HTML by design; review all traces and hover/custom data for publishability.

---

<a id="acceptance"></a>

### Acceptance

Run `python -B tests/test_report_content.py` and `python -B tests/test_report_content_browser.py`, along with the builder, routing, resources, catalog, validation and canonical component checks. The fixtures exercise an analytical consumer, a client-side application, and an independent consumer without editing the builder. Synthetic fixtures do not establish acceptance of real reports. The validated registry determines which real consumers are included in the build; visual acceptance is candidate-specific. Public delivery, legal text, contact transport, rights and deployment authorization require separate validation. See [builder](builder.md#english).

---

<a id="selected-project-evidence-contract"></a>

### Selected-project evidence contract

**Responsibility — `project.json` `showcase`:** select evidence from the project's existing declared chart IDs and output artifacts, in display order. **Boundaries:** no chart data, copied metric values, institutional text, runtime code or additional registry. The registry non-null `featured_order` determines feature order; published records with a non-null `featured_order` are eligible for the Selected Projects section regardless of collection. A featured record must have the v4 contract and nonempty `frames` and `metrics`; non-featured projects need no showcase.

Each frame has `chart` (a unique ID from `report.charts`) and `caption` (a project translation key). `tools/project_evidence.py` shares the same validated chart inputs between consumers, generating only the inert page payload with a unique mount ID. The compact presentation is static, uses the existing theme/locale and slideshow, and does not mutate the saved figure. Full interactivity belongs to the report.

Each showcase metric has only `label` (translation key) and `metric` (a reference to a definition in `report.metrics`). The canonical definition has `format`, `decimals` (0–6), `operation`, and `operands`. Operands refer to a declared `outputs/` source (`artifact` or `evidence`): JSON selector `{file, keys, divisor}` traverses explicit object keys and divides by a positive numeric normalization factor; CSV selector `{file, match, column}` requires exactly one row matching string-valued columns. `value` with one operand and `number` format renders the value; `relative_change` with two operands (current, previous) and `signed_percent` renders `(current/previous - 1) * 100`, rejecting zero denominators and nonfinite numbers. Locale decimal separators are applied at presentation. No arbitrary expression, Python execution, dataset read, or project-specific business rule is allowed in EP. Project authors own the selection and normalizers, metric meaning and editorial text. Chart inputs and output files remain unchanged; no data regeneration is performed.

`report.metrics` is the sole source of numeric definitions shared by reports and showcases, keyed by project-owned `content.<translation_namespace>.*` message identifiers with snake_case semantic segments. Definitions contain no `label`; each consumer provides its presentation label. Unknown references, former inline fields and collisions with static translations are rejected. ProjectEvidence caches the resolution within the build. Values are resolved from declared output sources before template rendering, not stored in translations.json. English uses comma grouping and decimal point; Brazilian Portuguese swaps the separators, and negative values use the typographic minus. Narrative interpretation remains project-authored. `report.links.knowledge_base` supplies the canonical institutional repository base; the project declares its specific reference paths.

Report refinement: Hero technologies and external source links live within the bounded overview. Report section rhythm uses shared foundation tokens; report H1 is larger than section H2. Opt-in `band=true` metrics and `columns=2` conclusions preserve generic defaults. The evidence grid composes chart and vertically centered interpretation at desktop widths, with explicit reverse order per consumer and chart-first stacking below desktop. Two-column conclusions use shorter titles, equal minimum two-line heading space and comments inside the disclosure body. Link downloads from the relevant section and preserve static image proportions. References separate source and technical links, with a full-width centered methods strip. Hero source links retain the native diagonal motion and theme-neutral bottom rule, with copper on hover and keyboard focus. General license badge destinations resolve to the applicable sections of the EP bilingual license pair. Retain the Portfolio local MIT text; dataset licenses remain declared by the source content.

Validation summaries pair prose with integrated metric bands on desktop, with a single external separator and stacked content below the existing desktop breakpoint. Evidence gutters separate chart and prose without additional vertical rules.

General original-code and original-content license badges are inherited under the general policy (MIT and CC BY-NC 4.0), with destinations in the localized anchors of EP `LICENSE.md`. `report.licenses` is the prepared ordered list of inherited badges; `report.license_exceptions` optionally maps either general badge ID to a nonempty reason for exclusion. Excluded badges cannot also be explicitly declared. Third-party data, media and trademarks are not licensed by inheritance; their declarations and rights remain independent. Project-owned translation and numeric metric keys use `content.<translation_namespace>.*`; the namespace is declared in v4 metadata and unique in the registry.

---

<a id="readme-top-pt-br"></a>

<a id="portugues"></a>

<div align="center">

# Contrato genérico do consumidor de relatório (schema v4)

<p align="center"><a href="../README.pt-BR.md#technical-documentation">← Documentação Técnica</a> | <a href="#english">Read in English</a></p>

*Conteúdo de relatório, metadados e recursos de evidência autorizados sob responsabilidade do projeto.*

</div>

<div align="center">

[Responsabilidades](#ownership-pt-br) · [Metadados e plano do site](#metadata-and-site-plan-pt-br) · [Slot de conteúdo confiável](#trusted-content-slot-pt-br) · [Arquivos e gráficos autorizados](#authorized-files-and-charts-pt-br) · [Aceite](#acceptance-pt-br) · [Contrato de evidências dos projetos selecionados](#selected-project-evidence-contract-pt-br)

</div>

---

<a id="ownership-pt-br"></a>

### Responsabilidades

`project.json` é responsável por metadados, IDs/rótulos/títulos/descrições ordenados de seções e declarações explícitas de recursos. `translations.json` é responsável pelos dicionários de idioma exclusivos do projeto. `content/project_content.html` é responsável pela composição do corpo do relatório usando Jinja confiável e componentes EP existentes. Python específico do projeto pode preparar evidências ou especificações JSON de figuras antes de um build; o builder nunca o importa nem executa. Código de navegador específico do projeto pode implementar uma aplicação no slot de conteúdo declarado; deve utilizar os serviços e eventos canônicos `UI.i18n` e `UI.theme`, sem redefinir armazenamento de preferências, navegação, comportamento de componentes ou estilos compartilhados. Análises de origem, datasets, notebooks e código Python permanecem fora do artefato publicado.

`tools/catalog.py` valida os metadados do projeto e a estrutura de seções. `tools/report_content.py` prepara um contexto de projeto, valida seus arquivos declarados, compõe a macro confiável e verifica a ordem de seções renderizadas e identidade de gráficos. `tools/project_evidence.py` carrega pares de figuras nativas e evidências declaradas. `tools/routing.py` fornece links de origem e validação de rotas locais; `tools/resources.py` seleciona arquivos compartilhados de runtime; `tools/builder.py` orquestra um único build atômico. A estrutura existente do relatório permanece a única responsável pelo head, cabeçalho, main e rodapé da página. Nenhum nome de projeto, regra de renderização específica de coleção, builder secundário ou substituição de template é necessário.

---

<a id="metadata-and-site-plan-pt-br"></a>

### Metadados e plano do site

O schema v4 utiliza `title`, `subtitle` (opcional; omissão ou null) e `description` como referências estáticas do namespace de `translations.json`. O nome completo é derivado em memória; `sections` contém referências de rótulo, título e descrição. `topic_ids`, tecnologias e declarações de evidência continuam explícitos em `project.json`. O campo opcional `notebooks` é um array ordenado de caminhos relativos únicos de notebooks do projeto; omissão é normalizada para `[]`, null é inválido. Cada caminho deve resolver para um notebook existente. São gerados apenas links nativos do GitHub; o conteúdo dos notebooks nunca entra no build. Os caminhos da documentação seguem por padrão a convenção bilíngue dos READMEs; declare ambos somente para uma substituição explícita (veja [catálogo](catalog.md#portugues)). Exemplo parcial (dados sintéticos):

<details>
<summary><strong>Exemplo de metadados</strong></summary>

```json
{
  "schema_version": 4,
  "translation_namespace": "example",
  "title": "content.example.metadata.title",
  "description": "content.example.metadata.description",
  "sections": [
    {"id":"overview","label":"content.example.metadata.overview.label","title":"content.example.metadata.overview.title"},
    {"id":"results","label":"content.example.metadata.results"}
  ],
  "report": {
    "files": [
      {"path":"outputs/summary.csv","role":"artifact","label":"content.example.summary.label","title":"content.example.summary.title","type":"content.example.artifact.tables","category":"content.example.artifact.observations"}
    ],
    "chart_fallback": "content.example.chart.fallback",
    "charts": [
      {"id":"observations","path":"outputs/figures/observations.json","label":"content.example.chart.label"}
    ],
    "badges": []
  }
}
```

</details>

`sections` é não vazio e ordenado. `navigable` é um booleano opcional (default `true`); `false` exclui apenas o destino do menu local, não a seção do relatório. O macro `content(sections, report)` recebe um mapa ordenado por ID; consulte `sections["id"]` ou itere sobre `sections.values()`. A composição acompanha a ordem declarada, e os marcadores `data-ui-section` correspondem somente ao subconjunto navegável. IDs semânticos autorais e chaves geradas `content.section.<id>.` usam snake_case estrito. O descritor preparado contém `id` interno e `fragment` público derivado trocando underscores por hífens; para links use `section.fragment`. O fragmento não é um segundo campo autoral. IDs inválidos, duplicados e colisões de destinos são rejeitados; links explícitos usam o fragmento público preparado. Um `title` null é permitido somente na primeira seção e deriva seu valor de `name` do projeto; seu rótulo de navegação permanece explícito. `label` é texto de navegação; quando `title` é omitido, o título utiliza o mesmo rótulo localizado. Declare uma referência explícita para um título distinto; null explícito continua reservado à primeira seção. `description` é uma referência estática opcional do dicionário do projeto; omissão e null explícito são equivalentes. `id` é único, minúsculo e portável; `top` é reservado. `report.files`, `report.charts` e `report.badges` são listas explícitas (vazio é válido). `report.metrics` é um mapa opcional de chaves de tradução numéricas geradas para o contrato de seletores numéricos abaixo. Não deve colidir com chaves de mensagem estáticas ou geradas. Tecnologias são herdadas dos metadados existentes, não repetidas em `report.badges`; `report.badges` aceita apenas IDs ativos de licença e `report_badges` apenas os respectivos caminhos do catálogo. Evidências SVG autorizadas permanecem independentes. Uma declaração de badge não constitui liberação de licença ou marca. Uma entrada de relatório no plano derivado usa `project` igual ao ID imutável registrado do projeto, `title: null` e `sections: []`; este último evita uma segunda fonte de seções. O registro é responsável pela rota pública, não pelo texto do relatório; os caminhos físicos de origem são independentes. Os metadados do projeto exigem schema v4. A versão 1 se aplica apenas ao plano de site derivado. O registro autoral usa schema v3; o plano interno é derivado em memória.

---

<a id="trusted-content-slot-pt-br"></a>

### Slot de conteúdo confiável

O arquivo é `content/project_content.html`, relativo ao projeto. Sua saída no nível superior deve ser vazia. Defina uma macro `content(sections, report)`; imports e outras macros são permitidos. O slot é renderizado uma vez dentro do `<main>` canônico; a sequência completa de IDs das seções deve corresponder à ordem declarada nos metadados. Apenas as seções navegáveis recebem `data-ui-section`. A macro canônica de chamador `report_sections.section(section, level=2)` fornece título localizado e descrição opcional. Hero possui sua composição de introdução dedicada. Conclusion e References aceitam o mesmo descritor de seção preparado e delegam ao wrapper canônico de seção de relatório. O título declarado é a fonte do título; Não aninhe outra estrutura de documento, injete JS/CSS inline nem duplique marcação de componentes. É um contrato confiável de autoria própria, não um sandbox para Jinja, JS, CSS não confiáveis ou dados arbitrários enviados.

<details>
<summary><strong>Exemplo de conteúdo Jinja</strong></summary>

```jinja
{# Responsibility: Compose project-owned report content.
   Boundaries: No shared UI, page shell, or preference implementation. #}
{% import 'components/web/report_sections.html' as r %}
{% import 'components/web/plotly.html' as p %}
{% import 'components/web/localization.html' as t %}
{% macro content(sections, report) %}
  {% call r.section(sections["overview"], 1) %}
    <p{{ t.binding(report.description) }}>{{ t.value(report.description) }}</p>
  {% endcall %}
  {% call r.section(sections["results"]) %}
    {{ p.prepared_chart(report.charts.observations) }}
    {% for file in report.artifacts %}<a href="{{ file.href }}" download>{{ file.name }}</a>{% endfor %}
  {% endcall %}
{% endmacro %}
```

</details>

O contexto fornece `report.title`, `report.description` (formato compartilhado de referência de mensagem), `report.technologies` (rótulos de tecnologias ordenados), `report.badges` (mapa por ID), `report.links` (origem no repositório, descritores ordenados de links dos notebooks (`href`, `label`), destinos bilíngues de documentação do mesmo resolvedor da Landing), `report.files` (mapa de caminhos publicáveis relativos ao projeto para URLs relativas ao relatório), `report.artifacts` (metadados de download preparados) e `report.charts` (mapa por ID de gráfico declarado). Valores de título/rótulo/descrição da seção em `sections` são chaves de tradução; chame `message(...)` para obter uma referência. `translations.json` usa o formato existente organizado primeiro por idioma `{"en": {"content.example.key": "..."}, "pt-BR": {"content.example.key": "..."}}`, incluindo as regras existentes de argumentos/plurais. Chaves de seções e páginas geradas não podem ser sobrescritas. Mensagens compartilhadas permanecem no EP. Use separadamente identificadores estáveis de dados e textos localizados de exibição.

---

<a id="authorized-files-and-charts-pt-br"></a>

### Arquivos e gráficos autorizados

Entradas `report.files` exigem `path` e `role`. O campo opcional `label` é uma chave de tradução da descrição exclusiva de artefatos; omissão e null explícito são equivalentes. Artefatos podem declarar adicionalmente `title` e `type` em conjunto como chaves de mensagem não vazias, com uma chave `category` opcional para uma dimensão temática independente. Omita categorias que apenas repetem os tipos de artefato. Omita `label` quando a descrição não acrescentar informação ao título; preserve descrições científicas ou contextuais relevantes. Reutilize as chaves compartilhadas de tipos de artefato quando aplicável; textos de títulos e categorias específicos do projeto permanecem sob responsabilidade do consumidor. Uma figura e uma tabela que apresentam o mesmo tema analítico podem reutilizar uma chave de título independente do formato; seus caminhos, tipos, vinculações de acessibilidade e identidades de download permanecem independentes. O serviço de relatório os resolve em referências localizadas; chaves de tipo/categoria identificam grupos sem interpretar nomes de arquivos ou projetos. Caminhos originais permanecem invariantes. Distribua downloads autorizados nas seções científicas pertinentes. Listas explícitas de permissão, arquivos regulares sem links simbólicos e caminhos portáveis são obrigatórios. A saída preserva a estrutura de diretórios relativa ao projeto; nenhum diretório inteiro é copiado. Papéis:

- `artifact`: evidência explicitamente publicável sob `outputs/`; PNG/JPG/JPEG/SVG/CSV/JSON/TXT/PDF/XLSX. Utilize links nativos de download; nenhuma prévia inline é gerada. O autor deve revisar formatos, proveniência, dados privados e conteúdo ativo antes da aprovação.
- `evidence`: CSV/JSON declarado sob `outputs/`, exclusivo do build, sem descrição ou metadados de exibição. Disponível a seletores numéricos, nunca copiado ou exposto em prévia/download. Valores derivados continuam públicos quando renderizados. Arquivos técnicos não referenciados podem permanecer sem declaração.
- `asset`: arquivos intencionalmente publicáveis sob `content/`; PNG/JPG/JPEG/WEBP/SVG/GIF/MP4/JSON/CSV/TXT. Uma aplicação pode usar `report.files[...]` para URL de um léxico declarado, não um caminho presumido. Busca dinâmica por JS e dependências CSS exigem declarações explícitas e revisão no navegador; o verificador de links HTML estáticos não analisa JS/CSS arbitrários.
- `script` / `style`: `.js` / `.css` específicos do projeto somente sob `content/`. Carregados uma vez, na ordem declarada, após os recursos canônicos do head. Sem JS/CSS inline, runtime externo, cópia de estilos compartilhados ou serviço independente de idioma/tema. Limite os seletores específicos da aplicação à própria raiz. Esse contrato permite aplicações locais no cliente; não fornece backend nem transporte geral de formulários.

As figuras nativas ficam em `outputs/figures/` (inglês) e no subdiretório `pt-BR/` (português); são JSONs exclusivos do build com `data` e `layout`, carregados por `ProjectEvidence`. `report.chart_fallback` é uma referência opcional de mensagem estática do projeto ou compartilhada, resolvida em ambos os idiomas. Um gráfico sem `fallback` explícito herda essa referência. Uma referência própria substitui o padrão; `fallback: null` preserva o comportamento sem mensagem específica. Sem padrão no relatório, cada gráfico deve declarar `fallback` explicitamente. `p.prepared_chart(spec)` compõe a montagem existente e payload inerte canônico. Cada gráfico declarado deve ocorrer exatamente uma vez; especificações/montagens não declaradas, ausentes, alteradas e duplicadas falham. Somente páginas com gráficos declarados carregam o bundle Plotly fixado (incluindo Selected Projects compacto). O bundle e badges compartilhados aparecem uma vez no artefato. Nenhuma geração de dados, treinamento ou recriação de figuras ocorre dentro do builder. Dados de gráficos preparados são publicados no HTML por design; revise todos os traces e dados de hover/custom quanto à possibilidade de publicação.

---

<a id="acceptance-pt-br"></a>

### Aceite

Execute `python -B tests/test_report_content.py` e `python -B tests/test_report_content_browser.py`, junto com verificações de builder, roteamento, recursos, catálogo, validação e componentes canônicos. Os cenários de teste exercitam um consumidor analítico, uma aplicação no cliente e um consumidor independente sem editar o builder. Cenários sintéticos não estabelecem o aceite dos relatórios reais. Os consumidores reais incluídos no build são determinados pelo registro validado; o aceite visual é específico de cada candidato. Disponibilização pública, texto legal, transporte de contato, direitos e autorização de deploy exigem validação separada. Consulte [builder](builder.md#portugues).

---

<a id="selected-project-evidence-contract-pt-br"></a>

### Contrato de evidências dos projetos selecionados

**Responsabilidade — `project.json` `showcase`:** selecionar evidências a partir de IDs de gráficos e artefatos de saída existentes declarados do projeto, em ordem de exibição. **Limites:** sem dados de gráficos, valores de métricas copiados, texto institucional, código de runtime ou registro adicional. A ordem `featured_order` não nula do registro determina a ordenação dos destaques; registros publicados com `featured_order` não nulo são elegíveis para a seção Selected Projects independentemente da coleção. Um registro em destaque deve possuir contrato v4 e `frames` e `metrics` não vazios; projetos sem destaque não precisam de showcase.

Cada frame possui `chart` (ID único de `report.charts`) e `caption` (chave de tradução do projeto). `tools/project_evidence.py` compartilha as mesmas entradas validadas de gráficos entre consumidores, gerando somente o payload inerte da página com um ID de montagem único. A apresentação compacta é estática, usa tema/idioma e slideshow existentes e não altera a figura salva. A interatividade completa pertence ao relatório.

Cada métrica de showcase possui apenas `label` (chave de tradução) e `metric` (referência a uma definição em `report.metrics`). A definição canônica possui `format`, `decimals` (0–6), `operation` e `operands`. Operandos referem-se a uma fonte declarada em `outputs/` (`artifact` ou `evidence`): o seletor JSON `{file, keys, divisor}` percorre chaves explícitas de objeto e divide por um fator numérico positivo de normalização; o seletor CSV `{file, match, column}` exige exatamente uma linha correspondente a colunas com valores de string. `value` com um operando e formato `number` renderiza o valor; `relative_change` com dois operandos (atual, anterior) e `signed_percent` renderiza `(current/previous - 1) * 100`, rejeitando denominadores zero e números não finitos. Separadores decimais por idioma são aplicados na apresentação. Nenhuma expressão arbitrária, execução Python, leitura de dataset ou regra de negócio específica do projeto é permitida no EP. Autores do projeto são responsáveis pela seleção e normalizadores, significado das métricas e texto editorial. Entradas de gráficos e arquivos de saída permanecem inalterados; nenhuma regeneração de dados é realizada.

`report.metrics` é a fonte única das definições numéricas compartilhadas pelo relatório e showcase, indexadas por identificadores de mensagens `content.<translation_namespace>.*` com segmentos semânticos snake_case. Definições não contêm `label`; cada consumidor fornece o rótulo de apresentação. Referências desconhecidas, campos inline antigos e colisões com traduções estáticas são rejeitados. A resolução é armazenada em cache em ProjectEvidence durante o build. Valores são resolvidos de fontes de saída declaradas antes da renderização do template, não armazenados em translations.json. Inglês usa vírgula para agrupamento e ponto decimal; português brasileiro inverte os separadores, e valores negativos usam o sinal tipográfico de menos. A interpretação narrativa permanece de autoria do projeto. `report.links.knowledge_base` fornece a base canônica do repositório institucional; o projeto declara seus caminhos específicos de referência.

Refinamento do relatório: tecnologias do Hero e links externos de origem ficam dentro da visão geral delimitada. O ritmo de seções do relatório usa tokens de fundações compartilhados; H1 do relatório é maior que H2 da seção. Métricas opcionais `band=true` e conclusões `columns=2` preservam padrões genéricos. A grade de evidências compõe gráfico e interpretação centralizada verticalmente em larguras desktop, com ordem inversa explícita por consumidor e empilhamento com gráfico primeiro abaixo de desktop. Conclusões de duas colunas usam títulos menores, espaço mínimo equivalente a duas linhas de título e comentários dentro do corpo expansível. Inclua links de download na seção correspondente e preserve as proporções das imagens estáticas. References separa links de fontes e técnicos, com faixa de métodos centralizada em largura total. Links de origem do Hero preservam movimento diagonal nativo e linha inferior neutra ao tema, com cobre em hover e foco por teclado. Os destinos dos badges gerais de licença resolvem as seções aplicáveis do par bilíngue de licenças EP. Preserve o texto MIT local do Portfolio; licenças de datasets permanecem declaradas pelo conteúdo da fonte.

Resumos de validação combinam texto com faixas integradas de métricas no desktop, com um único separador externo e conteúdo empilhado abaixo do breakpoint desktop existente. Espaçamentos de evidências separam gráfico e texto sem linhas verticais adicionais.

Badges gerais de licença de código autoral e conteúdo autoral são herdados conforme a política geral (MIT e CC BY-NC 4.0), com destinos nas âncoras localizadas de `LICENSE.md` do EP. `report.licenses` é a lista preparada de badges herdados ordenados; `report.license_exceptions` mapeia opcionalmente qualquer um dos IDs gerais de badges para motivo não vazio de exclusão. Badges excluídos não podem também ser declarados explicitamente. Dados, mídias e marcas de terceiros não são licenciados por herança; suas declarações e direitos permanecem independentes. Chaves de tradução e métricas numéricas pertencentes ao projeto usam `content.<translation_namespace>.*`; o namespace é declarado em metadados v4 e único no registro.
