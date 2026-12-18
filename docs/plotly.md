<a id="readme-top"></a>

<p align="center"><a href="../README.md#technical-documentation">← Technical Documentation</a> | <a href="./plotly.pt-BR.md">Ler em português</a></p>

<div align="center">

# Plotly presentation adapter

*Chart integration, localization, theme adaptation and validation.*

</div>

<div align="center">

[Integration contract](#integration-contract) · [Translation and data identity](#translation-and-data-identity) · [Styling and updates](#styling-and-updates)  
[Validation](#validation) · [Editorial chart composition](#editorial-chart-composition) · [Contact](#contact)

</div>

---

The notebook owns each native Plotly figure and its analytical outputs. The report loads the English JSON and the translated PT-BR JSON through declared chart paths. No intermediate chart schema or notebook adapter is required.

<a id="integration-contract"></a>
### Integration contract

Use Plotly Python in the notebook, show each relevant figure and export the native JSON with transparent `paper_bgcolor` and `plot_bgcolor`. Declare the English path in `project.json`; the corresponding PT-BR file is in the `pt-BR/` subdirectory. The existing `ProjectEvidence.chart()` consumer validates these files and encodes them as inert JSON. The report uses `p.prepared_chart(spec)` (see [report contract](report_content.md)). The builder selects the shared local runtime only when declared charts require it. No CDN is required.

<a id="translation-and-data-identity"></a>
### Translation and data identity

Shared UI messages belong to `config/translations.json` in the Design System (including the chart fallback). Project-specific scientific labels remain in each project’s existing `translations.json`, where their context and provenance are maintained. Do not create another dictionary or centralize unrelated labels merely because their strings match. The two native figures are the runtime inputs; the catalogs are the translation sources.

Use the existing locale-first message catalogs to produce only the missing language variant. Translate display text, keeping analytical values, category IDs, trace order, customdata, colors and interaction parameters unchanged. Preserve Plotly hover tokens. The browser uses the two native figures and applies localized text differences through Plotly APIs. No separate theme variant is needed.

<a id="styling-and-updates"></a>
### Styling and updates

The runtime follows the existing language and theme preferences. On the standard path, compact charts use `staticPlot: true`. After `Plotly.newPlot()`, the adapter uses `Plotly.react()`, `Plotly.relayout()` and `Plotly.restyle()` for locale and contrast changes. Figures remain transparent; authored scientific colors are preserved. The section heading supplies the visible chart title. Standard mounts use native resize, and each graph serializes its updates. Validate the preservation of selection, range, menu and trace visibility in the browser before release.

For editorial mounts with demonstrated narrow-width issues, the adapter composes the native layout from the current locale before rendering at the measured width. It rearranges margins, legends and visible heatmap colorbars at mount widths up to 480 px; the sensitivity figure retains its four panels in vertical order on narrow mounts. A clean native reconstruction restores the authored wide layout and carries explicit Cartesian ranges, trace visibility, selected points and drag mode. Narrow categorical axis labels may wrap at existing word boundaries; the original localized text and scientific arrays are unchanged. Compact and unaffected mounts use the standard update path. Validate transitions and interaction state before release.

<a id="validation"></a>
### Validation

Run `python -B tools/check_schemas.py --source <portfolio>` for native Plotly figure validation, `python -B tests/test_report_content.py` for consumer controls, and `python -B tests/test_plotly.py` with the configured browser for actual interaction regression. The shared optional runtime is `assets/vendor/plotly/plotly.min.js` (4.1.1, bytes from Plotly.py 7.1.0); see [MIT notice](../LICENSE.md#mit). Schema validation checks structure. Verify scientific equivalence separately by comparing values, trace order and identifiers across locales.

<a id="editorial-chart-composition"></a>
### Editorial chart composition

Use the existing section heading and chart mount. Keep the static fallback accessible, avoid duplicate chart titles and validate narrow viewports, dense labels and native controls. No extra cards or theme-specific figure copies.

For native Plotly modebar and date/number formatting, the adapter loads the official Brazilian locale once through the canonical JSON asset cache and registers once per runtime. No per-chart locale payload. Source: JSON transcription of `plotly/plotly.js` v3.3.1, `lib/locales/pt-br.js`, upstream blob `9a85104b0627a11f7f984b2d2ecdec502c2e957d`; [MIT notice](../LICENSE.md#mit), original upstream license blob `13ffac3c942fd6f6e8af7d4e58860bb306db3e2f`. English is Plotly's built-in locale. Upstream locale coverage is limited to its dictionary; project-specific labels use the central dictionary. No second translation preference is introduced.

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
