<a id="readme-top"></a>

<p align="center"><a href="../README.md#technical-documentation">← Technical Documentation</a> | <a href="./report_sections.pt-BR.md">Ler em português</a></p>

<div align="center">

# Report sections

*Reusable report sections, conclusions, references and evidence navigation.*

</div>

<div align="center">

[Generic content slot](#generic-content-slot) · [Conclusion and reusable disclosure](#conclusion-and-reusable-disclosure) · [Evidence downloads](#evidence-downloads)  
[References](#references) · [Verification](#verification) · [Contact](#contact)

</div>

---

Load resources from `config/ui.json` in canonical order; use `tools/presentation.py` for shared and content message references. No report-specific preference, dictionary, or page builder is required. Every project-specific visible string must be a `message('content.…')` reference except invariant evidence (filenames, format identifiers, source data). Technical text/CSV values are displayed as authored, not machine-translated. Do not bind translation text to a parent containing controls or child markup.

<p align="right"><sub><a href="#readme-top">↑ Back to top</a></sub></p>

---

<a id="generic-content-slot"></a>

### Generic content slot

`report_sections.section(section, level=2, navigable=none)` composes the canonical heading and section wrapper with caller content. The report content service prepares section keys, artifacts and chart specifications from project-owned metadata. Conclusion and References consume the same descriptor (id, title key and optional description key); the wrapper owns the heading and navigation attribute. With navigable=none, the descriptor determines navigation (default true). Nested compositions may set navigable=false and level=3. Report headings, conclusions, evidence downloads, validation summaries and reference groups declare the shared editorial motion profile on their outer wrappers. See [the consumer contract](report_content.md).

<p align="right"><sub><a href="#readme-top">↑ Back to top</a></sub></p>

---

<a id="conclusion-and-reusable-disclosure"></a>

### Conclusion and reusable disclosure

`report_sections.conclusion(descriptor,items,limitations=none,next_steps=none,level=2,navigable=none, columns=1)` renders the shared section heading and native disclosure rows. Supply nonempty `{label,comment,body}` items; `body` is a list of localized analytical paragraphs. The default one-column composition uses exclusive selection and a permanently visible localized `comment`. With `columns=2`, rows are independent and comments appear inside the expanded body. All rows start closed. Locale and theme changes do not reconstruct the list. `beyond_results(id,limitations=none,next_steps=none,level=3)` composes a static optional block with localized paragraph references for Limitations and localized unordered list items for Next Steps. Both columns share the canonical grid and stack when narrow. Neither column uses disclosure controls. Omit empty blocks.

Reusable indexed rows, Search-to-X and search controls are documented in [disclosure](disclosure.md). The report composes these primitives; it does not own their state, event handling or styles.

Report-specific conclusion disclosure layout and heading separators belong to `styles/report_sections.css`; generic disclosure state, search and animation remain in `styles/disclosure.css`.

<p align="right"><sub><a href="#readme-top">↑ Back to top</a></sub></p>

---

<a id="evidence-downloads"></a>

### Evidence downloads

Place native download links in the scientific section they support. The builder validates explicit resource declarations, regular in-root files, portable paths and local destinations. Use the prepared `report.files` or `report.artifacts` URL; do not enumerate directories, publish private inputs or generate new evidence in the report. Files remain byte-identical to their declared sources. No preview or explorer runtime is required.

<p align="right"><sub><a href="#readme-top">↑ Back to top</a></sub></p>

---

<a id="references"></a>

### References

`references(descriptor,sources=none,topics=none,methods=none,level=2,navigable=none)` is static, optional and uses the editorial grid (5/7 when both groups exist) with a canonical divider, without decorative surfaces. `sources` accepts `{label,href,description?,licenses?,note?,overview?}`; actual dataset license links only, optional dataset overview metrics in the shared metric format. `topics` accepts localized `{label,href}` for official Knowledge Base areas; shared diagonal links with neutral rest colour. `methods` is a list of localized references rendered by the existing monochrome method tags. Technical References occupies full width without data sources, and all columns stack at the shared mobile breakpoint. No tabs, rotation, technology duplication or separate reproducibility block. Notebook and Documentation remain in Hero. The builder validates local destinations and fragments; external destinations and dataset license scope require explicit consumer verification before publication. An optional localized `note` appears after the license badges and before the dataset overview.

<p align="right"><sub><a href="#readme-top">↑ Back to top</a></sub></p>

---

<a id="verification"></a>

### Verification

Run `python tests/test_report_sections.py` and `python tests/test_interactive.py` with the canonical environment. Tests cover path rejection, authorized downloads, bilingual startup and state preservation, localized fallback and accessible labels, no-script access, reduced motion, mobile containment, and catalogue search regressions. The fixture uses synthetic evidence. Verify real project reports and public URLs separately from synthetic fixtures.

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
