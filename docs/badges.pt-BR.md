<a id="readme-top"></a>

<div align="center">

| [English](./badges.md) · [Português](./badges.pt-BR.md) |

# Biblioteca de Badges EP

*Especificações visuais, uso, proveniência e manutenção da biblioteca compartilhada de badges.*

</div>

<div align="center">

[Especificação visual](#visual-specification) · [Uso e manutenção](#usage-and-maintenance) · [Catálogo, fontes e revisão de direitos](#catalog-sources-and-rights-review)  
[Licenciamento e atribuição de terceiros](#licensing-and-third-party-attribution) · [Integração ao site](#website-integration) · [Regras de categorias](#category-rules)  
[Contato](#contact)

</div>

---

**Biblioteca de Badges EP — design aprovado e composição integrada com aceite local. Disponibilização pública e revisão de direitos de terceiros permanecem separadas.**

Esta biblioteca oferece suporte à documentação educacional, identificação de tecnologias e projetos de Portfolio não comerciais.

57 SVGs: 47 tecnologias, 4 licenças e 6 estados localizados. Topics usa links de texto e Methods usa etiquetas informativas HTML/CSS; nenhuma categoria exige recursos SVG. Os 43 ícones PNG preparados ficam em `assets/icons/technologies/`; arquivos originais de origem são preservados em seu subdiretório `originals/` para proveniência e futura regeneração. Não são bibliotecas de badges adicionais.

<p align="right"><sub><a href="#readme-top">↑ Voltar ao topo</a></sub></p>

---

<a id="visual-specification"></a>

## Especificação visual

SVG flat-square, altura de 20 px, caixa de ícone de 14 × 14 px, texto Verdana/DejaVu Sans de 11 px, área branca de ícone e largura variável. Proporções originais e cores aprovadas são preservadas. PNGs preparados são incorporados aos SVGs; nenhum serviço externo é necessário para renderizá-los.

<p align="right"><sub><a href="#readme-top">↑ Voltar ao topo</a></sub></p>

---

<a id="usage-and-maintenance"></a>

## Uso e manutenção

Os SVGs gerados e seus ícones preparados são preservados. `config/badges.json` é a fonte de metadados e proveniência. `tools/badge_catalog.py` valida IDs/caminhos e é responsável pela ordenação de tecnologias. `tools/render_badges.py` gera SVGs a partir do catálogo e dos PNGs preparados; originais de origem, hashes SHA-256, parâmetros de recorte e estado de revisão de direitos permanecem registrados. Não edite manualmente os SVGs gerados.

Markdown: `![Python](relative/path/to/assets/badges/technologies/python.svg)` (ajuste o caminho relativo ao consumidor). Referências entre repositórios devem usar os caminhos canônicos publicados. HTML: `<img src="relative/path/to/assets/badges/technologies/python.svg" alt="Python" height="20">`; builds independentes podem incorporar o SVG canônico como data URI. Não mantenha cópias independentes como fontes.

<p align="right"><sub><a href="#readme-top">↑ Voltar ao topo</a></sub></p>

---

<a id="catalog-sources-and-rights-review"></a>

## Catálogo, fontes e revisão de direitos

As composições de badges EP, layout, tipografia, seleção cromática e adaptações originais são de autoria de Eduardo Junior Pereira, conforme declarado pelo titular dos direitos. Essa atribuição não reivindica as marcas de tecnologia subjacentes. O catálogo registra a autoria da composição separadamente de `rights_review`. Consulte [avisos de terceiros](../LICENSE.pt-BR.md#third-party-notices). Um link de origem é proveniência, não licença de redistribuição. Nomes e marcas pertencem a seus respectivos titulares. Nenhuma permissão de marca é declarada. Recortes experimentais, associações de ecossistemas e licenças de terceiros devem ser verificados antes do uso público.

<details>
<summary><strong>Catálogo de badges e revisão de direitos</strong></summary>

| Badge | Fonte | Seleção / nota | Revisão de direitos |
|---|---|---|---|
| ![CSS](../assets/badges/technologies/css.svg) | Recurso fornecido pelo autor | original; Símbolo CSS3 fornecido pelo autor; fundo quadriculado removido; proporções e cores preservadas. | pending |
| ![Visual Studio Code](../assets/badges/technologies/visual_studio_code.svg) | [Fonte](https://cdn.prod.website-files.com/65e8b43dbacbfb739916dc49/65eaa0b0d49c78b952e22d58_visual-studio-code-2019.svg) | original; Ícone fornecido pelo autor; cores e proporções preservadas. | pending |
| ![PyTorch](../assets/badges/technologies/pytorch.svg) | [Fonte](https://cdn.prod.website-files.com/65e8b43dbacbfb739916dc49/65eaa0b0d49c78b952e22d62_pytorch-logo.png) | image_direct; Imagem completa fornecida pelo autor; proporções e cores preservadas; fundo branco para contraste em ambos os temas. | pending |
| ![BeautifulSoup](../assets/badges/technologies/beautifulsoup.svg) | [Fonte](https://cdn.prod.website-files.com/65e8b43dbacbfb739916dc49/65eaa0b0d49c78b952e22d64_beatifulsoup-logo.jpg) | image_direct; Imagem completa fornecida pelo autor; proporções e cores preservadas; fundo branco para contraste em ambos os temas. | pending |
| ![Anaconda](../assets/badges/technologies/anaconda.svg) | [Fonte](https://cdn.prod.website-files.com/65e8b43dbacbfb739916dc49/65eaa0b0d49c78b952e22d57_anaconda-logo.svg) | original; Ícone fornecido pelo autor; cores e proporções preservadas. | pending |
| ![Adobe Premiere Pro](../assets/badges/technologies/adobe_premiere_pro.svg) | [Fonte](https://cdn.prod.website-files.com/65e8b43dbacbfb739916dc49/65eaa0b0d49c78b952e22d38_icon50-adobe-premiere-pro.png) | original; Ícone fornecido pelo autor; cores e proporções preservadas. | pending |
| ![Adobe Photoshop](../assets/badges/technologies/adobe_photoshop.svg) | [Fonte](https://cdn.prod.website-files.com/65e8b43dbacbfb739916dc49/65eaa0b0d49c78b952e22d3c_icon50-adobe-photoshop.png) | original; Ícone fornecido pelo autor; cores e proporções preservadas. | pending |
| ![Adobe After Effects](../assets/badges/technologies/adobe_after_effects.svg) | [Fonte](https://cdn.prod.website-files.com/65e8b43dbacbfb739916dc49/65eaa0b0d49c78b952e22d45_icon50-adobe-after-effects.png) | original; Ícone fornecido pelo autor; cores e proporções preservadas. | pending |
| ![Altair](../assets/badges/technologies/altair.svg) | [Fonte](https://raw.githubusercontent.com/vega/altair/main/design/altair-logo-light.svg) | original; Cores da origem original preservadas. | pending |
| ![Apache Cassandra](../assets/badges/technologies/apache_cassandra.svg) | [Fonte](https://s3.amazonaws.com/webflow-prod-assets/65e8b43dbacbfb739916dc49/65eabb02a15a8b694c889044_cassandra-logo.jpg) | original; Símbolo de olho isolado; SVG horizontal excluído. | pending |
| ![Apache Hadoop](../assets/badges/technologies/apache_hadoop.svg) | [Fonte](https://s3.amazonaws.com/webflow-prod-assets/65e8b43dbacbfb739916dc49/65eaa0b0d49c78b952e22d50_icon-hadoop.png) | arte recortada; Símbolo de elefante extraído da arte original. | pending |
| ![Apache Spark](../assets/badges/technologies/apache_spark.svg) | [Fonte](https://github.com/devicons/devicon/blob/master/icons/apachespark/apachespark-original.svg) | compact; — | pending |
| ![Bokeh](../assets/badges/technologies/bokeh.svg) | [Fonte](https://bokeh.org/img/bokeh-icon.svg) | original; Símbolo sem texto; aplicam-se as diretrizes de tamanho da marca. | pending |
| ![dlib](../assets/badges/technologies/dlib.svg) | [Fonte](https://github.com/simple-icons/simple-icons/blob/develop/icons/dlib.svg) | compact; — | pending |
| ![Docker Compose](../assets/badges/technologies/docker_compose.svg) | [Fonte](https://github.com/simple-icons/simple-icons/blob/develop/icons/docker.svg) | compact; Símbolo do ecossistema Docker; variante monocromática colorida. | pending |
| ![ipykernel](../assets/badges/technologies/ipykernel.svg) | Recurso fornecido pelo autor | original; Ícone genérico PyPI; não é o logo oficial dessa biblioteca. | pending |
| ![IPython](../assets/badges/technologies/ipython.svg) | [Fonte](https://ipython.org/ipython-logo.png) | original; Cores da origem original preservadas. | pending |
| ![ipywidgets](../assets/badges/technologies/ipywidgets.svg) | Recurso fornecido pelo autor | original; Ícone genérico PyPI; não é o logo oficial dessa biblioteca. | pending |
| ![joblib](../assets/badges/technologies/joblib.svg) | Recurso fornecido pelo autor | arte recortada; Engrenagem cinza grande isolada; original preservado. | pending |
| ![JupyterLab](../assets/badges/technologies/jupyterlab.svg) | [Fonte](https://github.com/devicons/devicon/blob/master/icons/jupyter/jupyter-original.svg) | compact; Símbolo do ecossistema Jupyter. | pending |
| ![Keras](../assets/badges/technologies/keras.svg) | [Fonte](https://s3.amazonaws.com/webflow-prod-assets/65e8b43dbacbfb739916dc49/65eaa0b0d49c78b952e22d5d_keras-logo.svg) | original; Cores da origem original preservadas. | pending |
| ![Markdown](../assets/badges/technologies/markdown.svg) | [Fonte](https://raw.githubusercontent.com/dcurtis/markdown-mark/master/svg/markdown-mark.svg) | original; Cores da origem original preservadas. | pending |
| ![Matplotlib](../assets/badges/technologies/matplotlib.svg) | [Fonte](https://github.com/matplotlib/matplotlib/blob/main/lib/matplotlib/mpl-data/images/matplotlib.svg) | compact; Arte distribuída com o pacote Python. | pending |
| ![MongoDB](../assets/badges/technologies/mongodb.svg) | [Fonte](https://s3.amazonaws.com/webflow-prod-assets/65e8b43dbacbfb739916dc49/65eaa0b0d49c78b952e22d3e_icon50-mongodb.png) | original; Cores da origem original preservadas. | pending |
| ![nbformat](../assets/badges/technologies/nbformat.svg) | Recurso fornecido pelo autor | original; Ícone genérico PyPI; não é o logo oficial dessa biblioteca. | pending |
| ![NLTK](../assets/badges/technologies/nltk.svg) | Recurso fornecido pelo autor | original; Ícone genérico PyPI compartilhado com nbformat; não é o logo oficial de NLTK. | pending |
| ![NumPy](../assets/badges/technologies/numpy.svg) | [Fonte](https://s3.amazonaws.com/webflow-prod-assets/65e8b43dbacbfb739916dc49/65eaa0b0d49c78b952e22d5f_numpy-logo.png) | original; Cores da origem original preservadas. | pending |
| ![ONNX Runtime](../assets/badges/technologies/onnx_runtime.svg) | [Fonte](https://onnxruntime.ai/images/logos/onnxruntime/ORT_icon_for_light_bg.svg) | original; Cores da origem original preservadas. | pending |
| ![OpenCV](../assets/badges/technologies/opencv.svg) | [Fonte](https://s3.amazonaws.com/webflow-prod-assets/65e8b43dbacbfb739916dc49/65eaa0b0d49c78b952e22d69_openCV-logo.png) | arte recortada; Arte recortada; proporções originais preservadas. | pending |
| ![openpyxl](../assets/badges/technologies/openpyxl.svg) | Recurso fornecido pelo autor | image_direct; Imagem completa fornecida pelo autor; proporções e cores preservadas; fundo branco para contraste em ambos os temas. | pending |
| ![pandas](../assets/badges/technologies/pandas.svg) | [Fonte](https://github.com/devicons/devicon/blob/master/icons/pandas/pandas-original.svg) | compact; — | pending |
| ![Plotly](../assets/badges/technologies/plotly.svg) | [Fonte](https://s3.amazonaws.com/webflow-prod-assets/65e8b43dbacbfb739916dc49/65eaa0b0d49c78b952e22d7a_Plotly-logo.png) | arte recortada; Arte recortada; proporções originais preservadas. | pending |
| ![Polars](../assets/badges/technologies/polars.svg) | [Fonte](https://raw.githubusercontent.com/pola-rs/polars-static/master/logos/polars_logo_blue.svg) | original; Cores da origem original preservadas. | pending |
| ![PostgreSQL](../assets/badges/technologies/postgresql.svg) | [Fonte](https://www.postgresql.org/media/img/about/press/elephant.png) | original; Cores da origem original preservadas. | pending |
| ![PySpark](../assets/badges/technologies/pyspark.svg) | [Fonte](https://github.com/devicons/devicon/blob/master/icons/apachespark/apachespark-original.svg) | compact; Símbolo compartilhado Apache Spark, não uma marca dedicada de PySpark. | pending |
| ![Python](../assets/badges/technologies/python.svg) | [Fonte](https://s3.amazonaws.com/webflow-prod-assets/65e8b43dbacbfb739916dc49/65eaa0b0d49c78b952e22d6c_python-logo.png) | original; Cores da origem original preservadas. | pending |
| ![scikit-image](../assets/badges/technologies/scikit_image.svg) | [Fonte](https://scikit-image.org/docs/stable/api/skimage.data.html#skimage.data.logo) | compact; Arte distribuída com o pacote Python. | pending |
| ![scikit-learn](../assets/badges/technologies/scikit_learn.svg) | [Fonte](https://cdn.prod.website-files.com/65e8b43dbacbfb739916dc49/65eaa0b0d49c78b952e22d6f_scikit-learn-logo.png) | image_direct; Imagem completa fornecida pelo autor; proporções e cores preservadas; fundo branco para contraste em ambos os temas. | pending |
| ![SciPy](../assets/badges/technologies/scipy.svg) | [Fonte](https://scipy.org/images/logo.svg) | original; Cores da origem original preservadas. | pending |
| ![seaborn](../assets/badges/technologies/seaborn.svg) | [Fonte](https://s3.amazonaws.com/webflow-prod-assets/65e8b43dbacbfb739916dc49/65eaa0b0d49c78b952e22d6e_seaborn-logo.svg) | arte recortada; Arte recortada; proporções originais preservadas. | pending |
| ![spaCy](../assets/badges/technologies/spacy.svg) | [Fonte](https://cdn.prod.website-files.com/65e8b43dbacbfb739916dc49/65eaa0b0d49c78b952e22d71_SpaCy-logo.png) | image_direct; Imagem completa fornecida pelo autor; proporções e cores preservadas; fundo branco para contraste em ambos os temas. | pending |
| ![SQLite](../assets/badges/technologies/sqlite.svg) | [Fonte](https://github.com/devicons/devicon/blob/master/icons/sqlite/sqlite-original.svg) | compact; — | pending |
| ![statsmodels](../assets/badges/technologies/statsmodels.svg) | [Fonte](https://www.statsmodels.org/devel/_static/statsmodels-logo-v2-no-text.svg) | original; Cores da origem original preservadas. | pending |
| ![Surprise](../assets/badges/technologies/surprise.svg) | — | text; Badge exclusivamente textual: cobre EP, texto branco, sem logo. | not_applicable |
| ![TensorFlow](../assets/badges/technologies/tensorflow.svg) | [Fonte](https://s3.amazonaws.com/webflow-prod-assets/65e8b43dbacbfb739916dc49/65eaa0b0d49c78b952e22d76_tensorflow-logo.png) | original; Cores da origem original preservadas. | pending |
| ![HTML5](../assets/badges/technologies/html5.svg) | [Fonte](https://www.w3.org/html/logo/downloads/HTML5_Badge.svg) | original; Cores da origem original preservadas. | pending |
| ![JavaScript](../assets/badges/technologies/javascript.svg) | [Fonte](https://raw.githubusercontent.com/voodootikigod/logo.js/master/js.svg) | original; Cores da origem original preservadas. | pending |
| ![MIT](../assets/badges/licenses/mit.svg) | — | license_split; Identificador azul mineral e prefixo monocromático adaptável ao tema. | not_applicable |
| ![CC BY-NC 4.0](../assets/badges/licenses/cc_by_nc_4_0.svg) | — | license_split; Identificador azul mineral e prefixo monocromático adaptável ao tema. | not_applicable |
| ![CC BY 4.0](../assets/badges/licenses/cc_by_4_0_data.svg) | — | license_split; licença de atribuição de dados, mesma paleta de tema aprovada. | not_applicable |
| [![CC0 1.0](../assets/badges/licenses/cc0_1_0_data.svg)](https://creativecommons.org/publicdomain/zero/1.0/) | [CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/) | license_split; dedicação ao domínio público apenas para dados com proveniência verificada. | not_applicable |
| ![Partial](../assets/badges/status/partial_en.svg) | — | text; Caminho localizado preservado para compatibilidade com README. | not_applicable |
| ![Parcial](../assets/badges/status/partial_pt_br.svg) | — | text; Caminho localizado preservado para compatibilidade com README. | not_applicable |
| ![Passed](../assets/badges/status/passed_en.svg) | — | text; Caminho localizado preservado para compatibilidade com README. | not_applicable |
| ![Aprovado](../assets/badges/status/passed_pt_br.svg) | — | text; Caminho localizado preservado para compatibilidade com README. | not_applicable |
| ![Pending](../assets/badges/status/pending_en.svg) | — | text; Caminho localizado preservado para compatibilidade com README. | not_applicable |
| ![Pendente](../assets/badges/status/pending_pt_br.svg) | — | text; Caminho localizado preservado para compatibilidade com README. | not_applicable |

</details>

<p align="right"><sub><a href="#readme-top">↑ Voltar ao topo</a></sub></p>

---

<a id="licensing-and-third-party-attribution"></a>

## Licenciamento e atribuição de terceiros

Logos e marcas de terceiros pertencem a seus respectivos titulares. Seu uso é exclusivamente para identificação de tecnologias e não implica endosso, patrocínio ou afiliação.

Bibliotecas de origem e referências de licença:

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

## Integração ao site

A biblioteca contém 57 SVGs; o catálogo acima registra seus caminhos gráficos canônicos.

As macros compartilhadas `badges(items)` e `method_badges(items)` em `components/web/badges.html` consomem caminhos canônicos e rótulos localizados. O serviço compartilhado de recursos aplica variantes explícitas de imagem. O builder estrutural canônico e a lista de recursos permitidos estão implementados. Seleção de badges específica do consumidor, caminhos resolvidos do catálogo e qualquer incorporação independente necessária permanecem tarefas explícitas de integração; não são automaticamente publicados pelo builder atual.

O HTML gerado é consumidor da biblioteca canônica, não uma fonte independente de artes de badges.

A revisão visual local cobre artes diretas (incluindo PyTorch), ícones genéricos PyPI, cinco ícones de ferramentas e o badge exclusivamente textual Surprise. Direitos de marcas permanecem pendentes.

<p align="right"><sub><a href="#readme-top">↑ Voltar ao topo</a></sub></p>

---

<a id="category-rules"></a>

## Regras de categorias

| Categoria | READMEs | Nova composição de relatório/vitrine | SVGs preservados |
|---|---|---|---:|
| Tecnologias | Sim | Badges gráficos; Hero do relatório | 47 |
| Licenças | Sim | Links gráficos; código/conteúdo no Hero, dados em Data Source | 4 |
| Status | Sim | Badges gráficos somente para estados comprovados | 6 |
| Topics | Não | Links de texto para Knowledge Base, sem setas | 0 |
| Methods | Não | Etiquetas informativas de texto via HTML/CSS canônico | 0 |
| Total | | | 57 |

As onze áreas da Knowledge Base (00–10) permanecem a fonte dos links de Topics. Topics e Methods não possuem entradas SVG ativas. Verifique os consumidores efetivamente publicados antes do lançamento.

### Estilo gráfico aprovado

- SVG flat-square, altura de 20 px, texto Verdana/DejaVu Sans de 11 px, largura variável registrada por entrada. Verifique o encaixe do texto antes de adicionar/alterar larguras.
- Ícone + nome: área branca de 24 px, caixa de ícone de 14 × 14 px, artes originais/preparadas existentes e cores aprovadas por entrada. Imagem direta: área de 18 px de altura com preenchimento lateral de 2 px, fundo branco, sem texto repetido; preserve proporções da arte. As cinco entradas aprovadas de arte direta permanecem inalteradas. Surprise é a tecnologia exclusivamente textual aprovada (cobre `#9D603B`, texto branco). Outras escolhas exclusivamente textuais exigem aprovação explícita.
- A arte genérica PyPI é explicitamente aprovada para ipykernel, ipywidgets, nbformat e NLTK; não é o logo oficial dessas bibliotecas. Outras substituições de ecossistema exigem aprovação e proveniência. Preserve IDs distintos de Apache Spark e PySpark mesmo quando a arte é idêntica.
- Licenças usam o par azul mineral aprovado (`#505B7A` / `#FFFFFF` claro; `#9EA7C4` / `#242424` escuro) e prefixo monocromático invertido. Cores de status permanecem inalteradas no manifesto. Licença de dados nunca implica licença de código ou conteúdo autoral.
- Contraste de pelo menos 4.5:1 para texto renderizado, incluindo ambas as variantes adaptativas e prefixos de licenças. Arte direta não é badge textual. Entradas de revisão de direitos permanecem inalteradas e direitos não resolvidos exigem revisão antes do uso público.

### Consumo e ordenação

Resolva `technology_ids(ids)` para eliminar duplicações por ID canônico e particionar de forma estável as artes primeiro e os exclusivamente textuais por último, preservando ordem relativa. Isso se aplica tanto ao HTML quanto ao Markdown. `active_entry(id)` resolve metadados ativos sem introduzir builder. O renderizador HTML recebe itens ordenados resolvidos `{src,label}`, com `href` opcional, pares de imagens `en_src`/`pt_br_src` ou `light`/`dark`. Use `message(key)` para referências traduzidas; nenhum manipulador adicional de preferências. `method_badges(items)` recebe uma lista de referências localizadas de mensagens, renderiza texto informativo neutro e usa tokens de tema em vez de SVGs por método. Methods não recebe links. Links de Topics usam a primitiva de link textual existente e são compostos em [Referências](report_sections.pt-BR.md). SVGs independentes mantêm `prefers-color-scheme`; alternância explícita de tema e idioma segue [apresentação](presentation.pt-BR.md). Badges não são responsáveis por nenhuma preferência de tema ou idioma.

### Comandos de manutenção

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

O padrão e `--check` são somente leitura. Sem IDs, verificações abrangem todos os badges gráficos do catálogo. `--write` exige `--id` ou `--all`, pré-valida as entradas ativas selecionadas, depois grava somente os caminhos dos SVGs gerados correspondentes. Nunca grava artes originais/preparadas nem altera o manifesto; Topics e Methods não são categorias gráficas. `--all` seleciona explicitamente o catálogo ativo. Sem regeneração automática durante build de site. A renderização usa bytes dos PNGs preparados e preserva a estrutura SVG aprovada; divergência é informada em vez de sobrescrever silenciosamente artes existentes. A verificação confere metadados, hashes de origem, PNGs incorporados, geometria, contraste, pares de idioma e paridade catálogo/caminhos; encaixe visual, direitos de marca e publicação são verificações separadas. Use o caminho gerado exato, não mantenha cópias de recursos de origem nos consumidores.

### Adicionar ou alterar um badge ativo

1. Reutilize o ID canônico existente se possível. Para nova tecnologia, obtenha arte adequada e rastreável e confirme os direitos; armazene o original em `assets/icons/technologies/originals/` e o PNG preparado em `assets/icons/technologies/`. Registre hash original, recorte, proveniência, aprovação e estado de direitos usando o schema do manifesto.
2. Insira formato, dimensões e cores aprovados em `config/badges.json` (mesmo schema de entrada ativa comparável). Para tecnologia exclusivamente textual, aprovação explícita, `mode: text`, `icon: null`, `approved_text_only: true`; para imagem direta, `mode: image_direct`. Preserve arquivos de origem e IDs estáveis. Não invente aliases nem altere ID existente. Verifique encaixe tipográfico e geometria de imagem.
3. Gere esse ID com `--write --id`, verifique o catálogo com `--check` e execute `tests/test_badges.py`; revise o diff, comportamento de tema e idioma e caminhos dos consumidores afetados. Atualize documentação de proveniência/direitos ao adicionar ou alterar artes. Regenere tudo somente por escolha deliberada. Publique apenas alterações autorizadas e verifique referências públicas dos recursos. Nenhum novo SVG de Topic/Method é necessário.

Uso em relatório: o Hero apresenta links de licenças de código/conteúdo autoral e Technologies. Data Source apresenta a licença real vinculada do dataset quando conhecida. Technical References apresenta links textuais de Topics e etiquetas de Methods (sem abas, rotação automática, duplicação de tecnologias ou seção Reproducibility repetida); consulte [seções de relatório](report_sections.pt-BR.md). Instruções completas de reprodutibilidade permanecem na documentação vinculada do projeto. Verifique consumidores publicados durante a validação integrada de lançamento.

<p align="right"><sub><a href="#readme-top">↑ Voltar ao topo</a></sub></p>

---

<a id="contact"></a>

<!-- EP-FOOTER:START -->
## Contato

<div align="center">

<a href="https://eduardojr-pereira.github.io/data-science-portfolio/"><img src="https://raw.githubusercontent.com/eduardojr-pereira/ep-brand-assets/main/assets/logos/logo_initials.png" alt="EP logo" height="90"></a>

Vamos nos conectar e trocar ideias e oportunidades.

<a href="mailto:eduardojr.pereira@gmail.com"><img src="https://raw.githubusercontent.com/eduardojr-pereira/ep-brand-assets/main/assets/icons/gmail_icon.svg" alt="Email" height="27"></a>&nbsp;&nbsp;
<a href="https://www.linkedin.com/in/eduardo-jr-pereira/"><img src="https://raw.githubusercontent.com/eduardojr-pereira/ep-brand-assets/main/assets/icons/linkedin_icon.svg" alt="LinkedIn" height="27"></a>&nbsp;&nbsp;
<a href="https://github.com/eduardojr-pereira"><img src="https://raw.githubusercontent.com/eduardojr-pereira/ep-brand-assets/main/assets/icons/github_icon.svg" alt="GitHub" height="27"></a>&nbsp;&nbsp;
<a href="https://discord.com/users/533043855122235393"><img src="https://raw.githubusercontent.com/eduardojr-pereira/ep-brand-assets/main/assets/icons/discord_icon.svg" alt="Discord" height="27"></a>

</div>

<!-- EP-FOOTER:END -->
