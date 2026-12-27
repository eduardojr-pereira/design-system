<a id="readme-top"></a>

<p align="center"><a href="./README.pt-BR.md">Ler em português</a></p>

<div align="center">

# Design System

*Visual identity, shared components and presentation infrastructure for the EP ecosystem.*

</div>

<div align="center">

[Overview](#overview) · [Visual Identity](#visual-identity) · [Technical Documentation](#technical-documentation) · [Directory Structure](#directory-structure) · [Usage and Integration](#usage-and-integration)  
[Testing and Validation](#testing-and-validation) · [Related Repositories](#related-repositories) · [License](#license)

</div>

---

<a id="overview"></a>

### Overview

Design System is the canonical source of visual identity and shared presentation infrastructure for the EP ecosystem. It centralizes design tokens, typography, themes, bilingual interface mechanisms, visual assets, components and renderers for the interactive portfolio, project reports and professional READMEs.

Consuming projects retain their own data, analyses and project-specific content. Shared components are maintained here rather than duplicated across repositories.

Institutional infrastructure includes a contact service, disabled in the institutional configuration and deployed independently of static page composition.

---

<a id="visual-identity"></a>

### Visual Identity

The institutional identity combines the EP logo, graphite and copper, Manrope and Inter typography, icons and animation. Analytical colour encoding is independent of branding.

<div align="center">

<img src="./assets/logos/logo_initials.png" width="64" alt="EP logo" />

</div>

See the [identity and typography tokens](./styles/foundations.css).

- [Animation Library](./docs/animations.md#english)
- [Badge Library](./docs/badges.md#english)

---

<a id="ecosystem-documentation"></a>

<a id="shared-components"></a>

<a id="technical-documentation"></a>

### Technical Documentation

The documents describe the architecture, responsibilities and current contracts. Browse the [documentation directory](./docs/) and the categories below.

<details>
<summary><strong>Architecture & Build</strong></summary>

| Component | Source | Responsibility |
|---|---|---|
| [Builder](./docs/builder.md#english) | [`builder.py`](./tools/builder.py) · [`resources.py`](./tools/resources.py) · [`routing.py`](./tools/routing.py) · [`base.html`](./templates/base.html) | Static composition, resources and routes. |
| [Catalogue](./docs/catalog.md#english) | [`catalog.py`](./tools/catalog.py) · [`schemas/`](./schemas/) | Project registration and metadata. |
| [Validation](./docs/validation.md#english) | [`validation.py`](./tools/validation.py) · [`check_schemas.py`](./tools/check_schemas.py) | Build contracts and schema validation. |

</details>

<details>
<summary><strong>Shared Components</strong></summary>

| Component | Source | Responsibility |
|---|---|---|
| [Layout](./docs/layout.md#english) | [`layout.css`](./styles/layout.css) | Responsive grid and containers. |
| [Editorial](./docs/editorial.md#english) | [`editorial.html`](./components/web/editorial.html) · [`editorial.css`](./styles/editorial.css) | Typography, hierarchy and project introduction. |
| [Buttons & Actions](./docs/buttons.md#english) | [`buttons.html`](./components/web/buttons.html) · [`buttons.css`](./styles/buttons.css) · [`buttons.js`](./scripts/buttons.js) | Action controls and localized notices. |
| [Cards & Interactive](./docs/interactive.md#english) | [`interactive.html`](./components/web/interactive.html) · [`interactive.css`](./styles/interactive.css) · [`interactive.js`](./scripts/interactive.js) | Cards, filters and catalogue interaction. |
| [Disclosure & Search](./docs/disclosure.md#english) | [`disclosure.html`](./components/web/disclosure.html) · [`disclosure.css`](./styles/disclosure.css) · [`links.css`](./styles/links.css) · [`disclosure.js`](./scripts/disclosure.js) | Reusable disclosure and search controls. |
| [Navigation](./docs/navigation.md#english) | [`navigation.html`](./components/web/navigation.html) · [`links.css`](./styles/links.css) · [`navigation.js`](./scripts/navigation.js) | Links, menus and navigation states. |
| [Header & Footer](./docs/shell.md#english) | [`header.html`](./components/web/header.html) · [`footer.html`](./components/web/footer.html) · [`header.css`](./styles/header.css) · [`footer.css`](./styles/footer.css) · [`navigation.js`](./scripts/navigation.js) | Shared shell, social navigation. |

</details>

<details>
<summary><strong>Presentation & Motion</strong></summary>

| Component | Source | Responsibility |
|---|---|---|
| [Presentation](./docs/presentation.md#english) | [`presentation.py`](./tools/presentation.py) · [`ui.json`](./config/ui.json) · [`localization.html`](./components/web/localization.html) · [`theme.js`](./scripts/theme.js) · [`i18n.js`](./scripts/i18n.js) · [`assets.js`](./scripts/assets.js) | Shared theme, locale and resource services. |
| [Motion](./docs/motion.md#english) | [`motion.html`](./components/web/motion.html) · [`motion.css`](./styles/motion.css) · [`scroll_trigger.js`](./scripts/scroll_trigger.js) | Transitions, entry animations and reduced motion. |

<a id="themes-and-internationalization"></a>

- **Themes:** light and dark, with shared semantic tokens in [Foundations](./styles/foundations.css).
- **Persistence:** the [theme controller](./scripts/theme.js) preserves a single preference.
- **Internationalization:** English and Brazilian Portuguese, via [i18n](./scripts/i18n.js) and [shared keys](./config/translations.json), with validated local translations.
- **Localization:** text, accessible attributes, SVG and dynamic messages; translation preserves component state.
- **Assets:** the [loader](./scripts/assets.js) resolves paths, variants and animations from the same version.
- **Charts:** the [Plotly adapter](./docs/plotly.md#english) integrates theme and locale without changing analytical values.
- **Technical contract:** [presentation services](./docs/presentation.md#english).

</details>

<details>
<summary><strong>Analytical Reports</strong></summary>

| Component | Source | Responsibility |
|---|---|---|
| [Analytical](./docs/analytical.md#english) | [`analytical.html`](./components/web/analytical.html) · [`analytical.css`](./styles/analytical.css) | Metrics, evidence compositions and tables. |
| [Plotly](./docs/plotly.md#english) | [`plotly.html`](./components/web/plotly.html) · [`plotly.css`](./styles/plotly.css) · [`plotly.js`](./scripts/plotly.js) | Chart presentation and localization. |
| [Report Content](./docs/report_content.md#english) | [`report_content.py`](./tools/report_content.py) · [`report.html`](./templates/report.html) · [`hero_projects.html`](./components/web/hero_projects.html) | Project-owned content and authorized evidence. |
| [Report Sections](./docs/report_sections.md#english) | [`report_sections.html`](./components/web/report_sections.html) · [`report_sections.css`](./styles/report_sections.css) | Conclusions, outputs and references. |

</details>

<details>
<summary><strong>Institutional Services</strong></summary>

| Component | Source | Responsibility |
|---|---|---|
| [Landing](./docs/landing.md#english) | [`landing.py`](./tools/landing.py) · [`landing.html`](./templates/landing.html) · [`landing_content.html`](./templates/landing_content.html) · [`landing.css`](./styles/landing.css) · [`landing.js`](./scripts/landing.js) | Institutional page composition. |
| [Contact Service](./docs/contact.md#english) | [`contact.js`](./scripts/contact.js) · [`services/contact/`](./services/contact/) | Form validation, abuse prevention and authenticated message delivery. |

</details>

---

<a id="directory-structure"></a>

### Directory Structure

The tree lists the repository files; ignored files and local builds are excluded.

<details>
<summary><strong>Repository tree</strong></summary>

```text
design-system/
├── .gitignore
├── CONTRIBUTING.md
├── LICENSE.md
├── LICENSE.pt-BR.md
├── README.md
├── README.pt-BR.md
├── SECURITY.md
├── requirements.txt
├── .github/
│   ├── dependabot.yml
│   ├── validation/
│   │   └── requirements.txt
│   └── workflows/
│       └── ci.yml
├── assets/
│   ├── media_provenance.json
│   ├── animations/
│   │   ├── lottie_about_graphite.json
│   │   ├── lottie_award_graphite.json
│   │   ├── lottie_checkbox_v1_orange.json
│   │   ├── lottie_discord_graphite.json
│   │   ├── lottie_github_graphite.json
│   │   ├── lottie_gmail_graphite.json
│   │   ├── lottie_hamburger_universal.json
│   │   ├── lottie_home_graphite.json
│   │   ├── lottie_initials.json
│   │   ├── lottie_knowledge_graphite.json
│   │   ├── lottie_linkedin_graphite.json
│   │   ├── lottie_projects_graphite.json
│   │   └── lottie_search_to_x_graphite.json
│   ├── badges/
│   │   ├── contributions/
│   │   │   ├── issues_open.svg
│   │   │   └── prs_welcome.svg
│   │   ├── licenses/
│   │   │   ├── cc_by_4_0_data.svg
│   │   │   ├── cc_by_nc_4_0.svg
│   │   │   ├── cc_by_sa_4_0_data.svg
│   │   │   └── mit.svg
│   │   └── security/
│   │       ├── codeql_enabled.svg
│   │       ├── dependabot_enabled.svg
│   │       └── private_reporting_enabled.svg
│   ├── cv/
│   │   ├── eduardo_pereira_cv_en.pdf
│   │   └── eduardo_pereira_cv_pt_br.pdf
│   ├── fonts/
│   │   ├── inter/
│   │   │   ├── Inter-Italic.ttf
│   │   │   └── Inter.ttf
│   │   └── manrope/
│   │       └── Manrope.ttf
│   ├── icons/
│   │   ├── discord_icon.svg
│   │   ├── github_icon.svg
│   │   ├── gmail_icon.svg
│   │   └── linkedin_icon.svg
│   ├── images/
│   │   ├── about_approach.webp
│   │   ├── about_journey.webp
│   │   ├── about_knowledge.webp
│   │   ├── contact_base.webp
│   │   ├── contact_lit.webp
│   │   ├── cta_poster.webp
│   │   └── portrait.webp
│   ├── linkedin_profile/
│   │   ├── banner_linkedin_1584x396.png
│   │   ├── perfil_gray.png
│   │   ├── thumb_ds_portfolio.png
│   │   ├── thumb_github.png
│   │   └── thumb_knowledge_base.png
│   ├── logos/
│   │   ├── favicon.png
│   │   ├── logo_initials.png
│   │   └── webclip.png
│   ├── open_graph/
│   │   ├── og_bike_sharing.jpg
│   │   ├── og_default.jpg
│   │   └── og_landing.jpg
│   ├── vendor/
│   │   ├── lottie/
│   │   │   └── lottie.min.js
│   │   └── plotly/
│   │       ├── plotly.min.js
│   │       └── pt-BR.json
│   └── videos/
│       └── cta_video.mp4
├── components/
│   └── web/
│       ├── analytical.html
│       ├── animated_icons.html
│       ├── badges.html
│       ├── buttons.html
│       ├── disclosure.html
│       ├── editorial.html
│       ├── footer.html
│       ├── header.html
│       ├── hero_projects.html
│       ├── interactive.html
│       ├── localization.html
│       ├── motion.html
│       ├── navigation.html
│       ├── plotly.html
│       └── report_sections.html
├── config/
│   ├── badges.json
│   ├── brand.json
│   ├── institutional.json
│   ├── navigation.json
│   ├── translations.json
│   └── ui.json
├── docs/
│   ├── analytical.md
│   ├── animations.md
│   ├── badges.md
│   ├── builder.md
│   ├── builder.pt-BR.md
│   ├── buttons.md
│   ├── catalog.md
│   ├── contact.md
│   ├── disclosure.md
│   ├── editorial.md
│   ├── interactive.md
│   ├── landing.md
│   ├── layout.md
│   ├── motion.md
│   ├── navigation.md
│   ├── plotly.md
│   ├── presentation.md
│   ├── report_content.md
│   ├── report_sections.md
│   ├── shell.md
│   └── validation.md
├── schemas/
│   ├── project.schema.json
│   ├── project_translations.schema.json
│   ├── registry.schema.json
│   └── site_plan.schema.json
├── scripts/
│   ├── animated_icons.js
│   ├── assets.js
│   ├── buttons.js
│   ├── contact.js
│   ├── disclosure.js
│   ├── i18n.js
│   ├── interactive.js
│   ├── landing.js
│   ├── navigation.js
│   ├── plotly.js
│   ├── scroll_trigger.js
│   └── theme.js
├── services/
│   └── contact/
│       ├── apps_script/
│       │   ├── Code.gs
│       │   └── appsscript.json
│       └── cloudflare/
│           ├── worker.js
│           └── wrangler.jsonc
├── styles/
│   ├── analytical.css
│   ├── animated_icons.css
│   ├── badges.css
│   ├── buttons.css
│   ├── disclosure.css
│   ├── editorial.css
│   ├── footer.css
│   ├── foundations.css
│   ├── header.css
│   ├── interactive.css
│   ├── landing.css
│   ├── layout.css
│   ├── legal.css
│   ├── links.css
│   ├── motion.css
│   ├── plotly.css
│   └── report_sections.css
├── templates/
│   ├── base.html
│   ├── landing.html
│   ├── landing_content.html
│   ├── legal.html
│   └── report.html
├── tests/
│   ├── support.py
│   ├── test_analytical.py
│   ├── test_badges.py
│   ├── test_builder.py
│   ├── test_buttons.py
│   ├── test_catalog.py
│   ├── test_contact_backend.cjs
│   ├── test_contact_layout.py
│   ├── test_contact_runtime.cjs
│   ├── test_cv.py
│   ├── test_editorial.py
│   ├── test_interactive.py
│   ├── test_legal.py
│   ├── test_motion.py
│   ├── test_navigation.py
│   ├── test_plotly.py
│   ├── test_presentation.py
│   ├── test_report_content.py
│   ├── test_report_content_browser.py
│   ├── test_report_sections.py
│   ├── test_resources.py
│   ├── test_routing.py
│   ├── test_shell.py
│   └── test_validation.py
└── tools/
    ├── badge_catalog.py
    ├── builder.py
    ├── catalog.py
    ├── check_schemas.py
    ├── institutional.py
    ├── landing.py
    ├── presentation.py
    ├── project_evidence.py
    ├── report_content.py
    ├── resources.py
    ├── routing.py
    └── validation.py
```

</details>

- `assets/` — Visual identity resources and fonts.
- `components/` — Canonical Jinja macros.
- `config/` — Institutional data, catalogues and dependency order.
- Project registry and per-project metadata: see [catalog contract](./docs/catalog.md#english). Build-time Python dependencies are pinned in [`requirements.txt`](./requirements.txt); institutional validation dependencies are declared in [`.github/validation/requirements.txt`](./.github/validation/requirements.txt); analytical dependencies remain project-owned.
- `docs/` — Bilingual technical contracts and the analytical palette preview.
- `scripts/` and `styles/` — Shared behavior and presentation.
- `schemas/` — JSON contracts for catalogs, project metadata, translations, charts and site plans.
- `templates/` and `tools/` — Static composition and build-time infrastructure.
- `services/` — External service implementations and deployment contracts.
- `tests/` — Component tests with shared infrastructure.

---

<a id="usage-and-integration"></a>

### Usage and Integration

Consumers retain project-specific data, analyses and content. Consult the [builder contract](./docs/builder.md#immutable-consumption), [project catalog](./docs/catalog.md#english), [presentation services](./docs/presentation.md#english), [profile and sharing assets](./docs/presentation.md#profile-and-sharing-assets) and [contact service integration](./docs/contact.md#english). The [validation guide](./docs/validation.md#integrated-validation-and-release-gates) describes setup and release gates. Check consumers before renaming resources; local generation does not publish changes.

---

<a id="testing-and-validation"></a>

### Testing and Validation

The [validation guide](./docs/validation.md#integrated-validation-and-release-gates) describes isolated environment setup, local tests and the integrated gate. CI validates contracts and saved evidence (without fitting models or executing notebooks); it does not publish changes. Technical checks do not replace visual and functional publication acceptance.

---

<a id="related-repositories"></a>

### Related Repositories

| Repository | Role |
|---|---|
| [Data Science Portfolio](https://github.com/eduardojr-pereira/data-science-portfolio) | Applied projects, interactive portfolio and project reports. |
| [Data Science Knowledge Base](https://github.com/eduardojr-pereira/data-science-knowledge-base) | Study notebooks, guides and technical reference materials. |

---

<a id="license"></a>

### License

The following terms apply only to material for which the author holds the necessary rights.

<table>
<tr><td align="center" valign="middle"><a href="./LICENSE.md#mit"><img src="./assets/badges/licenses/mit.svg" alt="MIT"></a></td><td valign="middle"><strong>Source code</strong> | Original scripts, components, renderers and tests.</td></tr>
<tr><td align="center" valign="middle"><a href="./LICENSE.md#cc-by-nc-4-0"><img src="./assets/badges/licenses/cc_by_nc_4_0.svg" alt="CC BY-NC 4.0"></a></td><td valign="middle"><strong>Documentation</strong> | Original technical and editorial content.</td></tr>
<tr><td align="center" valign="middle"><a href="./LICENSE.md#brand-identity">All rights reserved</a></td><td valign="middle"><strong>EP visual identity</strong> | Original institutional brand assets; no automatic permission for reuse or redistribution.</td></tr>
<tr><td align="center" valign="middle">Third-party terms</td><td valign="middle"><strong>External assets</strong> | Original licenses and permissions remain applicable.</td></tr>
</table>

<a id="scientific-colour-maps--mit-license"></a>

Scientific Colour Maps 9.0.0 — Fabio Crameri: see the [MIT terms, credits and provenance](./LICENSE.md#scientific-colour-maps). The [third-party notices](./LICENSE.md#third-party-notices) collect the remaining attributions and exceptions.

> [!WARNING]
> Third-party icons, trademarks, animations, libraries and colour maps retain their respective rights and license terms. Review provenance, redistribution rights and applicable notices before publication.
