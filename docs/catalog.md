<a id="readme-top"></a>

<div align="center">

| [English](./catalog.md) · [Português](./catalog.pt-BR.md) |

# Project catalog and metadata

*Project registration, metadata and catalog validation.*

</div>

<div align="center">

[Ownership](#ownership) · [Validation](#validation) · [Contact](#contact)

</div>

---

<a id="ownership"></a>

## Ownership

`config/projects.json` in the consumer is schema v2: an ordered list of `{path, featured}` records. The path identifies the collection and project; there is no duplicate category or slug field. The registry is the sole membership and featured-order input. No implicit directory discovery.

Each registered project has `project.json` (schema v1 for catalog-only entries; v2 for real reports): bilingual `name`, `description`, topic entries (`id`, bilingual `label`), canonical technology IDs, bilingual `documentation` paths and optional `notebook` (null when absent). Existing English titles/descriptions are preserved verbatim. The project owns these metadata, not EP Brand. Technology definitions and ordering belong to `config/badges.json` and `tools/badge_catalog.py`; no duplicate visual metadata. Repeated topic IDs must have identical labels. `en` and `pt-BR` are both mandatory. Documentation and notebook paths are relative to the project and identify existing files; a reference is not authorization to publish its contents.

`tools/catalog.py` validates the two schemas, registered paths, JSON uniqueness, locale parity, canonical technology IDs and file references. Generic JSON, field, bilingual value and local-file validation are supplied by [validation.py](validation.md); project schemas and registry policy stay in the catalog. It returns ordered validated records to the [builder](builder.md). Unknown fields, duplicates, traversal and symlinks are rejected. It does not choose public routes, copy assets, render pages or execute analytical code. The structural builder and routing module already validate declared page routes and report section navigation. For real reports v2 additionally requires ordered `sections` (unique ID, bilingual label/title, optional description) and a `report` declaration. See the [generic report contract](report_content.md) for composition and explicit files/charts; do not invent paths to absent reports.

Build dependencies are pinned in root `requirements.txt`; `requirements_test.txt` includes those pins and the additional browser-test packages. Chromium remains a separate system dependency. Version-pinned consumption and the explicit page plan are documented in [the builder contract](builder.md), not in the registry. The active publication plan declares the Landing and Bike Sharing report; Hangman is deferred and not an active consumer. Deployment remains pending.

<p align="right"><sub><a href="#readme-top">↑ Back to top</a></sub></p>

---

<a id="validation"></a>

## Validation

Run `python3 -B tests/test_catalog.py` from EP Brand (isolated fixtures in `~/Downloads`). For real metadata, call `load_projects` with the consumer root. The architectural validation in `tests/support.py` requires the first-party source header to contain `Responsibility:` and `Boundaries:` in English; JSON ownership is documented here instead of using invalid comments.

Every v2 project declares a unique `translation_namespace` (lowercase slug; `page`, `section`, `project`, `landing` are reserved). The registry rejects duplicate namespaces; project-owned dictionary and metric keys must begin with `content.<namespace>.`. Generated page keys and shared messages retain their existing owners.

<p align="right"><sub><a href="#readme-top">↑ Back to top</a></sub></p>

---

<a id="contact"></a>

<!-- EP-FOOTER:START -->
## Contact

<div align="center">

<a href="https://eduardojr-pereira.github.io/data-science-portfolio/"><img src="https://raw.githubusercontent.com/eduardojr-pereira/ep-brand-assets/main/assets/logos/logo_initials.png" alt="EP logo" height="90"></a>

Let's connect and exchange ideas and opportunities.

<a href="mailto:eduardojr.pereira@gmail.com"><img src="https://raw.githubusercontent.com/eduardojr-pereira/ep-brand-assets/main/assets/icons/gmail_icon.svg" alt="Email" height="27"></a>&nbsp;&nbsp;
<a href="https://www.linkedin.com/in/eduardo-jr-pereira/"><img src="https://raw.githubusercontent.com/eduardojr-pereira/ep-brand-assets/main/assets/icons/linkedin_icon.svg" alt="LinkedIn" height="27"></a>&nbsp;&nbsp;
<a href="https://github.com/eduardojr-pereira"><img src="https://raw.githubusercontent.com/eduardojr-pereira/ep-brand-assets/main/assets/icons/github_icon.svg" alt="GitHub" height="27"></a>&nbsp;&nbsp;
<a href="https://discord.com/users/533043855122235393"><img src="https://raw.githubusercontent.com/eduardojr-pereira/ep-brand-assets/main/assets/icons/discord_icon.svg" alt="Discord" height="27"></a>

</div>

<!-- EP-FOOTER:END -->
