<a id="readme-top"></a>

<p align="center"><a href="../README.md#technical-documentation">← Technical Documentation</a> | <a href="./badges.pt-BR.md">Ler em português</a></p>

<div align="center">

# EP Badge Library

*Visual specifications, usage, provenance and maintenance of the shared badge library.*

</div>

<div align="center">

[Overview](#overview) · [Visual specification](#visual-specification) · [Usage and maintenance](#usage-and-maintenance) · [Catalog, sources and rights review](#catalog-sources-and-rights-review)  
[Licensing and third-party attribution](#licensing-and-third-party-attribution) · [Website integration](#website-integration) · [Category rules](#category-rules)  
[Contact](#contact)

</div>

---

<a id="overview"></a>

### Overview

**EP Badge Library — typographic design.** Third-party rights review is separate from technical validation.

This library supports educational documentation, technology identification and noncommercial portfolio projects.

110 SVGs: 55 definitions (44 technologies, 5 licenses and 6 localized statuses), each with two variants. Topics and Methods remain HTML/CSS.

<p align="right"><sub><a href="#readme-top">↑ Back to top</a></sub></p>

---

<a id="visual-specification"></a>

### Visual specification

Flat-square SVG, height 20 px, 11 px Verdana/DejaVu Sans text, variable width. Technologies are typographic; monochrome variants adapt to color scheme with a neutral outline. Licenses retain their separate prefix.

<p align="right"><sub><a href="#readme-top">↑ Back to top</a></sub></p>

---

<a id="usage-and-maintenance"></a>

### Usage and maintenance

`config/badges.json` is the single catalog. `tools/badge_catalog.py` validates IDs/paths and preserves declared order. `tools/render_badges.py` generates both variants without external artwork. Do not edit generated SVGs manually.

Markdown: `![Python](relative/path/to/assets/badges/technologies/python.svg)` (adjust relative path for the consumer). Cross-repository references must use the canonical published paths. HTML: `<img src="relative/path/to/assets/badges/technologies/python.svg" alt="Python" height="20">`; standalone builds may embed the canonical SVG as a data URI. Do not maintain independent copies as sources.

<p align="right"><sub><a href="#readme-top">↑ Back to top</a></sub></p>

---

<a id="catalog-sources-and-rights-review"></a>

### Catalog, sources and rights review

The EP typographic compositions retain declared authorship; technology names belong to their respective owners. See [third-party notices](../LICENSE.md#third-party-notices).

<details>
<summary><strong>Badge catalog and rights review</strong></summary>

| ID | Colour | Monochrome | Category |
|---|---|---|---|
| `cc0_1_0_data` | ![CC0 1.0](../assets/badges/licenses/cc0_1_0_data.svg) | ![CC0 1.0](../assets/badges/monochrome/licenses/cc0_1_0_data.svg) | licenses |
| `cc_by_4_0_data` | ![CC BY 4.0](../assets/badges/licenses/cc_by_4_0_data.svg) | ![CC BY 4.0](../assets/badges/monochrome/licenses/cc_by_4_0_data.svg) | licenses |
| `cc_by_nc_4_0` | ![CC BY-NC 4.0](../assets/badges/licenses/cc_by_nc_4_0.svg) | ![CC BY-NC 4.0](../assets/badges/monochrome/licenses/cc_by_nc_4_0.svg) | licenses |
| `cc_by_sa_4_0_data` | ![CC BY-SA 4.0](../assets/badges/licenses/cc_by_sa_4_0_data.svg) | ![CC BY-SA 4.0](../assets/badges/monochrome/licenses/cc_by_sa_4_0_data.svg) | licenses |
| `mit` | ![MIT](../assets/badges/licenses/mit.svg) | ![MIT](../assets/badges/monochrome/licenses/mit.svg) | licenses |
| `partial_en` | ![Partial](../assets/badges/status/partial_en.svg) | ![Partial](../assets/badges/monochrome/status/partial_en.svg) | status |
| `partial_pt_br` | ![Parcial](../assets/badges/status/partial_pt_br.svg) | ![Parcial](../assets/badges/monochrome/status/partial_pt_br.svg) | status |
| `passed_en` | ![Passed](../assets/badges/status/passed_en.svg) | ![Passed](../assets/badges/monochrome/status/passed_en.svg) | status |
| `passed_pt_br` | ![Aprovado](../assets/badges/status/passed_pt_br.svg) | ![Aprovado](../assets/badges/monochrome/status/passed_pt_br.svg) | status |
| `pending_en` | ![Pending](../assets/badges/status/pending_en.svg) | ![Pending](../assets/badges/monochrome/status/pending_en.svg) | status |
| `pending_pt_br` | ![Pendente](../assets/badges/status/pending_pt_br.svg) | ![Pendente](../assets/badges/monochrome/status/pending_pt_br.svg) | status |
| `altair` | ![Altair](../assets/badges/technologies/altair.svg) | ![Altair](../assets/badges/monochrome/technologies/altair.svg) | technologies |
| `anaconda` | ![Anaconda](../assets/badges/technologies/anaconda.svg) | ![Anaconda](../assets/badges/monochrome/technologies/anaconda.svg) | technologies |
| `apache_cassandra` | ![Apache Cassandra](../assets/badges/technologies/apache_cassandra.svg) | ![Apache Cassandra](../assets/badges/monochrome/technologies/apache_cassandra.svg) | technologies |
| `apache_hadoop` | ![Apache Hadoop](../assets/badges/technologies/apache_hadoop.svg) | ![Apache Hadoop](../assets/badges/monochrome/technologies/apache_hadoop.svg) | technologies |
| `apache_spark` | ![Apache Spark](../assets/badges/technologies/apache_spark.svg) | ![Apache Spark](../assets/badges/monochrome/technologies/apache_spark.svg) | technologies |
| `beautifulsoup` | ![BeautifulSoup](../assets/badges/technologies/beautifulsoup.svg) | ![BeautifulSoup](../assets/badges/monochrome/technologies/beautifulsoup.svg) | technologies |
| `bokeh` | ![Bokeh](../assets/badges/technologies/bokeh.svg) | ![Bokeh](../assets/badges/monochrome/technologies/bokeh.svg) | technologies |
| `css` | ![CSS](../assets/badges/technologies/css.svg) | ![CSS](../assets/badges/monochrome/technologies/css.svg) | technologies |
| `dlib` | ![dlib](../assets/badges/technologies/dlib.svg) | ![dlib](../assets/badges/monochrome/technologies/dlib.svg) | technologies |
| `docker_compose` | ![Docker Compose](../assets/badges/technologies/docker_compose.svg) | ![Docker Compose](../assets/badges/monochrome/technologies/docker_compose.svg) | technologies |
| `github` | ![GitHub](../assets/badges/technologies/github.svg) | ![GitHub](../assets/badges/monochrome/technologies/github.svg) | technologies |
| `html5` | ![HTML5](../assets/badges/technologies/html5.svg) | ![HTML5](../assets/badges/monochrome/technologies/html5.svg) | technologies |
| `ipykernel` | ![ipykernel](../assets/badges/technologies/ipykernel.svg) | ![ipykernel](../assets/badges/monochrome/technologies/ipykernel.svg) | technologies |
| `ipython` | ![IPython](../assets/badges/technologies/ipython.svg) | ![IPython](../assets/badges/monochrome/technologies/ipython.svg) | technologies |
| `ipywidgets` | ![ipywidgets](../assets/badges/technologies/ipywidgets.svg) | ![ipywidgets](../assets/badges/monochrome/technologies/ipywidgets.svg) | technologies |
| `javascript` | ![JavaScript](../assets/badges/technologies/javascript.svg) | ![JavaScript](../assets/badges/monochrome/technologies/javascript.svg) | technologies |
| `joblib` | ![joblib](../assets/badges/technologies/joblib.svg) | ![joblib](../assets/badges/monochrome/technologies/joblib.svg) | technologies |
| `jupyterlab` | ![JupyterLab](../assets/badges/technologies/jupyterlab.svg) | ![JupyterLab](../assets/badges/monochrome/technologies/jupyterlab.svg) | technologies |
| `keras` | ![Keras](../assets/badges/technologies/keras.svg) | ![Keras](../assets/badges/monochrome/technologies/keras.svg) | technologies |
| `markdown` | ![Markdown](../assets/badges/technologies/markdown.svg) | ![Markdown](../assets/badges/monochrome/technologies/markdown.svg) | technologies |
| `matplotlib` | ![Matplotlib](../assets/badges/technologies/matplotlib.svg) | ![Matplotlib](../assets/badges/monochrome/technologies/matplotlib.svg) | technologies |
| `mongodb` | ![MongoDB](../assets/badges/technologies/mongodb.svg) | ![MongoDB](../assets/badges/monochrome/technologies/mongodb.svg) | technologies |
| `nbformat` | ![nbformat](../assets/badges/technologies/nbformat.svg) | ![nbformat](../assets/badges/monochrome/technologies/nbformat.svg) | technologies |
| `nltk` | ![NLTK](../assets/badges/technologies/nltk.svg) | ![NLTK](../assets/badges/monochrome/technologies/nltk.svg) | technologies |
| `numpy` | ![NumPy](../assets/badges/technologies/numpy.svg) | ![NumPy](../assets/badges/monochrome/technologies/numpy.svg) | technologies |
| `onnx_runtime` | ![ONNX Runtime](../assets/badges/technologies/onnx_runtime.svg) | ![ONNX Runtime](../assets/badges/monochrome/technologies/onnx_runtime.svg) | technologies |
| `opencv` | ![OpenCV](../assets/badges/technologies/opencv.svg) | ![OpenCV](../assets/badges/monochrome/technologies/opencv.svg) | technologies |
| `openpyxl` | ![openpyxl](../assets/badges/technologies/openpyxl.svg) | ![openpyxl](../assets/badges/monochrome/technologies/openpyxl.svg) | technologies |
| `pandas` | ![pandas](../assets/badges/technologies/pandas.svg) | ![pandas](../assets/badges/monochrome/technologies/pandas.svg) | technologies |
| `plotly` | ![Plotly](../assets/badges/technologies/plotly.svg) | ![Plotly](../assets/badges/monochrome/technologies/plotly.svg) | technologies |
| `polars` | ![Polars](../assets/badges/technologies/polars.svg) | ![Polars](../assets/badges/monochrome/technologies/polars.svg) | technologies |
| `postgresql` | ![PostgreSQL](../assets/badges/technologies/postgresql.svg) | ![PostgreSQL](../assets/badges/monochrome/technologies/postgresql.svg) | technologies |
| `pyspark` | ![PySpark](../assets/badges/technologies/pyspark.svg) | ![PySpark](../assets/badges/monochrome/technologies/pyspark.svg) | technologies |
| `python` | ![Python](../assets/badges/technologies/python.svg) | ![Python](../assets/badges/monochrome/technologies/python.svg) | technologies |
| `pytorch` | ![PyTorch](../assets/badges/technologies/pytorch.svg) | ![PyTorch](../assets/badges/monochrome/technologies/pytorch.svg) | technologies |
| `scikit_image` | ![scikit-image](../assets/badges/technologies/scikit_image.svg) | ![scikit-image](../assets/badges/monochrome/technologies/scikit_image.svg) | technologies |
| `scikit_learn` | ![scikit-learn](../assets/badges/technologies/scikit_learn.svg) | ![scikit-learn](../assets/badges/monochrome/technologies/scikit_learn.svg) | technologies |
| `scipy` | ![SciPy](../assets/badges/technologies/scipy.svg) | ![SciPy](../assets/badges/monochrome/technologies/scipy.svg) | technologies |
| `seaborn` | ![seaborn](../assets/badges/technologies/seaborn.svg) | ![seaborn](../assets/badges/monochrome/technologies/seaborn.svg) | technologies |
| `spacy` | ![spaCy](../assets/badges/technologies/spacy.svg) | ![spaCy](../assets/badges/monochrome/technologies/spacy.svg) | technologies |
| `sqlite` | ![SQLite](../assets/badges/technologies/sqlite.svg) | ![SQLite](../assets/badges/monochrome/technologies/sqlite.svg) | technologies |
| `statsmodels` | ![statsmodels](../assets/badges/technologies/statsmodels.svg) | ![statsmodels](../assets/badges/monochrome/technologies/statsmodels.svg) | technologies |
| `surprise` | ![Surprise](../assets/badges/technologies/surprise.svg) | ![Surprise](../assets/badges/monochrome/technologies/surprise.svg) | technologies |
| `tensorflow` | ![TensorFlow](../assets/badges/technologies/tensorflow.svg) | ![TensorFlow](../assets/badges/monochrome/technologies/tensorflow.svg) | technologies |

</details>

<p align="right"><sub><a href="#readme-top">↑ Back to top</a></sub></p>

---

<a id="licensing-and-third-party-attribution"></a>

### Licensing and third-party attribution

Third-party technology names and trademarks belong to their respective owners. Current canonical technology badges use text, without embedded logos. Technology identification does not imply endorsement, sponsorship or affiliation.

Third-party artwork attribution (not dependencies of typographic generation):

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

### Website integration

The library contains 110 SVGs; existing colour paths remain canonical and monochrome paths are under `assets/badges/monochrome/`.

The shared `badges(items)` and `method_badges(items)` macros in `components/web/badges.html` consume canonical paths and localized labels. The shared asset service applies explicit image variants. The canonical structural builder and resource allowlist are implemented. Consumer-specific badge selection, resolved catalog paths and any required standalone embedding remain explicit integration tasks; they are not automatically published by the current builder.

Generated HTML is a consumer of the canonical library,
not an independent source of badge artwork.

Visual validation of typographic variants must check text fit, contrast and light/dark color schemes before publication.

<p align="right"><sub><a href="#readme-top">↑ Back to top</a></sub></p>

---

<a id="category-rules"></a>

### Category rules

| Category | READMEs | New report/showcase composition | Preserved SVGs |
|---|---|---|---:|
| Technologies | Yes | Graphical badges; report Hero | 88 |
| Licenses | Yes | Graphical links; code/content in Hero, data in Data Source | 10 |
| Status | Yes | Graphical badges only for evidenced status | 12 |
| Topics | No | Text links to Knowledge Base, without arrows | 0 |
| Methods | No | Informational text tags via canonical HTML/CSS | 0 |
| Total | | | 110 |

The eleven Knowledge Base areas (00–10) remain the source of Topic links. Topics and Methods have no active SVG entries. Verify actual published consumers before release.

#### Approved graphical style

- Flat-square SVG, height 20 px, text 11 px Verdana/DejaVu Sans, variable width recorded per entry. Verify text fit before adding/changing widths.
- Technologies: text with existing colors; monochrome variant with adaptive colors and outline. GitHub has its own ID.
- Preserve distinct Apache Spark and PySpark IDs; no identity substitutions.
- Licenses use the approved mineral blue pair (`#505B7A` / `#FFFFFF` light; `#9EA7C4` / `#242424` dark) and inverse monochrome prefix. Status colors are unchanged in the manifest. Data license never implies a license for authored code or content.
- Minimum contrast of 4.5:1 for all text and license prefixes in both themes.

#### Consumption and ordering

Resolve `technology_ids(ids)` to deduplicate canonical IDs while preserving declared order. `active_entry(id)` resolves active metadata without introducing a builder. The HTML renderer receives resolved ordered `{src,label}` items, with optional `href`, `en_src`/`pt_br_src` or `light`/`dark` image pairs. Use `message(key)` for translated references; no additional preference handler. `method_badges(items)` receives a list of localized message references, renders neutral informational text, and uses theme tokens rather than per-method SVGs. Methods do not receive links. Topic links use the existing text-link primitive, and are composed in [References](report_sections.md). Standalone SVGs retain `prefers-color-scheme`; explicit theme and language switching follows [presentation](presentation.md). No theme or language preference is owned by badges.

#### Maintenance commands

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

`--check` (default) verifies both variants per ID, contrast, locale pairs and catalog/path parity. `--write` requires `--id` or `--all` and generates only selected SVGs after prevalidation. No automatic regeneration during builds.

#### Adding or changing an active badge

1. Reuse the canonical ID; for a new technology, define a snake_case ID and text label.
2. Record `mode: text`, colors, width, `path` and `monochrome_path` in the catalog. Preserve existing IDs and check contrast and fit.
3. Generate both variants with `--write --id`, verify with `--check` and run `tests/test_badges.py`. Review the diff and consumers before authorized publication.

Report usage: the Hero presents linked original code/content licenses and Technologies. Data Source presents the actual linked dataset license when known. Technical References presents text Topic links and Methods tags (no tabs, automatic rotation, technology duplication or repeated Reproducibility section); see [report sections](report_sections.md). Full reproducibility instructions remain in the linked project documentation. Verify published consumers during integrated release validation.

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
