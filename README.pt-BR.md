<a id="readme-top"></a>

<div align="center">

| [English](./README.md) · [Português](./README.pt-BR.md) |

# EP Brand Assets

*Identidade visual, componentes compartilhados e infraestrutura de apresentação para o ecossistema EP.*

</div>

<div align="center">

[Visão Geral](#overview) · [Identidade Visual](#visual-identity) · [Componentes](#shared-components) · [Temas e Idiomas](#themes-and-internationalization) · [Sistema Cromático](#ep-analytical-colour-system)  

[Documentação do Ecossistema](#ecosystem-documentation) · [Estrutura de Diretórios](#directory-structure) · [Uso e Integração](#usage-and-integration) · [Testes e Validação](#testing-and-validation) · [Repositórios](#related-repositories)  
[Licença](#license) · [Contato](#contact)

</div>

---

<a id="overview"></a>

## Visão Geral

EP Brand Assets é a fonte canônica da identidade visual e da infraestrutura compartilhada de apresentação do ecossistema EP. Centraliza tokens de design, tipografia, temas, mecanismos de interface bilíngue, ativos visuais, componentes e renderizadores para o portfólio interativo, os relatórios de projetos e os READMEs profissionais.

Os projetos consumidores mantêm seus próprios dados, análises e conteúdos específicos. Os componentes compartilhados são mantidos neste repositório, evitando duplicação entre repositórios.

---

<a id="visual-identity"></a>

## Identidade Visual

A identidade utiliza o logotipo EP, a paleta institucional grafite e cobre, tipografia compartilhada, ícones sociais e animações Lottie. A paleta institucional é distinta do sistema cromático analítico.

| Recurso | Prévia | Arquivo |
|---|---|---|
| Logotipo EP | <img src="assets/logos/logo_initials.png" width="64" alt="Logotipo EP" /> | [`logo_initials.png`](./assets/logos/logo_initials.png) |
| GitHub | <img src="assets/icons/github_icon.svg" width="26" alt="GitHub" /> | [`github_icon.svg`](./assets/icons/github_icon.svg) |
| LinkedIn | <img src="assets/icons/linkedin_icon.svg" width="26" alt="LinkedIn" /> | [`linkedin_icon.svg`](./assets/icons/linkedin_icon.svg) |
| E-mail | <img src="assets/icons/gmail_icon.svg" width="26" alt="E-mail" /> | [`gmail_icon.svg`](./assets/icons/gmail_icon.svg) |
| Discord | <img src="assets/icons/discord_icon.svg" width="26" alt="Discord" /> | [`discord_icon.svg`](./assets/icons/discord_icon.svg) |

Consulte as [animações](./assets/animations/) e [tokens de tema](./styles/foundations.css).

A biblioteca de animações inclui os seguintes recursos Lottie utilizados pelo layout editorial:

| Animação | Aplicação | Variantes |
|---|---|---|
| Award | Projetos Selecionados | [Grafite](./assets/animations/lottie_award_graphite.json) · [Branco](./assets/animations/lottie_award_white.json) · [Cobre](./assets/animations/lottie_award_copper.json) |
| Search-to-X | Controles dos painéis Sobre Mim | [Grafite](./assets/animations/lottie_search_to_x_graphite.json) · [Branco](./assets/animations/lottie_search_to_x_white.json) · [Cobre](./assets/animations/lottie_search_to_x_copper.json) |

### Biblioteca de Badges

A biblioteca centralizada contém 56 badges SVG: 47 de tecnologias, 3 de licenças e 6 de status. Novos relatórios usam links textuais de Topics e tags informativas de Methods. O gerador canônico é `tools/render_badges.py`. Consulte a [documentação da biblioteca](./docs/badges.pt-BR.md).

> [!NOTE]
> A Landing e o relatório Bike Sharing utilizam a infraestrutura compartilhada. A integração local foi aprovada, e a migração integrada do licenciamento passou nos testes de build e navegador. O deploy da revisão atual do site e a validação pública permanecem pendentes. A revisão dos direitos de terceiros é independente do aceite técnico.

<p align="right"><sub><a href="#readme-top">↑ Voltar ao topo</a></sub></p>

---

<a id="shared-components"></a>

## Componentes Compartilhados

Os componentes são mantidos no EP Brand e reutilizados quando pertinentes. O [builder canônico](./docs/builder.pt-BR.md) e os templates estruturais compõem a Landing e o relatório Bike Sharing. O conteúdo específico dos consumidores permanece no repositório Portfolio.

| Componente | Fonte |
|---|---|
| Configuração institucional | [`config/brand.json`](./config/brand.json) |
| Componentes web: cards, botões, links, navegação e controles | [`components/web/`](./components/web/) |
| Rodapés Markdown bilíngues | [`components/markdown/`](./components/markdown/) |
| Scripts e interações compartilhados | [`scripts/`](./scripts/) |
| Ordem de dependências | [`config/ui.json`](./config/ui.json) |
| Traduções compartilhadas | [`config/translations.json`](./config/translations.json) |
| Preparação da apresentação | [`tools/presentation.py`](./tools/presentation.py) |
| Validação compartilhada de build | [`tools/validation.py`](./tools/validation.py) |
| Adaptador Plotly | [Integração e validação](./docs/plotly.pt-BR.md) |
| Expansão e busca | [Contrato compartilhado](./docs/disclosure.pt-BR.md) |
| Testes de regressão | [`tests/`](./tests/) |

<p align="right"><sub><a href="#readme-top">↑ Voltar ao topo</a></sub></p>

---

<a id="themes-and-internationalization"></a>

## Temas e Internacionalização

A paleta e a tipografia estão centralizadas em [Foundations](./styles/foundations.css). Os temas claro e escuro são definidos por tokens CSS. A biblioteca de movimento, incluindo tokens e animações genéricas, está em [Motion](./styles/motion.css). A ordem de carregamento é definida em [config/ui.json](./config/ui.json).

O [controlador de tema](./scripts/theme.js) resolve e preserva uma preferência única. O [i18n](./scripts/i18n.js) traduz texto, atributos acessíveis, SVG e mensagens dinâmicas por meio de [chaves compartilhadas](./config/translations.json) e traduções locais validadas. O [carregador de ativos](./scripts/assets.js) resolve caminhos, variantes e animações a partir da mesma versão da biblioteca. Os estados dos componentes não são reinicializados pela tradução. Consulte o [contrato técnico](./docs/presentation.pt-BR.md). O [Header e Footer canônicos](./docs/shell.pt-BR.md) consomem os mesmos serviços e componentes compartilhados. O [adaptador Plotly](./docs/plotly.pt-BR.md) está integrado ao relatório Bike Sharing.

<p align="right"><sub><a href="#readme-top">↑ Voltar ao topo</a></sub></p>

---

<a id="ep-analytical-colour-system"></a>

## Sistema Cromático

O Sistema Cromático separa a codificação visual dos dados da identidade institucional. Escolha a classe conforme a semântica dos dados e, em seguida, a representação, o contraste e a codificação visual redundante adequados.

| Classe | Principal | Secundária | Especializada |
|---|---|---|---|
| Categórica | EP Muted Pastel | EP LipariS Adapted | — |
| Sequencial | Nuuk | Lipari | — |
| Divergente | Vik | Delphi | Ston |
| Multissequencial | Fes | — | — |
| Cíclica | VikO | — | — |

![Nove paletas analíticas; variantes categóricas nos dois temas e sete escalas contínuas](./docs/colormaps-preview.svg)

> [!WARNING]
> - **Fonte canônica:** A prévia das paletas é gerada diretamente de [config/colormaps.json](./config/colormaps.json), a configuração cromática canônica.
> - **Origem e atribuição:** As escalas contínuas utilizam Scientific Colour Maps 9.0.0 de Fabio Crameri. EP LipariS Adapted é uma adaptação própria, não uma escala oficial. Consulte a [metodologia e atribuição](./docs/colormaps.pt-BR.md) e a [licença MIT](./LICENSE.pt-BR.md#scientific-colour-maps).
> - **Acessibilidade:** As paletas categóricas exigem sinais visuais complementares, como marcadores, estilos de linha, padrões ou rótulos. O contraste cromático isolado não garante acessibilidade.
> - **Integração técnica:** O [adaptador Plotly](./docs/plotly.pt-BR.md) utiliza a configuração cromática centralizada nos 16 gráficos do relatório Bike Sharing.

<p align="right"><sub><a href="#readme-top">↑ Voltar ao topo</a></sub></p>

---

<a id="ecosystem-documentation"></a>

## Documentação do Ecossistema

Os contratos técnicos são mantidos neste repositório. Cada documento descreve sua própria responsabilidade e possui uma versão no outro idioma.

### Arquitetura e build

| Documento | Responsabilidade |
|---|---|
| [Contrato do builder estático](./docs/builder.pt-BR.md) | Composição de páginas estáticas, distribuição de recursos e validação estrutural. |
| [Catálogo de projetos e metadados](./docs/catalog.pt-BR.md) | Registro de projetos, metadados e validação do catálogo. |
| [Validação compartilhada durante o build](./docs/validation.pt-BR.md) | Verificações estruturais compartilhadas, validação de schemas e contratos de build. |
| [Temas, internacionalização e recursos compartilhados](./docs/presentation.pt-BR.md) | Serviços canônicos de tema, idioma e recursos compartilhados. |

### Sistema de design

| Documento | Responsabilidade |
|---|---|
| [Guia de Estilo](./docs/style-guide.pt-BR.md) | Demonstração de componentes, referência editorial e revisão local. |
| [Layout editorial canônico](./docs/layout.pt-BR.md) | Contêineres editoriais responsivos, grids e recursos tipográficos. |
| [Biblioteca de Movimento](./docs/motion.pt-BR.md) | Animações de entrada, transições e preferências de movimento compartilhadas. |
| [Autoria e proveniência das animações](./docs/animations.pt-BR.md) | Autoria, proveniência e integração das artes de animação compartilhadas. |
| [Biblioteca de Badges EP](./docs/badges.pt-BR.md) | Especificações visuais, uso, proveniência e manutenção da biblioteca compartilhada de badges. |

### Componentes compartilhados

| Documento | Responsabilidade |
|---|---|
| [Cabeçalho e Rodapé](./docs/shell.pt-BR.md) | Composição compartilhada do cabeçalho e rodapé, responsabilidades e validação. |
| [Links e Navegação](./docs/navigation.pt-BR.md) | Links compartilhados, controles de navegação e estados contextuais de interação. |
| [Botões e Ações](./docs/buttons.pt-BR.md) | Controles de ação compartilhados, contratos de interação e avisos localizados. |
| [Cards e Componentes Interativos](./docs/interactive.pt-BR.md) | Cards de projetos, interações do catálogo e integração dos consumidores. |
| [Expansíveis e busca compartilhados](./docs/disclosure.pt-BR.md) | Linhas expansíveis reutilizáveis, controles de busca e estados contextuais de interação. |
| [Componentes editoriais](./docs/editorial.pt-BR.md) | Hierarquia editorial compartilhada, tipografia e composição da introdução de projetos. |

### Apresentação analítica

| Documento | Responsabilidade |
|---|---|
| [Componentes analíticos](./docs/analytical.pt-BR.md) | Primitivas compartilhadas de relatório para métricas, composições de evidências e tabelas editoriais. |
| [Sistema Cromático](./docs/colormaps.pt-BR.md) | Classificação semântica das cores, seleção de paletas e aplicações analíticas. |
| [Adaptador de apresentação Plotly](./docs/plotly.pt-BR.md) | Integração de gráficos, localização, adaptação de temas e validação. |

### Integração dos consumidores

| Documento | Responsabilidade |
|---|---|
| [Integração da Landing](./docs/landing.pt-BR.md) | Composição da página institucional, configuração e contratos compartilhados de interação. |
| [Contrato genérico do consumidor de relatório (schema v2)](./docs/report-content.pt-BR.md) | Conteúdo de relatório, metadados e recursos de evidência autorizados sob responsabilidade do projeto. |
| [Seções de relatório](./docs/report-sections.pt-BR.md) | Seções reutilizáveis de relatório, conclusões, referências e navegação de evidências. |

<p align="right"><sub><a href="#readme-top">↑ Voltar ao topo</a></sub></p>

---

<a id="directory-structure"></a>

## Estrutura de Diretórios

A árvore abaixo apresenta todos os caminhos rastreados; arquivos ignorados e builds locais não estão incluídos.

<details>
<summary><strong>Árvore do repositório</strong></summary>

```text
ep-brand-assets/
├── assets/
│   ├── animations/
│   │   ├── lottie-checkbox-v1-orange.json
│   │   ├── lottie_about_copper.json
│   │   ├── lottie_about_graphite.json
│   │   ├── lottie_about_white.json
│   │   ├── lottie_award_copper.json
│   │   ├── lottie_award_graphite.json
│   │   ├── lottie_award_white.json
│   │   ├── lottie_discord_copper.json
│   │   ├── lottie_discord_graphite.json
│   │   ├── lottie_discord_white.json
│   │   ├── lottie_github_copper.json
│   │   ├── lottie_github_graphite.json
│   │   ├── lottie_github_white.json
│   │   ├── lottie_gmail_copper.json
│   │   ├── lottie_gmail_graphite.json
│   │   ├── lottie_gmail_white.json
│   │   ├── lottie_home_copper.json
│   │   ├── lottie_home_graphite.json
│   │   ├── lottie_home_white.json
│   │   ├── lottie_initials.json
│   │   ├── lottie_knowledge_copper.json
│   │   ├── lottie_knowledge_graphite.json
│   │   ├── lottie_knowledge_white.json
│   │   ├── lottie_linkedin_copper.json
│   │   ├── lottie_linkedin_graphite.json
│   │   ├── lottie_linkedin_white.json
│   │   ├── lottie_projects_copper.json
│   │   ├── lottie_projects_graphite.json
│   │   ├── lottie_projects_white.json
│   │   ├── lottie_search_to_x_copper.json
│   │   ├── lottie_search_to_x_graphite.json
│   │   └── lottie_search_to_x_white.json
│   ├── badges/
│   │   ├── licenses/
│   │   │   ├── cc_by_4_0_data.svg
│   │   │   ├── cc_by_nc_4_0.svg
│   │   │   └── mit.svg
│   │   ├── status/
│   │   │   ├── partial_en.svg
│   │   │   ├── partial_pt_br.svg
│   │   │   ├── passed_en.svg
│   │   │   ├── passed_pt_br.svg
│   │   │   ├── pending_en.svg
│   │   │   └── pending_pt_br.svg
│   │   └── technologies/
│   │       ├── adobe_after_effects.svg
│   │       ├── adobe_photoshop.svg
│   │       ├── adobe_premiere_pro.svg
│   │       ├── altair.svg
│   │       ├── anaconda.svg
│   │       ├── apache_cassandra.svg
│   │       ├── apache_hadoop.svg
│   │       ├── apache_spark.svg
│   │       ├── beautifulsoup.svg
│   │       ├── bokeh.svg
│   │       ├── css.svg
│   │       ├── dlib.svg
│   │       ├── docker_compose.svg
│   │       ├── html5.svg
│   │       ├── ipykernel.svg
│   │       ├── ipython.svg
│   │       ├── ipywidgets.svg
│   │       ├── javascript.svg
│   │       ├── joblib.svg
│   │       ├── jupyterlab.svg
│   │       ├── keras.svg
│   │       ├── markdown.svg
│   │       ├── matplotlib.svg
│   │       ├── mongodb.svg
│   │       ├── nbformat.svg
│   │       ├── nltk.svg
│   │       ├── numpy.svg
│   │       ├── onnx_runtime.svg
│   │       ├── opencv.svg
│   │       ├── openpyxl.svg
│   │       ├── pandas.svg
│   │       ├── plotly.svg
│   │       ├── polars.svg
│   │       ├── postgresql.svg
│   │       ├── pyspark.svg
│   │       ├── python.svg
│   │       ├── pytorch.svg
│   │       ├── scikit_image.svg
│   │       ├── scikit_learn.svg
│   │       ├── scipy.svg
│   │       ├── seaborn.svg
│   │       ├── spacy.svg
│   │       ├── sqlite.svg
│   │       ├── statsmodels.svg
│   │       ├── surprise.svg
│   │       ├── tensorflow.svg
│   │       └── visual_studio_code.svg
│   ├── fonts/
│   │   ├── inter/
│   │   │   ├── Inter-Italic.ttf
│   │   │   └── Inter.ttf
│   │   └── manrope/
│   │       └── Manrope.ttf
│   ├── icons/
│   │   ├── technologies/
│   │   │   ├── originals/
│   │   │   │   ├── altair.svg
│   │   │   │   ├── apache_cassandra.jpg
│   │   │   │   ├── apache_hadoop.png
│   │   │   │   ├── apache_spark.svg
│   │   │   │   ├── badge_adobe_after_effects.png
│   │   │   │   ├── badge_adobe_photoshop.png
│   │   │   │   ├── badge_adobe_premiere_pro.png
│   │   │   │   ├── badge_anaconda.svg
│   │   │   │   ├── badge_beautifulsoup.jpg
│   │   │   │   ├── badge_css.png
│   │   │   │   ├── badge_joblib.png
│   │   │   │   ├── badge_openpyxl.png
│   │   │   │   ├── badge_pypi_generic.png
│   │   │   │   ├── badge_pytorch.png
│   │   │   │   ├── badge_scikit_learn.png
│   │   │   │   ├── badge_spacy.png
│   │   │   │   ├── badge_visual_studio_code.svg
│   │   │   │   ├── bokeh.svg
│   │   │   │   ├── dlib.svg
│   │   │   │   ├── docker_compose.svg
│   │   │   │   ├── html5.svg
│   │   │   │   ├── ipython.png
│   │   │   │   ├── javascript.svg
│   │   │   │   ├── jupyterlab.svg
│   │   │   │   ├── keras.svg
│   │   │   │   ├── markdown.svg
│   │   │   │   ├── matplotlib.svg
│   │   │   │   ├── mongodb.png
│   │   │   │   ├── numpy.png
│   │   │   │   ├── onnx_runtime.svg
│   │   │   │   ├── opencv.png
│   │   │   │   ├── pandas.svg
│   │   │   │   ├── plotly.png
│   │   │   │   ├── polars.svg
│   │   │   │   ├── postgresql.png
│   │   │   │   ├── python.png
│   │   │   │   ├── scikit_image.png
│   │   │   │   ├── scipy.svg
│   │   │   │   ├── seaborn.svg
│   │   │   │   ├── sqlite.svg
│   │   │   │   ├── statsmodels.svg
│   │   │   │   └── tensorflow.png
│   │   │   ├── altair.png
│   │   │   ├── apache_cassandra.png
│   │   │   ├── apache_hadoop.png
│   │   │   ├── apache_spark.png
│   │   │   ├── badge_adobe_after_effects.png
│   │   │   ├── badge_adobe_photoshop.png
│   │   │   ├── badge_adobe_premiere_pro.png
│   │   │   ├── badge_anaconda.png
│   │   │   ├── badge_beautifulsoup.png
│   │   │   ├── badge_css.png
│   │   │   ├── badge_joblib.png
│   │   │   ├── badge_openpyxl.png
│   │   │   ├── badge_pypi_generic.png
│   │   │   ├── badge_pytorch.png
│   │   │   ├── badge_scikit_learn.png
│   │   │   ├── badge_spacy.png
│   │   │   ├── badge_visual_studio_code.png
│   │   │   ├── bokeh.png
│   │   │   ├── dlib.png
│   │   │   ├── docker_compose.png
│   │   │   ├── html5.png
│   │   │   ├── ipython.png
│   │   │   ├── javascript.png
│   │   │   ├── jupyterlab.png
│   │   │   ├── keras.png
│   │   │   ├── markdown.png
│   │   │   ├── matplotlib.png
│   │   │   ├── mongodb.png
│   │   │   ├── numpy.png
│   │   │   ├── onnx_runtime.png
│   │   │   ├── opencv.png
│   │   │   ├── pandas.png
│   │   │   ├── plotly.png
│   │   │   ├── polars.png
│   │   │   ├── postgresql.png
│   │   │   ├── pyspark.png
│   │   │   ├── python.png
│   │   │   ├── scikit_image.png
│   │   │   ├── scipy.png
│   │   │   ├── seaborn.png
│   │   │   ├── sqlite.png
│   │   │   ├── statsmodels.png
│   │   │   └── tensorflow.png
│   │   ├── check_icon.svg
│   │   ├── copy_icon.svg
│   │   ├── data_source_icon.svg
│   │   ├── discord_icon.svg
│   │   ├── flag_br.svg
│   │   ├── flag_us.svg
│   │   ├── github_icon.svg
│   │   ├── gmail_icon.svg
│   │   ├── knowledge_base_icon.svg
│   │   ├── linkedin_icon.svg
│   │   └── reproducibility_icon.svg
│   ├── images/
│   │   ├── about-approach.jpg
│   │   ├── about-journey.jpg
│   │   ├── about-knowledge.png
│   │   ├── contact-base.webp
│   │   ├── contact-lit.webp
│   │   ├── cta-poster.jpg
│   │   └── portrait.png
│   ├── logos/
│   │   ├── academic/
│   │   │   ├── puc-crest-black.png
│   │   │   ├── puc-crest-white.png
│   │   │   └── ufv-crest.png
│   │   ├── favicon.png
│   │   ├── logo_avatar_chatbot.png
│   │   ├── logo_blog_lamp.png
│   │   ├── logo_initials.png
│   │   └── webclip.png
│   ├── vendor/
│   │   ├── lottie/
│   │   │   └── lottie.min.js
│   │   └── plotly/
│   │       ├── plotly.min.js
│   │       └── pt-BR.json
│   ├── videos/
│   │   └── cta-video.mp4
│   └── media-provenance.json
├── components/
│   ├── markdown/
│   │   ├── footer.en.md
│   │   └── footer.pt-BR.md
│   └── web/
│       ├── analytical.html
│       ├── animated_icons.html
│       ├── assets.html
│       ├── badges.html
│       ├── buttons.html
│       ├── disclosure.html
│       ├── editorial.html
│       ├── footer.html
│       ├── header.html
│       ├── hero_projects.html
│       ├── interactive.html
│       ├── localization.html
│       ├── motion.html
│       ├── navigation.html
│       ├── plotly.html
│       ├── report_sections.html
│       └── social.html
├── config/
│   ├── badges.json
│   ├── brand.json
│   ├── colormaps.json
│   ├── institutional.json
│   ├── navigation.json
│   ├── translations.json
│   └── ui.json
├── docs/
│   ├── analytical.md
│   ├── analytical.pt-BR.md
│   ├── animations.md
│   ├── animations.pt-BR.md
│   ├── badges.md
│   ├── badges.pt-BR.md
│   ├── builder.md
│   ├── builder.pt-BR.md
│   ├── buttons.md
│   ├── buttons.pt-BR.md
│   ├── catalog.md
│   ├── catalog.pt-BR.md
│   ├── colormaps-preview.svg
│   ├── colormaps.md
│   ├── colormaps.pt-BR.md
│   ├── disclosure.md
│   ├── disclosure.pt-BR.md
│   ├── editorial.md
│   ├── editorial.pt-BR.md
│   ├── interactive.md
│   ├── interactive.pt-BR.md
│   ├── landing.md
│   ├── landing.pt-BR.md
│   ├── layout.md
│   ├── layout.pt-BR.md
│   ├── motion.md
│   ├── motion.pt-BR.md
│   ├── navigation.md
│   ├── navigation.pt-BR.md
│   ├── plotly.md
│   ├── plotly.pt-BR.md
│   ├── presentation.md
│   ├── presentation.pt-BR.md
│   ├── report-content.md
│   ├── report-content.pt-BR.md
│   ├── report-sections.md
│   ├── report-sections.pt-BR.md
│   ├── shell.md
│   ├── shell.pt-BR.md
│   ├── style-guide.md
│   ├── style-guide.pt-BR.md
│   ├── validation.md
│   └── validation.pt-BR.md
├── schemas/
│   ├── chart.schema.json
│   ├── project-translations.schema.json
│   ├── project.schema.json
│   ├── registry.schema.json
│   └── site-plan.schema.json
├── scripts/
│   ├── animated-icons.js
│   ├── artifact-explorer.js
│   ├── assets.js
│   ├── buttons.js
│   ├── disclosure.js
│   ├── header.js
│   ├── i18n.js
│   ├── interactive.js
│   ├── landing.js
│   ├── navigation.js
│   ├── plotly.js
│   ├── scroll-trigger.js
│   └── theme.js
├── style_guide/
│   ├── samples/
│   │   ├── evidence-bar-dark.svg
│   │   ├── evidence-bar-light.svg
│   │   ├── evidence-line-dark.svg
│   │   ├── evidence-line-light.svg
│   │   ├── observations.csv
│   │   ├── palette-delphi-shared.svg
│   │   ├── palette-ep-lipari-adapted-dark.svg
│   │   ├── palette-ep-lipari-adapted-light.svg
│   │   ├── palette-ep-muted-pastel-dark.svg
│   │   ├── palette-ep-muted-pastel-light.svg
│   │   ├── palette-fes-shared.svg
│   │   ├── palette-lipari-shared.svg
│   │   ├── palette-nuuk-shared.svg
│   │   ├── palette-ston-shared.svg
│   │   ├── palette-vik-shared.svg
│   │   ├── palette-vikO-shared.svg
│   │   └── summary.json
│   ├── demo.js
│   ├── editorial.json
│   └── layout.css
├── styles/
│   ├── analytical.css
│   ├── animated-icons.css
│   ├── badges.css
│   ├── buttons.css
│   ├── disclosure.css
│   ├── editorial.css
│   ├── fields.css
│   ├── footer.css
│   ├── foundations.css
│   ├── header.css
│   ├── interactive.css
│   ├── landing.css
│   ├── layout.css
│   ├── links.css
│   ├── motion.css
│   ├── plotly.css
│   ├── report-sections.css
│   └── social.css
├── templates/
│   ├── base.html
│   ├── landing.html
│   ├── landing_content.html
│   ├── report.html
│   └── style_guide.html
├── tests/
│   ├── support.py
│   ├── test_analytical.py
│   ├── test_badges.py
│   ├── test_builder.py
│   ├── test_buttons.py
│   ├── test_catalog.py
│   ├── test_editorial.py
│   ├── test_interactive.py
│   ├── test_motion.py
│   ├── test_navigation.py
│   ├── test_plotly.py
│   ├── test_presentation.py
│   ├── test_report_content.py
│   ├── test_report_content_browser.py
│   ├── test_report_sections.py
│   ├── test_resources.py
│   ├── test_routing.py
│   ├── test_shell.py
│   └── test_validation.py
├── tools/
│   ├── artifact_preview.py
│   ├── badge_catalog.py
│   ├── builder.py
│   ├── catalog.py
│   ├── check_schemas.py
│   ├── institutional.py
│   ├── landing.py
│   ├── plotly_presentation.py
│   ├── presentation.py
│   ├── project_evidence.py
│   ├── render_badges.py
│   ├── report_content.py
│   ├── resources.py
│   ├── routing.py
│   ├── style_guide.py
│   └── validation.py
├── .gitignore
├── LICENSE.md
├── LICENSE.pt-BR.md
├── README.md
├── README.pt-BR.md
├── requirements-test.txt
└── requirements.txt
```

</details>

- `assets/` — Recursos de identidade visual e fontes.
- `components/` — Rodapés Markdown e macros Jinja canônicas.
- `config/` — Dados institucionais, catálogos e ordem de dependências.
- Registro e metadados individuais: consulte o [contrato do catálogo](./docs/catalog.pt-BR.md). As dependências Python de build estão fixadas em [`requirements.txt`](./requirements.txt); as dependências de testes de navegador estão fixadas separadamente em [`requirements-test.txt`](./requirements-test.txt); as dependências analíticas pertencem aos projetos.
- `docs/` — Contratos técnicos bilíngues e prévia das paletas analíticas.
- `scripts/` e `styles/` — Comportamento e apresentação compartilhados.
- `schemas/` — Contratos JSON para catálogos, metadados de projetos, traduções, gráficos e planos de site.
- `templates/` e `tools/` — Composição estática e infraestrutura de build.
- `style_guide/` — Conteúdo de demonstração e amostras.
- `tests/` — Testes de componentes com infraestrutura comum.

<p align="right"><sub><a href="#readme-top">↑ Voltar ao topo</a></sub></p>

---

<a id="usage-and-integration"></a>

## Uso e Integração

A configuração [brand.json](./config/brand.json) define `asset_root` como caminho relativo à versão do EP Brand consumida. O builder resolve os recursos a partir do mesmo checkout ou referência imutável que fornece os componentes, sem dependência de uma branch mutável.

Os templates de `components/web/` são macros Jinja com escape HTML. O módulo [`tools/presentation.py`](./tools/presentation.py) prepara o ambiente Jinja, as referências de mensagens e os recursos do head na ordem de `config/ui.json`. O [builder](./docs/builder.pt-BR.md) reutiliza esse contrato para páginas estáticas explicitamente declaradas, incluindo a Landing e o relatório Bike Sharing integrados. Os templates de rodapé Markdown seguem a convenção editorial compartilhada, independentemente da composição das páginas web. Não renomeie ativos compartilhados sem verificar os consumidores. Nenhuma geração local publica mudanças.

<p align="right"><sub><a href="#readme-top">↑ Voltar ao topo</a></sub></p>

---

<a id="testing-and-validation"></a>

## Testes e Validação

Use um ambiente isolado fora do repositório (referência de validação: Python 3.14.4). Instale as versões fixadas de build/testes; um navegador compatível com Chromium é uma dependência de sistema separada. A partir da raiz:

<details>
<summary><strong>Reproduzir a validação</strong></summary>

```bash
python3 -m venv "$HOME/Downloads/ep-brand-test-env"
"$HOME/Downloads/ep-brand-test-env/bin/python" -m pip install -r requirements-test.txt
"$HOME/Downloads/ep-brand-test-env/bin/python" -m pip check
"$HOME/Downloads/ep-brand-test-env/bin/python" -B tests/support.py
```

</details>

`UI_TEST_BROWSER` permite informar o executável do navegador. Registre sua versão efetiva para reprodutibilidade; o binário do navegador não é fixado pelo pip. A suíte completa confere as versões instaladas nos dois manifestos. A suíte utiliza o manifesto de dependências, os componentes canônicos e as fontes reais do repositório. Os testes de componentes não substituem o aceite visual e funcional integrado no GitHub Pages. A suíte exige o player Lottie real, fixado em `config/ui.json`, e testa os serviços globais. O transporte real do formulário, o deploy da revisão atual do site e o aceite público permanecem pendentes.

<p align="right"><sub><a href="#readme-top">↑ Voltar ao topo</a></sub></p>

---

<a id="related-repositories"></a>

## Repositórios Relacionados

| Repositório | Função |
|---|---|
| [Data Science Portfolio](https://github.com/eduardojr-pereira/data-science-portfolio) | Projetos aplicados, portfólio interativo e relatórios de projetos. |
| [Data Science Knowledge Base](https://github.com/eduardojr-pereira/data-science-knowledge-base) | Notebooks de estudo, guias e materiais técnicos de referência. |

<p align="right"><sub><a href="#readme-top">↑ Voltar ao topo</a></sub></p>

---

<a id="license"></a>

## Licença

Os termos a seguir aplicam-se somente aos materiais sobre os quais o autor detém os direitos necessários.

<table>
<tr><td align="center" valign="middle"><a href="./LICENSE.pt-BR.md#mit"><img src="./assets/badges/licenses/mit.svg" alt="MIT"></a></td><td valign="middle"><strong>Código-fonte</strong> | Scripts, componentes, renderizadores e testes autorais.</td></tr>
<tr><td align="center" valign="middle"><a href="./LICENSE.pt-BR.md#cc-by-nc-4-0"><img src="./assets/badges/licenses/cc_by_nc_4_0.svg" alt="CC BY-NC 4.0"></a></td><td valign="middle"><strong>Documentação</strong> | Conteúdo técnico e editorial autoral.</td></tr>
<tr><td align="center" valign="middle"><a href="./LICENSE.pt-BR.md#brand-identity">Todos os direitos reservados</a></td><td valign="middle"><strong>Identidade visual EP</strong> | Ativos autorais da identidade institucional; sem permissão automática de reutilização ou redistribuição.</td></tr>
<tr><td align="center" valign="middle">Termos de terceiros</td><td valign="middle"><strong>Ativos externos</strong> | As licenças e permissões originais permanecem aplicáveis.</td></tr>
</table>

<a id="scientific-colour-maps--licença-mit"></a>

Scientific Colour Maps 9.0.0 — Fabio Crameri: consulte os [termos MIT, créditos e proveniência](./LICENSE.pt-BR.md#scientific-colour-maps). Os [avisos de terceiros](./LICENSE.pt-BR.md#third-party-notices) reúnem as demais atribuições e exceções.

> [!WARNING]
> Ícones, marcas, animações, bibliotecas e mapas cromáticos de terceiros mantêm seus respectivos direitos e termos de licença. Revise a procedência, os direitos de redistribuição e os avisos aplicáveis antes da publicação.

<p align="right"><sub><a href="#readme-top">↑ Voltar ao topo</a></sub></p>

---

<a id="contact"></a>

<!-- EP-FOOTER:START -->
## Contato

<div align="center">

<a href="https://eduardojr-pereira.github.io/data-science-portfolio/"><img src="./assets/logos/logo_initials.png" alt="Logotipo EP" height="90"></a>

Vamos nos conectar e trocar ideias e oportunidades.

<a href="mailto:eduardojr.pereira@gmail.com"><img src="./assets/icons/gmail_icon.svg" alt="E-mail" height="27"></a>&nbsp;&nbsp;
<a href="https://www.linkedin.com/in/eduardo-jr-pereira/"><img src="./assets/icons/linkedin_icon.svg" alt="LinkedIn" height="27"></a>&nbsp;&nbsp;
<a href="https://github.com/eduardojr-pereira"><img src="./assets/icons/github_icon.svg" alt="GitHub" height="27"></a>&nbsp;&nbsp;
<a href="https://discord.com/users/533043855122235393"><img src="./assets/icons/discord_icon.svg" alt="Discord" height="27"></a>

</div>

<!-- EP-FOOTER:END -->
