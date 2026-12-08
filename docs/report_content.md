<a id="readme-top"></a>

<p align="center"><a href="../README.md#technical-documentation">← Technical Documentation</a> | <a href="./report_content.pt-BR.md">Ler em português</a></p>

<div align="center">

# Generic report consumer contract (schema v3)

*Project-owned report content, metadata and authorized evidence resources.*

</div>

<div align="center">

[Ownership](#ownership) · [Metadata and site plan](#metadata-and-site-plan) · [Trusted content slot](#trusted-content-slot)  
[Authorized files and charts](#authorized-files-and-charts) · [Acceptance](#acceptance) · [Selected-project evidence contract](#selected-project-evidence-contract)  
[Contact](#contact)

</div>

---

<a id="ownership"></a>

### Ownership

`project.json` owns metadata, ordered section IDs/labels/titles/descriptions and explicit resource declarations. `translations.json` owns the project-only locale dictionaries. `content/project_content.html` owns the composition of the report body using trusted Jinja and existing EP components. Project-specific Python may prepare evidence or JSON figure specifications before a build; the builder never imports or executes it. Project-specific browser code may implement an application in the declared content slot; it must use the canonical `UI.i18n` and `UI.theme` services and events, not redefine preference storage, navigation, component behavior or shared styles. Source analysis, datasets, notebooks and Python code remain outside the published artifact.

`tools/catalog.py` validates the project metadata and section structure. `tools/report_content.py` prepares one project context, validates its declared files, composes the trusted macro and checks rendered section order and chart identity. `tools/plotly_presentation.py` and `tools/artifact_preview.py` retain ownership of chart bindings and bounded previews. `tools/routing.py` supplies source links and local route validation; `tools/resources.py` selects shared runtime files; `tools/builder.py` orchestrates a single atomic build. The existing report shell remains the only owner of the page head, header, main and footer. No project name, collection-specific rendering rule, secondary builder or template replacement is required.

<p align="right"><sub><a href="#readme-top">↑ Back to top</a></sub></p>

---

<a id="metadata-and-site-plan"></a>

### Metadata and site plan

Schema v3 uses `title`, `subtitle` (optional; omission or null), and `description` as static references into the project namespace in `translations.json`. The full name is derived in memory; `sections` contains label, title, and description references. `topic_ids`, technologies and evidence declarations remain explicit in `project.json`. The optional `notebook` may be omitted or null when absent; a declared path must resolve to an existing notebook. Documentation paths default to the bilingual README convention; declare both paths only for an explicit override (see [catalog](catalog.md)). Partial example (synthetic data):

<details>
<summary><strong>Metadata example</strong></summary>

```json
{
  "schema_version": 3,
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
      {"id":"observations","path":"content/charts/observations.json","label":"content.example.chart.label"}
    ],
    "badges": []
  }
}
```

</details>

`sections` is nonempty and ordered. Optional boolean `navigable` defaults to `true`; `false` excludes only the local menu destination, not the report section. The `content(sections, report)` macro receives an ordered mapping by ID; use `sections["id"]` or iterate over `sections.values()`. Composition follows declared order, and `data-ui-section` markers represent only the navigable subset. Authored semantic IDs and generated `content.section.<id>.` keys use strict snake_case. The prepared descriptor contains the internal `id` and public `fragment`, derived by replacing underscores with hyphens; use `section.fragment` for links. The fragment is not a second authored field. Invalid and duplicate IDs and destination collisions are rejected; Explicit fragment links use the prepared public fragment. A null `title` is permitted only on the first section and derives its value from the project `name`; its navigation label stays explicit. `label` is navigation copy; omitting `title` reuses the localized label as the heading. Declare an explicit reference for a distinct heading; explicit null remains reserved for the first section. `description` is an optional static project-owned translation reference; omission and explicit null are equivalent. `id` is unique, lowercase and portable; `top` is reserved. `report.files`, `report.charts` and `report.badges` are explicit lists (empty is valid). `report.metrics` is an optional map of generated numeric translation keys to the numeric selector contract below. It must not collide with static or generated message keys. Technologies are inherited from the existing metadata, not repeated in `report.badges`; additional graphical badges must be active canonical IDs. A badge declaration is not license or trademark clearance. A derived plan report entry uses `project` equal to the immutable registered project ID, `title: null`, and `sections: []`; the latter prevents a second section source. The registry owns the public route, not report copy; source locations are independent. The `--complete-site` gate rejects v1 text-only report fixtures. V1 metadata remains supported only for synthetic technical previews; complete sites require v3. The authorial registry uses schema v3; the internal plan is derived in memory.

<p align="right"><sub><a href="#readme-top">↑ Back to top</a></sub></p>

---

<a id="trusted-content-slot"></a>

### Trusted content slot

The file is `content/project_content.html`, relative to the project. Its top-level output must be empty. Define a `content(sections, report)` macro; imports and other macros are allowed. The slot is rendered once within the canonical `<main>`; the ordered declared section IDs must match metadata exactly; `data-ui-section` marks only the navigable subset. The canonical `report_sections.section(section, level=2)` caller macro supplies a localized heading and optional description. Hero has its dedicated introduction composition. Conclusion, Outputs and References accept the same prepared section descriptor and delegate to the canonical report section wrapper. The declared title is the heading source; Outputs uses the shared description only when no description is declared. Do not nest another document shell, inject inline JS/CSS or duplicate component markup. This is a trusted first-party authoring contract, not a sandbox for untrusted Jinja, JS, CSS or arbitrary uploaded data.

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
    {{ r.artifact_explorer('results-files', report.artifacts) }}
  {% endcall %}
{% endmacro %}
```

</details>

The context supplies `report.title`, `report.description` (shared message-reference format), `report.technologies` (ordered canonical badges), `report.badges` (map by ID), `report.links` (repository source, optional notebook, bilingual documentation destinations from the same resolver as the Landing), `report.files` (map of publishable project-relative paths to report-relative URLs), `report.artifacts` (prepared bounded previews), and `report.charts` (map by declared chart ID). Section heading/label/description values in `sections` are translation keys; call `message(...)` to obtain a reference. `translations.json` uses the existing locale-first `{"en": {"content.example.key": "..."}, "pt-BR": {"content.example.key": "..."}}` format, including existing argument/plural rules. Generated section and page keys may not be overridden. Shared messages remain in EP. Use stable data identifiers and localized display copy separately.

<p align="right"><sub><a href="#readme-top">↑ Back to top</a></sub></p>

---

<a id="authorized-files-and-charts"></a>

### Authorized files and charts

`report.files` entries require `path` and `role`. The optional `label` is a description translation key for artifacts only; omission and explicit null are equivalent. Artifacts may additionally declare `title` and `type` together as nonempty message keys, with an optional `category` key for an independent thematic dimension. Omit categories that merely repeat artifact types. Omit `label` when a description adds no information beyond the title; keep meaningful scientific or contextual descriptions. Reuse the shared artifact type keys where applicable; project-specific title and category copy remains consumer-owned. A figure and a table presenting the same analytical topic may reuse a format-neutral title key; their paths, types, accessibility bindings and download identities remain independent. The report service resolves these into localized references; type/category keys identify groups without interpreting filenames or project names. Original paths remain invariant. Declare the independent Outputs section in navigation metadata and compose it using `r.outputs(descriptor, report.artifacts)` after Conclusion and before References when applicable. Explicit allowlists, regular non-symlink files and portable paths are mandatory. The output preserves the project-relative directory structure; no entire directory is copied. Roles:

- `artifact`: explicitly publishable evidence under `outputs/`; PNG/JPG/JPEG/SVG/CSV/JSON/TXT/PDF/XLSX. The canonical preview helper renders only supported bounded previews; PDF/XLSX are download fallback. The author must review formats, provenance, private data and active content before approval.
- `evidence`: declared build-only CSV/JSON under `outputs/`, without a description or display metadata. Available to numeric selectors but never copied or exposed as a preview or download. Derived metric values remain public when rendered. Unreferenced technical files may remain undeclared.
- `asset`: intentionally publishable files under `content/`; PNG/JPG/JPEG/WEBP/SVG/GIF/MP4/JSON/CSV/TXT. An application may use `report.files[...]` for a declared lexicon URL, not a guessed path. Dynamic JS fetch and CSS dependencies require explicit declarations and browser review; the static HTML link checker does not analyze arbitrary JS/CSS.
- `script` / `style`: project-specific `.js` / `.css` under `content/` only. Loaded once, in declaration order, after the canonical head resources. No inline JS/CSS, external runtime, shared style copy or independent locale/theme service. Scope app-specific selectors to its own root. This contract allows local client-side applications; it does not provide a backend or general form transport.

Chart specifications stay under `content/charts/` and are not copied to public output. Each chart entry names a JSON file with required `figure`, `translations`, `colors`, `palette` and optional `config`, matching the existing `chart_payload` adapter (see [Plotly](plotly.md)). `report.chart_fallback` is an optional static project or shared message reference, resolved in both locales. A chart without an explicit `fallback` inherits that reference. A chart-specific reference overrides it; `fallback: null` retains the behavior without a specific message. Without a report default, each chart must declare `fallback` explicitly. `p.prepared_chart(spec)` composes the existing mount and canonical inert payload. Each declared chart must occur exactly once; undeclared, missing, altered and duplicate specs/mounts fail. Only pages with declared charts load the pinned Plotly bundle (including compact Selected Projects). The bundle and shared badges appear once in the artifact. No data generation, training or figure recreation occurs inside the builder. Prepared chart data is published in the HTML by design; review all traces and hover/custom data for publishability.

<p align="right"><sub><a href="#readme-top">↑ Back to top</a></sub></p>

---

<a id="acceptance"></a>

### Acceptance

Run `python -B tests/test_report_content.py` and `python -B tests/test_report_content_browser.py`, along with the builder, routing, resources, catalog, validation and canonical component checks. The fixtures exercise an analytical consumer, a client-side application, and an independent consumer without editing the builder. Synthetic fixtures do not establish acceptance of real reports. The validated registry determines which real consumers are included in the build; visual acceptance is candidate-specific. Public delivery, legal text, contact transport, rights and deployment authorization require separate validation. See [builder](builder.md).

<p align="right"><sub><a href="#readme-top">↑ Back to top</a></sub></p>

---

<a id="selected-project-evidence-contract"></a>

### Selected-project evidence contract

**Responsibility — `project.json` `showcase`:** select evidence from the project's existing declared chart IDs and output artifacts, in display order. **Boundaries:** no chart data, copied metric values, institutional text, runtime code or additional registry. The registry non-null `featured_order` determines feature order; published records with a non-null `featured_order` are eligible for the Selected Projects section regardless of collection. A featured record must have the v3 contract and nonempty `frames` and `metrics`; non-featured projects need no showcase.

Each frame has `chart` (a unique ID from `report.charts`) and `caption` (a project translation key). `tools/project_evidence.py` shares the same validated chart inputs between consumers, generating only the inert page payload with a unique mount ID. The compact presentation is static, uses the existing theme/locale and slideshow, and does not mutate the saved figure. Full interactivity belongs to the report.

Each showcase metric has only `label` (translation key) and `metric` (a reference to a definition in `report.metrics`). The canonical definition has `format`, `decimals` (0–6), `operation`, and `operands`. Operands refer to a declared `outputs/` source (`artifact` or `evidence`): JSON selector `{file, keys, divisor}` traverses explicit object keys and divides by a positive numeric normalization factor; CSV selector `{file, match, column}` requires exactly one row matching string-valued columns. `value` with one operand and `number` format renders the value; `relative_change` with two operands (current, previous) and `signed_percent` renders `(current/previous - 1) * 100`, rejecting zero denominators and nonfinite numbers. Locale decimal separators are applied at presentation. No arbitrary expression, Python execution, dataset read, or project-specific business rule is allowed in EP. Project authors own the selection and normalizers, metric meaning and editorial text. Chart inputs and output files remain unchanged; no data regeneration is performed.

`report.metrics` is the sole source of numeric definitions shared by reports and showcases, keyed by project-owned `content.<translation_namespace>.*` message identifiers with snake_case semantic segments. Definitions contain no `label`; each consumer provides its presentation label. Unknown references, former inline fields and collisions with static translations are rejected. ProjectEvidence caches the resolution within the build. Values are resolved from declared output sources before template rendering, not stored in translations.json. English uses comma grouping and decimal point; Brazilian Portuguese swaps the separators, and negative values use the typographic minus. Narrative interpretation remains project-authored. `report.links.knowledge_base` supplies the canonical institutional repository base; the project declares its specific reference paths.

Report refinement: Hero technologies and external source links live within the bounded overview. Report section rhythm uses shared foundation tokens; report H1 is larger than section H2. Opt-in `band=true` metrics and `columns=2` conclusions preserve generic defaults. The evidence grid composes chart and vertically centered interpretation at desktop widths, with explicit reverse order per consumer and chart-first stacking below desktop. Two-column conclusions use shorter titles, equal minimum two-line heading space and comments inside the disclosure body. Artifact previews show the original path as an eyebrow above a compact title and description; images preserve original proportions. References separate source and technical links, with a full-width centered methods strip. Hero source links retain the native diagonal motion and theme-neutral bottom rule, with copper on hover and keyboard focus. General license badge destinations resolve to the applicable sections of the EP bilingual license pair. Retain the Portfolio local MIT text; dataset licenses remain declared by the source content.

Validation summaries pair prose with integrated metric bands on desktop, with a single external separator and stacked content below the existing desktop breakpoint. Evidence gutters separate chart and prose without additional vertical rules; Artifact Explorer aligns its panels at the top.

General original-code and original-content license badges are inherited under the general policy (MIT and CC BY-NC 4.0), with destinations in EP `LICENSE.md` and `LICENSE.pt-BR.md`. `report.licenses` is the prepared ordered list of inherited badges; `report.license_exceptions` optionally maps either general badge ID to a nonempty reason for exclusion. Excluded badges cannot also be explicitly declared. Third-party data, media and trademarks are not licensed by inheritance; their declarations and rights remain independent. Project-owned translation and numeric metric keys use `content.<translation_namespace>.*`; the namespace is declared in v3 metadata and unique in the registry.

<p align="right"><sub><a href="#readme-top">↑ Back to top</a></sub></p>

---

<a id="contact"></a>

<!-- EP-FOOTER:START -->
### Contact

<div align="center">

<a href="https://eduardojr-pereira.github.io/data-science-portfolio/"><img src="https://raw.githubusercontent.com/eduardojr-pereira/ep-brand-assets/main/assets/logos/logo_initials.png" alt="EP logo" height="90"></a>

Let's connect and exchange ideas and opportunities.

<a href="mailto:eduardojr.pereira@gmail.com"><img src="https://raw.githubusercontent.com/eduardojr-pereira/ep-brand-assets/main/assets/icons/gmail_icon.svg" alt="Email" height="27"></a>&nbsp;&nbsp;
<a href="https://www.linkedin.com/in/eduardo-jr-pereira/"><img src="https://raw.githubusercontent.com/eduardojr-pereira/ep-brand-assets/main/assets/icons/linkedin_icon.svg" alt="LinkedIn" height="27"></a>&nbsp;&nbsp;
<a href="https://github.com/eduardojr-pereira"><img src="https://raw.githubusercontent.com/eduardojr-pereira/ep-brand-assets/main/assets/icons/github_icon.svg" alt="GitHub" height="27"></a>&nbsp;&nbsp;
<a href="https://discord.com/users/533043855122235393"><img src="https://raw.githubusercontent.com/eduardojr-pereira/ep-brand-assets/main/assets/icons/discord_icon.svg" alt="Discord" height="27"></a>

</div>

<!-- EP-FOOTER:END -->
