<a id="readme-top"></a>

<div align="center">

# Design System

<p align="center"><a href="./README.pt-BR.md">Ler em português</a></p>

*Visual identity, shared components and presentation infrastructure for the EP ecosystem.*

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
<a id="themes-and-internationalization"></a>

### Technical Documentation

The bilingual guides describe component responsibilities and integration contracts.

| Component | Guide |
| --- | :---: |
| **Builder**<br>Static composition, resources and routes. | [Read](./docs/builder.md#english) |
| **Catalogue**<br>Project registration and metadata. | [Read](./docs/catalog.md#english) |
| **Validation**<br>Build contracts and schema validation. | [Read](./docs/validation.md#english) |
| **Layout**<br>Responsive grid and containers. | [Read](./docs/layout.md#english) |
| **Editorial**<br>Typography, hierarchy and project introduction. | [Read](./docs/editorial.md#english) |
| **Buttons & Actions**<br>Action controls and localized notices. | [Read](./docs/buttons.md#english) |
| **Cards & Interactive**<br>Cards, filters and catalogue interaction. | [Read](./docs/interactive.md#english) |
| **Disclosure & Search**<br>Reusable disclosure and search controls. | [Read](./docs/disclosure.md#english) |
| **Navigation**<br>Links, menus and navigation states. | [Read](./docs/navigation.md#english) |
| **Header & Footer**<br>Shared shell, social navigation. | [Read](./docs/shell.md#english) |
| **Presentation**<br>Shared theme, locale and resource services. | [Read](./docs/presentation.md#english) |
| **Motion**<br>Transitions, entry animations and reduced motion. | [Read](./docs/motion.md#english) |
| **Analytical**<br>Metrics, evidence compositions and tables. | [Read](./docs/analytical.md#english) |
| **Plotly**<br>Chart presentation and localization. | [Read](./docs/plotly.md#english) |
| **Report Content**<br>Project-owned content and authorized evidence. | [Read](./docs/report_content.md#english) |
| **Report Sections**<br>Conclusions, outputs and references. | [Read](./docs/report_sections.md#english) |
| **Landing**<br>Institutional page composition. | [Read](./docs/landing.md#english) |
| **Contact Service**<br>Form validation, abuse prevention and authenticated message delivery. | [Read](./docs/contact.md#english) |

<a id="testing-and-validation"></a>

The [validation guide](./docs/validation.md#integrated-validation-and-release-gates) describes isolated environment setup, local tests and the integrated gate. CI validates contracts and saved evidence (without fitting models or executing notebooks); it does not publish changes. Technical checks do not replace visual and functional publication acceptance.

---

<a id="directory-structure"></a>
<a id="usage-and-integration"></a>

### Directory Structure

Clone the complete repository:

```bash
git clone https://github.com/eduardojr-pereira/design-system.git
cd design-system
```

Consult the [setup guide](./CONTRIBUTING.md#setup). Build dependencies are declared in [`requirements.txt`](./requirements.txt), and validation dependencies in [`.github/validation/requirements.txt`](./.github/validation/requirements.txt). Analytical dependencies belong to consuming projects.

Consumers retain project-specific data, analyses and content. Consult the [builder contract](./docs/builder.md#immutable-consumption), [project catalog](./docs/catalog.md#english), [presentation services](./docs/presentation.md#english), [profile and sharing assets](./docs/presentation.md#profile-and-sharing-assets) and [contact service integration](./docs/contact.md#english). The [validation guide](./docs/validation.md#integrated-validation-and-release-gates) describes setup and release gates. Check consumers before renaming resources; local generation does not publish changes.

<details>
<summary><strong>Repository tree (selected directories)</strong></summary>

```text
design-system/
├── .github/
│   ├── validation/
│   └── workflows/
├── assets/
├── components/
│   └── web/
├── config/
├── docs/
├── schemas/
├── scripts/
├── services/
│   └── contact/
├── styles/
├── templates/
├── tests/
├── tools/
├── CONTRIBUTING.md
├── LICENSE.md
├── README.md
├── README.pt-BR.md
├── SECURITY.md
└── requirements.txt
```

</details>

---

<a id="related-repositories"></a>
<a id="license"></a>
<a id="scientific-colour-maps--mit-license"></a>

### Licensing

The original source code is licensed under the [MIT License](./LICENSE.md#mit), and the original technical and editorial documentation under [CC BY-NC 4.0](./LICENSE.md#cc-by-nc-4-0).

The [EP visual identity](./LICENSE.md#brand-identity) is all rights reserved. Third-party materials remain subject to their respective terms, including [Scientific Colour Maps](./LICENSE.md#scientific-colour-maps). See the [License](./LICENSE.md#english) for details and attributions.

---

### Contributions and Security

Contributions are welcome. Please consult the [Contribution Guidelines](./CONTRIBUTING.md#english) before submitting issues or pull requests.

To report security vulnerabilities, please follow the [Security Policy](./SECURITY.md#english).
