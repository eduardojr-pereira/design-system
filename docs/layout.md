# Canonical editorial layout

`styles/foundations.css` owns typography, semantic colours and
spacing tokens. `styles/layout.css` owns all responsive layout
tokens, editorial containers, grid and equal-column span variants. Page-specific styles compose these primitives.

## Composition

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
These formulas remain subject to integrated visual acceptance.

No page-specific styles or independent theme tokens belong here.

## Consumer integration

Landing editorial sections, Style Guide chapters and report
sections consume the Wide container. Existing immersive Landing
compositions remain unchanged pending their visual review.

Analytical grids and the All Projects catalogue use the same
`ui-editorial-grid` engine and `ui-grid--two` / `ui-grid--three`
span variants. Analytical evidence composition remains in
`styles/analytical.css`. Reading containers
limit prose width without restricting charts and tables.

Nested Wide containers do not introduce a second page gutter.

## Typography resources

Inter Regular and Inter Italic use matching variable-font
resources from Inter version 4.001. The italic variant is
distributed under the existing Inter OFL notice.

Source: https://github.com/google/fonts/tree/e1d6480102fed30739fead0faee463101f892c8f/ofl/inter

Italic Git blob: c177578428248f08eedcc60e292acc6f414c2167

The canonical Inter family selects the genuine italic face
through font-style: italic. Consumers must not register
independent font families or duplicate font resources.
