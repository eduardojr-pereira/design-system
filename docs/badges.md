<a id="readme-top"></a>

<div align="center">

| [English](./badges.md) · [Português](./badges.pt-BR.md) |

# EP Badge Library

*Visual specifications, usage, provenance and maintenance of the shared badge library.*

</div>

<div align="center">

[Visual specification](#visual-specification) · [Usage and maintenance](#usage-and-maintenance) · [Catalog, sources and rights review](#catalog-sources-and-rights-review)  
[Licensing and third-party attribution](#licensing-and-third-party-attribution) · [Website integration](#website-integration) · [Category rules](#category-rules)  
[Contact](#contact)

</div>

---

**EP Badge Library — approved design and locally accepted integrated composition. Public delivery and third-party rights review remain separate.**

This library supports educational documentation, technology identification and noncommercial portfolio projects.

57 SVGs: 47 technologies, 4 licenses and 6 localized statuses. Topics use text links and Methods use informational HTML/CSS tags; neither category requires SVG assets. The 43 prepared PNG icons live in `assets/icons/technologies/`; original source files are preserved in its `originals/` subdirectory for provenance and future regeneration. They are not additional badge libraries.

<p align="right"><sub><a href="#readme-top">↑ Back to top</a></sub></p>

---

<a id="visual-specification"></a>

## Visual specification

Flat-square SVG, height 20 px, icon box 14 × 14 px, 11 px Verdana/DejaVu Sans text, white icon tile, variable width. Original proportions and approved colors are preserved. Prepared PNGs are embedded in the SVGs; no external service is required to render them.

<p align="right"><sub><a href="#readme-top">↑ Back to top</a></sub></p>

---

<a id="usage-and-maintenance"></a>

## Usage and maintenance

The generated SVGs and their prepared icons are preserved. `config/badges.json` is the source of metadata and provenance. `tools/badge_catalog.py` validates IDs/paths and owns technology ordering. `tools/render_badges.py` generates SVGs from the catalog and prepared PNGs; original sources, SHA-256 hashes, crop parameters and rights-review state remain recorded. Do not edit generated SVGs manually.

Markdown: `![Python](relative/path/to/assets/badges/technologies/python.svg)` (adjust relative path for the consumer). Cross-repository references must use the canonical published paths. HTML: `<img src="relative/path/to/assets/badges/technologies/python.svg" alt="Python" height="20">`; standalone builds may embed the canonical SVG as a data URI. Do not maintain independent copies as sources.

<p align="right"><sub><a href="#readme-top">↑ Back to top</a></sub></p>

---

<a id="catalog-sources-and-rights-review"></a>

## Catalog, sources and rights review

The EP badge compositions, layout, typography, colour selection and original adaptations are authored by Eduardo Junior Pereira, as declared by the rights holder. This attribution does not claim the underlying technology marks. The catalog records composition authorship separately from `rights_review`. See [third-party notices](../LICENSE.md#third-party-notices). A source link is provenance, not a redistribution license. Brand names and marks belong to their respective owners. No trademark permission is asserted. Experimental crops, ecosystem mappings, and third-party licenses must be checked before public use.

<details>
<summary><strong>Badge catalog and rights review</strong></summary>

| Badge | Source | Selection / note | Rights review |
|---|---|---|---|
| ![CSS](../assets/badges/technologies/css.svg) | Asset supplied by the author | original; CSS3 symbol supplied by the author; checkerboard background removed; proportions and colours preserved. | pending |
| ![Visual Studio Code](../assets/badges/technologies/visual_studio_code.svg) | [Source](https://cdn.prod.website-files.com/65e8b43dbacbfb739916dc49/65eaa0b0d49c78b952e22d58_visual-studio-code-2019.svg) | original; Icon supplied by the author; colours and proportions preserved. | pending |
| ![PyTorch](../assets/badges/technologies/pytorch.svg) | [Source](https://cdn.prod.website-files.com/65e8b43dbacbfb739916dc49/65eaa0b0d49c78b952e22d62_pytorch-logo.png) | image_direct; Full image supplied by the author; proportions and colours preserved; white background for contrast in both themes. | pending |
| ![BeautifulSoup](../assets/badges/technologies/beautifulsoup.svg) | [Source](https://cdn.prod.website-files.com/65e8b43dbacbfb739916dc49/65eaa0b0d49c78b952e22d64_beatifulsoup-logo.jpg) | image_direct; Full image supplied by the author; proportions and colours preserved; white background for contrast in both themes. | pending |
| ![Anaconda](../assets/badges/technologies/anaconda.svg) | [Source](https://cdn.prod.website-files.com/65e8b43dbacbfb739916dc49/65eaa0b0d49c78b952e22d57_anaconda-logo.svg) | original; Icon supplied by the author; colours and proportions preserved. | pending |
| ![Adobe Premiere Pro](../assets/badges/technologies/adobe_premiere_pro.svg) | [Source](https://cdn.prod.website-files.com/65e8b43dbacbfb739916dc49/65eaa0b0d49c78b952e22d38_icon50-adobe-premiere-pro.png) | original; Icon supplied by the author; colours and proportions preserved. | pending |
| ![Adobe Photoshop](../assets/badges/technologies/adobe_photoshop.svg) | [Source](https://cdn.prod.website-files.com/65e8b43dbacbfb739916dc49/65eaa0b0d49c78b952e22d3c_icon50-adobe-photoshop.png) | original; Icon supplied by the author; colours and proportions preserved. | pending |
| ![Adobe After Effects](../assets/badges/technologies/adobe_after_effects.svg) | [Source](https://cdn.prod.website-files.com/65e8b43dbacbfb739916dc49/65eaa0b0d49c78b952e22d45_icon50-adobe-after-effects.png) | original; Icon supplied by the author; colours and proportions preserved. | pending |
| ![Altair](../assets/badges/technologies/altair.svg) | [Source](https://raw.githubusercontent.com/vega/altair/main/design/altair-logo-light.svg) | original; Original source colors preserved. | pending |
| ![Apache Cassandra](../assets/badges/technologies/apache_cassandra.svg) | [Source](https://s3.amazonaws.com/webflow-prod-assets/65e8b43dbacbfb739916dc49/65eabb02a15a8b694c889044_cassandra-logo.jpg) | original; Isolated eye symbol; horizontal SVG excluded. | pending |
| ![Apache Hadoop](../assets/badges/technologies/apache_hadoop.svg) | [Source](https://s3.amazonaws.com/webflow-prod-assets/65e8b43dbacbfb739916dc49/65eaa0b0d49c78b952e22d50_icon-hadoop.png) | cropped artwork; Elephant symbol extracted from the original artwork. | pending |
| ![Apache Spark](../assets/badges/technologies/apache_spark.svg) | [Source](https://github.com/devicons/devicon/blob/master/icons/apachespark/apachespark-original.svg) | compact; — | pending |
| ![Bokeh](../assets/badges/technologies/bokeh.svg) | [Source](https://bokeh.org/img/bokeh-icon.svg) | original; Symbol without text; brand size guidelines apply. | pending |
| ![dlib](../assets/badges/technologies/dlib.svg) | [Source](https://github.com/simple-icons/simple-icons/blob/develop/icons/dlib.svg) | compact; — | pending |
| ![Docker Compose](../assets/badges/technologies/docker_compose.svg) | [Source](https://github.com/simple-icons/simple-icons/blob/develop/icons/docker.svg) | compact; Docker ecosystem symbol; colored monochrome variant. | pending |
| ![ipykernel](../assets/badges/technologies/ipykernel.svg) | Asset supplied by the author | original; Generic PyPI icon; not the official logo of this library. | pending |
| ![IPython](../assets/badges/technologies/ipython.svg) | [Source](https://ipython.org/ipython-logo.png) | original; Original source colors preserved. | pending |
| ![ipywidgets](../assets/badges/technologies/ipywidgets.svg) | Asset supplied by the author | original; Generic PyPI icon; not the official logo of this library. | pending |
| ![joblib](../assets/badges/technologies/joblib.svg) | Asset supplied by the author | cropped artwork; Large grey gear isolated; original retained. | pending |
| ![JupyterLab](../assets/badges/technologies/jupyterlab.svg) | [Source](https://github.com/devicons/devicon/blob/master/icons/jupyter/jupyter-original.svg) | compact; Jupyter ecosystem symbol. | pending |
| ![Keras](../assets/badges/technologies/keras.svg) | [Source](https://s3.amazonaws.com/webflow-prod-assets/65e8b43dbacbfb739916dc49/65eaa0b0d49c78b952e22d5d_keras-logo.svg) | original; Original source colors preserved. | pending |
| ![Markdown](../assets/badges/technologies/markdown.svg) | [Source](https://raw.githubusercontent.com/dcurtis/markdown-mark/master/svg/markdown-mark.svg) | original; Original source colors preserved. | pending |
| ![Matplotlib](../assets/badges/technologies/matplotlib.svg) | [Source](https://github.com/matplotlib/matplotlib/blob/main/lib/matplotlib/mpl-data/images/matplotlib.svg) | compact; Artwork distributed with the Python package. | pending |
| ![MongoDB](../assets/badges/technologies/mongodb.svg) | [Source](https://s3.amazonaws.com/webflow-prod-assets/65e8b43dbacbfb739916dc49/65eaa0b0d49c78b952e22d3e_icon50-mongodb.png) | original; Original source colors preserved. | pending |
| ![nbformat](../assets/badges/technologies/nbformat.svg) | Asset supplied by the author | original; Generic PyPI icon; not the official logo of this library. | pending |
| ![NLTK](../assets/badges/technologies/nltk.svg) | Asset supplied by the author | original; Generic PyPI icon shared with nbformat; not the official NLTK logo. | pending |
| ![NumPy](../assets/badges/technologies/numpy.svg) | [Source](https://s3.amazonaws.com/webflow-prod-assets/65e8b43dbacbfb739916dc49/65eaa0b0d49c78b952e22d5f_numpy-logo.png) | original; Original source colors preserved. | pending |
| ![ONNX Runtime](../assets/badges/technologies/onnx_runtime.svg) | [Source](https://onnxruntime.ai/images/logos/onnxruntime/ORT_icon_for_light_bg.svg) | original; Original source colors preserved. | pending |
| ![OpenCV](../assets/badges/technologies/opencv.svg) | [Source](https://s3.amazonaws.com/webflow-prod-assets/65e8b43dbacbfb739916dc49/65eaa0b0d49c78b952e22d69_openCV-logo.png) | cropped artwork; Cropped artwork; original proportions preserved. | pending |
| ![openpyxl](../assets/badges/technologies/openpyxl.svg) | Asset supplied by the author | image_direct; Full image supplied by the author; proportions and colours preserved; white background for contrast in both themes. | pending |
| ![pandas](../assets/badges/technologies/pandas.svg) | [Source](https://github.com/devicons/devicon/blob/master/icons/pandas/pandas-original.svg) | compact; — | pending |
| ![Plotly](../assets/badges/technologies/plotly.svg) | [Source](https://s3.amazonaws.com/webflow-prod-assets/65e8b43dbacbfb739916dc49/65eaa0b0d49c78b952e22d7a_Plotly-logo.png) | cropped artwork; Cropped artwork; original proportions preserved. | pending |
| ![Polars](../assets/badges/technologies/polars.svg) | [Source](https://raw.githubusercontent.com/pola-rs/polars-static/master/logos/polars_logo_blue.svg) | original; Original source colors preserved. | pending |
| ![PostgreSQL](../assets/badges/technologies/postgresql.svg) | [Source](https://www.postgresql.org/media/img/about/press/elephant.png) | original; Original source colors preserved. | pending |
| ![PySpark](../assets/badges/technologies/pyspark.svg) | [Source](https://github.com/devicons/devicon/blob/master/icons/apachespark/apachespark-original.svg) | compact; Shared Apache Spark symbol, not a dedicated PySpark mark. | pending |
| ![Python](../assets/badges/technologies/python.svg) | [Source](https://s3.amazonaws.com/webflow-prod-assets/65e8b43dbacbfb739916dc49/65eaa0b0d49c78b952e22d6c_python-logo.png) | original; Original source colors preserved. | pending |
| ![scikit-image](../assets/badges/technologies/scikit_image.svg) | [Source](https://scikit-image.org/docs/stable/api/skimage.data.html#skimage.data.logo) | compact; Artwork distributed with the Python package. | pending |
| ![scikit-learn](../assets/badges/technologies/scikit_learn.svg) | [Source](https://cdn.prod.website-files.com/65e8b43dbacbfb739916dc49/65eaa0b0d49c78b952e22d6f_scikit-learn-logo.png) | image_direct; Full image supplied by the author; proportions and colours preserved; white background for contrast in both themes. | pending |
| ![SciPy](../assets/badges/technologies/scipy.svg) | [Source](https://scipy.org/images/logo.svg) | original; Original source colors preserved. | pending |
| ![seaborn](../assets/badges/technologies/seaborn.svg) | [Source](https://s3.amazonaws.com/webflow-prod-assets/65e8b43dbacbfb739916dc49/65eaa0b0d49c78b952e22d6e_seaborn-logo.svg) | cropped artwork; Cropped artwork; original proportions preserved. | pending |
| ![spaCy](../assets/badges/technologies/spacy.svg) | [Source](https://cdn.prod.website-files.com/65e8b43dbacbfb739916dc49/65eaa0b0d49c78b952e22d71_SpaCy-logo.png) | image_direct; Full image supplied by the author; proportions and colours preserved; white background for contrast in both themes. | pending |
| ![SQLite](../assets/badges/technologies/sqlite.svg) | [Source](https://github.com/devicons/devicon/blob/master/icons/sqlite/sqlite-original.svg) | compact; — | pending |
| ![statsmodels](../assets/badges/technologies/statsmodels.svg) | [Source](https://www.statsmodels.org/devel/_static/statsmodels-logo-v2-no-text.svg) | original; Original source colors preserved. | pending |
| ![Surprise](../assets/badges/technologies/surprise.svg) | — | text; Text-only badge: EP copper, white text, no logo. | not_applicable |
| ![TensorFlow](../assets/badges/technologies/tensorflow.svg) | [Source](https://s3.amazonaws.com/webflow-prod-assets/65e8b43dbacbfb739916dc49/65eaa0b0d49c78b952e22d76_tensorflow-logo.png) | original; Original source colors preserved. | pending |
| ![HTML5](../assets/badges/technologies/html5.svg) | [Source](https://www.w3.org/html/logo/downloads/HTML5_Badge.svg) | original; Original source colors preserved. | pending |
| ![JavaScript](../assets/badges/technologies/javascript.svg) | [Source](https://raw.githubusercontent.com/voodootikigod/logo.js/master/js.svg) | original; Original source colors preserved. | pending |
| ![MIT](../assets/badges/licenses/mit.svg) | — | license_split; Mineral blue identifier and theme-adaptive monochrome prefix. | not_applicable |
| ![CC BY-NC 4.0](../assets/badges/licenses/cc_by_nc_4_0.svg) | — | license_split; Mineral blue identifier and theme-adaptive monochrome prefix. | not_applicable |
| ![CC BY 4.0](../assets/badges/licenses/cc_by_4_0_data.svg) | — | license_split; dataset attribution license, same approved theme palette. | not_applicable |
| [![CC0 1.0](../assets/badges/licenses/cc0_1_0_data.svg)](https://creativecommons.org/publicdomain/zero/1.0/) | [CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/) | license_split; public domain dedication for verified datasets only. | not_applicable |
| ![Partial](../assets/badges/status/partial_en.svg) | — | text; Localized path preserved for README compatibility. | not_applicable |
| ![Parcial](../assets/badges/status/partial_pt_br.svg) | — | text; Localized path preserved for README compatibility. | not_applicable |
| ![Passed](../assets/badges/status/passed_en.svg) | — | text; Localized path preserved for README compatibility. | not_applicable |
| ![Aprovado](../assets/badges/status/passed_pt_br.svg) | — | text; Localized path preserved for README compatibility. | not_applicable |
| ![Pending](../assets/badges/status/pending_en.svg) | — | text; Localized path preserved for README compatibility. | not_applicable |
| ![Pendente](../assets/badges/status/pending_pt_br.svg) | — | text; Localized path preserved for README compatibility. | not_applicable |

</details>

<p align="right"><sub><a href="#readme-top">↑ Back to top</a></sub></p>

---

<a id="licensing-and-third-party-attribution"></a>

## Licensing and third-party attribution

Third-party logos and trademarks belong to their respective owners.
Their use is solely for technology identification and does not imply
endorsement, sponsorship or affiliation.

Source libraries and license references:

- [Devicon](https://github.com/devicons/devicon/blob/master/LICENSE)
  — MIT.
- [Simple Icons](https://github.com/simple-icons/simple-icons/blob/develop/LICENSE.md)
  — CC0 1.0, subject to individual brand restrictions.
- [Markdown Mark](https://github.com/dcurtis/markdown-mark)
  — CC0 1.0.
- [HTML5 Logo](https://www.w3.org/html/logo/)
  — CC BY 3.0, attributed to W3C.
- Other technology marks retain their respective rights and terms.

EP repository licenses:

- [Code — MIT](../LICENSE.md#mit)
- [Original documentation — CC BY-NC 4.0](../LICENSE.md#cc-by-nc-4-0)
- [EP visual identity](../LICENSE.md#brand-identity)

Third-party artwork is not relicensed under the EP licenses.
Source attribution does not constitute a grant of additional rights.

<p align="right"><sub><a href="#readme-top">↑ Back to top</a></sub></p>

---

<a id="website-integration"></a>

## Website integration

The library contains 57 SVGs; the catalog above records their canonical graphical paths.

The shared `badges(items)` and `method_badges(items)` macros in `components/web/badges.html` consume canonical paths and localized labels. The shared asset service applies explicit image variants. The canonical structural builder and resource allowlist are implemented. Consumer-specific badge selection, resolved catalog paths and any required standalone embedding remain explicit integration tasks; they are not automatically published by the current builder.

Generated HTML is a consumer of the canonical library,
not an independent source of badge artwork.

Local visual review covers direct artwork (including PyTorch), generic PyPI icons, five tool icons and the text-only Surprise badge. Trademark rights remain pending.

<p align="right"><sub><a href="#readme-top">↑ Back to top</a></sub></p>

---

<a id="category-rules"></a>

## Category rules

| Category | READMEs | New report/showcase composition | Preserved SVGs |
|---|---|---|---:|
| Technologies | Yes | Graphical badges; report Hero | 47 |
| Licenses | Yes | Graphical links; code/content in Hero, data in Data Source | 4 |
| Status | Yes | Graphical badges only for evidenced status | 6 |
| Topics | No | Text links to Knowledge Base, without arrows | 0 |
| Methods | No | Informational text tags via canonical HTML/CSS | 0 |
| Total | | | 57 |

The eleven Knowledge Base areas (00–10) remain the source of Topic links. Topics and Methods have no active SVG entries. Verify actual published consumers before release.

### Approved graphical style

- Flat-square SVG, height 20 px, text 11 px Verdana/DejaVu Sans, variable width recorded per entry. Verify text fit before adding/changing widths.
- Icon + name: 24 px white tile, 14 × 14 px icon box, existing original/prepared artwork and approved per-entry colors. Direct image: 18 px high area with 2 px side padding, white background, no repeated text; preserve artwork proportions. The five approved direct artwork entries remain unchanged. Surprise is the approved text-only technology (copper `#9D603B`, white text). Other text-only choices require explicit approval.
- The generic PyPI artwork is explicitly approved for ipykernel, ipywidgets, nbformat and NLTK; it is not their official logo. Other ecosystem substitutions require approval and provenance. Preserve distinct Apache Spark and PySpark IDs even when their artwork is identical.
- Licenses use the approved mineral blue pair (`#505B7A` / `#FFFFFF` light; `#9EA7C4` / `#242424` dark) and inverse monochrome prefix. Status colors are unchanged in the manifest. Data license never implies a license for authored code or content.
- Contrast at least 4.5:1 for rendered text, including both adaptive variants and license prefixes. Direct artwork is not a text badge. Rights-review entries remain unchanged and unresolved rights require review before public use.

### Consumption and ordering

Resolve `technology_ids(ids)` to deduplicate by canonical ID and stably partition artwork first, text-only last, preserving relative order. This applies to both HTML and Markdown. `active_entry(id)` resolves active metadata without introducing a builder. The HTML renderer receives resolved ordered `{src,label}` items, with optional `href`, `en_src`/`pt_br_src` or `light`/`dark` image pairs. Use `message(key)` for translated references; no additional preference handler. `method_badges(items)` receives a list of localized message references, renders neutral informational text, and uses theme tokens rather than per-method SVGs. Methods do not receive links. Topic links use the existing text-link primitive, and are composed in [References](report-sections.md). Standalone SVGs retain `prefers-color-scheme`; explicit theme and language switching follows [presentation](presentation.md). No theme or language preference is owned by badges.

### Maintenance commands

<details>
<summary><strong>Maintenance commands</strong></summary>

```sh
python tools/render_badges.py --check
python tools/render_badges.py --check --id python
python tools/render_badges.py --write --id python
python tools/render_badges.py --write --all
python tests/test_badges.py
```

</details>

The default and `--check` are read-only. Without IDs, checks cover every graphical badge in the catalog. `--write` requires `--id` or `--all`, prevalidates the selected active entries, then writes only those generated SVG paths. It never writes original/prepared artwork or changes the manifest; Topics and Methods are not graphical categories. `--all` explicitly selects the active catalog. No automatic regeneration during a website build. Rendering uses prepared PNG bytes and preserves the approved SVG structure; a mismatch is reported instead of silently overwriting existing artwork. Verification checks metadata, source hashes, embedded PNGs, geometry, contrast, locale pairs and catalog/path parity; visual fit, trademark rights and publication are separate checks. Use the exact generated path, do not maintain copied source assets in consumers.

### Adding or changing an active badge

1. Reuse existing canonical ID if possible. For a new technology, obtain suitable traceable artwork and confirm rights; store original under `assets/icons/technologies/originals/` and prepared PNG under `assets/icons/technologies/`. Record original hash, crop, provenance, approval and rights state using the manifest schema.
2. Enter the approved format, dimensions and colors in `config/badges.json` (same schema as comparable active entry). For text-only technology, explicit approval, `mode: text`, `icon: null`, `approved_text_only: true`; for direct image, `mode: image_direct`. Preserve source files and stable IDs. Do not invent aliases or change an existing ID. Verify font fit and image geometry.
3. Generate that ID with `--write --id`, verify the catalog with `--check` and run `tests/test_badges.py`; review the diff, theme and locale behavior and affected consumer paths. Update provenance/rights documentation when adding or changing artwork. Only regenerate all by deliberate choice. Publish only authorized changes and verify public asset references. No new Topic/Method SVG is needed.

Report usage: the Hero presents linked original code/content licenses and Technologies. Data Source presents the actual linked dataset license when known. Technical References presents text Topic links and Methods tags (no tabs, automatic rotation, technology duplication or repeated Reproducibility section); see [report sections](report-sections.md). Full reproducibility instructions remain in the linked project documentation. Verify published consumers during integrated release validation.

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
