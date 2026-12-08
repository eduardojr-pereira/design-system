<a id="readme-top"></a>

<p align="center"><a href="../README.md#technical-documentation">← Technical Documentation</a> | <a href="./colormaps.pt-BR.md">Ler em português</a></p>

<div align="center">

# Colour System

*Semantic colour classification, palette selection and analytical applications.*

</div>

<div align="center">

[Overview](#overview) · [Palette selection](#palette-selection) · [Accessibility](#accessibility) · [Analytical application](#application) · [Contact](#contact)

</div>

---

<a id="overview"></a>

### Overview

Scientific Colour Maps 9.0.0 — Fabio Crameri, [MIT notice](../LICENSE.md#scientific-colour-maps). DOI: https://doi.org/10.5281/zenodo.24343380. Method: https://doi.org/10.1038/s41467-020-19160-7.

<p align="right"><sub><a href="#readme-top">↑ Back to top</a></sub></p>

---

<a id="palette-selection"></a>

### Palette selection

Classify the colour-encoded variable first: independent categories → categorical; ordered magnitude → sequential; meaningful central reference → diverging; distinct ordered domains → multi-sequential; periodic values → cyclic. Choose continuous or discrete representation where appropriate. Primary palettes: EP Muted Pastel, Nuuk, Vik, Fes, VikO. Alternatives: adapted LipariS, Lipari, Delphi; Ston for dark-centred divergence. Preserve official RGB samples and document limits, direction and midpoint. Do not switch scientific scales solely because the interface theme changes.

<p align="right"><sub><a href="#readme-top">↑ Back to top</a></sub></p>

---

<a id="accessibility"></a>

### Accessibility

Custom categorical palettes require redundant visual encoding (dash, symbol, pattern or text); contrast against background alone does not establish colour-vision accessibility. LipariS adaptation is not an official Crameri palette. Use the same series roles across comparable figures. No project-specific hex codes for analytical series.

<p align="right"><sub><a href="#readme-top">↑ Back to top</a></sub></p>

---

<a id="application"></a>

### Analytical application

Bike Sharing uses explicit colour bindings in its 16 saved chart specifications: EP Muted Pastel (7 charts), Nuuk (6), Vik (2: correlation and residuals), and VikO (1: weekday). The top-level default palette is EP Muted Pastel; per-trace bindings determine the actual selected scales. Project-specific chart preparation and interpretation belong to the Bike Sharing documentation. Colour bindings affect presentation, not data or model calculations.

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
