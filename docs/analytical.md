# Analytical components

Optional primitives for report content; no imposed report grid, data processing, chart engine or builder. Import `components/web/analytical.html` with the canonical Jinja environment. Use the shared resource manifest. A project can also supply ordinary semantic HTML directly. Do not duplicate the shared CSS in project content.

| Macro | Contract |
|---|---|
| `surface()` | Jinja call block, optional surface for arbitrary content; same 22px padding, 16px radius, border and shadow as All Projects. The catalogue alone adds its interactive hover. |
| `grid(columns=2)` | Call block using the canonical editorial grid. One, two or three equal columns, adapted to the shared responsive grid. |
| `metrics(items, compact=false, section_motion=false, protagonist=false, group=none)` | List of `{value,label,note?,accent?}`. Supports editorial strips, compact compositions and an optional first protagonist. Values, labels and notes may be localized references. Accent applies only to an explicitly selected protagonist. Empty lists are omitted. |
| `divider()` | Semantic horizontal rule using the shared border token. |
| `prose()` | Call block for paragraphs, lists and other semantic text. |
| `callout(title=none)` | Aside call block with optional shared minor heading. Neutral emphasis, not an automatically inferred validation status. |
| `figure(caption=none)` | Call block for a plot or other figure with optional localized caption. Plot and application code/data remain consumer-owned; no automatic resizing or theme adapter here. |
| `image_figure(image, caption=none)` | Static figure with required `src`, `alt`, optional paired `light`/`dark` or `en_src`/`pt_br_src`. The central asset service switches variants. |
| `data_table(caption, columns, rows, note=none, source=none, highlight_rows=none, highlight_cells=none, editorial=true)` | Native semantic table with a localized caption, columns `{label,numeric?,row_header?}` and ordered rows. Optional localized note/source and explicit zero-based row/cell highlights. Editorial heading enabled by default. Numeric formatting is consumer-owned. Empty columns omit the table. |

The All Projects catalogue consumes `ui-editorial-grid ui-grid--three` and `ui-surface` directly; Selected Projects consumes `metrics(...,true)`. These primitives preserve the current approved canonical geometry derived from the Selected Projects and All Projects studies. Analytical surfaces do not inherit catalogue hover motion. Figures, tables and prose may be used without a surface; interactive applications can use a surface or free composition. Reuse `interactive.evidence()` for image evidence playback, Navigation for links and Buttons for actions. Do not add separate chart/table/application cards, per-project palettes, independent preference state or duplicate Evidence controls. Plotly, Conclusion and References consume the integrated canonical components documented in their respective contracts.

Supply translated content through the existing presentation dictionary and `message(key)`. Do not use fixture numbers as project results. Table values and units, captions, figure alt text, accessible controls and plot behavior are the consumer's responsibility. An empty table body is valid only when the consumer intentionally supplies headers without observations; provide explanatory text in the surrounding content when applicable.

Verification: `python tests/test_analytical.py` and `python tests/test_interactive.py`. Browser fixtures use synthetic evidence and require the canonical fonts. Test both themes, language change, table semantics and contained overflow, shared metric/card geometry, responsive columns and no-JavaScript fallback. This is technical validation, not integrated visual acceptance or publication.


## Editorial indicators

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

### Structural dividers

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

Integrated visual acceptance remains pending.


## Integrated evidence composition

The canonical grid accepts evidence=true for one analytical
figure followed by its interpretation. At wide desktop sizes,
the pair uses an asymmetric 8/4-column composition with a
canonical vertical divider.

At smaller sizes the figure and interpretation stack, preserving
the available chart width. Ordinary comparative grids remain
available through the existing columns argument.

Report sections use the shared 24px content rhythm. The section
heading does not introduce a duplicate bottom margin in this
composition.


## Editorial tables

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

Integrated visual acceptance remains pending.

Integrated metric bands suppress cell-top rules because the surrounding summary owns its horizontal dividers. All values and units remain consumer-supplied.
