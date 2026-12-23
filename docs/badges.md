<a id="readme-top"></a>

<p align="center"><a href="../README.md#technical-documentation">← Technical Documentation</a> | <a href="./badges.pt-BR.md">Ler em português</a></p>

<div align="center">

# EP Badge Library

*Visual specifications, usage, provenance and maintenance of the shared badge library.*

</div>

<div align="center">

[Overview](#overview) · [Visual specification](#visual-specification) · [Usage and maintenance](#usage-and-maintenance) · [Catalog, sources and rights review](#catalog-sources-and-rights-review)  
[Licensing and third-party attribution](#licensing-and-third-party-attribution) · [Website integration](#website-integration) · [Category rules](#category-rules)  
[Contact](#contact)

</div>

---

<a id="overview"></a>

### Overview

The library contains nine static SVGs: four licence, two contribution and three security badges. Technologies use native Markdown or textual labels; evidenced statuses use text. Topics and Methods remain HTML/CSS. Third-party rights review is separate from technical validation.

<p align="right"><sub><a href="#readme-top">↑ Back to top</a></sub></p>

---

<a id="visual-specification"></a>

### Visual specification

All four licence SVGs use 232 × 24 px, two equal 116 px panels, 11 px medium text, 3 px corner radius, and a thin neutral border. The left panel is white with black text; the right panel is black with white text. The same SVG is used in both themes.

Contribution and security badges retain the 24 px height, 11 px medium text and 3 px corner radius. Width follows the text, with nominal horizontal padding of 12 px per side. The left panel is white; the right panel uses `#245B78` for contributions and `#594568` for security.

<p align="right"><sub><a href="#readme-top">↑ Back to top</a></sub></p>

---

<a id="usage-and-maintenance"></a>

### Usage and maintenance

`config/badges.json` retains text-only technology IDs and labels and the four licence records. `tools/badge_catalog.py` derives paths only for licences. Keep the declared order. Use inline code above the purpose in a blockquote in individual READMEs; place the dependency note separately. Status results are text, not images. Reuse the original licence paths and legal destinations. No generator or theme variants.

The five institutional badges are intended for Markdown documentation. They are excluded from the report catalog and resource allowlist. Use natural line wrapping without non-breaking spaces. The reference visual gap is 8 px. Security labels indicate enabled settings, not the absence of vulnerabilities.

<p align="right"><sub><a href="#readme-top">↑ Back to top</a></sub></p>

---

<a id="catalog-sources-and-rights-review"></a>

### Catalog, sources and rights review

The EP typographic compositions retain declared authorship; technology names belong to their respective owners. See [third-party notices](../LICENSE.md#third-party-notices).

<details>
<summary><strong>Badge catalog and rights review</strong></summary>

| ID | Colour | Category |
|---|---|---|
| `cc_by_4_0_data` | ![CC BY 4.0](../assets/badges/licenses/cc_by_4_0_data.svg) | licenses |
| `cc_by_nc_4_0` | ![CC BY-NC 4.0](../assets/badges/licenses/cc_by_nc_4_0.svg) | licenses |
| `cc_by_sa_4_0_data` | ![CC BY-SA 4.0](../assets/badges/licenses/cc_by_sa_4_0_data.svg) | licenses |
| `mit` | ![MIT](../assets/badges/licenses/mit.svg) | licenses |
| `issues_open` | ![Issues — Open](../assets/badges/contributions/issues_open.svg) | contributions |
| `prs_welcome` | ![PRs — Welcome](../assets/badges/contributions/prs_welcome.svg) | contributions |
| `codeql_enabled` | ![CodeQL — Enabled](../assets/badges/security/codeql_enabled.svg) | security |
| `dependabot_enabled` | ![Dependabot — Enabled](../assets/badges/security/dependabot_enabled.svg) | security |
| `private_reporting_enabled` | ![Private Reporting — Enabled](../assets/badges/security/private_reporting_enabled.svg) | security |

</details>

<p align="right"><sub><a href="#readme-top">↑ Back to top</a></sub></p>

---

<a id="licensing-and-third-party-attribution"></a>

### Licensing and third-party attribution

Third-party technology names and trademarks belong to their respective owners. Technology identification uses text, without graphical badges. Technology identification does not imply endorsement, sponsorship or affiliation.

Third-party artwork attribution (not dependencies of typographic generation):

- [Devicon](https://github.com/devicons/devicon/blob/master/LICENSE)
  — MIT.
- [Simple Icons](https://github.com/simple-icons/simple-icons/blob/develop/LICENSE.md)
  — CC0 1.0, subject to individual brand restrictions.
- [Markdown Mark](https://github.com/dcurtis/markdown-mark)
  — CC0 1.0.
- [HTML5 Logo](https://www.w3.org/html/logo/)
  — CC BY 3.0, attributed to W3C.
- Other technology marks retain their respective rights and terms.

EP repository licenses:

- [Code — MIT](../LICENSE.md#mit)
- [Original documentation — CC BY-NC 4.0](../LICENSE.md#cc-by-nc-4-0)
- [EP visual identity](../LICENSE.md#brand-identity)

Third-party artwork is not relicensed under the EP licenses.
Source attribution does not constitute a grant of additional rights.

<p align="right"><sub><a href="#readme-top">↑ Back to top</a></sub></p>

---

<a id="website-integration"></a>

### Website integration

The shared `badges(items)` macro renders licence images and their legal links; `method_badges(items)` renders informational text. The builder publishes only explicitly selected licence paths. Technology labels are text in the catalogue and report. Keep language bindings and legal destinations. Verify text fit and both themes before publication. Use only active license IDs in `report.badges` and their catalog paths in `report_badges`. Authorized SVG evidence is declared separately.

<p align="right"><sub><a href="#readme-top">↑ Back to top</a></sub></p>

---

<a id="category-rules"></a>

### Category rules

| Category | Presentation | SVGs |
|---|---|---:|
| Technologies | Text, ordered by declared ID | 0 |
| Licenses | Graphical legal links; code/content and dataset scope | 4 |
| Contributions | Documentation badges | 2 |
| Security | Documentation badges for enabled settings | 3 |
| Status | Text, evidenced results only | 0 |
| Topics | Text links | 0 |
| Methods | Informational HTML/CSS tags | 0 |

`technology_ids(ids)` validates and deduplicates textual IDs, preserving order. `active_entry(id)` resolves catalog metadata; only licence records have a path. Preserve distinct Apache Spark and PySpark IDs. The report resource allowlist rejects non-licence SVGs. Data licences do not imply a licence for authored code or content.

Run `python tests/test_badges.py` for static geometry, contrast and browser controls; validate actual consumers before coordinated publication. Maintain SVG files directly; no generation during builds.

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
