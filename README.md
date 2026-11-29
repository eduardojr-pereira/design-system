<a id="readme-top"></a>

<div align="center">

| [English](./README.md) · [Português](./README.pt-BR.md) |

# EP Brand Assets

*Visual identity, shared components and presentation infrastructure for the EP ecosystem.*

</div>

<div align="center">

[Overview](#overview) · [Visual Identity](#visual-identity) · [Shared Components](#shared-components) · [Themes and Internationalization](#themes-and-internationalization) · [Colour System](#ep-analytical-colour-system)  

[Ecosystem Documentation](#ecosystem-documentation) · [Directory Structure](#directory-structure) · [Usage and Integration](#usage-and-integration) · [Testing and Validation](#testing-and-validation) · [Related Repositories](#related-repositories)  
[License](#license) · [Contact](#contact)

</div>

---

<a id="overview"></a>

## Overview

EP Brand Assets is the canonical source of visual identity and shared presentation infrastructure for the EP ecosystem. It centralizes design tokens, typography, themes, bilingual interface mechanisms, visual assets, components and renderers for the interactive portfolio, project reports and professional READMEs.

Consuming projects retain their own data, analyses and project-specific content. Shared components are maintained here rather than duplicated across repositories.

---

<a id="visual-identity"></a>

## Visual Identity

The identity uses the EP logo, institutional graphite and copper palette, shared typography, social icons and Lottie animations. The institutional palette is distinct from the analytical colour system.

| Asset | Preview | File |
|---|---|---|
| EP logo | <img src="assets/logos/logo_initials.png" width="64" alt="EP logo" /> | [`logo_initials.png`](./assets/logos/logo_initials.png) |
| GitHub | <img src="assets/icons/github_icon.svg" width="26" alt="GitHub" /> | [`github_icon.svg`](./assets/icons/github_icon.svg) |
| LinkedIn | <img src="assets/icons/linkedin_icon.svg" width="26" alt="LinkedIn" /> | [`linkedin_icon.svg`](./assets/icons/linkedin_icon.svg) |
| Email | <img src="assets/icons/gmail_icon.svg" width="26" alt="Email" /> | [`gmail_icon.svg`](./assets/icons/gmail_icon.svg) |
| Discord | <img src="assets/icons/discord_icon.svg" width="26" alt="Discord" /> | [`discord_icon.svg`](./assets/icons/discord_icon.svg) |

See [animations](./assets/animations/) and [theme tokens](./styles/foundations.css).

The animation library includes the following Lottie assets used by the editorial layout:

| Animation | Application | Variants |
|---|---|---|
| Award | Selected Projects | [Graphite](./assets/animations/lottie_award_graphite.json) · [White](./assets/animations/lottie_award_white.json) · [Copper](./assets/animations/lottie_award_copper.json) |
| Search-to-X | About Me panel controls | [Graphite](./assets/animations/lottie_search_to_x_graphite.json) · [White](./assets/animations/lottie_search_to_x_white.json) · [Copper](./assets/animations/lottie_search_to_x_copper.json) |

### Badge Library

The centralized library contains 56 SVGs: 47 technologies, 3 licenses and 6 statuses. New reports use Topic text links and informational Method tags. The canonical generator is `tools/render_badges.py`. See the [badge library documentation](./docs/badges.md).

> [!NOTE]
> The Landing and the Bike Sharing report use the shared infrastructure. Their local integration has been accepted, and the integrated licensing migration passed build and browser tests. Deployment of the current site revision and public validation remain pending. Third-party rights reviews remain separate from technical acceptance.

<p align="right"><sub><a href="#readme-top">↑ Back to top</a></sub></p>

---

<a id="shared-components"></a>

## Shared Components

Components are maintained in EP Brand and reused where relevant. The canonical [builder](./docs/builder.md) and structural templates compose the Landing and the Bike Sharing report. Consumer-specific content remains in the Portfolio repository.

| Component | Source |
|---|---|
| Institutional configuration | [`config/brand.json`](./config/brand.json) |
| Web components: cards, buttons, links, navigation and controls | [`components/web/`](./components/web/) |
| Bilingual Markdown footers | [`components/markdown/`](./components/markdown/) |
| Shared scripts and interactions | [`scripts/`](./scripts/) |
| Dependency order | [`config/ui.json`](./config/ui.json) |
| Shared translations | [`config/translations.json`](./config/translations.json) |
| Presentation preparation | [`tools/presentation.py`](./tools/presentation.py) |
| Shared build-time validation | [`tools/validation.py`](./tools/validation.py) |
| Plotly adapter | [Integration and validation](./docs/plotly.md) |
| Disclosure and search | [Shared control contract](./docs/disclosure.md) |
| Regression tests | [`tests/`](./tests/) |

<p align="right"><sub><a href="#readme-top">↑ Back to top</a></sub></p>

---

<a id="themes-and-internationalization"></a>

## Themes and Internationalization

The palette and typography are centralized in [Foundations](./styles/foundations.css). Light and dark themes are defined by CSS tokens. Shared motion tokens and generic animations live in [Motion](./styles/motion.css). Loading order is declared in [config/ui.json](./config/ui.json).

The [theme controller](./scripts/theme.js) resolves and persists a single preference. [Internationalization](./scripts/i18n.js) binds text, accessible attributes, SVG labels and dynamic messages using [shared keys](./config/translations.json) and validated local translations. The [asset loader](./scripts/assets.js) resolves paths, variants and animations from the same library version. Translation does not reset component state. See the [technical contract](./docs/presentation.md). The [canonical Header and Footer](./docs/shell.md) consume these same services and shared components. The [Plotly adapter](./docs/plotly.md) is integrated into the Bike Sharing report.

<p align="right"><sub><a href="#readme-top">↑ Back to top</a></sub></p>

---

<a id="ep-analytical-colour-system"></a>

## Colour System

The Colour System separates visual encoding of data from institutional branding. Choose the class according to the data semantics, then the appropriate representation, contrast and redundant visual encoding.

| Class | Primary | Secondary | Specialized |
|---|---|---|---|
| Categorical | EP Muted Pastel | EP LipariS Adapted | — |
| Sequential | Nuuk | Lipari | — |
| Diverging | Vik | Delphi | Ston |
| Multi-sequential | Fes | — | — |
| Cyclic | VikO | — | — |

![Nine analytical palettes; categorical variants in both themes and seven continuous scales](./docs/colormaps-preview.svg)

> [!WARNING]
> - **Source of Truth:** The palette preview is generated directly from [config/colormaps.json](./config/colormaps.json), the canonical colour configuration.
> - **Origin and Attribution:** Continuous scales use Scientific Colour Maps 9.0.0 by Fabio Crameri. EP LipariS Adapted is a custom adaptation, not an official scale. See the [methodology and attribution](./docs/colormaps.md) and [MIT license](./LICENSE.md#scientific-colour-maps).
> - **Accessibility:** Categorical palettes require complementary visual cues, such as markers, line styles, patterns or labels. Colour contrast alone does not guarantee accessibility.
> - **Technical Integration:** The [Plotly adapter](./docs/plotly.md) consumes the canonical colour configuration for the 16 charts in the Bike Sharing report.

<p align="right"><sub><a href="#readme-top">↑ Back to top</a></sub></p>

---

<a id="ecosystem-documentation"></a>

## Ecosystem Documentation

Technical contracts are maintained in this repository. Each document describes its own responsibility and has a counterpart in the other language.

### Architecture and build

| Document | Responsibility |
|---|---|
| [Static builder contract](./docs/builder.md) | Static page composition, resource distribution and structural validation. |
| [Project catalog and metadata](./docs/catalog.md) | Project registration, metadata and catalog validation. |
| [Shared build-time validation](./docs/validation.md) | Shared structural checks, schema validation and build-time contracts. |
| [Themes, internationalization and shared assets](./docs/presentation.md) | Canonical theme, locale and shared resource services. |

### Design system

| Document | Responsibility |
|---|---|
| [Style Guide](./docs/style-guide.md) | Component demonstration, editorial reference and local review. |
| [Canonical editorial layout](./docs/layout.md) | Responsive editorial containers, grids and typography resources. |
| [Motion Library](./docs/motion.md) | Shared entry animations, transitions and motion preferences. |
| [Animation authorship and provenance](./docs/animations.md) | Authorship, provenance and integration of shared animation artwork. |
| [EP Badge Library](./docs/badges.md) | Visual specifications, usage, provenance and maintenance of the shared badge library. |

### Shared components

| Document | Responsibility |
|---|---|
| [Header and Footer](./docs/shell.md) | Shared header and footer composition, ownership and validation. |
| [Links & Navigation](./docs/navigation.md) | Shared links, navigation controls and contextual interaction states. |
| [Buttons & Actions](./docs/buttons.md) | Shared action controls, interaction contracts and localized notices. |
| [Cards & Interactive Components](./docs/interactive.md) | Project cards, catalog interactions and consumer integration. |
| [Shared disclosure and search](./docs/disclosure.md) | Reusable disclosure rows, search controls and contextual interaction states. |
| [Editorial components](./docs/editorial.md) | Shared editorial hierarchy, typography and project introduction composition. |

### Analytical presentation

| Document | Responsibility |
|---|---|
| [Analytical components](./docs/analytical.md) | Shared report primitives for metrics, evidence compositions and editorial tables. |
| [Colour System](./docs/colormaps.md) | Semantic colour classification, palette selection and analytical applications. |
| [Plotly presentation adapter](./docs/plotly.md) | Chart integration, localization, theme adaptation and validation. |

### Consumer integration

| Document | Responsibility |
|---|---|
| [Landing integration](./docs/landing.md) | Institutional page composition, configuration and shared interaction contracts. |
| [Generic report consumer contract (schema v2)](./docs/report-content.md) | Project-owned report content, metadata and authorized evidence resources. |
| [Report sections](./docs/report-sections.md) | Reusable report sections, conclusions, references and evidence navigation. |

<p align="right"><sub><a href="#readme-top">↑ Back to top</a></sub></p>

---

<a id="directory-structure"></a>

## Directory Structure

The tree below lists all tracked paths; ignored files and local builds are not included.

<details>
<summary><strong>Repository tree</strong></summary>

```text
ep-brand-assets/
├── assets/
│   ├── animations/
│   │   ├── lottie-checkbox-v1-orange.json
│   │   ├── lottie_about_copper.json
│   │   ├── lottie_about_graphite.json
│   │   ├── lottie_about_white.json
│   │   ├── lottie_award_copper.json
│   │   ├── lottie_award_graphite.json
│   │   ├── lottie_award_white.json
│   │   ├── lottie_discord_copper.json
│   │   ├── lottie_discord_graphite.json
│   │   ├── lottie_discord_white.json
│   │   ├── lottie_github_copper.json
│   │   ├── lottie_github_graphite.json
│   │   ├── lottie_github_white.json
│   │   ├── lottie_gmail_copper.json
│   │   ├── lottie_gmail_graphite.json
│   │   ├── lottie_gmail_white.json
│   │   ├── lottie_home_copper.json
│   │   ├── lottie_home_graphite.json
│   │   ├── lottie_home_white.json
│   │   ├── lottie_initials.json
│   │   ├── lottie_knowledge_copper.json
│   │   ├── lottie_knowledge_graphite.json
│   │   ├── lottie_knowledge_white.json
│   │   ├── lottie_linkedin_copper.json
│   │   ├── lottie_linkedin_graphite.json
│   │   ├── lottie_linkedin_white.json
│   │   ├── lottie_projects_copper.json
│   │   ├── lottie_projects_graphite.json
│   │   ├── lottie_projects_white.json
│   │   ├── lottie_search_to_x_copper.json
│   │   ├── lottie_search_to_x_graphite.json
│   │   └── lottie_search_to_x_white.json
│   ├── badges/
│   │   ├── licenses/
│   │   │   ├── cc_by_4_0_data.svg
│   │   │   ├── cc_by_nc_4_0.svg
│   │   │   └── mit.svg
│   │   ├── status/
│   │   │   ├── partial_en.svg
│   │   │   ├── partial_pt_br.svg
│   │   │   ├── passed_en.svg
│   │   │   ├── passed_pt_br.svg
│   │   │   ├── pending_en.svg
│   │   │   └── pending_pt_br.svg
│   │   └── technologies/
│   │       ├── adobe_after_effects.svg
│   │       ├── adobe_photoshop.svg
│   │       ├── adobe_premiere_pro.svg
│   │       ├── altair.svg
│   │       ├── anaconda.svg
│   │       ├── apache_cassandra.svg
│   │       ├── apache_hadoop.svg
│   │       ├── apache_spark.svg
│   │       ├── beautifulsoup.svg
│   │       ├── bokeh.svg
│   │       ├── css.svg
│   │       ├── dlib.svg
│   │       ├── docker_compose.svg
│   │       ├── html5.svg
│   │       ├── ipykernel.svg
│   │       ├── ipython.svg
│   │       ├── ipywidgets.svg
│   │       ├── javascript.svg
│   │       ├── joblib.svg
│   │       ├── jupyterlab.svg
│   │       ├── keras.svg
│   │       ├── markdown.svg
│   │       ├── matplotlib.svg
│   │       ├── mongodb.svg
│   │       ├── nbformat.svg
│   │       ├── nltk.svg
│   │       ├── numpy.svg
│   │       ├── onnx_runtime.svg
│   │       ├── opencv.svg
│   │       ├── openpyxl.svg
│   │       ├── pandas.svg
│   │       ├── plotly.svg
│   │       ├── polars.svg
│   │       ├── postgresql.svg
│   │       ├── pyspark.svg
│   │       ├── python.svg
│   │       ├── pytorch.svg
│   │       ├── scikit_image.svg
│   │       ├── scikit_learn.svg
│   │       ├── scipy.svg
│   │       ├── seaborn.svg
│   │       ├── spacy.svg
│   │       ├── sqlite.svg
│   │       ├── statsmodels.svg
│   │       ├── surprise.svg
│   │       ├── tensorflow.svg
│   │       └── visual_studio_code.svg
│   ├── fonts/
│   │   ├── inter/
│   │   │   ├── Inter-Italic.ttf
│   │   │   └── Inter.ttf
│   │   └── manrope/
│   │       └── Manrope.ttf
│   ├── icons/
│   │   ├── technologies/
│   │   │   ├── originals/
│   │   │   │   ├── altair.svg
│   │   │   │   ├── apache_cassandra.jpg
│   │   │   │   ├── apache_hadoop.png
│   │   │   │   ├── apache_spark.svg
│   │   │   │   ├── badge_adobe_after_effects.png
│   │   │   │   ├── badge_adobe_photoshop.png
│   │   │   │   ├── badge_adobe_premiere_pro.png
│   │   │   │   ├── badge_anaconda.svg
│   │   │   │   ├── badge_beautifulsoup.jpg
│   │   │   │   ├── badge_css.png
│   │   │   │   ├── badge_joblib.png
│   │   │   │   ├── badge_openpyxl.png
│   │   │   │   ├── badge_pypi_generic.png
│   │   │   │   ├── badge_pytorch.png
│   │   │   │   ├── badge_scikit_learn.png
│   │   │   │   ├── badge_spacy.png
│   │   │   │   ├── badge_visual_studio_code.svg
│   │   │   │   ├── bokeh.svg
│   │   │   │   ├── dlib.svg
│   │   │   │   ├── docker_compose.svg
│   │   │   │   ├── html5.svg
│   │   │   │   ├── ipython.png
│   │   │   │   ├── javascript.svg
│   │   │   │   ├── jupyterlab.svg
│   │   │   │   ├── keras.svg
│   │   │   │   ├── markdown.svg
│   │   │   │   ├── matplotlib.svg
│   │   │   │   ├── mongodb.png
│   │   │   │   ├── numpy.png
│   │   │   │   ├── onnx_runtime.svg
│   │   │   │   ├── opencv.png
│   │   │   │   ├── pandas.svg
│   │   │   │   ├── plotly.png
│   │   │   │   ├── polars.svg
│   │   │   │   ├── postgresql.png
│   │   │   │   ├── python.png
│   │   │   │   ├── scikit_image.png
│   │   │   │   ├── scipy.svg
│   │   │   │   ├── seaborn.svg
│   │   │   │   ├── sqlite.svg
│   │   │   │   ├── statsmodels.svg
│   │   │   │   └── tensorflow.png
│   │   │   ├── altair.png
│   │   │   ├── apache_cassandra.png
│   │   │   ├── apache_hadoop.png
│   │   │   ├── apache_spark.png
│   │   │   ├── badge_adobe_after_effects.png
│   │   │   ├── badge_adobe_photoshop.png
│   │   │   ├── badge_adobe_premiere_pro.png
│   │   │   ├── badge_anaconda.png
│   │   │   ├── badge_beautifulsoup.png
│   │   │   ├── badge_css.png
│   │   │   ├── badge_joblib.png
│   │   │   ├── badge_openpyxl.png
│   │   │   ├── badge_pypi_generic.png
│   │   │   ├── badge_pytorch.png
│   │   │   ├── badge_scikit_learn.png
│   │   │   ├── badge_spacy.png
│   │   │   ├── badge_visual_studio_code.png
│   │   │   ├── bokeh.png
│   │   │   ├── dlib.png
│   │   │   ├── docker_compose.png
│   │   │   ├── html5.png
│   │   │   ├── ipython.png
│   │   │   ├── javascript.png
│   │   │   ├── jupyterlab.png
│   │   │   ├── keras.png
│   │   │   ├── markdown.png
│   │   │   ├── matplotlib.png
│   │   │   ├── mongodb.png
│   │   │   ├── numpy.png
│   │   │   ├── onnx_runtime.png
│   │   │   ├── opencv.png
│   │   │   ├── pandas.png
│   │   │   ├── plotly.png
│   │   │   ├── polars.png
│   │   │   ├── postgresql.png
│   │   │   ├── pyspark.png
│   │   │   ├── python.png
│   │   │   ├── scikit_image.png
│   │   │   ├── scipy.png
│   │   │   ├── seaborn.png
│   │   │   ├── sqlite.png
│   │   │   ├── statsmodels.png
│   │   │   └── tensorflow.png
│   │   ├── check_icon.svg
│   │   ├── copy_icon.svg
│   │   ├── data_source_icon.svg
│   │   ├── discord_icon.svg
│   │   ├── flag_br.svg
│   │   ├── flag_us.svg
│   │   ├── github_icon.svg
│   │   ├── gmail_icon.svg
│   │   ├── knowledge_base_icon.svg
│   │   ├── linkedin_icon.svg
│   │   └── reproducibility_icon.svg
│   ├── images/
│   │   ├── about-approach.jpg
│   │   ├── about-journey.jpg
│   │   ├── about-knowledge.png
│   │   ├── contact-base.webp
│   │   ├── contact-lit.webp
│   │   ├── cta-poster.jpg
│   │   └── portrait.png
│   ├── logos/
│   │   ├── academic/
│   │   │   ├── puc-crest-black.png
│   │   │   ├── puc-crest-white.png
│   │   │   └── ufv-crest.png
│   │   ├── favicon.png
│   │   ├── logo_avatar_chatbot.png
│   │   ├── logo_blog_lamp.png
│   │   ├── logo_initials.png
│   │   └── webclip.png
│   ├── vendor/
│   │   ├── lottie/
│   │   │   └── lottie.min.js
│   │   └── plotly/
│   │       ├── plotly.min.js
│   │       └── pt-BR.json
│   ├── videos/
│   │   └── cta-video.mp4
│   └── media-provenance.json
├── components/
│   ├── markdown/
│   │   ├── footer.en.md
│   │   └── footer.pt-BR.md
│   └── web/
│       ├── analytical.html
│       ├── animated_icons.html
│       ├── assets.html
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
│       ├── report_sections.html
│       └── social.html
├── config/
│   ├── badges.json
│   ├── brand.json
│   ├── colormaps.json
│   ├── institutional.json
│   ├── navigation.json
│   ├── translations.json
│   └── ui.json
├── docs/
│   ├── analytical.md
│   ├── analytical.pt-BR.md
│   ├── animations.md
│   ├── animations.pt-BR.md
│   ├── badges.md
│   ├── badges.pt-BR.md
│   ├── builder.md
│   ├── builder.pt-BR.md
│   ├── buttons.md
│   ├── buttons.pt-BR.md
│   ├── catalog.md
│   ├── catalog.pt-BR.md
│   ├── colormaps-preview.svg
│   ├── colormaps.md
│   ├── colormaps.pt-BR.md
│   ├── disclosure.md
│   ├── disclosure.pt-BR.md
│   ├── editorial.md
│   ├── editorial.pt-BR.md
│   ├── interactive.md
│   ├── interactive.pt-BR.md
│   ├── landing.md
│   ├── landing.pt-BR.md
│   ├── layout.md
│   ├── layout.pt-BR.md
│   ├── motion.md
│   ├── motion.pt-BR.md
│   ├── navigation.md
│   ├── navigation.pt-BR.md
│   ├── plotly.md
│   ├── plotly.pt-BR.md
│   ├── presentation.md
│   ├── presentation.pt-BR.md
│   ├── report-content.md
│   ├── report-content.pt-BR.md
│   ├── report-sections.md
│   ├── report-sections.pt-BR.md
│   ├── shell.md
│   ├── shell.pt-BR.md
│   ├── style-guide.md
│   ├── style-guide.pt-BR.md
│   ├── validation.md
│   └── validation.pt-BR.md
├── schemas/
│   ├── chart.schema.json
│   ├── project-translations.schema.json
│   ├── project.schema.json
│   ├── registry.schema.json
│   └── site-plan.schema.json
├── scripts/
│   ├── animated-icons.js
│   ├── artifact-explorer.js
│   ├── assets.js
│   ├── buttons.js
│   ├── disclosure.js
│   ├── header.js
│   ├── i18n.js
│   ├── interactive.js
│   ├── landing.js
│   ├── navigation.js
│   ├── plotly.js
│   ├── scroll-trigger.js
│   └── theme.js
├── style_guide/
│   ├── samples/
│   │   ├── evidence-bar-dark.svg
│   │   ├── evidence-bar-light.svg
│   │   ├── evidence-line-dark.svg
│   │   ├── evidence-line-light.svg
│   │   ├── observations.csv
│   │   ├── palette-delphi-shared.svg
│   │   ├── palette-ep-lipari-adapted-dark.svg
│   │   ├── palette-ep-lipari-adapted-light.svg
│   │   ├── palette-ep-muted-pastel-dark.svg
│   │   ├── palette-ep-muted-pastel-light.svg
│   │   ├── palette-fes-shared.svg
│   │   ├── palette-lipari-shared.svg
│   │   ├── palette-nuuk-shared.svg
│   │   ├── palette-ston-shared.svg
│   │   ├── palette-vik-shared.svg
│   │   ├── palette-vikO-shared.svg
│   │   └── summary.json
│   ├── demo.js
│   ├── editorial.json
│   └── layout.css
├── styles/
│   ├── analytical.css
│   ├── animated-icons.css
│   ├── badges.css
│   ├── buttons.css
│   ├── disclosure.css
│   ├── editorial.css
│   ├── fields.css
│   ├── footer.css
│   ├── foundations.css
│   ├── header.css
│   ├── interactive.css
│   ├── landing.css
│   ├── layout.css
│   ├── links.css
│   ├── motion.css
│   ├── plotly.css
│   ├── report-sections.css
│   └── social.css
├── templates/
│   ├── base.html
│   ├── landing.html
│   ├── landing_content.html
│   ├── report.html
│   └── style_guide.html
├── tests/
│   ├── support.py
│   ├── test_analytical.py
│   ├── test_badges.py
│   ├── test_builder.py
│   ├── test_buttons.py
│   ├── test_catalog.py
│   ├── test_editorial.py
│   ├── test_interactive.py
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
├── tools/
│   ├── artifact_preview.py
│   ├── badge_catalog.py
│   ├── builder.py
│   ├── catalog.py
│   ├── check_schemas.py
│   ├── institutional.py
│   ├── landing.py
│   ├── plotly_presentation.py
│   ├── presentation.py
│   ├── project_evidence.py
│   ├── render_badges.py
│   ├── report_content.py
│   ├── resources.py
│   ├── routing.py
│   ├── style_guide.py
│   └── validation.py
├── .gitignore
├── LICENSE.md
├── LICENSE.pt-BR.md
├── README.md
├── README.pt-BR.md
├── requirements-test.txt
└── requirements.txt
```

</details>

- `assets/` — Visual identity resources and fonts.
- `components/` — Markdown footers and canonical Jinja macros.
- `config/` — Institutional data, catalogues and dependency order.
- Project registry and per-project metadata: see [catalog contract](./docs/catalog.md). Build-time Python dependencies are pinned in [`requirements.txt`](./requirements.txt); browser-test dependencies are pinned separately in [`requirements-test.txt`](./requirements-test.txt); analytical dependencies remain project-owned.
- `docs/` — Bilingual technical contracts and the analytical palette preview.
- `scripts/` and `styles/` — Shared behavior and presentation.
- `schemas/` — JSON contracts for catalogs, project metadata, translations, charts and site plans.
- `templates/` and `tools/` — Static composition and build-time infrastructure.
- `style_guide/` — Demonstration content and samples.
- `tests/` — Component tests with shared infrastructure.

<p align="right"><sub><a href="#readme-top">↑ Back to top</a></sub></p>

---

<a id="usage-and-integration"></a>

## Usage and Integration

[brand.json](./config/brand.json) declares `asset_root` relative to the consumed EP Brand version. The builder resolves resources from the same checkout or immutable reference as the components, not a mutable branch.

The templates in `components/web/` are HTML-autoescaped Jinja macros. [`tools/presentation.py`](./tools/presentation.py) prepares the Jinja environment, message references and head resources in the order declared by `config/ui.json`. The [builder](./docs/builder.md) reuses this contract for explicitly declared static pages, including the integrated Landing and Bike Sharing report. Markdown footer templates follow the shared editorial convention independently of web page composition. Do not rename shared assets without checking consumers. Local generation does not publish changes.

<p align="right"><sub><a href="#readme-top">↑ Back to top</a></sub></p>

---

<a id="testing-and-validation"></a>

## Testing and Validation

Use an isolated environment outside the repository (reference validation: Python 3.14.4). Install the exact build/test pins; a Chromium-compatible browser is a separate system dependency. From the repository root:

<details>
<summary><strong>Reproduce the validation</strong></summary>

```bash
python3 -m venv "$HOME/Downloads/ep-brand-test-env"
"$HOME/Downloads/ep-brand-test-env/bin/python" -m pip install -r requirements-test.txt
"$HOME/Downloads/ep-brand-test-env/bin/python" -m pip check
"$HOME/Downloads/ep-brand-test-env/bin/python" -B tests/support.py
```

</details>

`UI_TEST_BROWSER` can specify the browser executable. Record its actual version for reproducibility; the browser binary is not pinned by pip. The full suite checks installed package versions against both manifests. The suite uses the dependency manifest, canonical components and the actual repository fonts. Component tests do not replace integrated visual and functional acceptance on GitHub Pages. The suite requires the real Lottie player pinned in `config/ui.json` and tests the global presentation services. The real contact transport, deployment of the current site revision and public acceptance remain pending.

<p align="right"><sub><a href="#readme-top">↑ Back to top</a></sub></p>

---

<a id="related-repositories"></a>

## Related Repositories

| Repository | Role |
|---|---|
| [Data Science Portfolio](https://github.com/eduardojr-pereira/data-science-portfolio) | Applied projects, interactive portfolio and project reports. |
| [Data Science Knowledge Base](https://github.com/eduardojr-pereira/data-science-knowledge-base) | Study notebooks, guides and technical reference materials. |

<p align="right"><sub><a href="#readme-top">↑ Back to top</a></sub></p>

---

<a id="license"></a>

## License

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

<p align="right"><sub><a href="#readme-top">↑ Back to top</a></sub></p>

---

<a id="contact"></a>

<!-- EP-FOOTER:START -->
## Contact

<div align="center">

<a href="https://eduardojr-pereira.github.io/data-science-portfolio/"><img src="./assets/logos/logo_initials.png" alt="EP logo" height="90"></a>

Let's connect and exchange ideas and opportunities.

<a href="mailto:eduardojr.pereira@gmail.com"><img src="./assets/icons/gmail_icon.svg" alt="Email" height="27"></a>&nbsp;&nbsp;
<a href="https://www.linkedin.com/in/eduardo-jr-pereira/"><img src="./assets/icons/linkedin_icon.svg" alt="LinkedIn" height="27"></a>&nbsp;&nbsp;
<a href="https://github.com/eduardojr-pereira"><img src="./assets/icons/github_icon.svg" alt="GitHub" height="27"></a>&nbsp;&nbsp;
<a href="https://discord.com/users/533043855122235393"><img src="./assets/icons/discord_icon.svg" alt="Discord" height="27"></a>

</div>

<!-- EP-FOOTER:END -->
