<a id="readme-top"></a>

<p align="center"><a href="./README.md">Read in English</a></p>

<div align="center">

# Design System

*Identidade visual, componentes compartilhados e infraestrutura de apresentação para o ecossistema EP.*

</div>

<div align="center">

[Visão Geral](#overview) · [Identidade Visual](#visual-identity) · [Documentação Técnica](#technical-documentation) · [Estrutura de Diretórios](#directory-structure) · [Uso e Integração](#usage-and-integration)  
[Testes e Validação](#testing-and-validation) · [Repositórios](#related-repositories) · [Licença](#license)

</div>

---

<a id="overview"></a>

### Visão Geral

Design System é a fonte canônica da identidade visual e da infraestrutura compartilhada de apresentação do ecossistema EP. Centraliza tokens de design, tipografia, temas, mecanismos de interface bilíngue, ativos visuais, componentes e renderizadores para o portfólio interativo, os relatórios de projetos e os READMEs profissionais.

Os projetos consumidores mantêm seus próprios dados, análises e conteúdos específicos. Os componentes compartilhados são mantidos neste repositório, evitando duplicação entre repositórios.

A infraestrutura institucional inclui um serviço de contato, desabilitado na configuração institucional e implantado independentemente da composição estática.

---

<a id="visual-identity"></a>

### Identidade Visual

A identidade institucional reúne o logotipo EP, grafite e cobre, tipografia Manrope e Inter, ícones e animações. O sistema cromático analítico é independente da marca.

<div align="center">

<img src="./assets/logos/logo_initials.png" width="64" alt="EP logo" />

</div>

Consulte os [tokens de identidade e tipografia](./styles/foundations.css).

- [Biblioteca de Animações](./docs/animations.md#portugues)
- [Biblioteca de Badges](./docs/badges.md#portugues)

---

<a id="ecosystem-documentation"></a>

<a id="shared-components"></a>

<a id="technical-documentation"></a>

### Documentação Técnica

Os documentos descrevem a arquitetura, as responsabilidades e os contratos vigentes. Consulte o [diretório de documentação](./docs/) e as categorias a seguir.

<details>
<summary><strong>Arquitetura e Build</strong></summary>

| Componente | Fonte | Responsabilidade |
|---|---|---|
| [Builder](./docs/builder.md#portugues) | [`builder.py`](./tools/builder.py) · [`resources.py`](./tools/resources.py) · [`routing.py`](./tools/routing.py) · [`base.html`](./templates/base.html) | Composição estática, recursos e rotas. |
| [Catálogo](./docs/catalog.md#portugues) | [`catalog.py`](./tools/catalog.py) · [`schemas/`](./schemas/) | Registro e metadados de projetos. |
| [Validação](./docs/validation.md#portugues) | [`validation.py`](./tools/validation.py) · [`check_schemas.py`](./tools/check_schemas.py) | Contratos de build e validação de schemas. |

</details>

<details>
<summary><strong>Componentes Compartilhados</strong></summary>

| Componente | Fonte | Responsabilidade |
|---|---|---|
| [Layout](./docs/layout.md#portugues) | [`layout.css`](./styles/layout.css) | Grid e contêineres responsivos. |
| [Editorial](./docs/editorial.md#portugues) | [`editorial.html`](./components/web/editorial.html) · [`editorial.css`](./styles/editorial.css) | Tipografia, hierarquia e introdução de projetos. |
| [Botões e Ações](./docs/buttons.md#portugues) | [`buttons.html`](./components/web/buttons.html) · [`buttons.css`](./styles/buttons.css) · [`buttons.js`](./scripts/buttons.js) | Controles de ação e avisos localizados. |
| [Cards e Interações](./docs/interactive.md#portugues) | [`interactive.html`](./components/web/interactive.html) · [`interactive.css`](./styles/interactive.css) · [`interactive.js`](./scripts/interactive.js) | Cards, filtros e interação do catálogo. |
| [Expansão e Busca](./docs/disclosure.md#portugues) | [`disclosure.html`](./components/web/disclosure.html) · [`disclosure.css`](./styles/disclosure.css) · [`links.css`](./styles/links.css) · [`disclosure.js`](./scripts/disclosure.js) | Controles reutilizáveis de expansão e busca. |
| [Navegação](./docs/navigation.md#portugues) | [`navigation.html`](./components/web/navigation.html) · [`links.css`](./styles/links.css) · [`navigation.js`](./scripts/navigation.js) | Links, menus e estados de navegação. |
| [Header e Footer](./docs/shell.md#portugues) | [`header.html`](./components/web/header.html) · [`footer.html`](./components/web/footer.html) · [`header.css`](./styles/header.css) · [`footer.css`](./styles/footer.css) · [`navigation.js`](./scripts/navigation.js) | Shell compartilhado, navegação social. |

</details>

<details>
<summary><strong>Apresentação e Motion</strong></summary>

| Componente | Fonte | Responsabilidade |
|---|---|---|
| [Apresentação](./docs/presentation.md#portugues) | [`presentation.py`](./tools/presentation.py) · [`ui.json`](./config/ui.json) · [`localization.html`](./components/web/localization.html) · [`theme.js`](./scripts/theme.js) · [`i18n.js`](./scripts/i18n.js) · [`assets.js`](./scripts/assets.js) | Serviços compartilhados de tema, idioma e recursos. |
| [Movimento](./docs/motion.md#portugues) | [`motion.html`](./components/web/motion.html) · [`motion.css`](./styles/motion.css) · [`scroll_trigger.js`](./scripts/scroll_trigger.js) | Transições, animações de entrada e movimento reduzido. |

<a id="themes-and-internationalization"></a>

- **Temas:** claro e escuro, com tokens semânticos compartilhados em [Foundations](./styles/foundations.css).
- **Persistência:** o [controlador de tema](./scripts/theme.js) preserva uma preferência única.
- **Internacionalização:** inglês e português brasileiro, via [i18n](./scripts/i18n.js) e [chaves compartilhadas](./config/translations.json), com traduções locais validadas.
- **Localização:** textos, atributos acessíveis, SVG e mensagens dinâmicas; a tradução preserva o estado dos componentes.
- **Recursos:** o [carregador](./scripts/assets.js) resolve caminhos, variantes e animações da mesma versão.
- **Gráficos:** o [adaptador Plotly](./docs/plotly.md#portugues) integra tema e idioma sem alterar valores analíticos.
- **Contrato técnico:** [serviços de apresentação](./docs/presentation.md#portugues).

</details>

<details>
<summary><strong>Relatórios Analíticos</strong></summary>

| Componente | Fonte | Responsabilidade |
|---|---|---|
| [Analítico](./docs/analytical.md#portugues) | [`analytical.html`](./components/web/analytical.html) · [`analytical.css`](./styles/analytical.css) | Métricas, composições de evidências e tabelas. |
| [Plotly](./docs/plotly.md#portugues) | [`plotly.html`](./components/web/plotly.html) · [`plotly.css`](./styles/plotly.css) · [`plotly.js`](./scripts/plotly.js) | Apresentação e localização de gráficos. |
| [Conteúdo de Relatório](./docs/report_content.md#portugues) | [`report_content.py`](./tools/report_content.py) · [`report.html`](./templates/report.html) · [`hero_projects.html`](./components/web/hero_projects.html) | Conteúdo dos projetos e evidências autorizadas. |
| [Seções de Relatório](./docs/report_sections.md#portugues) | [`report_sections.html`](./components/web/report_sections.html) · [`report_sections.css`](./styles/report_sections.css) | Conclusões, outputs e referências. |

</details>

<details>
<summary><strong>Serviços Institucionais</strong></summary>

| Componente | Fonte | Responsabilidade |
|---|---|---|
| [Landing](./docs/landing.md#portugues) | [`landing.py`](./tools/landing.py) · [`landing.html`](./templates/landing.html) · [`landing_content.html`](./templates/landing_content.html) · [`landing.css`](./styles/landing.css) · [`landing.js`](./scripts/landing.js) | Composição da página institucional. |
| [Contact Service](./docs/contact.md#portugues) | [`contact.js`](./scripts/contact.js) · [`services/contact/`](./services/contact/) | Validação do formulário, prevenção de abuso e envio autenticado. |

</details>

---

<a id="directory-structure"></a>

### Estrutura de Diretórios

A árvore apresenta os arquivos do repositório; arquivos ignorados e builds locais não estão incluídos.

<details>
<summary><strong>Árvore do repositório</strong></summary>

```text
design-system/
├── .gitignore
├── CONTRIBUTING.md
├── LICENSE.md
├── LICENSE.pt-BR.md
├── README.md
├── README.pt-BR.md
├── SECURITY.md
├── requirements.txt
├── .github/
│   ├── dependabot.yml
│   ├── validation/
│   │   └── requirements.txt
│   └── workflows/
│       └── ci.yml
├── assets/
│   ├── media_provenance.json
│   ├── animations/
│   │   ├── lottie_about_graphite.json
│   │   ├── lottie_award_graphite.json
│   │   ├── lottie_checkbox_v1_orange.json
│   │   ├── lottie_discord_graphite.json
│   │   ├── lottie_github_graphite.json
│   │   ├── lottie_gmail_graphite.json
│   │   ├── lottie_hamburger_universal.json
│   │   ├── lottie_home_graphite.json
│   │   ├── lottie_initials.json
│   │   ├── lottie_knowledge_graphite.json
│   │   ├── lottie_linkedin_graphite.json
│   │   ├── lottie_projects_graphite.json
│   │   └── lottie_search_to_x_graphite.json
│   ├── badges/
│   │   ├── contributions/
│   │   │   ├── issues_open.svg
│   │   │   └── prs_welcome.svg
│   │   ├── licenses/
│   │   │   ├── cc_by_4_0_data.svg
│   │   │   ├── cc_by_nc_4_0.svg
│   │   │   ├── cc_by_sa_4_0_data.svg
│   │   │   └── mit.svg
│   │   └── security/
│   │       ├── codeql_enabled.svg
│   │       ├── dependabot_enabled.svg
│   │       └── private_reporting_enabled.svg
│   ├── cv/
│   │   ├── eduardo_pereira_cv_en.pdf
│   │   └── eduardo_pereira_cv_pt_br.pdf
│   ├── fonts/
│   │   ├── inter/
│   │   │   ├── Inter-Italic.ttf
│   │   │   └── Inter.ttf
│   │   └── manrope/
│   │       └── Manrope.ttf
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
│   └── videos/
│       └── cta_video.mp4
├── components/
│   └── web/
│       ├── analytical.html
│       ├── animated_icons.html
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
│       └── report_sections.html
├── config/
│   ├── badges.json
│   ├── brand.json
│   ├── institutional.json
│   ├── navigation.json
│   ├── translations.json
│   └── ui.json
├── docs/
│   ├── analytical.md
│   ├── animations.md
│   ├── badges.md
│   ├── builder.md
│   ├── builder.pt-BR.md
│   ├── buttons.md
│   ├── catalog.md
│   ├── contact.md
│   ├── disclosure.md
│   ├── editorial.md
│   ├── interactive.md
│   ├── landing.md
│   ├── layout.md
│   ├── motion.md
│   ├── navigation.md
│   ├── plotly.md
│   ├── presentation.md
│   ├── report_content.md
│   ├── report_sections.md
│   ├── shell.md
│   └── validation.md
├── schemas/
│   ├── project.schema.json
│   ├── project_translations.schema.json
│   ├── registry.schema.json
│   └── site_plan.schema.json
├── scripts/
│   ├── animated_icons.js
│   ├── assets.js
│   ├── buttons.js
│   ├── contact.js
│   ├── disclosure.js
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
│       │   ├── Code.gs
│       │   └── appsscript.json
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
│   └── report_sections.css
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
└── tools/
    ├── badge_catalog.py
    ├── builder.py
    ├── catalog.py
    ├── check_schemas.py
    ├── institutional.py
    ├── landing.py
    ├── presentation.py
    ├── project_evidence.py
    ├── report_content.py
    ├── resources.py
    ├── routing.py
    └── validation.py
```

</details>

- `assets/` — Recursos de identidade visual e fontes.
- `components/` — Macros Jinja canônicas.
- `config/` — Dados institucionais, catálogos e ordem de dependências.
- Registro e metadados individuais: consulte o [contrato do catálogo](./docs/catalog.md#portugues). As dependências Python de build estão fixadas em [`requirements.txt`](./requirements.txt); as dependências de validação institucional estão declaradas em [`.github/validation/requirements.txt`](./.github/validation/requirements.txt); as dependências analíticas pertencem aos projetos.
- `docs/` — Contratos técnicos bilíngues e prévia das paletas analíticas.
- `scripts/` e `styles/` — Comportamento e apresentação compartilhados.
- `schemas/` — Contratos JSON para catálogos, metadados de projetos, traduções, gráficos e planos de site.
- `templates/` e `tools/` — Composição estática e infraestrutura de build.
- `services/` — Implementações de serviços externos e contratos de implantação.
- `tests/` — Testes de componentes com infraestrutura comum.

---

<a id="usage-and-integration"></a>

### Uso e Integração

O consumidor mantém dados, análises e conteúdo específico de cada projeto. Consulte o [contrato do builder](./docs/builder.md#immutable-consumption-pt-br), o [catálogo de projetos](./docs/catalog.md#portugues), os [serviços de apresentação](./docs/presentation.md#portugues), os [recursos de perfil e compartilhamento](./docs/presentation.md#profile-and-sharing-assets-pt-br) e a [integração do serviço de contato](./docs/contact.md#portugues). A configuração e os gates de validação e liberação estão no [guia de validação](./docs/validation.md#integrated-validation-and-release-gates-pt-br). Verifique os consumidores antes de renomear recursos; a geração local não publica alterações.

---

<a id="testing-and-validation"></a>

### Testes e Validação

O [guia de validação](./docs/validation.md#integrated-validation-and-release-gates-pt-br) descreve a preparação do ambiente isolado, os testes locais e o gate integrado. A CI valida contratos e evidências salvas (sem ajuste de modelos ou execução de notebooks); não publica alterações. Testes técnicos não substituem o aceite visual e funcional da publicação.

---

<a id="related-repositories"></a>

### Repositórios Relacionados

| Repositório | Função |
|---|---|
| [Data Science Portfolio](https://github.com/eduardojr-pereira/data-science-portfolio) | Projetos aplicados, portfólio interativo e relatórios de projetos. |
| [Data Science Knowledge Base](https://github.com/eduardojr-pereira/data-science-knowledge-base) | Notebooks de estudo, guias e materiais técnicos de referência. |

---

<a id="license"></a>

### Licença

Os termos a seguir aplicam-se somente aos materiais sobre os quais o autor detém os direitos necessários.

<table>
<tr><td align="center" valign="middle"><a href="./LICENSE.md#mit-pt-br"><img src="./assets/badges/licenses/mit.svg" alt="MIT"></a></td><td valign="middle"><strong>Código-fonte</strong> | Scripts, componentes, renderizadores e testes autorais.</td></tr>
<tr><td align="center" valign="middle"><a href="./LICENSE.md#cc-by-nc-4-0-pt-br"><img src="./assets/badges/licenses/cc_by_nc_4_0.svg" alt="CC BY-NC 4.0"></a></td><td valign="middle"><strong>Documentação</strong> | Conteúdo técnico e editorial autoral.</td></tr>
<tr><td align="center" valign="middle"><a href="./LICENSE.md#brand-identity-pt-br">Todos os direitos reservados</a></td><td valign="middle"><strong>Identidade visual EP</strong> | Ativos autorais da identidade institucional; sem permissão automática de reutilização ou redistribuição.</td></tr>
<tr><td align="center" valign="middle">Termos de terceiros</td><td valign="middle"><strong>Ativos externos</strong> | As licenças e permissões originais permanecem aplicáveis.</td></tr>
</table>

<a id="scientific-colour-maps--licença-mit"></a>

Scientific Colour Maps 9.0.0 — Fabio Crameri: consulte os [termos MIT, créditos e proveniência](./LICENSE.md#scientific-colour-maps-pt-br). Os [avisos de terceiros](./LICENSE.md#third-party-notices-pt-br) reúnem as demais atribuições e exceções.

> [!WARNING]
> Ícones, marcas, animações, bibliotecas e mapas cromáticos de terceiros mantêm seus respectivos direitos e termos de licença. Revise a procedência, os direitos de redistribuição e os avisos aplicáveis antes da publicação.
