<a id="readme-top"></a>

<a id="english"></a>

<div align="center">

# Themes, internationalization and shared assets

<p align="center"><a href="../README.md#technical-documentation">← Technical Documentation</a> | <a href="#portugues">Ler em português</a></p>

*Canonical theme, locale and shared resource services.*

</div>

<div align="center">

[Ownership and loading contract](#ownership-and-loading-contract) · [Translation references](#translation-references) · [Shared assets and Lottie](#shared-assets-and-lottie) · [Profile and sharing assets](#profile-and-sharing-assets) · [Validation](#validation)

</div>

---

<a id="ownership-and-loading-contract"></a>

### Ownership and loading contract

<details>
<summary><strong>Component ownership and responsibilities</strong></summary>

| Owner | Responsibility |
|---|---|
| `styles/foundations.css` | Semantic palette and typography, no preference state. |
| `scripts/theme.js` | One theme preference, early application, persistence, event. |
| `scripts/i18n.js` | One locale preference, message lookup, plural/number formatting, text and attribute bindings, event. |
| `config/translations.json` | Shared EN/PT-BR messages. |
| `components/web/localization.html` | Declarative Jinja binding primitives, no local dictionaries. |
| `scripts/assets.js` | Canonical URL resolution, source/player cache, Lottie lifecycle. |
| `tools/presentation.py` | Validated message references, page configuration and head resource tags for the builder/tests. |
| `config/ui.json` | Dependency order and pinned animation runtime/asset registry. |

</details>

`head_resources(resource_base, local)` emits configuration and synchronous theme/i18n/motion scripts before the styles, then the deferred component scripts.

The resource base must refer to a single version of the canonical library (e.g. `./` or `../`). It is supplied by the [builder](builder.md#english); do not hardcode a mutable `main` URL. `brand.json` owns the relative `asset_root`. The helper does not build a page or copy assets. `static_message` validates argument-free message references in both languages; `inert_json` safely serializes script data for the page configuration and chart specifications. Publication remains a separate consumer responsibility. The institutional landing and legal pages omit report-section CSS; legal pages and a landing without chart frames also omit the Plotly adapter. The full site still distributes these shared resources for reports.

The locale precedence is an explicit stored choice (`ui.locale`), first supported browser locale (en or pt mapped to en/PT-BR), then English. The theme precedence is an explicit stored choice (`ui.theme`), then system preference. On unavailable storage both controllers remain usable in memory. The browser's initial language is set before the body; a non-English initial page conceals the untranslated fallback until synchronous translation at DOMContentLoaded, without an arbitrary timeout. Without JavaScript the English HTML and its default theme remain visible. Theme and language storage are shared by pages on the same origin. Other origins do not share storage. `UI.theme.set('light'|'dark')` and `UI.i18n.set('en'|'pt-BR')` are the only setters; `current()` reads each state. `UI.i18n.isReady()` indicates that the initial DOM bindings have committed (including the English fallback on startup failure); late consumers may initialize immediately, otherwise they subscribe to the committed language event.

The events `ui:themechange` and `ui:languagechange` are emitted after application, and components do not dispatch them themselves.

`tools/validation.py` reads build-time JSON configuration and declares the supported locale identifiers (see the [shared validation guide](validation.md#english)). Message-key ownership, argument parity, inert serialization and Jinja bindings remain presentation responsibilities.

---

<a id="translation-references"></a>

### Translation references

`validate_dictionary(source, prefix)` checks one locale-first dictionary without merging it; `dictionaries()` validates both sources before composing a fresh page dictionary. Generated bilingual strings use `register_message()` to check both locale destinations and message arguments before inserting either value. Bulk project dictionary merges retain their separate collision checks.

`environment(local)` validates keys, locale parity and message arguments, then exposes `message(key)` to Jinja. Shared keys use `shared.*`; local keys use `content.*` and cannot override shared strings. Supply local translations in the same locale-first JSON structure as `config/translations.json`. The builder supplies page-specific dictionaries at generation and calls `validate_bindings(html, local)` before writing each rendered document. Static binding keys must exist and require no runtime arguments.

The runtime resolves all bindings against the candidate locale before committing any text, preference or event; invalid changes leave the previous state intact. Catalogue search metadata uses the same bilingual dictionary at render time. Literal strings passed to macros are invariant data (e.g. Python, a project name unchanged across locales); use `message(key)` for any translated content. Example:

```jinja
{% import 'components/web/navigation.html' as n %}
{{ n.diagonal(message('shared.project.view'), project.href) }}
```

A macro writes the English fallback and `data-i18n-text`, `data-i18n-aria-label`, `data-i18n-placeholder`, `data-i18n-alt` or `data-i18n-title` using the common binding helper. Bind text only on leaf nodes, not wrappers containing icons or controls. No translated HTML strings or `innerHTML` are used. Runtime `UI.i18n.bind(node,target,key,args)` updates dynamic bindings; `bindFrom` transfers an existing message binding or invariant literal; `clear` removes it. Catalog counts use one complete plural message with numeric arguments; zero is plural. Send state binds the corresponding message, not a second dictionary. Changes keep current filter identifiers, query, slide, playback intent, and submission state. Marquee clones are decorative copies without translation bindings. Native Plotly `%{...}` tokens are preserved by the message formatter; [the optional chart adapter](plotly.md#english) consumes the same dictionary. Published project reports use the current chart contract. Chart integration is validated per consumer; public delivery and actual contact transport remain separate.

---

<a id="shared-assets-and-lottie"></a>

### Shared assets and Lottie

`UI.assets.url(relativePath)` resolves canonical assets from the configured base, rejecting traversal and absolute paths. A consumer must supply project-specific figure URLs, not add them to the brand registry.

The loader consumes one registry in `config/ui.json`, downloads each JSON once per page, clones source data before any recolor, and lazily loads one local, pinned runtime. `UI.assets.mount(host,{id,variant:'theme',colorToken,onReady})` mounts an animation; the caller owns interaction and frame semantics. `get(host)` returns the ready player, `isPending(host)` identifies an in-flight mount until readiness or failure, and `unmount(host)` disposes it. Animated links do not remount while a load is pending; after a genuine failure they may retry on a new interaction. Playback and page-visibility resets remain the responsibility of the animated-link consumer.

Theme changes remount themed or recolored assets, stale asynchronous loads cannot replace a newer mount, and disconnected hosts are disposed. Themed Lotties reuse one graphite JSON; the loader applies white or copper to graphite shapes while preserving other colours. Explicit colorToken retains its existing behaviour. Checkbox frame semantics remain in Navigation (selected hold 44–85, select 0–44, deselect 85–119). Static fallback is preserved if the player or data is unavailable.

The SVG player explicitly sets `rendererSettings.runExpressions=false` for every mount. This is defense in depth, not a guarantee of safety for arbitrary animation data. Do not load untrusted animation JSON.

Runtime: Lottie-web 5.12.2, upstream `airbnb/lottie-web` commit `846dbf2a5c40df245db4307490cecae02b9dcca4`; the pinned `build/player/lottie.min.js` is stored verbatim in `assets/vendor/lottie/`. The original player and license Git blob hashes are recorded as upstream provenance in the manifest; the MIT notice must accompany the runtime. Individual animation authorship and source evidence are documented in [animations.md](animations.md#english); the player license is not the animation license. The [global third-party notices](../LICENSE.md#third-party-notices) accompany distributed resources. The canonical contract tests verify the pinned player and consolidated MIT notice against upstream provenance. No runtime CDN fetch or additional copy per component. The structural builder copies the declared canonical runtime resources and the consolidated bilingual `LICENSE.md` from the same version. Real consumer publication must preserve that immutable-version contract. Other original visual assets and licenses are unchanged.

Static images retain a fixed source and localized alternative text. Use intrinsically theme-aware SVGs when needed. The `badges(items)` macro accepts resolved pairs from the canonical catalog. Reports render graphical license badges. Technology labels are text in reports and non-editorial cards; editorial Landing cards omit graphical badges while retaining searchable technology labels. Verify consumer composition separately from public delivery. `UI.assets.json(path)` exposes the same cached JSON source loader for canonical asset files, including the optional Plotly locale; consumers must not mutate cached source objects. Failed runtime/source requests are evicted; a subsequent mount or relevant theme refresh can retry. Static fallbacks remain accessible and failures are reported to the browser console.

---

<a id="profile-and-sharing-assets"></a>

### Profile and sharing assets

- **LinkedIn Profile:** [assets/linkedin_profile/](../assets/linkedin_profile/) contains the profile banner (`banner_linkedin_1584x396.png`), profile photo (`perfil_gray.png`) and featured-item thumbnails (`thumb_ds_portfolio.png`, `thumb_github.png`, `thumb_knowledge_base.png`). These files serve LinkedIn, an external consumer independent of the builder.
- **Open Graph:** [assets/open_graph/](../assets/open_graph/) centralizes original EP social-sharing artwork with provenance documented in the manifest. The mandatory image format is optimized JPEG at 1200 × 630 px (1.91:1), preferably below 300 KB, named `og_<identifier>.jpg`. The existing `config/brand.json` associates project registry paths with their covers; unassigned projects use the institutional fallback. Project titles and descriptions come from `project.json`. Complete-site builds validate dimensions, provenance hashes and absolute sharing URLs. Sharing metadata is rendered in English. Provenance is recorded in [media_provenance.json](../assets/media_provenance.json).

---

<a id="validation"></a>

### Validation

Run `python -B tests/support.py` in an isolated environment installed from `.github/validation/requirements.txt`, with a Chromium-compatible browser, canonical fonts and the pinned runtime. The full runner validates both dependency manifests before regression. Tests use the same manifest/head helper and an intercepted same-origin fixture serving actual local files; no external network is needed after installation. The checkbox test requires the real player, not a mock; tests validate translation parity, first-render guard, language changes, dynamic states, reload persistence, theme preference and fallback. Header/Footer optical scales are covered by the local shell suite; see [Header and Footer](shell.md#english). Verify integrated consumer pages, including Plotly content, and public delivery separately. Contact transport is disabled in the current site configuration; provider validation is required before enabling it.

For Header and Footer composition and configuration, see [Header and Footer](shell.md#english).

---

<a id="readme-top-pt-br"></a>

<a id="portugues"></a>

<div align="center">

# Temas, internacionalização e recursos compartilhados

<p align="center"><a href="../README.pt-BR.md#technical-documentation">← Documentação Técnica</a> | <a href="#english">Read in English</a></p>

*Serviços canônicos de tema, idioma e recursos compartilhados.*

</div>

<div align="center">

[Responsabilidades e contrato de carregamento](#ownership-and-loading-contract-pt-br) · [Referências de tradução](#translation-references-pt-br) · [Recursos compartilhados e Lottie](#shared-assets-and-lottie-pt-br) · [Recursos de perfil e compartilhamento](#profile-and-sharing-assets-pt-br) · [Validação](#validation-pt-br)

</div>

---

<a id="ownership-and-loading-contract-pt-br"></a>

### Responsabilidades e contrato de carregamento

<details>
<summary><strong>Responsabilidades dos componentes</strong></summary>

| Responsável | Responsabilidade |
|---|---|
| `styles/foundations.css` | Paleta semântica e tipografia, sem estado de preferências. |
| `scripts/theme.js` | Uma preferência de tema, aplicação antecipada, persistência, evento. |
| `scripts/i18n.js` | Uma preferência de idioma, consulta de mensagens, formatação de plurais/números, vinculações de texto e atributos, evento. |
| `config/translations.json` | Mensagens EN/PT-BR compartilhadas. |
| `components/web/localization.html` | Primitivas declarativas de vinculação Jinja, sem dicionários locais. |
| `scripts/assets.js` | Resolução canônica de URLs, cache de origem/player, ciclo de vida do Lottie. |
| `tools/presentation.py` | Referências de mensagens validadas, configuração de página e tags de recursos do head para builder/testes. |
| `config/ui.json` | Ordem de dependências e registro de recursos/runtime de animação fixado. |

</details>

`head_resources(resource_base, local)` emite configuração e scripts síncronos de tema/i18n/movimento antes dos estilos, depois os scripts deferidos dos componentes.

A base de recursos deve referir-se a uma única versão da biblioteca canônica (por exemplo, `./` ou `../`). É fornecida pelo [builder](builder.md#portugues); não codifique uma URL mutável de `main`. `brand.json` é responsável pelo `asset_root` relativo. O auxiliar não constrói página nem copia recursos. `static_message` valida referências de mensagens sem argumentos em ambos os idiomas; `inert_json` serializa com segurança dados de script para configuração da página e especificações de gráficos. A publicação permanece uma responsabilidade separada do consumidor. A Landing institucional e as páginas legais não carregam o CSS de seções de relatório; páginas legais e Landing sem quadros de gráficos também omitem o adaptador Plotly. O site completo continua distribuindo esses recursos compartilhados para os relatórios.

A precedência de idioma é uma escolha explícita armazenada (`ui.locale`), primeiro idioma suportado do navegador (en ou pt mapeado para en/PT-BR), depois inglês. A precedência de tema é uma escolha explícita armazenada (`ui.theme`), depois a preferência do sistema. Com armazenamento indisponível, ambos os controladores permanecem utilizáveis em memória. O idioma inicial do navegador é definido antes do body; uma página inicialmente em idioma diferente do inglês oculta a alternativa não traduzida até a tradução síncrona em DOMContentLoaded, sem timeout arbitrário. Sem JavaScript, o HTML em inglês e seu tema padrão permanecem visíveis. O armazenamento de tema e idioma é compartilhado por páginas da mesma origem. Outras origens não compartilham armazenamento. `UI.theme.set('light'|'dark')` e `UI.i18n.set('en'|'pt-BR')` são os únicos setters; `current()` lê cada estado. `UI.i18n.isReady()` indica que as vinculações iniciais do DOM foram aplicadas (incluindo a alternativa em inglês em caso de falha inicial); consumidores tardios podem inicializar imediatamente, caso contrário escutam o evento de idioma confirmado.

Os eventos `ui:themechange` e `ui:languagechange` são emitidos após aplicação, e os componentes não os emitem por conta própria.

`tools/validation.py` lê a configuração JSON durante o build e declara os identificadores de idioma aceitos (consulte o [guia de validação compartilhada](validation.md#portugues)). Responsabilidade pelas chaves de mensagens, paridade de argumentos, serialização inerte e vinculações Jinja permanecem com presentation.

---

<a id="translation-references-pt-br"></a>

### Referências de tradução

`validate_dictionary(source, prefix)` valida um dicionário organizado por idioma sem combiná-lo; `dictionaries()` valida ambas as fontes antes de compor um novo dicionário de página. Textos bilíngues gerados usam `register_message()` para verificar os dois destinos e os argumentos das mensagens antes de inserir qualquer valor. A combinação em lote dos dicionários de projetos mantém suas verificações próprias de colisão.

`environment(local)` valida chaves, paridade de idiomas e argumentos de mensagens, depois disponibiliza `message(key)` ao Jinja. Chaves compartilhadas usam `shared.*`; chaves locais usam `content.*` e não podem sobrescrever textos compartilhados. Forneça traduções locais na mesma estrutura JSON organizada primeiro por idioma de `config/translations.json`. O builder fornece dicionários específicos da página na geração e chama `validate_bindings(html, local)` antes de gravar cada documento renderizado. Chaves de vinculação estáticas devem existir e não exigir argumentos de runtime.

O runtime resolve todas as vinculações no idioma candidato antes de confirmar qualquer texto, preferência ou evento; mudanças inválidas deixam o estado anterior intacto. Metadados de busca do catálogo usam o mesmo dicionário bilíngue no momento da renderização. Textos literais fornecidos às macros são dados invariantes (por exemplo, Python, nome de projeto inalterado entre idiomas); use `message(key)` para qualquer conteúdo traduzido. Exemplo:

```jinja
{% import 'components/web/navigation.html' as n %}
{{ n.diagonal(message('shared.project.view'), project.href) }}
```

Uma macro grava a alternativa em inglês e `data-i18n-text`, `data-i18n-aria-label`, `data-i18n-placeholder`, `data-i18n-alt` ou `data-i18n-title` usando o auxiliar comum de vinculação. Vincule texto somente em nós folha, não em wrappers contendo ícones ou controles. Não são utilizados textos HTML traduzidos nem `innerHTML`. `UI.i18n.bind(node,target,key,args)` em runtime atualiza vinculações dinâmicas; `bindFrom` transfere uma vinculação existente de mensagem ou literal invariante; `clear` a remove. Contagens do catálogo usam uma mensagem plural completa com argumentos numéricos; zero é plural. Estado de envio vincula a mensagem correspondente, não um segundo dicionário. Mudanças mantêm identificadores atuais de filtros, consulta, slide, intenção de reprodução e estado de envio. Clones da marquee são cópias decorativas sem vinculações de tradução. Tokens nativos de Plotly `%{...}` são preservados pelo formatador de mensagens; [o adaptador opcional de gráficos](plotly.md#portugues) consome o mesmo dicionário. Os relatórios de projetos publicados utilizam o contrato atual de gráficos. A integração é validada por consumidor; disponibilização pública e transporte real de contato permanecem separados.

---

<a id="shared-assets-and-lottie-pt-br"></a>

### Recursos compartilhados e Lottie

`UI.assets.url(relativePath)` resolve recursos canônicos a partir da base configurada, rejeitando travessia de caminhos e caminhos absolutos. Um consumidor deve fornecer URLs de figuras específicas do projeto, não adicioná-las ao registro da marca.

O carregador consome um único registro em `config/ui.json`, baixa cada JSON uma vez por página, clona dados de origem antes de qualquer recoloração e carrega sob demanda um único runtime local fixado. `UI.assets.mount(host,{id,variant:'theme',colorToken,onReady})` monta uma animação; o chamador é responsável pela interação e semântica dos frames. `get(host)` retorna o player pronto, `isPending(host)` identifica uma montagem em andamento até ficar pronta ou falhar, e `unmount(host)` o descarta. Links animados não remontam durante carregamento pendente; após uma falha real podem tentar novamente em nova interação. A reprodução e a restauração do estado em mudanças de visibilidade da página continuam sob responsabilidade do consumidor de links animados.

Mudanças de tema remontam recursos temáticos ou recoloridos, carregamentos assíncronos obsoletos não podem substituir montagem mais recente, e hosts desconectados são descartados. Os Lotties temáticos reutilizam um JSON grafite; o carregador aplica branco ou cobre às formas grafite preservando as demais cores. O colorToken explícito mantém seu comportamento. A semântica dos frames do checkbox permanece em Navigation (selecionado 44–85, seleção 0–44, desseleção 85–119). A alternativa estática é preservada se o player ou dados estiverem indisponíveis.

O player SVG define explicitamente `rendererSettings.runExpressions=false` para cada montagem. Trata-se de defesa em profundidade, não garantia de segurança para dados de animação arbitrários. Não carregue JSON de animação não confiável.

Runtime: Lottie-web 5.12.2, commit upstream `airbnb/lottie-web` `846dbf2a5c40df245db4307490cecae02b9dcca4`; o `build/player/lottie.min.js` fixado é armazenado literalmente em `assets/vendor/lottie/`. Os hashes de blobs Git originais do player e licença são registrados como proveniência upstream no manifesto; o aviso MIT deve acompanhar o runtime. Autoria individual de animações e evidências de origem são documentadas em [guia de animações](animations.md#portugues); a licença do player não é a licença da animação. Os [avisos globais de terceiros](../LICENSE.md#third-party-notices-pt-br) acompanham os recursos distribuídos. Os testes de contrato canônicos verificam o player fixado e o aviso MIT consolidado em relação à proveniência upstream. Sem consulta a CDN em runtime ou cópia adicional por componente. O builder estrutural copia os recursos canônicos de runtime declarados e o arquivo bilíngue consolidado `LICENSE.md` da mesma versão. A publicação real do consumidor deve preservar esse contrato de versão imutável. Outros recursos visuais e licenças originais permanecem inalterados.

As imagens estáticas mantêm sua origem e o texto alternativo localizado. Use SVG intrinsecamente adaptável ao tema quando necessário. A macro `badges(items)` aceita pares resolvidos do catálogo canônico. Relatórios exibem badges gráficos de licença. Tecnologias aparecem como texto nos relatórios e nos cards não editoriais; os cards editoriais da Landing omitem as imagens, preservando os rótulos pesquisáveis das tecnologias. Verifique a composição dos consumidores separadamente da disponibilização pública. `UI.assets.json(path)` disponibiliza o mesmo carregador de origem JSON com cache para arquivos canônicos de recursos, incluindo o idioma opcional de Plotly; consumidores não devem modificar objetos de origem em cache. Requisições de runtime/origem com falha são removidas do cache; uma montagem posterior ou atualização pertinente de tema pode tentar novamente. Alternativas estáticas permanecem acessíveis e falhas são informadas no console do navegador.

---

<a id="profile-and-sharing-assets-pt-br"></a>

### Recursos de perfil e compartilhamento

- **Perfil LinkedIn:** [assets/linkedin_profile/](../assets/linkedin_profile/) contém o banner de perfil (`banner_linkedin_1584x396.png`), a foto de perfil (`perfil_gray.png`) e as miniaturas dos destaques (`thumb_ds_portfolio.png`, `thumb_github.png`, `thumb_knowledge_base.png`). Os arquivos destinam-se ao LinkedIn, consumidor externo independente do builder.
- **Open Graph:** [assets/open_graph/](../assets/open_graph/) centraliza as artes próprias da EP para compartilhamento social, com proveniência documentada no manifesto. O padrão obrigatório é JPEG otimizado de 1200 × 630 px (1,91:1), preferencialmente abaixo de 300 KB, com nome `og_<identificador>.jpg`. O `config/brand.json` existente associa os caminhos dos projetos às respectivas capas; projetos sem capa específica utilizam a imagem institucional. Os títulos e descrições dos projetos vêm de `project.json`. Builds completos validam dimensões, hashes de proveniência e URLs absolutas de compartilhamento. Os metadados de compartilhamento são renderizados em inglês. A proveniência é registrada em [media_provenance.json](../assets/media_provenance.json).

---

<a id="validation-pt-br"></a>

### Validação

Execute `python -B tests/support.py` em ambiente isolado instalado a partir de `.github/validation/requirements.txt`, com navegador compatível com Chromium, fontes canônicas e runtime fixado. O executor completo valida ambos os manifestos de dependências antes da regressão. Os testes usam o mesmo manifesto/auxiliar de head e um cenário de mesma origem interceptado que serve arquivos locais reais; nenhuma rede externa é necessária após instalação. O teste do checkbox exige o player real, não um mock; testes validam paridade de tradução, proteção da primeira renderização, mudanças de idioma, estados dinâmicos, persistência após recarregamento, preferência de tema e alternativa. As escalas ópticas de Header/Footer são cobertas pela suíte local da estrutura; consulte [Cabeçalho e Rodapé](shell.md#portugues). Verifique separadamente as páginas integradas dos consumidores, incluindo conteúdo Plotly, e a disponibilização pública. O transporte de contato está desabilitado na configuração vigente; a validação do provedor é necessária antes de habilitá-lo.

Para composição e configuração de Header e Footer, consulte [Cabeçalho e Rodapé](shell.md#portugues).
