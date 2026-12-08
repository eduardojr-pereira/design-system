<a id="readme-top"></a>

<p align="center"><a href="../README.md#technical-documentation">← Technical Documentation</a> | <a href="./layout.pt-BR.md">Ler em português</a></p>

<div align="center">

# Canonical editorial layout

*Responsive editorial containers, grids and typography resources.*

</div>

<div align="center">

[Overview](#overview) · [Composition](#composition) · [Consumer integration](#consumer-integration) · [Typography resources](#typography-resources)  
[Contact](#contact)

</div>

---

<a id="overview"></a>

### Overview

`styles/foundations.css` owns typography, semantic colours and
spacing tokens. `styles/layout.css` owns all responsive layout
tokens, editorial containers, grid and equal-column span variants. Page-specific styles compose these primitives.

<p align="right"><sub><a href="#readme-top">↑ Back to top</a></sub></p>

---

<a id="composition"></a>

### Composition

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

Sections retain ownership of vertical rhythm, backgrounds and
content-dependent height. No fixed viewport height is imposed by
the shared layout primitives.

The initial responsive thresholds are 48rem, 64rem and 90rem.
The 80rem interpolation boundary adjusts margins only.
Verify responsive composition in each consumer and validate public delivery separately.

No page-specific styles or independent theme tokens belong here.

<p align="right"><sub><a href="#readme-top">↑ Back to top</a></sub></p>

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

<p align="right"><sub><a href="#readme-top">↑ Back to top</a></sub></p>

---

<a id="typography-resources"></a>

### Typography resources

Inter Regular and Inter Italic use matching variable-font
resources from Inter version 4.001. The italic variant is
distributed under the existing Inter OFL notice.

Source: https://github.com/google/fonts/tree/e1d6480102fed30739fead0faee463101f892c8f/ofl/inter

Italic Git blob: c177578428248f08eedcc60e292acc6f414c2167

The canonical Inter family selects the genuine italic face
through font-style: italic. Consumers must not register
independent font families or duplicate font resources.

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
