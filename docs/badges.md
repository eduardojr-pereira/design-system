<a id="readme-top"></a>

<a id="english"></a>

<div align="center">

# EP Badge Library

<p align="center"><a href="../README.md#technical-documentation">← Technical Documentation</a> | <a href="#portugues">Ler em português</a></p>

*Visual specifications, usage, provenance and maintenance of the shared badge library.*

</div>

<div align="center">

[Overview](#overview) · [Visual specification](#visual-specification) · [Usage and maintenance](#usage-and-maintenance) · [Catalog, sources and rights review](#catalog-sources-and-rights-review) · [Licensing and third-party attribution](#licensing-and-third-party-attribution) · [Website integration](#website-integration) · [Category rules](#category-rules)

</div>

---

<a id="overview"></a>

### Overview

The library contains nine static SVGs: four licence, two contribution and three security badges. Use native Markdown or text labels for technologies. Report evidence-backed status results as text. Topics and Methods remain HTML/CSS. Third-party rights review is separate from technical validation.

---

<a id="visual-specification"></a>

### Visual specification

All four licence SVGs use 232 × 24 px, two equal 116 px panels, 11 px medium text, 3 px corner radius, and a thin neutral border. The left panel is white with black text; the right panel is black with white text. The same SVG is used in both themes.

Contribution and security badges retain the 24 px height, 11 px medium text and 3 px corner radius. Width follows the text, with nominal horizontal padding of 12 px per side. The left panel is white; the right panel uses `#245B78` for contributions and `#594568` for security.

---

<a id="usage-and-maintenance"></a>

### Usage and maintenance

`config/badges.json` retains text-only technology IDs and labels and the four licence records. `tools/badge_catalog.py` derives paths only for licences. Keep the declared order. Use inline code above the purpose in a blockquote in individual READMEs; place the dependency note separately. Status results are text, not images. Reuse the original licence paths and legal destinations. No generator or theme variants.

The five institutional badges are intended for Markdown documentation. They are excluded from the report catalog and resource allowlist. Use natural line wrapping without non-breaking spaces. The reference visual gap is 8 px. Security labels indicate enabled settings, not the absence of vulnerabilities.

---

<a id="catalog-sources-and-rights-review"></a>

### Catalog, sources and rights review

The EP typographic compositions retain declared authorship; technology names belong to their respective owners. See [third-party notices](../LICENSE.md#third-party-notices).

<details>
<summary><strong>Badge catalog and rights review</strong></summary>

**Licenses (`licenses`)**

- `cc_by_4_0_data` — ![CC BY 4.0](../assets/badges/licenses/cc_by_4_0_data.svg)
- `cc_by_nc_4_0` — ![CC BY-NC 4.0](../assets/badges/licenses/cc_by_nc_4_0.svg)
- `cc_by_sa_4_0_data` — ![CC BY-SA 4.0](../assets/badges/licenses/cc_by_sa_4_0_data.svg)
- `mit` — ![MIT](../assets/badges/licenses/mit.svg)

**Contributions (`contributions`)**

- `issues_open` — ![Issues — Open](../assets/badges/contributions/issues_open.svg)
- `prs_welcome` — ![PRs — Welcome](../assets/badges/contributions/prs_welcome.svg)

**Security (`security`)**

- `codeql_enabled` — ![CodeQL — Enabled](../assets/badges/security/codeql_enabled.svg)
- `dependabot_enabled` — ![Dependabot — Enabled](../assets/badges/security/dependabot_enabled.svg)
- `private_reporting_enabled` — ![Private Reporting — Enabled](../assets/badges/security/private_reporting_enabled.svg)

</details>

---

<a id="licensing-and-third-party-attribution"></a>

### Licensing and third-party attribution

Third-party technology names and trademarks belong to their respective owners. Technology identification uses text, without graphical badges. Technology identification does not imply endorsement, sponsorship or affiliation.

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

---

<a id="website-integration"></a>

### Website integration

The [badges.html](../components/web/badges.html) and [badges.css](../styles/badges.css) components use metadata from the [canonical catalog](../config/badges.json).

The shared `badges(items)` macro renders licence images and their legal links; `method_badges(items)` renders informational text. The builder publishes only explicitly selected licence paths. Technology labels are text in the catalogue and report. Keep language bindings and legal destinations. Verify text fit and both themes before publication. Use only active license IDs in `report.badges` and their catalog paths in `report_badges`. Authorized SVG evidence is declared separately.

---

<a id="category-rules"></a>

### Category rules

| Category | Presentation | SVGs |
|---|---|---:|
| Technologies | Text, ordered by declared ID | 0 |
| Licenses | Graphical legal links; code/content and dataset scope | 4 |
| Contributions | Documentation badges | 2 |
| Security | Documentation badges for enabled settings | 3 |
| Status | Text, evidenced results only | 0 |
| Topics | Text links | 0 |
| Methods | Informational HTML/CSS tags | 0 |

`technology_ids(ids)` validates and deduplicates textual IDs, preserving order. `active_entry(id)` resolves catalog metadata; only licence records have a path. Preserve distinct Apache Spark and PySpark IDs. The report resource allowlist rejects non-licence SVGs. Data licences do not imply a licence for authored code or content.

Run `python tests/test_badges.py` for static geometry, contrast and browser controls; validate actual consumers before coordinated publication. Maintain SVG files directly; no generation during builds.

---

<a id="readme-top-pt-br"></a>

<a id="portugues"></a>

<div align="center">

# Biblioteca de Badges EP

<p align="center"><a href="../README.pt-BR.md#technical-documentation">← Documentação Técnica</a> | <a href="#english">Read in English</a></p>

*Especificações visuais, uso, proveniência e manutenção da biblioteca compartilhada de badges.*

</div>

<div align="center">

[Visão Geral](#overview-pt-br) · [Especificação visual](#visual-specification-pt-br) · [Uso e manutenção](#usage-and-maintenance-pt-br) · [Catálogo, fontes e revisão de direitos](#catalog-sources-and-rights-review-pt-br) · [Licenciamento e atribuição de terceiros](#licensing-and-third-party-attribution-pt-br) · [Integração ao site](#website-integration-pt-br) · [Regras de categorias](#category-rules-pt-br)

</div>

---

<a id="overview-pt-br"></a>

### Visão Geral

A biblioteca contém nove SVGs estáticos: quatro de licenças, dois de contribuições e três de segurança. Use Markdown nativo ou rótulos textuais para tecnologias. Apresente resultados de status comprovados como texto. Topics e Methods permanecem em HTML/CSS. A revisão de direitos de terceiros é independente da validação técnica.

---

<a id="visual-specification-pt-br"></a>

### Especificação visual

Os quatro SVGs de licenças usam 232 × 24 px, duas metades de 116 px, texto de 11 px e peso médio, raio de 3 px e borda neutra fina. A metade esquerda é branca com texto preto; a direita é preta com texto branco. O mesmo SVG atende aos dois temas.

As badges de contribuições e segurança preservam a altura de 24 px, a fonte de 11 px, o peso médio e o raio de 3 px. A largura varia conforme o texto, com margem horizontal nominal de 12 px por lado. O segmento esquerdo é branco; o direito usa `#245B78` para contribuições e `#594568` para segurança.

---

<a id="usage-and-maintenance-pt-br"></a>

### Uso e manutenção

`config/badges.json` mantém IDs e rótulos textuais de tecnologias e os quatro registros de licenças. `tools/badge_catalog.py` deriva caminhos apenas para licenças. Preserve a ordem declarada. Use inline code acima da finalidade em blockquote nos READMEs individuais; separe a nota de dependências. Resultados de status são texto, não imagens. Reutilize os caminhos e destinos legais originais. Sem gerador ou variantes temáticas.

As cinco badges institucionais são destinadas à documentação Markdown. Não integram o catálogo de relatórios nem sua lista de recursos permitidos. Use quebra natural de linha, sem espaços inseparáveis. O espaçamento visual de referência é de 8 px. As indicações de segurança representam configurações habilitadas, não ausência de vulnerabilidades.

---

<a id="catalog-sources-and-rights-review-pt-br"></a>

### Catálogo, fontes e revisão de direitos

As composições tipográficas EP preservam a autoria declarada; nomes de tecnologias pertencem a seus titulares. Veja [avisos de terceiros](../LICENSE.md#third-party-notices-pt-br).

<details>
<summary><strong>Catálogo de badges e revisão de direitos</strong></summary>

**Licenças (`licenses`)**

- `cc_by_4_0_data` — ![CC BY 4.0](../assets/badges/licenses/cc_by_4_0_data.svg)
- `cc_by_nc_4_0` — ![CC BY-NC 4.0](../assets/badges/licenses/cc_by_nc_4_0.svg)
- `cc_by_sa_4_0_data` — ![CC BY-SA 4.0](../assets/badges/licenses/cc_by_sa_4_0_data.svg)
- `mit` — ![MIT](../assets/badges/licenses/mit.svg)

**Contribuições (`contributions`)**

- `issues_open` — ![Issues — Open](../assets/badges/contributions/issues_open.svg)
- `prs_welcome` — ![PRs — Welcome](../assets/badges/contributions/prs_welcome.svg)

**Segurança (`security`)**

- `codeql_enabled` — ![CodeQL — Enabled](../assets/badges/security/codeql_enabled.svg)
- `dependabot_enabled` — ![Dependabot — Enabled](../assets/badges/security/dependabot_enabled.svg)
- `private_reporting_enabled` — ![Private Reporting — Enabled](../assets/badges/security/private_reporting_enabled.svg)

</details>

---

<a id="licensing-and-third-party-attribution-pt-br"></a>

### Licenciamento e atribuição de terceiros

Nomes tecnológicos e marcas de terceiros pertencem a seus respectivos titulares. A identificação de tecnologias usa texto, sem badges gráficos. A identificação de tecnologias não implica endosso, patrocínio ou afiliação.

Atribuição de artes de terceiros (não são dependências da geração tipográfica):

- [Devicon](https://github.com/devicons/devicon/blob/master/LICENSE)
  — MIT.
- [Simple Icons](https://github.com/simple-icons/simple-icons/blob/develop/LICENSE.md)
  — CC0 1.0, sujeito a restrições individuais de marcas.
- [Markdown Mark](https://github.com/dcurtis/markdown-mark)
  — CC0 1.0.
- [HTML5 Logo](https://www.w3.org/html/logo/)
  — CC BY 3.0, atribuído ao W3C.
- Outras marcas de tecnologia mantêm seus respectivos direitos e termos.

Licenças do repositório EP:

- [Código — MIT](../LICENSE.md#mit-pt-br)
- [Documentação autoral — CC BY-NC 4.0](../LICENSE.md#cc-by-nc-4-0-pt-br)
- [Identidade visual EP](../LICENSE.md#brand-identity-pt-br)

Artes de terceiros não são relicenciadas sob as licenças EP. A atribuição de origem não constitui concessão de direitos adicionais.

---

<a id="website-integration-pt-br"></a>

### Integração ao site

Os componentes [badges.html](../components/web/badges.html) e [badges.css](../styles/badges.css) utilizam os metadados do [catálogo canônico](../config/badges.json).

A macro compartilhada `badges(items)` renderiza imagens de licenças e links legais; `method_badges(items)` renderiza texto informativo. O builder publica apenas caminhos de licenças explicitamente selecionados. Tecnologias são rótulos textuais no catálogo e nos relatórios. Preserve vinculações de idioma e destinos legais. Verifique se o texto cabe no componente e teste os dois temas antes de publicar. Use apenas IDs ativos de licença em `report.badges` e os respectivos caminhos do catálogo em `report_badges`. Declare evidências SVG autorizadas separadamente.

---

<a id="category-rules-pt-br"></a>

### Regras de categorias

| Categoria | Apresentação | SVGs |
|---|---|---:|
| Tecnologias | Texto, na ordem de IDs declarados | 0 |
| Licenças | Links legais gráficos; escopo de código/conteúdo e dados | 4 |
| Contribuições | Badges documentais | 2 |
| Segurança | Badges documentais de configuração | 3 |
| Status | Texto, somente resultados comprovados | 0 |
| Topics | Links textuais | 0 |
| Methods | Tags informativas HTML/CSS | 0 |

`technology_ids(ids)` valida e deduplica IDs textuais preservando a ordem. `active_entry(id)` resolve metadados do catálogo; somente licenças possuem caminho. Preserve IDs distintos Apache Spark e PySpark. A lista de recursos do relatório rejeita SVGs que não sejam licenças. Licença de dados não implica licença de código ou conteúdo autoral.

Execute `python tests/test_badges.py` para geometria, contraste e controles de navegador; valide consumidores antes da publicação coordenada. Mantenha os SVGs diretamente, sem geração durante o build.
