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

`tools/plotly_presentation.py`, `components/web/plotly.html`, `scripts/plotly.js` and `styles/plotly.css` form the optional chart adapter. The report owns its actual figure and content translations. The adapter consumes `UI.theme.current()` and `UI.i18n.current()` and listens to the existing committed state events. It never owns a preference, reads browser language, or changes analytical values.

<p align="right"><sub><a href="#readme-top">↑ Back to top</a></sub></p>

---

<a id="integration-contract"></a>

### Integration contract

The canonical builder supports one optional, shared Plotly.js runtime per page with graphs. Reports select it through declared charts and `p.prepared_chart(spec)` (see [report contract](report_content.md)). Ordinary builds without a declared chart consumer do not copy the runtime. The adapter does not fetch a CDN or introduce another runtime. Use the shared editorial headings and analytical figure/surface primitives outside the mount. Give each chart a unique ID. The adapter defaults to `responsive: true` and `displaylogo: false`; declare `config` only for additional or overriding settings. The browser runtime always enforces responsiveness and its own locale/compact-mode settings. Keep the project palette explicit. Example:

<details>
<summary><strong>Python and Jinja integration example</strong></summary>

```python
import json
from plotly_presentation import chart_payload

spec = chart_payload(
    'demand', json.loads(fig.to_json()), local=translations,
    translations={
        'layout': {
            'title.text': 'content.chart.title',
            'xaxis.title.text': 'content.chart.axis',
            'xaxis.ticktext': ['content.work', 'content.holiday'],
            'updatemenus[0].buttons[0].label': 'content.chart.show',
        },
        'traces': [{'index': 0, 'fields': {
            'name': 'content.chart.series',
            'text': ['content.work', 'content.holiday'],
            'hovertemplate': 'content.chart.hover',
        }}],
    },
    palette='ep-muted-pastel',
    colors=[{'trace': 0, 'path': 'marker.color',
             'palette': 'ep-muted-pastel', 'index': 0}],
)
```

```jinja
{% import 'components/web/plotly.html' as p %}
{{ p.chart('demand', message('content.chart.accessible_label'), message('content.chart.fallback')) }}
{{ spec }}
```

</details>

`chart_payload` returns safely encoded inert JSON. Supply JSON-compatible figure data and layout, not an arbitrary Plotly HTML export. Animated frames need separate project integration. The runtime discovers mounts after the initial language commit, on global preference/resize events, when a late runtime first becomes available, or through an explicit `await UI.plotly.refresh()` after a dynamic mount/runtime load. Evidence changes schedule only registered graphs in the emitting evidence root; new dynamic mounts still require explicit discovery. Keep specs immutable for the lifetime of each mount. Initial rendering uses the already-resolved global language/theme; the fallback remains visible until a successful mount. Fixed input width is removed for responsive containers; authored height is retained.

<p align="right"><sub><a href="#readme-top">↑ Back to top</a></sub></p>

---

<a id="translation-and-data-identity"></a>

### Translation and data identity

Use the same locale-first `content.*` dictionaries and message keys as the rest of the report. All supplied bindings must exist in both languages. `chart_payload` accepts only presentation fields, not data, ranges, filters or visibility. See `LAYOUT_TEXT` and `TRACE_TEXT` for supported fields. Axis titles, tick labels, annotations, legend titles/names, trace hover/text templates, dropdown labels, range-selector buttons and slider labels use explicit bindings. Supply every translatable field; omitted fields are invariant and will not be guessed. Plotly tokens `%{x}`, `%{text}`, `%{y:.2f}` remain untouched by the shared message formatter. Use stable category values with `tickvals`/translated `ticktext` and per-point presentation `text` with `%{text}` in hover; do not replace underlying category IDs. Pie/sunburst legends that derive labels directly from data, dynamic menu arguments carrying localized values, and animated figures need explicit project-level integration rather than rewriting data identities. Scalar fields require scalar message keys; ticktext requires an array. Array lengths are checked against declared tickvals or unambiguous flat point coordinates when available. Other dimensions require consumer validation. The project owns meaningful wording and translation coverage. Reuse one message key across ticks, point text, series names or hover bindings when they express the same concept and presentation format. Keep distinct meanings and independently authored copy separate, even when their current text matches. Never infer shared meaning from text equality alone. Stable model names may also reuse project-owned, chart-independent semantic keys across charts; context-specific titles, metric labels and hover formats remain independent.

