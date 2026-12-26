<a id="readme-top"></a>

<p align="center"><a href="../README.md#technical-documentation">← Technical Documentation</a> | <a href="./catalog.pt-BR.md">Ler em português</a></p>

<div align="center">

# Project catalog and metadata

*Project registration, metadata and catalog validation.*

</div>

<div align="center">

[Ownership](#ownership) · [Validation](#validation) · [Contact](#contact)

</div>

---

<a id="ownership"></a>

### Ownership

The consumer `config/registry.json` uses schema v3: `schema_version`, `legal` and the ordered `collections`, `topics`, `domains` and `projects` lists. Each entry requires `id`, `source_path`, `collection_id` and `published`. An omitted `route` resolves to `<source_path>/reports/index.html`; an explicit route preserves an independent public destination. Null is not a route. Before relocating a published project's source, explicitly retain its existing public route if the default would change it. Identity is independent of source location, collection and public URL. `published` selects build inclusion, not deployment authorization. `featured_order` may be omitted (equivalent to null) or a unique positive integer; only included projects may be featured. The `projects` order controls the catalog independently of feature order. Optional `landing_card` owns bilingual card title and subtitle independently of report metadata. No implicit directory discovery. Each collection declares `id`, a bilingual singular `label` and a bilingual `filter_label`. Cards and reports consume the same `label`; filters consume the declared editorial variant. Unknown, duplicate or reserved (`all`) IDs are rejected.

The optional `landing_card` object contains two bilingual values, `title` and `subtitle`, used only for catalog presentation. Original project metadata remains authoritative for report content and search. Unknown fields, missing locales and empty translations are rejected.

Registry v3 defines `domains`, a flat ordered list of IDs and bilingual labels. Each project may declare `primary_domain_id` (known ID or null; omission means unclassified) and `secondary_domain_ids` (unique known IDs, excluding the primary; omission means an empty list). No domain is inferred from the collection, topics or technologies. Areas uses their union across included projects; professional counts, if implemented, must use only the primary, counting unclassified projects separately. Topics and technologies remain independent. New domains are data, not Builder branches.

Each included project has `project.json` (schema v4): static `title`, optional `subtitle` (omission or null), and `description` references to `translations.json`, topic references (`topic_ids`), canonical technology IDs, optional bilingual `documentation` paths (defaults to `README.md` and `README.pt-BR.md`; an explicit override must provide both locales) and optional `notebooks` (ordered array of unique relative notebook paths; omission normalizes to `[]`, null is invalid). The project owns these metadata, not Design System. Technology definitions and ordering belong to `config/badges.json` and `tools/badge_catalog.py`; no duplicate visual metadata. The `topics` registry in `config/registry.json` owns unique IDs, bilingual labels and filter order. `topic_ids` contains only known, nonduplicated IDs; labels are resolved in memory. Topics remain available in textual search and project presentation. `en` and `pt-BR` are both mandatory. Documentation and notebook paths are relative to the project and identify existing files; a reference is not authorization to publish its contents.

`tools/catalog.py` validates registry and metadata structural and semantic contracts, registered paths, JSON uniqueness, locale parity, canonical technology IDs and file references. Generic JSON, field, bilingual value and local-file validation are supplied by [validation.py](validation.md); project schemas and registry policy stay in the catalog. It returns ordered validated records to the [builder](builder.md). Unknown fields, duplicates, traversal and symlinks are rejected. It resolves canonical report routes according to the registry contract, but does not copy assets, render pages or execute analytical code. The builder and routing module validate declared page routes and report section navigation. For real reports v4 requires ordered `sections` (unique ID, required label reference, optional title and description) and a `report` declaration. See the [generic report contract](report_content.md) for composition and explicit files/charts; do not invent paths to absent reports.

Build dependencies are pinned in root `requirements.txt`; `.github/validation/requirements.txt` includes those pins and the additional institutional validation dependencies. Chromium remains a separate system dependency. Version-pinned consumption and the derived in-memory plan are documented in [the builder contract](builder.md), not in the registry. The registry selects reports included in the build; the institutional Landing and legal pages belong to the derived plan. Build inclusion does not authorize deployment.

<p align="right"><sub><a href="#readme-top">↑ Back to top</a></sub></p>

---

<a id="validation"></a>

### Validation

Run `python3 -B tests/test_catalog.py` from Design System (isolated fixtures in `~/Downloads`). For real metadata, call `load_projects` with the consumer root. The architectural validation in `tests/support.py` requires the first-party source header to contain `Responsibility:` and `Boundaries:` in English; JSON ownership is documented here instead of using invalid comments.

Every v4 project declares a unique `translation_namespace` (lowercase slug; `page`, `section`, `project`, `landing` are reserved). The registry rejects duplicate namespaces; project-owned dictionary and metric keys must begin with `content.<namespace>.`. Generated page keys and shared messages retain their existing owners.

<p align="right"><sub><a href="#readme-top">↑ Back to top</a></sub></p>

---

<a id="contact"></a>

<!-- EP-FOOTER:START -->
### Contact

<div align="center">

<a href="https://eduardojr-pereira.github.io/data-science-portfolio/"><img src="https://raw.githubusercontent.com/eduardojr-pereira/design-system/main/assets/logos/logo_initials.png" alt="EP logo" height="90"></a>

Let's connect and exchange ideas and opportunities.

<a href="mailto:eduardojr.pereira@gmail.com"><img src="https://raw.githubusercontent.com/eduardojr-pereira/design-system/main/assets/icons/gmail_icon.svg" alt="Email" height="27"></a>&nbsp;&nbsp;
<a href="https://www.linkedin.com/in/eduardo-jr-pereira/"><img src="https://raw.githubusercontent.com/eduardojr-pereira/design-system/main/assets/icons/linkedin_icon.svg" alt="LinkedIn" height="27"></a>&nbsp;&nbsp;
<a href="https://github.com/eduardojr-pereira"><img src="https://raw.githubusercontent.com/eduardojr-pereira/design-system/main/assets/icons/github_icon.svg" alt="GitHub" height="27"></a>&nbsp;&nbsp;
<a href="https://discord.com/users/533043855122235393"><img src="https://raw.githubusercontent.com/eduardojr-pereira/design-system/main/assets/icons/discord_icon.svg" alt="Discord" height="27"></a>

</div>

<!-- EP-FOOTER:END -->
