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

**Biblioteca de Badges EP — design tipográfico.** A revisão de direitos de terceiros é independente da validação técnica.

Esta biblioteca oferece suporte à documentação educacional, identificação de tecnologias e projetos de Portfolio não comerciais.

110 SVGs: 55 definições (44 tecnologias, 5 licenças e 6 estados localizados), cada uma com duas variantes. Topics e Methods permanecem HTML/CSS.

<p align="right"><sub><a href="#readme-top">↑ Voltar ao topo</a></sub></p>

---

<a id="visual-specification"></a>

### Especificação visual

SVG flat-square, altura 20 px, texto Verdana/DejaVu Sans 11 px, largura variável. Tecnologias são tipográficas; a versão monocromática adapta as cores ao tema, com contorno neutro. Licenças mantêm o prefixo separado.

<p align="right"><sub><a href="#readme-top">↑ Voltar ao topo</a></sub></p>

---

<a id="usage-and-maintenance"></a>

### Uso e manutenção

`config/badges.json` é o catálogo único. `tools/badge_catalog.py` valida IDs/caminhos e preserva a ordem declarada. `tools/render_badges.py` gera as duas variantes sem fontes gráficas externas. Não edite SVGs gerados manualmente.

Markdown: `![Python](relative/path/to/assets/badges/technologies/python.svg)` (ajuste o caminho relativo ao consumidor). Referências entre repositórios devem usar os caminhos canônicos publicados. HTML: `<img src="relative/path/to/assets/badges/technologies/python.svg" alt="Python" height="20">`; builds independentes podem incorporar o SVG canônico como data URI. Não mantenha cópias independentes como fontes.

<p align="right"><sub><a href="#readme-top">↑ Voltar ao topo</a></sub></p>

---

<a id="catalog-sources-and-rights-review"></a>

### Catálogo, fontes e revisão de direitos