For native Plotly modebar and date/number formatting, the adapter loads the official Brazilian locale once through the canonical JSON asset cache and registers once per runtime. No per-chart locale payload. Source: JSON transcription of `plotly/plotly.js` v3.3.1, `lib/locales/pt-br.js`, upstream blob `9a85104b0627a11f7f984b2d2ecdec502c2e957d`; [MIT notice](../LICENSE.md#mit), original upstream license blob `13ffac3c942fd6f6e8af7d4e58860bb306db3e2f`. English is Plotly's built-in locale. Upstream locale coverage is limited to its dictionary; project-specific labels use the central dictionary. No second translation preference is introduced.

<p align="right"><sub><a href="#readme-top">↑ Back to top</a></sub></p>

---

<a id="styling-and-updates"></a>

### Styling and updates

Institutional tokens set typography, paper/plot surfaces, grid, axes, legend, hover, controls and borders. Analytical palettes are distinct. Optional categorical `palette` sets the colorway from `config/colormaps.json`; explicit `colors` bindings resolve categorical indices or lists of indices, or continuous `colorscale` references. Preserve authored colors unless an explicit binding is supplied; do not recolor semantic categories indiscriminately. A continuous scale remains the same across themes. `colors` supports marker/line/fill paths and marker/trace colorscales. Project data semantics, redundant encoding and palette choice are authored in the report.

After initial `newPlot`, theme and text changes use `Plotly.relayout` and `Plotly.restyle` on the existing graph. Native config locale changes use `Plotly.react` with the live data/layout, not the original specification. No newPlot, purge, replacement of data arrays, or explicit resets of zoom/menu/visibility/selection occur on theme/locale changes. Editorial geometry is measured after any awaited native locale update; the recorded width is the applied width, and further changes during the update are reconciled. Work is serialized per graph and coalesced to the latest global preferences; a failure invalidates the recorded presentation state for that graph, does not block others, and can retry on a later refresh even when the user reverts to the last successful preference. The tested scope is Cartesian charts and their controls; verify every real project figure and uncommon chart type before publication.

<p align="right"><sub><a href="#readme-top">↑ Back to top</a></sub></p>

---

<a id="validation"></a>

### Validation

Run `python tests/test_plotly.py` in the existing environment with Plotly, Jinja2, Playwright and a Chromium-compatible browser. The suite loads the actual installed Plotly.js bundle after DOM ready; it covers native modebar translation, localized hover, theme palette, category identities, repeated switches, selection/zoom/menu/visibility, failure isolation, responsive width and no-JS fallback. Run `test_presentation.py` because the shared formatter excludes native `%{...}` syntax. Bike Sharing and Credit Risk Modeling declare 16 and 14 saved chart specifications, respectively. Revalidate chart translations, responsiveness and public delivery for release; component tests alone do not establish those results.

The shared optional runtime is `assets/vendor/plotly/plotly.min.js` (4.1.1, exact bytes from Plotly.py 7.1.0). `resource_paths(..., plotly_runtime=True)` selects it; `copy_resources` requires the same selection. Consumers must explicitly include its resolved URL. Builds without charts do not need the runtime. Declared report charts select it. The existing vendor MIT license matches the tagged upstream license. The adapter normalizes the pinned runtime’s modebar logo link and removes its unreferenced repeated decorative group ID after plots and redraws, without changing vendor code or branding.

<p align="right"><sub><a href="#readme-top">↑ Back to top</a></sub></p>

---

<a id="editorial-chart-composition"></a>

### Editorial chart composition

Prepared report charts render their localized label as the
canonical external Analytical Subheading. The adapter suppresses
the duplicate internal Plotly title for this variant.

The optional editorial argument of chart() enables the same
presentation in other compositions.

Editorial charts consume the section background and canonical
Inter typography. Scientific palettes and all trace data remain
unchanged.

Initial geometry reserves separate space for the native modebar,
legend and range/update controls. The adapter does not remove
native controls or rewrite their arguments.

Axes use automatic margins. Simple categorical horizontal bars adapt label wrapping, margins and height to the actual container width without changing category values or error bars. All editorial charts use the actual container width; narrow layouts reduce margins, stack native range selectors and update menus, and rotate heatmap axis labels as needed. A single native colorbar keeps a stable horizontal orientation below the plot at every width to avoid Plotly 4.1.1 redraw artifacts on orientation changes. Geometry updates do not change ranges, trace values, visibility or menu selection. The viewport retains overflow containment as a fallback, not an imposed minimum width.

Geometry is established at mount time and adapted on width changes. Existing theme and locale
updates retain the live Plotly state and do not reset ranges,
visibility or selections.

Exact control clearance, legend wrapping, localized labels and
responsive behavior require final integrated visual validation.

Editorial headings are centered above their chart viewport. Top geometry is compact and reserves separate rows for legends and controls; native menu hover/active fill is mapped to theme accent and on-accent text in the canonical stylesheet (pinned vendor runtime). Compact landing charts keep their own geometry.

Native menu state colors: the vendor active fill is mapped to the accent only outside hover. Hover uses surface/text tokens as a pair; the header arrow always uses the theme text token. Test the actual pointer transitions in both themes, including the active option.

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
