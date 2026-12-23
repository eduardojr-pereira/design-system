<a id="readme-top"></a>

<p align="center"><a href="../README.pt-BR.md#technical-documentation">← Documentação Técnica</a> | <a href="./badges.md">Read in English</a></p>

<div align="center">

# Biblioteca de Badges EP

*Especificações visuais, uso, proveniência e manutenção da biblioteca compartilhada de badges.*

</div>

<div align="center">

[Visão Geral](#overview) · [Especificação visual](#visual-specification) · [Uso e manutenção](#usage-and-maintenance) · [Catálogo, fontes e revisão de direitos](#catalog-sources-and-rights-review)  
[Licenciamento e atribuição de terceiros](#licensing-and-third-party-attribution) · [Integração ao site](#website-integration) · [Regras de categorias](#category-rules)  
[Contato](#contact)

</div>

---

<a id="overview"></a>

### Visão Geral

A biblioteca contém nove SVGs estáticos: quatro de licenças, dois de contribuições e três de segurança. Tecnologias usam Markdown nativo ou rótulos textuais; status comprovados usam texto. Topics e Methods permanecem em HTML/CSS. A revisão de direitos de terceiros é independente da validação técnica.

<p align="right"><sub><a href="#readme-top">↑ Voltar ao topo</a></sub></p>

---

<a id="visual-specification"></a>

### Especificação visual

Os quatro SVGs de licenças usam 232 × 24 px, duas metades de 116 px, texto de 11 px e peso médio, raio de 3 px e borda neutra fina. A metade esquerda é branca com texto preto; a direita é preta com texto branco. O mesmo SVG atende aos dois temas.

As badges de contribuições e segurança preservam a altura de 24 px, a fonte de 11 px, o peso médio e o raio de 3 px. A largura varia conforme o texto, com margem horizontal nominal de 12 px por lado. O segmento esquerdo é branco; o direito usa `#245B78` para contribuições e `#594568` para segurança.

<p align="right"><sub><a href="#readme-top">↑ Voltar ao topo</a></sub></p>

---

<a id="usage-and-maintenance"></a>

### Uso e manutenção

`config/badges.json` mantém IDs e rótulos textuais de tecnologias e os quatro registros de licenças. `tools/badge_catalog.py` deriva caminhos apenas para licenças. Preserve a ordem declarada. Use inline code acima da finalidade em blockquote nos READMEs individuais; separe a nota de dependências. Resultados de status são texto, não imagens. Reutilize os caminhos e destinos legais originais. Sem gerador ou variantes temáticas.

As cinco badges institucionais são destinadas à documentação Markdown. Não integram o catálogo de relatórios nem sua lista de recursos permitidos. Use quebra natural de linha, sem espaços inseparáveis. O espaçamento visual de referência é de 8 px. As indicações de segurança representam configurações habilitadas, não ausência de vulnerabilidades.

<p align="right"><sub><a href="#readme-top">↑ Voltar ao topo</a></sub></p>

---

<a id="catalog-sources-and-rights-review"></a>

### Catálogo, fontes e revisão de direitos

As composições tipográficas EP preservam a autoria declarada; nomes de tecnologias pertencem a seus titulares. Veja [avisos de terceiros](../LICENSE.pt-BR.md#third-party-notices).

<details>
<summary><strong>Catálogo de badges e revisão de direitos</strong></summary>

| ID | Colorido | Categoria |
|---|---|---|
| `cc_by_4_0_data` | ![CC BY 4.0](../assets/badges/licenses/cc_by_4_0_data.svg) | licenses |
| `cc_by_nc_4_0` | ![CC BY-NC 4.0](../assets/badges/licenses/cc_by_nc_4_0.svg) | licenses |
| `cc_by_sa_4_0_data` | ![CC BY-SA 4.0](../assets/badges/licenses/cc_by_sa_4_0_data.svg) | licenses |
| `mit` | ![MIT](../assets/badges/licenses/mit.svg) | licenses |
| `issues_open` | ![Issues — Open](../assets/badges/contributions/issues_open.svg) | contributions |
| `prs_welcome` | ![PRs — Welcome](../assets/badges/contributions/prs_welcome.svg) | contributions |
| `codeql_enabled` | ![CodeQL — Enabled](../assets/badges/security/codeql_enabled.svg) | security |
| `dependabot_enabled` | ![Dependabot — Enabled](../assets/badges/security/dependabot_enabled.svg) | security |
| `private_reporting_enabled` | ![Private Reporting — Enabled](../assets/badges/security/private_reporting_enabled.svg) | security |

</details>

<p align="right"><sub><a href="#readme-top">↑ Voltar ao topo</a></sub></p>

---

<a id="licensing-and-third-party-attribution"></a>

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

- [Código — MIT](../LICENSE.pt-BR.md#mit)
- [Documentação autoral — CC BY-NC 4.0](../LICENSE.pt-BR.md#cc-by-nc-4-0)
- [Identidade visual EP](../LICENSE.pt-BR.md#brand-identity)

Artes de terceiros não são relicenciadas sob as licenças EP. A atribuição de origem não constitui concessão de direitos adicionais.

<p align="right"><sub><a href="#readme-top">↑ Voltar ao topo</a></sub></p>

---

<a id="website-integration"></a>

### Integração ao site

O macro compartilhado `badges(items)` renderiza imagens de licenças e links legais; `method_badges(items)` renderiza texto informativo. O builder publica apenas caminhos de licenças explicitamente selecionados. Tecnologias são rótulos textuais no catálogo e nos relatórios. Preserve vinculações de idioma e destinos legais. Verifique encaixe do texto e ambos os temas antes de publicar. Use apenas IDs ativos de licença em `report.badges` e os respectivos caminhos do catálogo em `report_badges`. Declare evidências SVG autorizadas separadamente.

<p align="right"><sub><a href="#readme-top">↑ Voltar ao topo</a></sub></p>

---

<a id="category-rules"></a>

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

<p align="right"><sub><a href="#readme-top">↑ Voltar ao topo</a></sub></p>

---

<a id="contact"></a>

<!-- EP-FOOTER:START -->
### Contato

<div align="center">

<a href="https://eduardojr-pereira.github.io/data-science-portfolio/"><img src="https://raw.githubusercontent.com/eduardojr-pereira/design-system/main/assets/logos/logo_initials.png" alt="EP logo" height="90"></a>

Vamos nos conectar e trocar ideias e oportunidades.

<a href="mailto:eduardojr.pereira@gmail.com"><img src="https://raw.githubusercontent.com/eduardojr-pereira/design-system/main/assets/icons/gmail_icon.svg" alt="Email" height="27"></a>&nbsp;&nbsp;
<a href="https://www.linkedin.com/in/eduardo-jr-pereira/"><img src="https://raw.githubusercontent.com/eduardojr-pereira/design-system/main/assets/icons/linkedin_icon.svg" alt="LinkedIn" height="27"></a>&nbsp;&nbsp;
<a href="https://github.com/eduardojr-pereira"><img src="https://raw.githubusercontent.com/eduardojr-pereira/design-system/main/assets/icons/github_icon.svg" alt="GitHub" height="27"></a>&nbsp;&nbsp;
<a href="https://discord.com/users/533043855122235393"><img src="https://raw.githubusercontent.com/eduardojr-pereira/design-system/main/assets/icons/discord_icon.svg" alt="Discord" height="27"></a>

</div>

<!-- EP-FOOTER:END -->