As composições tipográficas EP preservam a autoria declarada; nomes de tecnologias pertencem a seus titulares. Veja [avisos de terceiros](../LICENSE.pt-BR.md#third-party-notices).

<details>
<summary><strong>Catálogo de badges e revisão de direitos</strong></summary>

| ID | Colorido | Monocromático | Categoria |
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

<p align="right"><sub><a href="#readme-top">↑ Voltar ao topo</a></sub></p>

---

<a id="licensing-and-third-party-attribution"></a>

### Licenciamento e atribuição de terceiros

Nomes tecnológicos e marcas de terceiros pertencem a seus respectivos titulares. Os badges tecnológicos canônicos atuais usam texto, sem logotipos incorporados. A identificação de tecnologias não implica endosso, patrocínio ou afiliação.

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

A biblioteca contém 110 SVGs; os caminhos coloridos originais permanecem canônicos e os monocromáticos ficam em `assets/badges/monochrome/`.

As macros compartilhadas `badges(items)` e `method_badges(items)` em `components/web/badges.html` consomem caminhos canônicos e rótulos localizados. O serviço compartilhado de recursos aplica variantes explícitas de imagem. O builder estrutural canônico e a lista de recursos permitidos estão implementados. Seleção de badges específica do consumidor, caminhos resolvidos do catálogo e qualquer incorporação independente necessária permanecem tarefas explícitas de integração; não são automaticamente publicados pelo builder atual.

O HTML gerado é consumidor da biblioteca canônica, não uma fonte independente de artes de badges.

A validação visual das variantes tipográficas deve conferir encaixe do texto, contraste e temas claro/escuro antes da publicação.

<p align="right"><sub><a href="#readme-top">↑ Voltar ao topo</a></sub></p>

---

<a id="category-rules"></a>

### Regras de categorias

| Categoria | READMEs | Nova composição de relatório/vitrine | SVGs preservados |
|---|---|---|---:|
| Tecnologias | Sim | Badges gráficos; Hero do relatório | 88 |
| Licenças | Sim | Links gráficos; código/conteúdo no Hero, dados em Data Source | 10 |
| Status | Sim | Badges gráficos somente para estados comprovados | 12 |
| Topics | Não | Links de texto para Knowledge Base, sem setas | 0 |
| Methods | Não | Etiquetas informativas de texto via HTML/CSS canônico | 0 |
| Total | | | 110 |

As onze áreas da Knowledge Base (00–10) permanecem a fonte dos links de Topics. Topics e Methods não possuem entradas SVG ativas. Verifique os consumidores efetivamente publicados antes do lançamento.

#### Estilo gráfico aprovado

- SVG flat-square, altura de 20 px, texto Verdana/DejaVu Sans de 11 px, largura variável registrada por entrada. Verifique o encaixe do texto antes de adicionar/alterar larguras.
- Tecnologias: texto com as cores existentes; variante monocromática com cores adaptativas e contorno. GitHub possui ID próprio.
- Preserve IDs distintos de Apache Spark e PySpark; não há substituições de identidade.
- Licenças usam o par azul mineral aprovado (`#505B7A` / `#FFFFFF` claro; `#9EA7C4` / `#242424` escuro) e prefixo monocromático invertido. Cores de status permanecem inalteradas no manifesto. Licença de dados nunca implica licença de código ou conteúdo autoral.
- Contraste mínimo de 4,5:1 para todos os textos e prefixos de licenças, em ambos os temas.

#### Consumo e ordenação

Resolva `technology_ids(ids)` para eliminar duplicações por ID, preservando a ordem declarada. `active_entry(id)` resolve metadados ativos sem introduzir builder. O renderizador HTML recebe itens ordenados resolvidos `{src,label}`, com `href` opcional, pares de imagens `en_src`/`pt_br_src` ou `light`/`dark`. Use `message(key)` para referências traduzidas; nenhum manipulador adicional de preferências. `method_badges(items)` recebe uma lista de referências localizadas de mensagens, renderiza texto informativo neutro e usa tokens de tema em vez de SVGs por método. Methods não recebe links. Links de Topics usam a primitiva de link textual existente e são compostos em [Referências](report_sections.pt-BR.md). SVGs independentes mantêm `prefers-color-scheme`; alternância explícita de tema e idioma segue [apresentação](presentation.pt-BR.md). Badges não são responsáveis por nenhuma preferência de tema ou idioma.

#### Comandos de manutenção

<details>
<summary><strong>Comandos de manutenção</strong></summary>

```sh
python tools/render_badges.py --check
python tools/render_badges.py --check --id python
python tools/render_badges.py --write --id python
python tools/render_badges.py --write --all
python tests/test_badges.py
```

</details>

`--check` (padrão) verifica as duas variantes de cada ID, contraste, pares de idioma e paridade catálogo/caminhos. `--write` exige `--id` ou `--all` e gera apenas os SVGs selecionados após pré-validação. Nenhuma regeneração automática durante o build.

#### Adicionar ou alterar um badge ativo

1. Reutilize o ID canônico; para nova tecnologia, defina ID snake_case e rótulo textual.
2. Registre `mode: text`, cores, largura, `path` e `monochrome_path` no catálogo. Preserve IDs existentes e confira contraste e encaixe.
3. Gere ambas as variantes com `--write --id`, verifique com `--check` e execute `tests/test_badges.py`. Revise o diff e os consumidores antes de publicação autorizada.

Uso em relatório: o Hero apresenta links de licenças de código/conteúdo autoral e Technologies. Data Source apresenta a licença real vinculada do dataset quando conhecida. Technical References apresenta links textuais de Topics e etiquetas de Methods (sem abas, rotação automática, duplicação de tecnologias ou seção Reproducibility repetida); consulte [seções de relatório](report_sections.pt-BR.md). Instruções completas de reprodutibilidade permanecem na documentação vinculada do projeto. Verifique consumidores publicados durante a validação integrada de lançamento.

<p align="right"><sub><a href="#readme-top">↑ Voltar ao topo</a></sub></p>

---

<a id="contact"></a>

<!-- EP-FOOTER:START -->
### Contato

<div align="center">

<a href="https://eduardojr-pereira.github.io/data-science-portfolio/"><img src="https://raw.githubusercontent.com/eduardojr-pereira/ep-brand-assets/main/assets/logos/logo_initials.png" alt="EP logo" height="90"></a>

Vamos nos conectar e trocar ideias e oportunidades.

<a href="mailto:eduardojr.pereira@gmail.com"><img src="https://raw.githubusercontent.com/eduardojr-pereira/ep-brand-assets/main/assets/icons/gmail_icon.svg" alt="Email" height="27"></a>&nbsp;&nbsp;
<a href="https://www.linkedin.com/in/eduardo-jr-pereira/"><img src="https://raw.githubusercontent.com/eduardojr-pereira/ep-brand-assets/main/assets/icons/linkedin_icon.svg" alt="LinkedIn" height="27"></a>&nbsp;&nbsp;
<a href="https://github.com/eduardojr-pereira"><img src="https://raw.githubusercontent.com/eduardojr-pereira/ep-brand-assets/main/assets/icons/github_icon.svg" alt="GitHub" height="27"></a>&nbsp;&nbsp;
<a href="https://discord.com/users/533043855122235393"><img src="https://raw.githubusercontent.com/eduardojr-pereira/ep-brand-assets/main/assets/icons/discord_icon.svg" alt="Discord" height="27"></a>

</div>

<!-- EP-FOOTER:END -->
