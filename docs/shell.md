<a id="readme-top"></a>

<p align="center"><a href="../README.md#technical-documentation">← Technical Documentation</a> | <a href="./shell.pt-BR.md">Ler em português</a></p>

<div align="center">

# Header and Footer

*Shared header and footer composition, ownership and validation.*

</div>

<div align="center">

[Ownership](#ownership) · [Usage](#usage) · [Validation](#validation)  
[Contact](#contact)

</div>

---

<a id="ownership"></a>

### Ownership

- `components/web/header.html` and `components/web/footer.html`: contextual composition; consume the canonical navigation, buttons, localization and social components. `config/brand.json` owns institutional URLs; `config/navigation.json` owns landing section IDs, semantic roles, order, social destinations and labels. Translations are in `config/translations.json`.
- `styles/header.css` and `styles/footer.css`: shell layout, responsive placement and editorial optical icon geometry; consume the shared foundations, [motion](motion.md), [navigation](navigation.md) and [buttons](buttons.md).
- `scripts/navigation.js`: measures sticky height, forwards preference commands and synchronizes an optional approved menu animation with the native disclosure state. Global preferences follow [presentation.md](presentation.md).
- `components/web/animated_icons.html`, `styles/animated_icons.css`, `scripts/animated_icons.js`: shared link artwork, fallback, hover/focus playback intent and final-frame reduced motion. Asset loading and variants are owned by UI.assets (see [presentation.md](presentation.md)).
- `components/web/footer.html` and `styles/animated_icons.css`: Follow & Connect content, icon-only actions and geometry. The parent controls placement; no separate player or preference state.

Footer headings use the shared [editorial primitives](editorial.md); placement and spacing remain shell responsibilities.

<p align="right"><sub><a href="#readme-top">↑ Back to top</a></sub></p>

---

<a id="usage"></a>

### Usage

Load brand and navigation from the same immutable Design System version. The existing `brand_assets` key in `config/brand.json` points to the Design System repository; its name is retained for compatibility with current consumers. The canonical landing destination is `brand.website`. Section roles home/about/portfolio resolve to IDs in `navigation.sections` through `navigation.landing_href`. Do not hardcode fragments or repeat URLs. The builder must verify actual target sections before publication.

```jinja
{% import 'components/web/header.html' as h %}
{% import 'components/web/footer.html' as f %}
{{ h.landing_header(brand,navigation,logo_src) }}
{{ f.footer(brand,navigation,'',logo_src,privacy_href,terms_href,year=build_year) }}
```

Report composition:

```jinja
{{ h.report_header(brand,navigation,sections,landing_url,logo_src) }}
{{ f.footer(brand,navigation,none,logo_src,privacy_href,terms_href,year=build_year,report=true) }}
```

`build_year` is supplied by the Builder from its reference date; direct fixtures must supply an explicit year.

`sections` contains project-local translation keys and local hash hrefs, matching `data-ui-section` IDs. For local fixtures a resolved landing URL without fragment can be supplied to both report macros; `none` selects `brand.website`. The footer logo and Header EP. resolve to the same home role as Navigation/Home. Back to Portfolio is present once in every report Header and points to the portfolio role. Back to Top targets the current `#top`, after Terms of Use, only in report Footers (including the internal legal reading root on legal pages). Both Landing and report footers render the same icon-only social component exactly once, in the last column; the Contact form does not render it. Social order is LinkedIn, GitHub, Gmail, Discord. Labels remain accessible, with localized tooltips; artwork uses theme rest and copper hover/focus, loops for social and plays once for navigation. Mobile social links form a horizontal row. Reduced motion and inactive tabs stop at the final frame.

Landing, reports and legal pages share one native navigation disclosure at every viewport. The single row contains the logo, language and theme selectors, and the menu at the right. The panel includes contextual section links, the return destination on reports and legal pages, and the three GitHub destinations without a nested menu. The active section remains marked. Native disclosure and static Hamburger/X artwork work without JavaScript or Lottie; optional approved theme variants use UI.assets and never block opening or closing. Reduced motion keeps the static artwork. The header measures `--ui-sticky-offset` and remains sticky during scrolling and retains the visible-locale entry replay contract. The footer uses an identity column and three equal-width navigation, resources and social columns, with equal gutters; tablet keeps the latter three equal and mobile centers the CV action. Identity is logo/name, two shared bio paragraphs and the canonical CV action; no tagline, About heading or watermark. Navigation uses compact artwork links without descriptions or arrows. Resources contains Portfolio, Knowledge Base and Blog; the latter uses the shared development notice rather than a fabricated destination. The legal links remain beside copyright, with Back to Top only on reports. Tablet and mobile reflow without changing order. Editorial optical scales: Home 136%, Award 100%, All Projects 95%, About Me 180%, Contact 80%. Editorial icons use theme-rest/copper-hover. `logo_src` resolves the canonical logo; legal URLs must be real destinations supplied by the builder, not placeholders. No document migration or legal content is generated here.

<p align="right"><sub><a href="#readme-top">↑ Back to top</a></sub></p>

---

<a id="validation"></a>

### Validation

Run `python3 tests/support.py` with canonical assets and the supported browser. Shell fixtures cover contextual destinations, social placement/order, universal navigation, themes/locales, native fallback and real shared Lottie playback. Local tests are technical checks only. Verify integrated shell composition and GitHub Pages delivery separately.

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
