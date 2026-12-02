<a id="readme-top"></a>

<div align="center">

| [English](./style_guide.md) · [Português](./style_guide.pt-BR.md) |

# Style Guide

*Component demonstration, editorial reference and local review.*

</div>

<div align="center">

[Approved editorial source and local review](#approved-editorial-source-and-local-review) · [Contact](#contact)

</div>

---

The Style Guide is a consumer of the canonical builder and shared components, not a second component library. It uses the existing theme, localization, motion and asset services. The guide-only layout stylesheet arranges demonstration samples and displays semantic color tokens; it never defines shared component styles or theme values.

The explicit `style_guide` page kind is reserved for `style-guide/index.html`; it uses the same page plan, route validation, canonical shell and resource copying as other pages. The page uses the ten declared guide sections and their bilingual example text. Its layout resource is selected only when this page is declared. Ordinary builds omit the guide-only specimens, layout and script; selection of the optional Plotly.js runtime depends on the declared consumers. They inherit the approved shared changes: bilingual institutional tagline, official logo, native external-link policy, return-link underlines and document-top anchor, footer-aware scroll selection, compact navigation and nested menus, indexed disclosures and Search-to-X artwork, animated icon presentation, report reference layout and the Plotly adapter. The guide is a single editorial page; its cover, chapter index, specimens and layout reuse the existing visual foundations. No new runtime services are introduced.

The guide demonstrates foundations, editorial headings, links and actions, analytical primitives, motion and native disclosure. The link examples use matching guide fragments or corresponding sections of the local landing fixture. Standalone carousel arrows are omitted until the canonical working carousel is composed in the guide. Numbers and text are illustrative. The guide also composes the canonical catalogue, two-slide carousel, evidence controls, marquee and all 56 badge specimens from the active catalog. It copies those SVG files only for an explicitly declared guide, never for ordinary builds. Both language versions of status badges are shown as specimens, not validation outcomes. Artwork rights remain pending. The guide adds real Plotly line and heatmap specimens, the canonical palette preview, synthetic CSV/JSON artifact previews and a local send-state demonstration with no transport. The guide selects the shared optional Plotly.js runtime (4.1.1), sourced from pinned Plotly.py 7.1.0; the tagged upstream MIT license and source digest are recorded in the [global third-party notices](../LICENSE.md#third-party-notices). The guide-only adapter calls the existing send-state API and owns no shared behavior. Technical landing/legal fixture routes are for local review only; no actual contact transport or production legal pages are implied.

The editorial guide is versioned and has local visual acceptance (see Approved editorial source and local review below). Local approval of the current guide and the integrated Landing and Bike Sharing consumers does not imply production deployment or third-party rights clearance. The public plan excludes the guide.

Canonical web anchors use a non-sticky document-top target. Absolute HTTPS destinations open in a separate tab with noopener and noreferrer; relative routes, fragments, mailto and local downloads preserve native behavior. This policy is rendered by the shared navigation macro, not a runtime listener. The canonical header uses the same official shell image as the footer, with a localized accessible link label.

Both return links use the shared directional underline, hidden at rest and animated on hover or keyboard focus, in the same semantic accent as the incoming label. Only the label replacement axis differs. Reduced-motion settings remain respected.

Scroll navigation retains the last section until the canonical footer occupies strictly more than half of the viewport below the sticky header. The existing scroll controller clears section selection while the footer dominates and restores it on reverse scroll; a short footer does not clear selection merely because the document reaches its end.

The guide presents both native independent and exclusive indexed disclosures. The shared Search-to-X controller owns playback; native details grouping owns exclusivity. Modern browsers animate intrinsic panel height, while unsupported engines retain native behavior. Reference group labels sit outside their surfaces. Synthetic evidence SVGs and palette strips use the canonical catalog and do not represent real project findings. Guide-specific presentation context is isolated in tools/style_guide.py.

Badge specimens use a compact editorial grid with aligned locale groups. Only section links in the compact Header menu use the corner variant of the canonical arrow primitive; editorial links, radial actions and all other links keep their original diagonal artwork. Both variants share the existing motion. Nested disclosures use the native top layer for lateral placement when sufficient room exists, otherwise the same menu tree supports drilldown and return. Search-to-X fallback SVGs are removed from rendering whenever the player is ready.

Specimen observations originate in `style_guide/samples/observations.csv`: the line chart and displayed observation/series counts are derived from it. The summary JSON and evidence SVGs are generated specimen outputs; regenerate them when changing the CSV. The build rejects a stale summary. The heatmap and the analytical table are separate illustrative examples. The send fixture is outside a form and has no transport; its success state is a local, explicitly selected fixture acknowledgement, never a real server confirmation.

The synthetic Selected Projects specimen includes a compact Plotly line/bar sequence using the canonical evidence frame and chart payload; the second specimen retains image variants. Both are demonstrations, not new portfolio projects. Guide JSON inputs use the shared strict reader, and palette images consume the canonical asset macro.

<p align="right"><sub><a href="#readme-top">↑ Back to top</a></sub></p>

---

<a id="approved-editorial-source-and-local-review"></a>

## Approved editorial source and local review

`style_guide/editorial.json` holds the ten-section bilingual editorial page with locally accepted compact specimens. The file is page content, not a new layout or component implementation. Use this source for editorial review; synthetic plans remain test fixtures only. The ordinary Portfolio publication plan deliberately omits the internal guide.

From the PUC root, with the existing Python environment active, create an isolated plan in Downloads and build through the canonical builder:

<details>
<summary><strong>Reproduce the local Style Guide build</strong></summary>

```bash
WORK=$(mktemp -d "$HOME/Downloads/ep-style-guide-XXXXXX")
export WORK
python -B - <<'PYCODE'
import json, os
from pathlib import Path
plan = json.loads(Path('04_Projetos/config/site-plan.json').read_text(encoding='utf-8'))
page = json.loads(Path('ep-brand-assets/style_guide/editorial.json').read_text(encoding='utf-8'))
assert not any(p['kind'] == 'style_guide' for p in plan['pages'])
plan['pages'].append(page)
(Path(os.environ['WORK']) / 'editorial-plan.json').write_text(json.dumps(plan, ensure_ascii=False, indent=2), encoding='utf-8')
PYCODE
python -B ep-brand-assets/tools/builder.py --source 04_Projetos \
  --plan "$WORK/editorial-plan.json" --output "$WORK/site" --complete-site
```

</details>

The guide is available at `style-guide/index.html` within that local build. No public route or deployment is authorized by this command. The legal and contact specimens remain demonstrations, not release approval.

<p align="right"><sub><a href="#readme-top">↑ Back to top</a></sub></p>

---

<a id="contact"></a>

<!-- EP-FOOTER:START -->
## Contact

<div align="center">

<a href="https://eduardojr-pereira.github.io/data-science-portfolio/"><img src="https://raw.githubusercontent.com/eduardojr-pereira/ep-brand-assets/main/assets/logos/logo_initials.png" alt="EP logo" height="90"></a>

Let's connect and exchange ideas and opportunities.

<a href="mailto:eduardojr.pereira@gmail.com"><img src="https://raw.githubusercontent.com/eduardojr-pereira/ep-brand-assets/main/assets/icons/gmail_icon.svg" alt="Email" height="27"></a>&nbsp;&nbsp;
<a href="https://www.linkedin.com/in/eduardo-jr-pereira/"><img src="https://raw.githubusercontent.com/eduardojr-pereira/ep-brand-assets/main/assets/icons/linkedin_icon.svg" alt="LinkedIn" height="27"></a>&nbsp;&nbsp;
<a href="https://github.com/eduardojr-pereira"><img src="https://raw.githubusercontent.com/eduardojr-pereira/ep-brand-assets/main/assets/icons/github_icon.svg" alt="GitHub" height="27"></a>&nbsp;&nbsp;
<a href="https://discord.com/users/533043855122235393"><img src="https://raw.githubusercontent.com/eduardojr-pereira/ep-brand-assets/main/assets/icons/discord_icon.svg" alt="Discord" height="27"></a>

</div>

<!-- EP-FOOTER:END -->
