<a id="readme-top"></a>

<div align="center">

| [English](./README.md) · [Português](./README.pt-BR.md) |

# EP Brand Assets

*Visual identity, shared components and presentation infrastructure for the EP ecosystem.*

</div>

<div align="center">

[Overview](#overview) · [Visual Identity](#visual-identity) · [Directory Structure](#directory-structure) · [Usage and Integration](#usage-and-integration)  
[Testing and Validation](#testing-and-validation) · [Related Repositories](#related-repositories) · [License](#license) · [Contact](#contact)

</div>

---

<a id="overview"></a>

## Overview

EP Brand Assets is the canonical source of visual identity and shared presentation infrastructure for the EP ecosystem. It centralizes design tokens, typography, themes, bilingual interface mechanisms, visual assets, components and renderers for the interactive portfolio, project reports and professional READMEs.

Consuming projects retain their own data, analyses and project-specific content. Shared components are maintained here rather than duplicated across repositories.

Institutional infrastructure includes the contact service, with implementation and deployment independent of static page composition.

---

<a id="visual-identity"></a>

## Visual Identity

The institutional identity combines the EP logo, graphite and copper, Manrope and Inter typography, icons and animation. Analytical colour encoding is independent of branding.

<div align="center">

<img src="./assets/logos/logo_initials.png" width="64" alt="EP logo" />

</div>

See the [identity and typography tokens](./styles/foundations.css).

<a id="ecosystem-documentation"></a>

<a id="shared-components"></a>

<details>
<summary><strong>Shared Components and Infrastructure</strong></summary>

| Component | Source | Responsibility |
|---|---|---|
| [Layout](./docs/layout.md) | [`layout.css`](./styles/layout.css) | Responsive grid and containers. |
| [Editorial](./docs/editorial.md) | [`editorial.html`](./components/web/editorial.html) · [`editorial.css`](./styles/editorial.css) | Typography, hierarchy and project introduction. |
| [Navigation](./docs/navigation.md) | [`navigation.html`](./components/web/navigation.html) · [`links.css`](./styles/links.css) · [`navigation.js`](./scripts/navigation.js) | Links, menus and navigation states. |
| [Buttons & Actions](./docs/buttons.md) | [`buttons.html`](./components/web/buttons.html) · [`buttons.css`](./styles/buttons.css) · [`buttons.js`](./scripts/buttons.js) | Action controls and localized notices. |
| [Cards & Interactive](./docs/interactive.md) | [`interactive.html`](./components/web/interactive.html) · [`interactive.css`](./styles/interactive.css) · [`interactive.js`](./scripts/interactive.js) | Cards, filters and catalogue interaction. |
| [Header & Footer](./docs/shell.md) | [`header.html`](./components/web/header.html) · [`footer.html`](./components/web/footer.html) · [`social.html`](./components/web/social.html) · [`header.css`](./styles/header.css) · [`footer.css`](./styles/footer.css) · [`social.css`](./styles/social.css) · [`header.js`](./scripts/header.js) · [`components/markdown/`](./components/markdown/) | Shared shell, social navigation and Markdown footers. |
| [Motion](./docs/motion.md) | [`motion.html`](./components/web/motion.html) · [`motion.css`](./styles/motion.css) · [`scroll-trigger.js`](./scripts/scroll-trigger.js) | Transitions, entry animations and reduced motion. |
| [Disclosure & Search](./docs/disclosure.md) | [`disclosure.html`](./components/web/disclosure.html) · [`disclosure.css`](./styles/disclosure.css) · [`fields.css`](./styles/fields.css) · [`disclosure.js`](./scripts/disclosure.js) | Reusable disclosure and search controls. |
| [Analytical](./docs/analytical.md) | [`analytical.html`](./components/web/analytical.html) · [`analytical.css`](./styles/analytical.css) | Metrics, evidence compositions and tables. |
| [Report Sections](./docs/report-sections.md) | [`report_sections.html`](./components/web/report_sections.html) · [`report-sections.css`](./styles/report-sections.css) · [`artifact-explorer.js`](./scripts/artifact-explorer.js) · [`artifact_preview.py`](./tools/artifact_preview.py) | Conclusions, outputs and references. |
| [Plotly](./docs/plotly.md) | [`plotly.html`](./components/web/plotly.html) · [`plotly.css`](./styles/plotly.css) · [`plotly.js`](./scripts/plotly.js) · [`plotly_presentation.py`](./tools/plotly_presentation.py) | Chart presentation and localization. |
| [Badges](./docs/badges.md) | [`badges.html`](./components/web/badges.html) · [`badges.css`](./styles/badges.css) · [`render_badges.py`](./tools/render_badges.py) · [`badges.json`](./config/badges.json) | Technology, licence and status identification. |
| [Animated Icons](./docs/animations.md) | [`animated_icons.html`](./components/web/animated_icons.html) · [`animated-icons.css`](./styles/animated-icons.css) · [`animated-icons.js`](./scripts/animated-icons.js) · [`assets/animations/`](./assets/animations/) | Animated artwork and interactive states. |
| [Presentation](./docs/presentation.md) | [`presentation.py`](./tools/presentation.py) · [`ui.json`](./config/ui.json) · [`localization.html`](./components/web/localization.html) · [`assets.html`](./components/web/assets.html) · [`theme.js`](./scripts/theme.js) · [`i18n.js`](./scripts/i18n.js) · [`assets.js`](./scripts/assets.js) | Shared theme, locale and resource services. |
| [Colour System](./docs/colormaps.md) | [`colormaps.json`](./config/colormaps.json) | Canonical analytical palettes and classification. |
| [Builder](./docs/builder.md) | [`builder.py`](./tools/builder.py) · [`resources.py`](./tools/resources.py) · [`routing.py`](./tools/routing.py) · [`base.html`](./templates/base.html) | Static composition, resources and routes. |
| [Catalogue](./docs/catalog.md) | [`catalog.py`](./tools/catalog.py) · [`schemas/`](./schemas/) | Project registration and metadata. |
| [Validation](./docs/validation.md) | [`validation.py`](./tools/validation.py) · [`check_schemas.py`](./tools/check_schemas.py) | Build contracts and schema validation. |
| [Landing](./docs/landing.md) | [`landing.py`](./tools/landing.py) · [`landing.html`](./templates/landing.html) · [`landing_content.html`](./templates/landing_content.html) · [`landing.css`](./styles/landing.css) · [`landing.js`](./scripts/landing.js) | Institutional page composition. |
| [Contact Service](./docs/contact.md) | [`contact.js`](./scripts/contact.js) · [`services/contact/`](./services/contact/) | Form validation, abuse prevention and authenticated message delivery. |
| [Report Content](./docs/report-content.md) | [`report_content.py`](./tools/report_content.py) · [`report.html`](./templates/report.html) · [`hero_projects.html`](./components/web/hero_projects.html) | Project-owned content and authorized evidence. |
| [Style Guide](./docs/style-guide.md) | [`style_guide.py`](./tools/style_guide.py) · [`style_guide.html`](./templates/style_guide.html) · [`style_guide/`](./style_guide/) | Demonstration of canonical components. |

</details>

<details>
<summary><strong>Animation Library</strong></summary>

The library contains 12 identities and 32 JSON files registered in [config/ui.json](./config/ui.json). The table distinguishes applications and artwork available in the library.

| Animation | Application |
|---|---|
| [Home](./assets/animations/lottie_home_graphite.json) | Home navigation |
| [Award](./assets/animations/lottie_award_graphite.json) | Selected Projects |
| [Projects](./assets/animations/lottie_projects_graphite.json) | All Projects |
| [About](./assets/animations/lottie_about_graphite.json) | About Me |
| [Gmail](./assets/animations/lottie_gmail_graphite.json) | Contact and social navigation |
| [LinkedIn](./assets/animations/lottie_linkedin_graphite.json) | Social navigation |
| [GitHub](./assets/animations/lottie_github_graphite.json) | Social navigation |
| [Discord](./assets/animations/lottie_discord_graphite.json) | Social navigation |
| [Knowledge](./assets/animations/lottie_knowledge_graphite.json) | Knowledge Base artwork in the library |
| [Search-to-X](./assets/animations/lottie_search_to_x_graphite.json) | Search and disclosure controls |
| [Checkbox](./assets/animations/lottie-checkbox-v1-orange.json) | Checkbox control artwork |
| [Initials](./assets/animations/lottie_initials.json) | Institutional initials artwork |

**Colour variants:** ten identities have Graphite, White and Copper versions; Checkbox and Initials have one file each. Links for variant-based animations point to the graphite version; all versions are in [assets/animations/](./assets/animations/). Authorship and provenance: [technical documentation](./docs/animations.md).

</details>

<details>
<summary><strong>Badge Library</strong></summary>

57 SVGs: 47 technologies, 4 licences and 6 statuses. New reports use Topic text links and informational Method tags. Generator: [`render_badges.py`](./tools/render_badges.py). [Documentation](./docs/badges.md).

</details>

<a id="themes-and-internationalization"></a>

<details>
<summary><strong>Themes and Internationalization</strong></summary>

- **Themes:** light and dark, with shared semantic tokens in [Foundations](./styles/foundations.css).
- **Persistence:** the [theme controller](./scripts/theme.js) preserves a single preference.
- **Internationalization:** English and Brazilian Portuguese, via [i18n](./scripts/i18n.js) and [shared keys](./config/translations.json), with validated local translations.
- **Localization:** text, accessible attributes, SVG and dynamic messages; translation preserves component state.
- **Assets:** the [loader](./scripts/assets.js) resolves paths, variants and animations from the same version.
- **Charts:** the [Plotly adapter](./docs/plotly.md) integrates theme and locale without changing analytical values.
- **Technical contract:** [presentation services](./docs/presentation.md).

</details>

<a id="ep-analytical-colour-system"></a>

<details>
<summary><strong>Colour System</strong></summary>

Choose the class according to data semantics, then the appropriate representation and contrast.

| Name | Class | Palette |
|---|---|---|
| EP Muted Pastel | Categorical<br><sub>Primary</sub> | Light<br><img src="./style_guide/samples/palette-ep-muted-pastel-light.svg" width="200" alt="EP Muted Pastel (light)" /><br>Dark<br><img src="./style_guide/samples/palette-ep-muted-pastel-dark.svg" width="200" alt="EP Muted Pastel (dark)" /> |
| EP LipariS Adapted | Categorical<br><sub>Secondary</sub> | Light<br><img src="./style_guide/samples/palette-ep-lipari-adapted-light.svg" width="200" alt="EP LipariS Adapted (light)" /><br>Dark<br><img src="./style_guide/samples/palette-ep-lipari-adapted-dark.svg" width="200" alt="EP LipariS Adapted (dark)" /> |
| Nuuk | Sequential<br><sub>Primary</sub> | <img src="./style_guide/samples/palette-nuuk-shared.svg" width="200" alt="Nuuk (shared)" /> |
| Lipari | Sequential<br><sub>Secondary</sub> | <img src="./style_guide/samples/palette-lipari-shared.svg" width="200" alt="Lipari (shared)" /> |
| Vik | Diverging<br><sub>Primary</sub> | <img src="./style_guide/samples/palette-vik-shared.svg" width="200" alt="Vik (shared)" /> |
| Delphi | Diverging<br><sub>Secondary</sub> | <img src="./style_guide/samples/palette-delphi-shared.svg" width="200" alt="Delphi (shared)" /> |
| Ston | Diverging<br><sub>Specialized</sub> | <img src="./style_guide/samples/palette-ston-shared.svg" width="200" alt="Ston (shared)" /> |
| Fes | Multi-sequential<br><sub>Primary</sub> | <img src="./style_guide/samples/palette-fes-shared.svg" width="200" alt="Fes (shared)" /> |
| VikO | Cyclic<br><sub>Primary</sub> | <img src="./style_guide/samples/palette-vikO-shared.svg" width="200" alt="VikO (shared)" /> |

**Source and use:** the existing Style Guide samples represent [config/colormaps.json](./config/colormaps.json). Both categorical palettes adapt to the theme; the seven continuous scales retain their original values. Use markers, line styles, patterns or labels as complementary encoding; contrast alone does not guarantee accessibility. Continuous scales are Scientific Colour Maps 9.0.0 by Fabio Crameri; EP LipariS Adapted is a custom, unofficial adaptation. See [methodology](./docs/colormaps.md) · [MIT](./LICENSE.md#scientific-colour-maps).

</details>

> [!NOTE]
> The Landing and the Bike Sharing report use the shared infrastructure. Their local integration has been accepted, and the integrated licensing migration passed build and browser tests. Deployment of the current site revision and public validation remain pending. Third-party rights reviews remain separate from technical acceptance.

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
│   │   │   ├── cc0_1_0_data.svg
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
│   ├── cv/
│   │   ├── cv_eduardo_en.pdf
│   │   └── cv_eduardo_pt.pdf
│   ├── fonts/
│   │   ├── inter/
│   │   │   ├── Inter-Italic.ttf
│   │   │   └── Inter.ttf
│   │   └── manrope/
│   │       └── Manrope.ttf
│   ├── github-profile/
│   │   ├── education/
│   │   │   ├── academic-puc.svg
│   │   │   └── academic-ufv.svg
│   │   ├── hero/
│   │   │   ├── email.svg
│   │   │   ├── intro-r04.svg
│   │   │   ├── linkedin.svg
│   │   │   ├── orbital-en-r02.svg
│   │   │   └── website.svg
│   │   ├── knowledge-base/
│   │   │   ├── badge-apache-spark.svg
│   │   │   ├── badge-git.svg
│   │   │   ├── badge-python.svg
│   │   │   ├── badge-scikit-learn-r02.svg
│   │   │   ├── badge-sql.svg
│   │   │   ├── badge-tensorflow.svg
│   │   │   └── overview-kpis.svg
│   │   ├── mindset/
│   │   │   ├── badge-analytical-thinking.svg
│   │   │   ├── badge-communication.svg
│   │   │   ├── badge-problem-solving.svg
│   │   │   ├── signature-en-dark-r02.svg
│   │   │   └── signature-en-light-r02.svg
│   │   ├── motion/
│   │   │   ├── decision-flow-en-dark-r03.svg
│   │   │   ├── decision-flow-en-light-r03.svg
│   │   │   ├── divider-en-dark.svg
│   │   │   ├── divider-en-light.svg
│   │   │   └── divider-static.svg
│   │   ├── navigation/
│   │   │   ├── browse-independent-experiments-en.svg
│   │   │   ├── browse-learning-labs-en.svg
│   │   │   ├── projects-empty-status-en.svg
│   │   │   ├── study-area-00-en.svg
│   │   │   ├── study-area-01-en.svg
│   │   │   ├── study-area-02-en.svg
│   │   │   ├── study-area-03-en.svg
│   │   │   ├── study-area-04-en.svg
│   │   │   ├── study-area-05-en.svg
│   │   │   ├── study-area-06-en.svg
│   │   │   ├── study-area-07-en.svg
│   │   │   ├── study-area-08-en.svg
│   │   │   ├── study-area-09-en.svg
│   │   │   └── study-area-10-en.svg
│   │   ├── portfolio/
│   │   │   ├── language-proficiency-en-dark-r02.svg
│   │   │   ├── language-proficiency-en-light-r02.svg
│   │   │   ├── projects-by-domain-en-dark-r02.svg
│   │   │   └── projects-by-domain-en-light-r02.svg
│   │   └── selected-projects/
│   │       └── bike-sharing-profile-r03.svg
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
│   ├── contact.md
│   ├── contact.pt-BR.md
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
│   ├── contact.js
│   ├── disclosure.js
│   ├── header.js
│   ├── i18n.js
│   ├── interactive.js
│   ├── landing.js
│   ├── navigation.js
│   ├── plotly.js
│   ├── scroll-trigger.js
│   └── theme.js
├── services/
│   └── contact/
│       ├── apps-script/
│       │   ├── appsscript.json
│       │   └── Code.gs
│       └── cloudflare/
│           ├── worker.js
│           └── wrangler.jsonc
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
│   ├── legal.css
│   ├── links.css
│   ├── motion.css
│   ├── plotly.css
│   ├── report-sections.css
│   └── social.css
├── templates/
│   ├── base.html
│   ├── landing.html
│   ├── landing_content.html
│   ├── legal.html
│   ├── report.html
│   └── style_guide.html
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
- `services/` — External service implementations and deployment contracts.
- `tests/` — Component tests with shared infrastructure.

<p align="right"><sub><a href="#readme-top">↑ Back to top</a></sub></p>

---

<a id="usage-and-integration"></a>

## Usage and Integration

- **GitHub Profile:** the [profile repository](https://github.com/eduardojr-pereira/eduardojr-pereira) contains only its README. The 43 active SVG compositions are maintained in [assets/github-profile/](./assets/github-profile/), independently of the institutional badge catalogue. Image URLs are pinned to an immutable EP commit.
- **Profile asset maintenance:** preserve independent navigation links, approved light/dark variants, animations, responsive layout and alternative text. Academic compositions embed the canonical PNG crests to remain self-contained. Original crests and their provenance records remain unchanged.
- **Profile recovery:** verify asset URLs and the pinned commit before changing references. If rendering fails persistently, the approved self-contained profile baseline remains recoverable from commit `ac4cb816ef7b1b440f1c8a7777f4da7a75788dfb` in the profile repository. No parallel backup README is maintained.
- **Versioning:** consume the library through an immutable Git reference or checkout. [brand.json](./config/brand.json) defines `asset_root` relative to the consumed version.
- **Components:** Jinja macros in [components/web/](./components/web/) use HTML autoescaping; [Markdown footers](./components/markdown/) are independent of web composition.
- **Presentation:** [`presentation.py`](./tools/presentation.py) prepares the Jinja environment, messages and resources in the order declared in [config/ui.json](./config/ui.json).
- **Build and distribution:** the [canonical builder](./docs/builder.md) composes declared pages and resolves resources from the same version, including Landing and Bike Sharing.
- **Project integration:** follow the [catalogue contract](./docs/catalog.md) and keep data, analysis and project-specific content in the consumer.
- **Contact service:** the [contact service documentation](./docs/contact.md) describes the serverless architecture, security controls, configuration, deployment and maintenance. External services are deployed independently of the builder.
- **Publication:** check consumers before renaming assets; local generation does not publish changes.

<p align="right"><sub><a href="#readme-top">↑ Back to top</a></sub></p>

---

<a id="testing-and-validation"></a>

## Testing and Validation

Run the following procedures from the EP Brand Assets root. Reference validation used Python 3.14.4 and a Chromium-compatible browser installed separately.

**1. Prepare an isolated environment**

Create a virtual environment outside the repository and activate it.

```bash
python3 -m venv "$HOME/Downloads/ep-brand-test-env"
source "$HOME/Downloads/ep-brand-test-env/bin/activate"
```

**2. Install pinned dependencies**

The test manifest includes the build manifest; verify installed dependencies.

```bash
python -m pip install -r requirements-test.txt
python -m pip check
```

**3. Run automated tests**

The component suite uses the actual fonts, canonical components, pinned Lottie runtime and presentation services. Contact runtime/backend mocks run when Node.js is already available; otherwise the runner reports an explicit skip. To include the integrated Contact layout, supply `--contact-site PATH_TO_BUILT_SITE` after an isolated complete build (see the [contact service guide](./docs/contact.md)).

```bash
python -B tests/support.py
```

**4. Check structural contracts**

Run the targeted validation test; the full suite also checks these contracts.

```bash
python -B tests/test_validation.py
```

**5. Validate visual integration**

The [Style Guide](./docs/style-guide.md) provides the reproducible integrated build procedure, with an explicit plan and isolated output. It requires a local Portfolio checkout. Inspect the generated composition without publishing.

Adjust `PORTFOLIO_ROOT` to the local checkout and keep output outside both repositories. This command adds the Style Guide to a temporary copy of the plan without modifying the original.

```bash
export PORTFOLIO_ROOT="../data-science-portfolio"
WORK=$(mktemp -d "$HOME/Downloads/ep-style-guide-XXXXXX") &&
export WORK &&
python -B - <<'PYCODE' &&
import json, os
from pathlib import Path
source = Path(os.environ['PORTFOLIO_ROOT'])
plan = json.loads((source / 'config/site-plan.json').read_text(encoding='utf-8'))
page = json.loads(Path('style_guide/editorial.json').read_text(encoding='utf-8'))
assert not any(p['kind'] == 'style_guide' for p in plan['pages'])
plan['pages'].append(page)
(Path(os.environ['WORK']) / 'editorial-plan.json').write_text(
    json.dumps(plan, ensure_ascii=False, indent=2), encoding='utf-8')
PYCODE
python -B tools/builder.py --source "$PORTFOLIO_ROOT" \
  --plan "$WORK/editorial-plan.json" --output "$WORK/site" --complete-site
```

**Notes:** `UI_TEST_BROWSER` can select the executable; record the actual browser version, which is not pinned by pip. The suite checks versions against both manifests. Tests do not replace visual and functional acceptance on GitHub Pages. Contact layout and simulated runtime/backend tests are documented in the [contact service guide](./docs/contact.md). Live validation of the revised backend, deployment and public acceptance remain pending.

<p align="right"><sub><a href="#readme-top">↑ Back to top</a></sub></p>

---

<a id="related-repositories"></a>

## Related Repositories

| Repository | Role |
|---|---|
| [Data Science Portfolio](https://github.com/eduardojr-pereira/data-science-portfolio) | Applied projects, interactive portfolio and project reports. |
| [Data Science Knowledge Base](https://github.com/eduardojr-pereira/data-science-knowledge-base) | Study notebooks, guides and technical reference materials. |
| [GitHub Profile](https://github.com/eduardojr-pereira/eduardojr-pereira) | Professional presentation using canonical EP assets. |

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
