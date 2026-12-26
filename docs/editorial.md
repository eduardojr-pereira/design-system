<a id="readme-top"></a>

<p align="center"><a href="../README.md#technical-documentation">← Technical Documentation</a> | <a href="./editorial.pt-BR.md">Ler em português</a></p>

<div align="center">

# Editorial components

*Shared editorial hierarchy, typography and project introduction composition.*

</div>

<div align="center">

[Overview](#overview) · [Usage](#usage) · [Verification](#verification) · [Approved editorial hierarchy](#approved-editorial-hierarchy)  
[Project introduction composition](#project-introduction-composition) · [Contact](#contact)

</div>

---

<a id="overview"></a>

### Overview

`components/web/editorial.html` owns the shared section heading, category eyebrow, project title/subtitle/description and minor heading. `styles/editorial.css` owns their typography and report introduction geometry. `styles/motion.css` owns the section entry timings. All components use the canonical theme tokens and localization bindings. No page-specific theme, translation controller or script is introduced.

<p align="right"><sub><a href="#readme-top">↑ Back to top</a></sub></p>

---

<a id="usage"></a>

### Usage

```jinja
{% import 'components/web/editorial.html' as e %}
{% import 'components/web/hero_projects.html' as h %}
{{ e.section_heading(message('content.results'), message('content.results_intro'), 'results-heading') }}
{{ h.hero_projects(project, 'overview') }}
```

`section_heading(title, description=none, id=none, level=2, section_motion=false, align='start')` renders one semantic heading (levels 1–6, default and fallback h2), optional italic description and the canonical one-pixel divider. The heading uses Manrope 500, uppercase, tracking -0.05em and line-height 1.05. The optional end alignment applies on notebook and desktop; smaller compositions remain start-aligned. Title-to-description spacing is 8px, description-to-divider 12px and divider-to-content 24px. Existing motion bindings are preserved.

`hero_projects(project, id='project-intro', navigable=true)` expects `category`, `title`, `description` and optionally `subtitle`, `licenses`, `business_context`, `objectives` (list of references), `notebooks` (ordered list of `{href,label}` descriptors), `documentation_href`, `documentation_href_pt`, `technologies`. Text values are `message(key)` references unless invariant. The title is h1; use an ID matching the report navigation and a single intro per page. The license list uses the [shared badge contract](badges.md) with actual `href` values; technologies appear as text. The consumer resolves assets and legal/source destinations, supplies project-specific text and omits unavailable links and optional groups. No independent reproducibility section is needed; instructions belong in the linked documentation. Badge inventory and generation follow the badge library; analytical components and References are handled separately. The intro has no tabs, fixed height or separate language handler. Its title, subtitle, descriptive text, category and minor heading styles are shared with the existing Selected Projects, cards and shell where applicable.

For prepared report data, `h.report_hero(report, section, business_context, objectives)` maps the existing report fields into the same Hero contract. Consumers supply localized references for the business context and objectives. Use `e.paragraph(message(key))` for an unstyled localized paragraph; the project retains ownership of the message namespace.

<p align="right"><sub><a href="#readme-top">↑ Back to top</a></sub></p>

---

<a id="verification"></a>

### Verification

`python tests/test_editorial.py` runs the actual shared templates, resources and fonts through the browser fixture: full/minimal intro, heading geometry, shared typography, links and badges, both themes/locales, narrow/short viewport, motion and no-JS fallback. `python tests/support.py` runs the architecture contract and all component suites. Verify integrated consumer compositions and GitHub Pages delivery separately.

<p align="right"><sub><a href="#readme-top">↑ Back to top</a></sub></p>

---

<a id="approved-editorial-hierarchy"></a>

### Approved editorial hierarchy

The responsive reference sizes at 360, 768, 1280 and 1920 CSS
pixels are:

| Role | Mobile | Tablet | Notebook | Desktop |
| --- | ---: | ---: | ---: | ---: |
| Section Heading | 36 | 48 | 60 | 80 |
| Project Title | 32 | 42 | 52 | 72 |
| Project Subtitle | 18 | 20 | 22 | 24 |
| Editorial Heading | 24 | 28 | 32 | 40 |
| Analytical Subheading | 20 | 20 | 22 | 24 |

The values interpolate through canonical rem/vw tokens.

Body and project descriptions remain 1rem. Small Text is
.875rem, Caption .75rem and Eyebrow .625rem.

Eyebrows use genuine Inter Italic, warm-grey text, lowercase,
regular weight and one copper dot.

`content_heading()` renders either an Editorial Heading or an
Analytical Subheading without introducing separate template
implementations.

The existing minor heading remains available for established
navigation, footer and utility roles.

At widths of at least 851px and heights up to 780px, `--ui-section-title-scale` scales Landing and report section headings to 95% of their respective sizes without changing section spacing.

Landing sections consume the canonical heading sizes instead of
local viewport-height typography overrides. Project cards consume
the canonical project description while retaining their compact
card-title composition.

Fixture tests do not substitute for consumer acceptance or public delivery checks.

<p align="right"><sub><a href="#readme-top">↑ Back to top</a></sub></p>

---

<a id="project-introduction-composition"></a>

### Project introduction composition

Selected Projects and report introductions share the
`ui-project-flow` spacing rules. The title follows the
category or existing index at 12px; the subtitle follows
the title at 8px. Editorial content groups are separated
by 24px, and links following badge groups use 32px.

Optional elements do not reserve empty space. The report
retains its contextual details and license badges.

Graphical and methodological badge groups share the
canonical 8px gap without modifying badge artwork.

`resolve_editorial()` in `tools/catalog.py` resolves the localized title and optional subtitle from project-owned translation references and derives the full name in memory. Landing and report preparation consume the validated metadata.

The diagonal link component supports localized destination
bindings through `href_pt`. External Notebook and Documentation
links reuse this component without introducing a new arrow
implementation or language controller.

Report content remains responsible for supplying project
metadata and analytical context. No builder branch is
specific to Bike Sharing.

The optional `section_heading` caller slot places an accessory alongside its title and description within the same canonical divider; narrower screens stack the accessory below. A contextual heading size can be supplied through `--ui-section-heading-size` without duplicating typography.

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
