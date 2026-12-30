<a id="readme-top"></a>

<a id="english"></a>

<div align="center">

# Animation authorship and provenance

<p align="center"><a href="../README.md#technical-documentation">← Technical Documentation</a> | <a href="#portugues">Ler em português</a></p>

*Authorship, source verification, licensing and runtime recolouring of shared animation artwork.*

</div>

---

<a id="overview"></a>

<a id="source-evidence"></a>

### Source evidence

EP animation integration and adaptations: Eduardo Junior Pereira. The reported source of third-party animations is LottieFiles; Award and Search-to-X retain the verified useAnimations MIT source. Other individual source pages have not been verified. The canonical runtime registry is [config/ui.json](../config/ui.json); it declares 13 identities and 13 JSON files. Nine identities declare graphite/white/copper runtime variants; Checkbox and Initials can use explicit colour tokens. Search-to-X uses CSS currentColor without remounting. Hamburger retains a fixed three-colour palette (#C5BEB5, #C98D62, #ED8C7E) in both themes.

<details>
<summary><strong>Animation authorship and source evidence</strong></summary>

| Identity and application | Authorship evidence and scope |
| --- | --- |
| **[Checkbox](../assets/animations/lottie_checkbox_v1_orange.json)** (`checkbox`) — Checkbox control artwork | LottieFiles — reported source; EP adaptation/integration. Individual source page and license not verified. |
| **[Initials](../assets/animations/lottie_initials.json)** (`initials`) — Institutional initials artwork | LottieFiles — reported source; EP adaptation/integration. Individual source page and license not verified. |
| **[Home](../assets/animations/lottie_home_graphite.json)** (`home`) — Home navigation | LottieFiles — reported source; EP adaptation/integration. Individual source page and license not verified. |
| **[Award](../assets/animations/lottie_award_graphite.json)** (`award`) — Selected Projects | [useAnimations](https://github.com/useAnimations/react-useanimations/blob/f7af6f53f6f1a97486ad95756b281a34e9f7c670/icons/award.json) — MIT; EP colour adaptation. The retained graphite file and former colour variants differ from upstream only in static RGB values; original motion credited to useAnimations. |
| **[Projects](../assets/animations/lottie_projects_graphite.json)** (`projects`) — All Projects | LottieFiles — reported source; EP adaptation/integration. Individual source page and license not verified. |
| **[About](../assets/animations/lottie_about_graphite.json)** (`about`) — About Me | LottieFiles — reported source; EP adaptation/integration. Individual source page and license not verified. |
| **[Gmail](../assets/animations/lottie_gmail_graphite.json)** (`gmail`) — Contact and social navigation | LottieFiles — reported source; EP adaptation/integration. Individual license not verified; trademark rights separate. |
| **[GitHub](../assets/animations/lottie_github_graphite.json)** (`github`) — Social navigation | LottieFiles — reported source; EP adaptation/integration. Individual license not verified; trademark rights separate. |
| **[LinkedIn](../assets/animations/lottie_linkedin_graphite.json)** (`linkedin`) — Social navigation | LottieFiles — reported source; EP adaptation/integration. Individual license not verified; trademark rights separate. |
| **[Discord](../assets/animations/lottie_discord_graphite.json)** (`discord`) — Social navigation | LottieFiles — reported source; EP adaptation/integration. Individual license not verified; trademark rights separate. |
| **[Knowledge](../assets/animations/lottie_knowledge_graphite.json)** (`knowledge`) — Existing Knowledge Base artwork reused for the Methodology navigation link | LottieFiles — reported source; EP adaptation/integration. Individual source page and license not verified. |
| **[Search-to-X](../assets/animations/lottie_search_to_x_graphite.json)** (`search_to_x`) — Search and disclosure controls | [useAnimations](https://github.com/useAnimations/react-useanimations/blob/f7af6f53f6f1a97486ad95756b281a34e9f7c670/icons/searchToX.json) — MIT; EP colour adaptation. The retained graphite file and former colour variants differ from upstream only in static RGB values; original motion credited to useAnimations. |
| **[Hamburger](../assets/animations/lottie_hamburger_universal.json)** (`hamburger`) — Header menu | Ilya Gusinski (Ilya G.) — EP colour adaptation. See the [specific notice and original terms](../LICENSE.md#third-party-notices). |

</details>

---

<a id="licensing"></a>

### Licensing and integration

Lottie-web is an MIT-licensed runtime, not a license for the animation artwork. Do not infer artwork rights from an exporter or player. The two useAnimations assets preserve the upstream notice in [global third-party notices](../LICENSE.md#third-party-notices). The registry and consuming components define the JSON assets, timing, scale, geometry and colour.

Animated icons and interactive state integration use [animated_icons.html](../components/web/animated_icons.html), [shell.css](../styles/shell.css) and [animated_icons.js](../scripts/animated_icons.js). The [presentation contract](presentation.md#english) documents shared loading.

---

<a id="readme-top-pt-br"></a>

<a id="portugues"></a>

<div align="center">

# Autoria e proveniência das animações

<p align="center"><a href="../README.pt-BR.md#technical-documentation">← Documentação Técnica</a> | <a href="#english">Read in English</a></p>

*Autoria, verificação de fontes, licenciamento e recoloração em runtime das artes de animação compartilhadas.*

</div>

---

<a id="overview-pt-br"></a>

<a id="source-evidence-pt-br"></a>

### Evidências das fontes

Integração e adaptações de animação EP: Eduardo Junior Pereira. A origem informada das animações de terceiros é LottieFiles; Award e Search-to-X conservam a fonte MIT comprovada de useAnimations. As demais páginas individuais de origem não foram verificadas. O registro canônico de execução é [config/ui.json](../config/ui.json); ele declara 13 identidades e 13 arquivos JSON. Nove identidades declaram variantes grafite/branco/cobre em runtime; Checkbox e Initials podem usar tokens explícitos de cor. Search-to-X usa currentColor do CSS sem remontagem. Hamburger mantém uma paleta fixa de três cores (#C5BEB5, #C98D62, #ED8C7E) nos dois temas.

<details>
<summary><strong>Autoria das animações e evidências das fontes</strong></summary>

| Identidade e aplicação | Evidência de autoria e escopo |
| --- | --- |
| **[Checkbox](../assets/animations/lottie_checkbox_v1_orange.json)** (`checkbox`) — Arte de controle Checkbox | LottieFiles — origem informada; adaptação/integração EP. Página e licença individuais não verificadas. |
| **[Initials](../assets/animations/lottie_initials.json)** (`initials`) — Arte das iniciais institucionais | LottieFiles — origem informada; adaptação/integração EP. Página e licença individuais não verificadas. |
| **[Início](../assets/animations/lottie_home_graphite.json)** (`home`) — Navegação para Início | LottieFiles — origem informada; adaptação/integração EP. Página e licença individuais não verificadas. |
| **[Award](../assets/animations/lottie_award_graphite.json)** (`award`) — Projetos Selecionados | [useAnimations](https://github.com/useAnimations/react-useanimations/blob/f7af6f53f6f1a97486ad95756b281a34e9f7c670/icons/award.json) — MIT; adaptação cromática EP. O arquivo grafite preservado e as antigas variantes diferem da fonte original apenas nos valores RGB estáticos; a animação original é creditada a useAnimations. |
| **[Projetos](../assets/animations/lottie_projects_graphite.json)** (`projects`) — Todos os Projetos | LottieFiles — origem informada; adaptação/integração EP. Página e licença individuais não verificadas. |
| **[Sobre](../assets/animations/lottie_about_graphite.json)** (`about`) — Sobre Mim | LottieFiles — origem informada; adaptação/integração EP. Página e licença individuais não verificadas. |
| **[Gmail](../assets/animations/lottie_gmail_graphite.json)** (`gmail`) — Contato e navegação social | LottieFiles — origem informada; adaptação/integração EP. Licença individual não verificada; direitos de marca separados. |
| **[GitHub](../assets/animations/lottie_github_graphite.json)** (`github`) — Navegação social | LottieFiles — origem informada; adaptação/integração EP. Licença individual não verificada; direitos de marca separados. |
| **[LinkedIn](../assets/animations/lottie_linkedin_graphite.json)** (`linkedin`) — Navegação social | LottieFiles — origem informada; adaptação/integração EP. Licença individual não verificada; direitos de marca separados. |
| **[Discord](../assets/animations/lottie_discord_graphite.json)** (`discord`) — Navegação social | LottieFiles — origem informada; adaptação/integração EP. Licença individual não verificada; direitos de marca separados. |
| **[Knowledge](../assets/animations/lottie_knowledge_graphite.json)** (`knowledge`) — Arte existente da Knowledge Base reutilizada no link de navegação de Metodologia | LottieFiles — origem informada; adaptação/integração EP. Página e licença individuais não verificadas. |
| **[Search-to-X](../assets/animations/lottie_search_to_x_graphite.json)** (`search_to_x`) — Controles de busca e expansão | [useAnimations](https://github.com/useAnimations/react-useanimations/blob/f7af6f53f6f1a97486ad95756b281a34e9f7c670/icons/searchToX.json) — MIT; adaptação cromática EP. O arquivo grafite preservado e as antigas variantes diferem da fonte original apenas nos valores RGB estáticos; a animação original é creditada a useAnimations. |
| **[Hamburger](../assets/animations/lottie_hamburger_universal.json)** (`hamburger`) — Menu do cabeçalho | Ilya Gusinski (Ilya G.) — adaptação cromática EP. Consulte o [aviso específico e os termos originais](../LICENSE.md#third-party-notices-pt-br). |

</details>

---

<a id="licensing-pt-br"></a>

### Licenciamento e integração

Lottie-web é um runtime sob licença MIT, não uma licença para as artes das animações. Não deduza os direitos sobre a arte a partir do exportador ou do player. Os dois recursos de useAnimations preservam o aviso da fonte original nos [avisos globais de terceiros](../LICENSE.md#third-party-notices-pt-br). O registro e os componentes consumidores definem os recursos JSON, temporização, escala, geometria e cor.

A integração dos ícones animados e dos estados interativos utiliza [animated_icons.html](../components/web/animated_icons.html), [shell.css](../styles/shell.css) e [animated_icons.js](../scripts/animated_icons.js). O [contrato de apresentação](presentation.md#portugues) documenta o carregamento compartilhado.
