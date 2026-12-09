<a id="readme-top"></a>

<p align="center"><a href="../README.md#technical-documentation">← Technical Documentation</a> | <a href="./report_sections.pt-BR.md">Ler em português</a></p>

<div align="center">

# Report sections

*Reusable report sections, conclusions, references and evidence navigation.*

</div>

<div align="center">

[Generic content slot](#generic-content-slot) · [Conclusion and reusable disclosure](#conclusion-and-reusable-disclosure) · [Artifact Explorer](#artifact-explorer)  
[References](#references) · [Verification](#verification) · [Contact](#contact)

</div>

---

Load resources from `config/ui.json` in canonical order; use `tools/presentation.py` for shared and content message references. No report-specific preference, dictionary, or page builder is required. Every project-specific visible string must be a `message('content.…')` reference except invariant evidence (filenames, format identifiers, source data). Technical text/CSV values are displayed as authored, not machine-translated. Do not bind translation text to a parent containing controls or child markup.

<p align="right"><sub><a href="#readme-top">↑ Back to top</a></sub></p>

---

<a id="generic-content-slot"></a>

### Generic content slot

`report_sections.section(section, level=2, navigable=none)` composes the canonical heading and section wrapper with caller content. The report content service prepares section keys, artifacts and chart specifications from project-owned metadata. Conclusion, Outputs and References consume the same descriptor (id, title key and optional description key); the wrapper owns the heading and navigation attribute. With navigable=none, the descriptor determines navigation (default true). Nested compositions may set navigable=false and level=3. Outputs uses the shared fallback description when none is declared. Report headings, conclusions, evidence previews, validation summaries and reference groups declare the shared editorial motion profile on their outer wrappers. See [the consumer contract](report_content.md).

<p align="right"><sub><a href="#readme-top">↑ Back to top</a></sub></p>

---

<a id="conclusion-and-reusable-disclosure"></a>

### Conclusion and reusable disclosure

`report_sections.conclusion(descriptor,items,limitations=none,next_steps=none,level=2,navigable=none, columns=1)` renders the shared section heading and native disclosure rows. Supply nonempty `{label,comment,body}` items; `body` is a list of localized analytical paragraphs. The default one-column composition uses exclusive selection and a permanently visible localized `comment`. With `columns=2`, rows are independent and comments appear inside the expanded body. All rows start closed. Locale and theme changes do not reconstruct the list. `beyond_results(id,limitations=none,next_steps=none,level=3)` composes a static optional block with localized paragraph references for Limitations and localized unordered list items for Next Steps. Both columns share the canonical grid and stack when narrow. Neither column uses disclosure controls. Omit empty blocks. Outputs is a separate optional section after Conclusion and before References; it does not use a disclosure.

Reusable indexed rows, Search-to-X and search controls are documented in [disclosure](disclosure.md). The report composes these primitives; it does not own their state, event handling or styles.

Report-specific conclusion disclosure layout and heading separators belong to `styles/report_sections.css`; generic disclosure state, search and animation remain in `styles/disclosure.css`.

<p align="right"><sub><a href="#readme-top">↑ Back to top</a></sub></p>

---

<a id="artifact-explorer"></a>

### Artifact Explorer

Use `tools/artifact_preview.py:prepare_artifact(root,relative,allowed,label=None)` for each explicitly authorized file. The report content service supplies the exact allowed relative paths, trusted publication root, safe resolved local URL, and unique component IDs; it must never expose private inputs or construct URLs from query strings. No automatic folder enumeration. This helper accepts regular in-root non-symlink files only and uses the same portable path contract as `routing.path_name`: ASCII letters, digits, underscores, hyphens and single-dot-separated segments. Spaces, non-ASCII names, percent encoding and unsafe segments are rejected before preview; no source file is renamed. The returned path is relative to the publication root; resolve it with `routing.relative_href` for a report. The report does not fetch or execute arbitrary text. PNG/JPEG/SVG use image elements (SVG never inline or object); CSV uses a semantic table of up to five data rows and 12 columns; TXT and JSON display inert UTF-8 source. Text reads are bounded to 64 KiB and CSV cells to 300 characters. Truncated previews are identified; invalid/unsupported formats including PDF receive a localized download fallback. A browser-independent embedded PDF reader is not provided. Only authorized downloadable evidence may enter this component; the builder must ensure safe MIME types and no active documents are exposed inline. A missing image has a localized fallback. Image alternatives and text preview labels reuse the artifact title (or filename when no title is declared). Download links combine the localized action with that title through native accessible references; the visible text and original file URL remain unchanged; the canonical download SVG (`navigation.arrow('download')`) provides the shared hover/focus motion without a button surface. No preview generates new results or edits source data.

`outputs(descriptor,files,level=2,navigable=none)` composes a canonical independent section heading and `artifact_explorer(id,files,level=3)`. Prepared artifact objects may supply localized `title`, `label` (description), `type`, and `category`; `path` preserves original identity. Type options and counts are derived from the declared files, with the first type selected initially; category options are optional and consumer-defined with an All option when at least two distinct categories are present. Do not duplicate artifact types as categories. Shared artifact types use `shared.artifacts.figures`, `shared.artifacts.tables` and `shared.artifacts.metrics`; category labels remain consumer-owned. Shared navigation owns filter selection; the explorer combines type, category and bilingual search, including original path/name/format. The 4/8 editorial grid uses localized list scrolling and responsive stacking. Selecting an item updates its preview. When the selected panel becomes visible, the shared entry keyframes provide a short transition using existing motion tokens, without delaying selection, changing natural layout height or replaying an unchanged selection. Reduced motion and unenhanced links remain static. Filtering restores the last explicit selection for the active type when visible, otherwise retains a visible preview or selects the first matching artifact. Automatic previews never overwrite that preference; a new explicit selection replaces it. Preferences are scoped to the current page instance. With no matches, no preview is displayed. Close/Escape clears the query explicitly; language/theme changes preserve selected item, query, search expansion and active filters. Without JavaScript, the search and filter controls are hidden and all previews/download links are reachable via native anchors. No extra library.

<p align="right"><sub><a href="#readme-top">↑ Back to top</a></sub></p>

---

<a id="references"></a>

### References

`references(descriptor,sources=none,topics=none,methods=none,level=2,navigable=none)` is static, optional and uses the editorial grid (5/7 when both groups exist) with a canonical divider, without decorative surfaces. `sources` accepts `{label,href,description?,licenses?,overview?}`; actual dataset license links only, optional dataset overview metrics in the shared metric format. `topics` accepts localized `{label,href}` for official Knowledge Base areas; shared diagonal links with neutral rest colour. `methods` is a list of localized references rendered by the existing monochrome method tags. Technical References occupies full width without data sources, and all columns stack at the shared mobile breakpoint. No tabs, rotation, technology duplication or separate reproducibility block. Notebook and Documentation remain in Hero. The builder validates local destinations and fragments; external destinations and dataset license scope require explicit consumer verification before publication.

<p align="right"><sub><a href="#readme-top">↑ Back to top</a></sub></p>

---

<a id="verification"></a>

### Verification

Run `python tests/test_report_sections.py` and `python tests/test_interactive.py` with the canonical environment. Tests cover bounded previews and path rejection, bilingual startup and state preservation, localized fallback and accessible labels, no-script access, reduced motion, mobile containment, and catalogue search regressions. The fixture uses synthetic evidence. Verify real project reports and public URLs separately from synthetic fixtures.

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
