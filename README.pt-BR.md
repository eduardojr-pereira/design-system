<a id="readme-top"></a>

<p align="right"><a href="./README.md">Read in English</a></p>

<div align="center">

# EP Brand Assets

*Identidade visual, componentes compartilhados e infraestrutura de apresentação para o ecossistema EP.*

</div>

<div align="center">

[Visão Geral](#overview) · [Identidade Visual](#visual-identity) · [Estrutura de Diretórios](#directory-structure) · [Uso e Integração](#usage-and-integration)  
[Testes e Validação](#testing-and-validation) · [Repositórios](#related-repositories) · [Licença](#license) · [Contato](#contact)

</div>

---

<a id="overview"></a>

## Visão Geral

EP Brand Assets é a fonte canônica da identidade visual e da infraestrutura compartilhada de apresentação do ecossistema EP. Centraliza tokens de design, tipografia, temas, mecanismos de interface bilíngue, ativos visuais, componentes e renderizadores para o portfólio interativo, os relatórios de projetos e os READMEs profissionais.

Os projetos consumidores mantêm seus próprios dados, análises e conteúdos específicos. Os componentes compartilhados são mantidos neste repositório, evitando duplicação entre repositórios.

A infraestrutura institucional inclui o serviço de contato, com implementação e implantação independentes da composição estática.

---

<a id="visual-identity"></a>

## Identidade Visual

A identidade institucional reúne o logotipo EP, grafite e cobre, tipografia Manrope e Inter, ícones e animações. O sistema cromático analítico é independente da marca.

<div align="center">

<img src="./assets/logos/logo_initials.png" width="64" alt="EP logo" />

</div>

Consulte os [tokens de identidade e tipografia](./styles/foundations.css).

<a id="ecosystem-documentation"></a>

<a id="shared-components"></a>

<details>
<summary><strong>Componentes e Infraestrutura</strong></summary>

| Componente | Fonte | Responsabilidade |
|---|---|---|
| [Layout](./docs/layout.pt-BR.md) | [`layout.css`](./styles/layout.css) | Grid e contêineres responsivos. |
| [Editorial](./docs/editorial.pt-BR.md) | [`editorial.html`](./components/web/editorial.html) · [`editorial.css`](./styles/editorial.css) | Tipografia, hierarquia e introdução de projetos. |
| [Navegação](./docs/navigation.pt-BR.md) | [`navigation.html`](./components/web/navigation.html) · [`links.css`](./styles/links.css) · [`navigation.js`](./scripts/navigation.js) | Links, menus e estados de navegação. |
| [Botões e Ações](./docs/buttons.pt-BR.md) | [`buttons.html`](./components/web/buttons.html) · [`buttons.css`](./styles/buttons.css) · [`buttons.js`](./scripts/buttons.js) | Controles de ação e avisos localizados. |
| [Cards e Interações](./docs/interactive.pt-BR.md) | [`interactive.html`](./components/web/interactive.html) · [`interactive.css`](./styles/interactive.css) · [`interactive.js`](./scripts/interactive.js) | Cards, filtros e interação do catálogo. |
| [Header e Footer](./docs/shell.pt-BR.md) | [`header.html`](./components/web/header.html) · [`footer.html`](./components/web/footer.html) · [`social.html`](./components/web/social.html) · [`header.css`](./styles/header.css) · [`footer.css`](./styles/footer.css) · [`social.css`](./styles/social.css) · [`header.js`](./scripts/header.js) · [`components/markdown/`](./components/markdown/) | Shell compartilhado, navegação social e rodapés Markdown. |
| [Movimento](./docs/motion.pt-BR.md) | [`motion.html`](./components/web/motion.html) · [`motion.css`](./styles/motion.css) · [`scroll_trigger.js`](./scripts/scroll_trigger.js) | Transições, animações de entrada e movimento reduzido. |
| [Expansão e Busca](./docs/disclosure.pt-BR.md) | [`disclosure.html`](./components/web/disclosure.html) · [`disclosure.css`](./styles/disclosure.css) · [`fields.css`](./styles/fields.css) · [`disclosure.js`](./scripts/disclosure.js) | Controles reutilizáveis de expansão e busca. |
| [Analítico](./docs/analytical.pt-BR.md) | [`analytical.html`](./components/web/analytical.html) · [`analytical.css`](./styles/analytical.css) | Métricas, composições de evidências e tabelas. |
| [Seções de Relatório](./docs/report_sections.pt-BR.md) | [`report_sections.html`](./components/web/report_sections.html) · [`report_sections.css`](./styles/report_sections.css) · [`artifact_explorer.js`](./scripts/artifact_explorer.js) · [`artifact_preview.py`](./tools/artifact_preview.py) | Conclusões, outputs e referências. |
| [Plotly](./docs/plotly.pt-BR.md) | [`plotly.html`](./components/web/plotly.html) · [`plotly.css`](./styles/plotly.css) · [`plotly.js`](./scripts/plotly.js) · [`plotly_presentation.py`](./tools/plotly_presentation.py) | Apresentação e localização de gráficos. |
| [Badges](./docs/badges.pt-BR.md) | [`badges.html`](./components/web/badges.html) · [`badges.css`](./styles/badges.css) · [`render_badges.py`](./tools/render_badges.py) · [`badges.json`](./config/badges.json) | Identificação de tecnologias, licenças e status. |
| [Ícones Animados](./docs/animations.pt-BR.md) | [`animated_icons.html`](./components/web/animated_icons.html) · [`animated_icons.css`](./styles/animated_icons.css) · [`animated_icons.js`](./scripts/animated_icons.js) · [`assets/animations/`](./assets/animations/) | Artes animadas e estados de interação. |
| [Apresentação](./docs/presentation.pt-BR.md) | [`presentation.py`](./tools/presentation.py) · [`ui.json`](./config/ui.json) · [`localization.html`](./components/web/localization.html) · [`assets.html`](./components/web/assets.html) · [`theme.js`](./scripts/theme.js) · [`i18n.js`](./scripts/i18n.js) · [`assets.js`](./scripts/assets.js) | Serviços compartilhados de tema, idioma e recursos. |
| [Sistema Cromático](./docs/colormaps.pt-BR.md) | [`colormaps.json`](./config/colormaps.json) | Paletas analíticas canônicas e classificação. |
| [Builder](./docs/builder.pt-BR.md) | [`builder.py`](./tools/builder.py) · [`resources.py`](./tools/resources.py) · [`routing.py`](./tools/routing.py) · [`base.html`](./templates/base.html) | Composição estática, recursos e rotas. |
| [Catálogo](./docs/catalog.pt-BR.md) | [`catalog.py`](./tools/catalog.py) · [`schemas/`](./schemas/) | Registro e metadados de projetos. |
| [Validação](./docs/validation.pt-BR.md) | [`validation.py`](./tools/validation.py) · [`check_schemas.py`](./tools/check_schemas.py) | Contratos de build e validação de schemas. |
| [Landing](./docs/landing.pt-BR.md) | [`landing.py`](./tools/landing.py) · [`landing.html`](./templates/landing.html) · [`landing_content.html`](./templates/landing_content.html) · [`landing.css`](./styles/landing.css) · [`landing.js`](./scripts/landing.js) | Composição da página institucional. |
| [Contact Service](./docs/contact.pt-BR.md) | [`contact.js`](./scripts/contact.js) · [`services/contact/`](./services/contact/) | Validação do formulário, prevenção de abuso e envio autenticado. |
| [Conteúdo de Relatório](./docs/report_content.pt-BR.md) | [`report_content.py`](./tools/report_content.py) · [`report.html`](./templates/report.html) · [`hero_projects.html`](./components/web/hero_projects.html) | Conteúdo dos projetos e evidências autorizadas. |

</details>

<details>
<summary><strong>Biblioteca de Animações</strong></summary>

A biblioteca contém 12 identidades e 32 arquivos JSON registrados em [config/ui.json](./config/ui.json). A tabela distingue aplicações e artes disponíveis na biblioteca.

| Animação | Aplicação |
|---|---|
| [Início](./assets/animations/lottie_home_graphite.json) | Navegação para Início |
| [Award](./assets/animations/lottie_award_graphite.json) | Projetos Selecionados |
| [Projetos](./assets/animations/lottie_projects_graphite.json) | Todos os Projetos |
| [Sobre](./assets/animations/lottie_about_graphite.json) | Sobre Mim |
| [Gmail](./assets/animations/lottie_gmail_graphite.json) | Contato e navegação social |
| [LinkedIn](./assets/animations/lottie_linkedin_graphite.json) | Navegação social |
| [GitHub](./assets/animations/lottie_github_graphite.json) | Navegação social |
| [Discord](./assets/animations/lottie_discord_graphite.json) | Navegação social |
| [Knowledge](./assets/animations/lottie_knowledge_graphite.json) | Arte da Knowledge Base na biblioteca |
| [Search-to-X](./assets/animations/lottie_search_to_x_graphite.json) | Controles de busca e expansão |
| [Checkbox](./assets/animations/lottie_checkbox_v1_orange.json) | Arte de controle Checkbox |
| [Initials](./assets/animations/lottie_initials.json) | Arte das iniciais institucionais |

**Variantes cromáticas:** dez identidades têm Grafite, Branco e Cobre; Checkbox e Initials possuem um arquivo cada. Os links das animações com variantes apontam para a versão grafite; todas as versões estão em [assets/animations/](./assets/animations/). Autoria e proveniência: [documentação técnica](./docs/animations.pt-BR.md).

</details>

<details>
<summary><strong>Biblioteca de Badges</strong></summary>

108 SVGs: 54 definições (44 tecnologias, 4 licenças e 6 status), cada uma com variante colorida e monocromática. Novos relatórios utilizam links textuais de Topics e tags informativas de Methods. Gerador: [`render_badges.py`](./tools/render_badges.py). [Documentação](./docs/badges.pt-BR.md).

</details>

<a id="themes-and-internationalization"></a>

<details>
<summary><strong>Temas e Internacionalização</strong></summary>

- **Temas:** claro e escuro, com tokens semânticos compartilhados em [Foundations](./styles/foundations.css).
- **Persistência:** o [controlador de tema](./scripts/theme.js) preserva uma preferência única.
- **Internacionalização:** inglês e português brasileiro, via [i18n](./scripts/i18n.js) e [chaves compartilhadas](./config/translations.json), com traduções locais validadas.
- **Localização:** textos, atributos acessíveis, SVG e mensagens dinâmicas; a tradução preserva o estado dos componentes.
- **Recursos:** o [carregador](./scripts/assets.js) resolve caminhos, variantes e animações da mesma versão.
- **Gráficos:** o [adaptador Plotly](./docs/plotly.pt-BR.md) integra tema e idioma sem alterar valores analíticos.
- **Contrato técnico:** [serviços de apresentação](./docs/presentation.pt-BR.md).

</details>

<a id="ep-analytical-colour-system"></a>

<details>
<summary><strong>Sistema Cromático</strong></summary>

Escolha a classe pela semântica dos dados, depois a representação e o contraste adequados.

| Nome | Classe | Paleta |
|---|---|---|
| EP Muted Pastel | Categórica<br><sub>Principal</sub> | Claro<br><img src="./assets/colormaps/palette_ep_muted_pastel_light.svg" width="200" alt="EP Muted Pastel (light)" /><br>Escuro<br><img src="./assets/colormaps/palette_ep_muted_pastel_dark.svg" width="200" alt="EP Muted Pastel (dark)" /> |
| EP LipariS Adapted | Categórica<br><sub>Secundária</sub> | Claro<br><img src="./assets/colormaps/palette_ep_lipari_adapted_light.svg" width="200" alt="EP LipariS Adapted (light)" /><br>Escuro<br><img src="./assets/colormaps/palette_ep_lipari_adapted_dark.svg" width="200" alt="EP LipariS Adapted (dark)" /> |
| Nuuk | Sequencial<br><sub>Principal</sub> | <img src="./assets/colormaps/palette_nuuk_shared.svg" width="200" alt="Nuuk (shared)" /> |
| Lipari | Sequencial<br><sub>Secundária</sub> | <img src="./assets/colormaps/palette_lipari_shared.svg" width="200" alt="Lipari (shared)" /> |
| Vik | Divergente<br><sub>Principal</sub> | <img src="./assets/colormaps/palette_vik_shared.svg" width="200" alt="Vik (shared)" /> |
| Delphi | Divergente<br><sub>Secundária</sub> | <img src="./assets/colormaps/palette_delphi_shared.svg" width="200" alt="Delphi (shared)" /> |
| Ston | Divergente<br><sub>Especializada</sub> | <img src="./assets/colormaps/palette_ston_shared.svg" width="200" alt="Ston (shared)" /> |
| Fes | Multissequencial<br><sub>Principal</sub> | <img src="./assets/colormaps/palette_fes_shared.svg" width="200" alt="Fes (shared)" /> |
| VikO | Cíclica<br><sub>Principal</sub> | <img src="./assets/colormaps/palette_viko_shared.svg" width="200" alt="VikO (shared)" /> |

**Fonte e uso:** as prévias das paletas representam [config/colormaps.json](./config/colormaps.json). As duas paletas categóricas adaptam-se ao tema; as sete escalas contínuas mantêm os valores originais. Utilize marcadores, estilos de linha, padrões ou rótulos como codificação complementar; contraste isolado não garante acessibilidade. As escalas contínuas são Scientific Colour Maps 9.0.0 de Fabio Crameri; EP LipariS Adapted é uma adaptação própria, não oficial. Consulte [metodologia](./docs/colormaps.pt-BR.md) · [MIT](./LICENSE.pt-BR.md#scientific-colour-maps).

</details>

> [!NOTE]
> A Landing e o relatório Bike Sharing utilizam a infraestrutura compartilhada. A integração local R06, incluindo os recursos otimizados e os downloads de CV habilitados, recebeu aceite técnico e visual em 03/12/2026. A CI posterior da EP também foi concluída com sucesso ([execução 47290629885](https://github.com/eduardojr-pereira/ep-brand-assets/actions/runs/47290629885)). O deploy e a validação pública da versão R06 permanecem pendentes; a revisão de direitos de terceiros é independente do aceite técnico.

<p align="right"><sub><a href="#readme-top">↑ Voltar ao topo</a></sub></p>

---

<a id="directory-structure"></a>

## Estrutura de Diretórios

A árvore abaixo apresenta o conteúdo previsto do repositório nesta revisão; arquivos ignorados e builds locais não estão incluídos.

<details>
<summary><strong>Árvore do repositório</strong></summary>

```text
ep-brand-assets/
├── .github/
│   └── workflows/
│       └── ci.yml
├── assets/
│   ├── animations/
│   │   ├── lottie_checkbox_v1_orange.json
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
│   │   │   ├── cc0_1_0_data.svg
│   │   │   ├── cc_by_4_0_data.svg
│   │   │   ├── cc_by_nc_4_0.svg
│   │   │   └── mit.svg
│   │   ├── monochrome/
│   │   │   ├── licenses/
│   │   │   │   ├── cc0_1_0_data.svg
│   │   │   │   ├── cc_by_4_0_data.svg
│   │   │   │   ├── cc_by_nc_4_0.svg
│   │   │   │   └── mit.svg
│   │   │   ├── status/
│   │   │   │   ├── partial_en.svg
│   │   │   │   ├── partial_pt_br.svg
│   │   │   │   ├── passed_en.svg
│   │   │   │   ├── passed_pt_br.svg
│   │   │   │   ├── pending_en.svg
│   │   │   │   └── pending_pt_br.svg
│   │   │   └── technologies/
│   │   │       ├── altair.svg
│   │   │       ├── anaconda.svg
│   │   │       ├── apache_cassandra.svg
│   │   │       ├── apache_hadoop.svg
│   │   │       ├── apache_spark.svg
│   │   │       ├── beautifulsoup.svg
│   │   │       ├── bokeh.svg
│   │   │       ├── css.svg
│   │   │       ├── dlib.svg
│   │   │       ├── docker_compose.svg
│   │   │       ├── github.svg
│   │   │       ├── html5.svg
│   │   │       ├── ipykernel.svg
│   │   │       ├── ipython.svg
│   │   │       ├── ipywidgets.svg
│   │   │       ├── javascript.svg
│   │   │       ├── joblib.svg
│   │   │       ├── jupyterlab.svg
│   │   │       ├── keras.svg
│   │   │       ├── markdown.svg
│   │   │       ├── matplotlib.svg
│   │   │       ├── mongodb.svg
│   │   │       ├── nbformat.svg
│   │   │       ├── nltk.svg
│   │   │       ├── numpy.svg
│   │   │       ├── onnx_runtime.svg
│   │   │       ├── opencv.svg
│   │   │       ├── openpyxl.svg
│   │   │       ├── pandas.svg
│   │   │       ├── plotly.svg
│   │   │       ├── polars.svg
│   │   │       ├── postgresql.svg
│   │   │       ├── pyspark.svg
│   │   │       ├── python.svg
│   │   │       ├── pytorch.svg
│   │   │       ├── scikit_image.svg
│   │   │       ├── scikit_learn.svg
│   │   │       ├── scipy.svg
│   │   │       ├── seaborn.svg
│   │   │       ├── spacy.svg
│   │   │       ├── sqlite.svg
│   │   │       ├── statsmodels.svg
│   │   │       ├── surprise.svg
│   │   │       └── tensorflow.svg
│   │   ├── status/
│   │   │   ├── partial_en.svg
│   │   │   ├── partial_pt_br.svg
│   │   │   ├── passed_en.svg
│   │   │   ├── passed_pt_br.svg
│   │   │   ├── pending_en.svg
│   │   │   └── pending_pt_br.svg
│   │   └── technologies/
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
│   │       ├── github.svg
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
│   │       └── tensorflow.svg
│   ├── colormaps/
│   │   ├── palette_delphi_shared.svg
│   │   ├── palette_ep_lipari_adapted_dark.svg
│   │   ├── palette_ep_lipari_adapted_light.svg
│   │   ├── palette_ep_muted_pastel_dark.svg
│   │   ├── palette_ep_muted_pastel_light.svg
│   │   ├── palette_fes_shared.svg
│   │   ├── palette_lipari_shared.svg
│   │   ├── palette_nuuk_shared.svg
│   │   ├── palette_ston_shared.svg
│   │   ├── palette_vik_shared.svg
│   │   └── palette_viko_shared.svg
│   ├── cv/
│   │   ├── eduardo_pereira_cv_en.pdf
│   │   └── eduardo_pereira_cv_pt_br.pdf
│   ├── fonts/
│   │   ├── inter/
│   │   │   ├── Inter-Italic.ttf
│   │   │   └── Inter.ttf
│   │   └── manrope/
│   │       └── Manrope.ttf
│   ├── github_profile/
│   │   ├── education/
│   │   │   ├── academic_puc.svg
│   │   │   └── academic_ufv.svg
│   │   ├── hero/
│   │   │   ├── email.svg
│   │   │   ├── intro.svg
│   │   │   ├── linkedin.svg
│   │   │   ├── orbital_en.svg
│   │   │   └── website.svg
│   │   ├── knowledge_base/
│   │   │   ├── badge_apache_spark.svg
│   │   │   ├── badge_git.svg
│   │   │   ├── badge_python.svg
│   │   │   ├── badge_scikit_learn.svg
│   │   │   ├── badge_sql.svg
│   │   │   ├── badge_tensorflow.svg
│   │   │   └── overview_kpis.svg
│   │   ├── mindset/
│   │   │   ├── badge_analytical_thinking.svg
│   │   │   ├── badge_communication.svg
│   │   │   ├── badge_problem_solving.svg
│   │   │   ├── signature_en_dark.svg
│   │   │   └── signature_en_light.svg
│   │   ├── motion/
│   │   │   ├── decision_flow_en_dark.svg
│   │   │   ├── decision_flow_en_light.svg
│   │   │   ├── divider_en_dark.svg
│   │   │   ├── divider_en_light.svg
│   │   │   └── divider_static.svg
│   │   ├── navigation/
│   │   │   ├── browse_independent_experiments_en.svg
│   │   │   ├── browse_learning_labs_en.svg
│   │   │   ├── projects_empty_status_en.svg
│   │   │   ├── study_area_00_en.svg
│   │   │   ├── study_area_01_desktop_en.svg
│   │   │   ├── study_area_01_en.svg
│   │   │   ├── study_area_02_desktop_en.svg
│   │   │   ├── study_area_02_en.svg
│   │   │   ├── study_area_03_en.svg
│   │   │   ├── study_area_04_en.svg
│   │   │   ├── study_area_05_desktop_en.svg
│   │   │   ├── study_area_05_en.svg
│   │   │   ├── study_area_06_desktop_en.svg
│   │   │   ├── study_area_06_en.svg
│   │   │   ├── study_area_07_en.svg
│   │   │   ├── study_area_08_en.svg
│   │   │   ├── study_area_09_desktop_en.svg
│   │   │   ├── study_area_09_en.svg
│   │   │   ├── study_area_10_desktop_en.svg
│   │   │   ├── study_area_10_en.svg
│   │   │   └── study_area_placeholder.svg
│   │   ├── portfolio/
│   │   │   ├── language_proficiency_en_dark.svg
│   │   │   ├── language_proficiency_en_light.svg
│   │   │   ├── projects_by_domain_en_dark.svg
│   │   │   └── projects_by_domain_en_light.svg
│   │   └── selected_projects/
│   │       └── bike_sharing_profile.svg
│   ├── icons/
│   │   ├── discord_icon.svg
│   │   ├── github_icon.svg
│   │   ├── gmail_icon.svg
│   │   └── linkedin_icon.svg
│   ├── images/
│   │   ├── about_approach.webp
│   │   ├── about_journey.webp
│   │   ├── about_knowledge.webp
│   │   ├── contact_base.webp
│   │   ├── contact_lit.webp
│   │   ├── cta_poster.webp
│   │   └── portrait.webp
│   ├── linkedin_profile/
│   │   ├── banner_linkedin_1584x396.png
│   │   ├── perfil_gray.png
│   │   ├── thumb_ds_portfolio.png
│   │   ├── thumb_github.png
│   │   └── thumb_knowledge_base.png
│   ├── logos/
│   │   ├── academic/
│   │   │   ├── puc_crest_black.png
│   │   │   ├── puc_crest_white.png
│   │   │   └── ufv_crest.png
│   │   ├── favicon.png
│   │   ├── logo_initials.png
│   │   └── webclip.png
│   ├── open_graph/
│   │   ├── og_bike_sharing.jpg
│   │   ├── og_default.jpg
│   │   └── og_landing.jpg
│   ├── vendor/
│   │   ├── lottie/
│   │   │   └── lottie.min.js
│   │   └── plotly/
│   │       ├── plotly.min.js
│   │       └── pt-BR.json
│   ├── videos/
│   │   └── cta_video.mp4
│   └── media_provenance.json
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
│   ├── colormaps_preview.svg
│   ├── colormaps.md
│   ├── colormaps.pt-BR.md
│   ├── contact.md
│   ├── contact.pt-BR.md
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
│   ├── report_content.md
│   ├── report_content.pt-BR.md
│   ├── report_sections.md
│   ├── report_sections.pt-BR.md
│   ├── shell.md
│   ├── shell.pt-BR.md
│   ├── validation.md
│   └── validation.pt-BR.md
├── schemas/
│   ├── chart.schema.json
│   ├── project_translations.schema.json
│   ├── project.schema.json
│   ├── registry.schema.json
│   └── site_plan.schema.json
├── scripts/
│   ├── animated_icons.js
│   ├── artifact_explorer.js
│   ├── assets.js
│   ├── buttons.js
│   ├── contact.js
│   ├── disclosure.js
│   ├── header.js
│   ├── i18n.js
│   ├── interactive.js
│   ├── landing.js
│   ├── navigation.js
│   ├── plotly.js
│   ├── scroll_trigger.js
│   └── theme.js
├── services/
│   └── contact/
│       ├── apps_script/
│       │   ├── appsscript.json
│       │   └── Code.gs
│       └── cloudflare/
│           ├── worker.js
│           └── wrangler.jsonc
├── styles/
│   ├── analytical.css
│   ├── animated_icons.css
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
│   ├── legal.css
│   ├── links.css
│   ├── motion.css
│   ├── plotly.css
│   ├── report_sections.css
│   └── social.css
├── templates/
│   ├── base.html
│   ├── landing.html
│   ├── landing_content.html
│   ├── legal.html
│   └── report.html
├── tests/
│   ├── support.py
│   ├── test_analytical.py
│   ├── test_badges.py
│   ├── test_builder.py
│   ├── test_buttons.py
│   ├── test_catalog.py
│   ├── test_contact_backend.cjs
│   ├── test_contact_layout.py
│   ├── test_contact_runtime.cjs
│   ├── test_cv.py
│   ├── test_editorial.py
│   ├── test_interactive.py
│   ├── test_legal.py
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
│   └── validation.py
├── .gitignore
├── LICENSE.md
├── LICENSE.pt-BR.md
├── README.md
├── README.pt-BR.md
├── requirements_test.txt
└── requirements.txt
```

</details>

- `assets/` — Recursos de identidade visual e fontes.
- `components/` — Rodapés Markdown e macros Jinja canônicas.
- `config/` — Dados institucionais, catálogos e ordem de dependências.
- Registro e metadados individuais: consulte o [contrato do catálogo](./docs/catalog.pt-BR.md). As dependências Python de build estão fixadas em [`requirements.txt`](./requirements.txt); as dependências de testes de navegador estão fixadas separadamente em [`requirements_test.txt`](./requirements_test.txt); as dependências analíticas pertencem aos projetos.
- `docs/` — Contratos técnicos bilíngues e prévia das paletas analíticas.
- `scripts/` e `styles/` — Comportamento e apresentação compartilhados.
- `schemas/` — Contratos JSON para catálogos, metadados de projetos, traduções, gráficos e planos de site.
- `templates/` e `tools/` — Composição estática e infraestrutura de build.
- `services/` — Implementações de serviços externos e contratos de implantação.
- `tests/` — Testes de componentes com infraestrutura comum.

<p align="right"><sub><a href="#readme-top">↑ Voltar ao topo</a></sub></p>

---

<a id="usage-and-integration"></a>

## Uso e Integração

- **GitHub Profile:** o [repositório do perfil](https://github.com/eduardojr-pereira/eduardojr-pereira) contém somente seu README. As 50 composições SVG ativas são mantidas em [assets/github_profile/](./assets/github_profile/), incluindo seis variantes desktop de navegação e um placeholder transparente. Os badges específicos do Profile são preservados na composição aprovada, sujeitos aos avisos aplicáveis. As URLs das imagens são fixadas em um commit imutável da EP.
- **Perfil LinkedIn:** [assets/linkedin_profile/](./assets/linkedin_profile/) contém o banner de perfil (`banner_linkedin_1584x396.png`), a foto de perfil (`perfil_gray.png`) e as miniaturas dos destaques (`thumb_ds_portfolio.png`, `thumb_github.png`, `thumb_knowledge_base.png`). Esses arquivos estão em uso no LinkedIn, consumidor externo. A ausência de referências no builder web não indica obsolescência. Preservar seus caminhos e bytes originais em auditorias, otimizações e backups, salvo atualização específica dos assets do LinkedIn expressamente aprovada.
- **Open Graph:** [assets/open_graph/](./assets/open_graph/) centraliza as artes próprias da EP para compartilhamento social, produzidas com assistência do ChatGPT. O padrão obrigatório é JPEG otimizado de 1200 × 630 px (1,91:1), preferencialmente abaixo de 300 KB, com nome `og_<identificador>.jpg`. O `config/brand.json` existente associa os caminhos dos projetos às respectivas capas; projetos sem capa específica utilizam a imagem institucional. Os títulos e descrições dos projetos vêm de `project.json`. Builds completos validam dimensões, hashes de proveniência e URLs absolutas de compartilhamento. Os metadados de compartilhamento são renderizados em inglês. A proveniência é registrada em [media_provenance.json](./assets/media_provenance.json).
- **Manutenção dos assets do Profile:** preservar links independentes, variantes claro/escuro aprovadas, animações, layout responsivo e textos alternativos. As composições acadêmicas incorporam os brasões PNG canônicos para permanecerem autossuficientes. Os brasões originais e seus registros de proveniência permanecem inalterados.
- **Recuperação do Profile:** verificar URLs e o commit fixado antes de alterar referências. Em caso de falha persistente de renderização, a baseline autossuficiente aprovada pode ser recuperada do commit `ac4cb816ef7b1b440f1c8a7777f4da7a75788dfb` do repositório do perfil. Não é mantido um README reserva paralelo.
- **Versionamento:** utilize checkout ou referência Git imutável para builds, snapshots e assets do Profile. Referências documentais a recursos compartilhados continuamente atualizados podem acompanhar a `main`. [brand.json](./config/brand.json) define `asset_root` relativo à versão consumida.
- **Componentes:** as macros Jinja de [components/web/](./components/web/) utilizam escape HTML; os [rodapés Markdown](./components/markdown/) são independentes da composição web.
- **Apresentação:** [`presentation.py`](./tools/presentation.py) prepara o ambiente Jinja, mensagens e recursos na ordem de [config/ui.json](./config/ui.json).
- **Build e distribuição:** o [builder canônico](./docs/builder.pt-BR.md) compõe as páginas declaradas e resolve recursos da mesma versão, incluindo Landing e Bike Sharing.
- **Integração de projetos:** respeite o [contrato de catálogo](./docs/catalog.pt-BR.md) e mantenha dados, análises e conteúdo específico no consumidor.
- **Serviço de contato:** a [documentação do serviço de contato](./docs/contact.pt-BR.md) descreve a arquitetura serverless, os controles de segurança, a configuração, a implantação e a manutenção. A implantação dos serviços externos é independente do builder.
- **Integração contínua:** [ci.yml](./.github/workflows/ci.yml) executa a suíte canônica em acionamento manual, push e pull request para `main`, com revisão imutável do Portfolio; não realiza deploy.
- **Publicação:** verifique consumidores antes de renomear recursos; geração local não publica mudanças.

<p align="right"><sub><a href="#readme-top">↑ Voltar ao topo</a></sub></p>

---

<a id="testing-and-validation"></a>

## Testes e Validação

Execute os procedimentos a partir da raiz do EP Brand Assets. A validação de referência utilizou Python 3.14.4 e um navegador compatível com Chromium, instalado separadamente.

**1. Prepare um ambiente isolado**

Crie um ambiente virtual fora do repositório e ative-o.

```bash
python3 -m venv "$HOME/Downloads/ep-brand-test-env"
source "$HOME/Downloads/ep-brand-test-env/bin/activate"
```

**2. Instale as dependências fixadas**

O manifesto de testes inclui o de build; verifique as dependências instaladas.

```bash
python -m pip install -r requirements_test.txt
python -m pip check
```

**3. Execute os testes automatizados**

A suíte completa utiliza as fontes reais, componentes canônicos, runtime Lottie fixado e serviços de apresentação.

```bash
python -B tests/support.py
```

Os testes simulados de runtime/backend do contato são executados quando o Node.js já está disponível; caso contrário, o executor informa explicitamente a omissão. Para incluir o layout integrado do Contact, informe `--contact-site CAMINHO_DO_SITE_GERADO` após um build completo isolado (consulte o [guia do serviço de contato](./docs/contact.pt-BR.md)). O gate integrado exige também as dependências de validação do projeto de referência, schemas formais, evidências científicas regeneradas e verificações do site real no navegador. Consulte o [contrato de validação](./docs/validation.pt-BR.md#integrated-validation-and-release-gates).

**4. Verifique os contratos estruturais**

Execute o teste direcionado de validação; a suíte completa também verifica esses contratos.

```bash
python -B tests/test_validation.py
```

**5. Valide a integração visual**

Gere o Portfolio em uma saída isolada, sem alterar os repositórios ou publicar. Ajuste `PORTFOLIO_ROOT` para o checkout local.

```bash
export PORTFOLIO_ROOT="../data-science-portfolio"
WORK=$(mktemp -d "$HOME/Downloads/ep-portfolio-XXXXXX") &&
python -B tools/builder.py --source "$PORTFOLIO_ROOT" \
  --output "$WORK/site" --complete-site
```

**Observações:** `UI_TEST_BROWSER` permite selecionar o executável; registre a versão real do navegador, não fixada pelo pip. A suíte confere as versões dos dois manifestos. Os testes não substituem o aceite visual e funcional no GitHub Pages. Os testes de layout e simulações de runtime/backend do contato estão documentados no [guia do serviço de contato](./docs/contact.pt-BR.md). A validação real do backend revisado, a implantação e o aceite público permanecem pendentes.

<p align="right"><sub><a href="#readme-top">↑ Voltar ao topo</a></sub></p>

---

<a id="related-repositories"></a>

## Repositórios Relacionados

| Repositório | Função |
|---|---|
| [Data Science Portfolio](https://github.com/eduardojr-pereira/data-science-portfolio) | Projetos aplicados, portfólio interativo e relatórios de projetos. |
| [Data Science Knowledge Base](https://github.com/eduardojr-pereira/data-science-knowledge-base) | Notebooks de estudo, guias e materiais técnicos de referência. |
| [GitHub Profile](https://github.com/eduardojr-pereira/eduardojr-pereira) | Apresentação profissional com assets canônicos EP. |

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
