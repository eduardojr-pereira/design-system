<a id="readme-top"></a>

<p align="center"><a href="../README.md#technical-documentation">← Technical Documentation</a> | <a href="./analytical.pt-BR.md">Ler em português</a></p>

<div align="center">

# Analytical components

*Shared report primitives for metrics, evidence compositions and editorial tables.*

</div>

<div align="center">

[Editorial indicators](#editorial-indicators) · [Integrated evidence composition](#integrated-evidence-composition) · [Editorial tables](#editorial-tables)  
[Contact](#contact)

</div>

---

Optional primitives for report content; no imposed report grid, data processing, chart engine or builder. Import `components/web/analytical.html` with the canonical Jinja environment. Use the shared resource manifest. A project can also supply ordinary semantic HTML directly. Do not duplicate the shared CSS in project content.

<details>
<summary><strong>Macro contracts</strong></summary>

| Macro | Contract |
|---|---|
| `surface()` | Jinja call block, optional surface for arbitrary content; same 22px padding, 16px radius, border and shadow as All Projects. The catalogue alone adds its interactive hover. |
| `grid(columns=2, evidence=false, reverse=false, section_motion=false)` | Call block using the canonical editorial grid. One, two or three equal columns, adapted to the shared responsive grid. |
| `metrics(items, compact=false, section_motion=false, protagonist=false, group=none, balanced=false, band=false, integrated=false)` | List of `{value,label,note?,accent?}`. Supports editorial strips, compact compositions and an optional first protagonist. Values, labels and notes may be localized references. Accent applies only to an explicitly selected protagonist. Empty lists are omitted. `balanced` balances a three-item layout; `band` adds the bounded centered presentation; `integrated` uses the surrounding summary rule instead of a separate band rule. |
| `divider()` | Semantic horizontal rule using the shared border token. |
| `prose(section_motion=false)` | Call block for paragraphs, lists and other semantic text. |
| `callout(title=none)` | Aside call block with optional shared minor heading. Neutral emphasis, not an automatically inferred validation status. |
| `figure(caption=none)` | Call block for a plot or other figure with optional localized caption. Plot and application code/data remain consumer-owned; no automatic resizing or theme adapter here. |
| `image_figure(image, caption=none)` | Static figure with required `src`, `alt`, optional paired `light`/`dark` or `en_src`/`pt_br_src`. The central asset service switches variants. |
| `data_table(caption, columns, rows, note=none, source=none, highlight_rows=none, highlight_cells=none, editorial=true)` | Native semantic table with a localized caption, columns `{label,numeric?,row_header?}` and ordered rows. Optional localized note/source and explicit zero-based row/cell highlights. Editorial heading enabled by default. Numeric formatting is consumer-owned. Empty columns omit the table. |

</details>

The All Projects catalogue consumes `ui-editorial-grid ui-grid--three` and `ui-surface` directly; Selected Projects consumes `metrics(...,true)`. These primitives preserve the approved canonical geometry used by Selected Projects and All Projects. Analytical surfaces do not inherit catalogue hover motion. Figures, tables and prose may be used without a surface; interactive applications can use a surface or free composition. Reuse `interactive.evidence()` for image evidence playback, Navigation for links and Buttons for actions. Do not add separate chart/table/application cards, per-project palettes, independent preference state or duplicate Evidence controls. Plotly, Conclusion and References consume the integrated canonical components documented in their respective contracts.

Supply translated content through the existing presentation dictionary and `message(key)`. Do not use fixture numbers as project results. Table values and units, captions, figure alt text, accessible controls and plot behavior are the consumer's responsibility. An empty table body is valid only when the consumer intentionally supplies headers without observations; provide explanatory text in the surrounding content when applicable.

Verification: `python tests/test_analytical.py` and `python tests/test_interactive.py`. Browser fixtures use synthetic evidence and require the canonical fonts. Test both themes, language change, table semantics and contained overflow, shared metric/card geometry, responsive columns and no-JavaScript fallback. This is technical validation, not integrated visual acceptance or publication.

<p align="right"><sub><a href="#readme-top">↑ Back to top</a></sub></p>

---

<a id="editorial-indicators"></a>

### Editorial indicators

The metric component supports two narrative compositions:

- An editorial strip of related indicators.
- An asymmetric composition with the first metric as protagonist.

The existing compact variant is retained for narrow evidence
compositions. All variants share the same metric markup and
typographic roles.

Primary KPI sizes follow the approved 40/48/64/80px reference
scale. Secondary values reuse the Editorial Heading token.
Labels use Small Text and notes use Caption. The protagonist
label reuses the canonical Eyebrow component.

Numbers use the principal text colour unless the consumer
explicitly selects copper for exceptional analytical emphasis.
Colour must not imply a positive or negative result.

#### Structural dividers

Both editorial compositions use the same canonical one-pixel
border token for horizontal and vertical rules.

Horizontal rules organize rows. Vertical rules separate adjacent
columns and sit at the midpoint of the inter-column gutter.
When indicators stack, vertical rules at the outer grid edge
are clipped, leaving horizontal separation.

No exterior frame, individual metric background, decorative
card or independent divider colour is introduced.

The metric group fills its allocated inline width, including inside start-aligned reference source compositions. Component width determines the number of columns. The initial
container thresholds are 20rem for compact metrics, 28rem for
standard two-column metrics and 50rem for three-column or
asymmetric compositions.

Project content owns values, units, periods and protagonist
selection. No numerical analysis occurs in the component.

Verify integrated Landing and project report compositions separately from component tests and public delivery.

<p align="right"><sub><a href="#readme-top">↑ Back to top</a></sub></p>

---

<a id="integrated-evidence-composition"></a>

### Integrated evidence composition

The canonical grid accepts evidence=true for one analytical
figure followed by its interpretation. At widths of at least 64rem, the pair uses an asymmetric 8/4-column composition with the editorial gutter, not an additional vertical rule. `reverse=true` reverses the desktop placement while preserving chart-first source order and narrow-screen stacking.

At smaller sizes the figure and interpretation stack, preserving
the available chart width. Ordinary comparative grids remain
available through the existing columns argument.

Report sections use the shared 24px content rhythm. The section
heading does not introduce a duplicate bottom margin in this
composition.

<p align="right"><sub><a href="#readme-top">↑ Back to top</a></sub></p>

---

<a id="editorial-tables"></a>

### Editorial tables

Tables use the canonical Analytical Subheading as the external
title while retaining their native accessible caption.

The editorial presentation uses the section background without
individual cards, zebra patterns, exterior frames or vertical
dividers.

Typography and spacing:

- Column headers: Inter 600, 12px.
- Data: Inter 400, 14px.
- Explicit highlights: Inter 600, 14px.
- Notes and sources: Caption, 12px.
- Cell padding: 12px vertically and 16px horizontally.
- Horizontal dividers: canonical one-pixel border token.

Text aligns to the start; numeric values align to the end and
use tabular figures where supported.

Highlights require explicit consumer selection through
highlight_rows or highlight_cells. They are never inferred from
the ordering, magnitude or sign of numerical results.

The Artifact Explorer uses the same table component with
editorial=false to retain a compact visible native caption
inside the existing file preview hierarchy.

Horizontal scrolling remains local to the accessible table
viewport. No independent sorting, filtering or pagination
controller is introduced in this implementation.

All data, numerical precision, localized formatting and
analytical interpretation remain consumer-owned.

Integrated metric bands suppress cell-top rules because the surrounding summary owns its horizontal dividers. All values and units remain consumer-supplied.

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
