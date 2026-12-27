<a id="readme-top"></a>

<a id="english"></a>

<div align="center">

# Header and Footer

<p align="center"><a href="../README.md#technical-documentation">← Technical Documentation</a> | <a href="#portugues">Ler em português</a></p>

*Shared header and footer composition, ownership and validation.*

</div>

<div align="center">

[Ownership](#ownership) · [Usage](#usage) · [Validation](#validation)

</div>

---

<a id="ownership"></a>

### Ownership

- `components/web/header.html` and `components/web/footer.html`: contextual composition; consume the canonical navigation, buttons, localization and social components. `config/brand.json` owns institutional URLs; `config/navigation.json` owns landing section IDs, semantic roles, order, social destinations and labels. Translations are in `config/translations.json`.
- `styles/header.css` and `styles/footer.css`: shell layout, responsive placement and editorial optical icon geometry; consume the shared foundations, [motion](motion.md#english), [navigation](navigation.md#english) and [buttons](buttons.md#english).
- `scripts/navigation.js`: measures sticky height, forwards preference commands and synchronizes an optional approved menu animation with the native disclosure state. Global preferences follow [presentation.md](presentation.md#english).
- `components/web/animated_icons.html`, `styles/animated_icons.css`, `scripts/animated_icons.js`: shared link artwork, fallback, hover/focus playback intent and final-frame reduced motion. Asset loading and variants are owned by UI.assets (see [presentation.md](presentation.md#english)).
- `components/web/footer.html` and `styles/animated_icons.css`: Follow & Connect content, icon-only actions and geometry. The parent controls placement; no separate player or preference state.

Footer headings use the shared [editorial primitives](editorial.md#english); placement and spacing remain shell responsibilities.

---

<a id="usage"></a>

### Usage

Load brand and navigation from the same immutable Design System version. The existing `brand_assets` key in `config/brand.json` points to the Design System repository; its name is retained for compatibility with current consumers. The canonical landing destination is `brand.website`. Section roles home/about/portfolio resolve to IDs in `navigation.sections` through `navigation.landing_href`. Do not hardcode fragments or repeat URLs. The builder must verify actual target sections before publication.

```jinja
{% import 'components/web/header.html' as h %}
{% import 'components/web/footer.html' as f %}
{{ h.landing_header(brand,navigation,logo_src) }}
{{ f.footer(brand,navigation,'',logo_src,privacy_href,terms_href,year=build_year) }}
```

Report composition:

```jinja
{{ h.report_header(brand,navigation,sections,landing_url,logo_src) }}
{{ f.footer(brand,navigation,none,logo_src,privacy_href,terms_href,year=build_year,report=true) }}
```

`build_year` is supplied by the Builder from its reference date; direct fixtures must supply an explicit year.

`sections` contains project-local translation keys and local hash hrefs, matching `data-ui-section` IDs. For local fixtures a resolved landing URL without fragment can be supplied to both report macros; `none` selects `brand.website`. The footer logo and Header EP. resolve to the same home role as Navigation/Home. Back to Portfolio is present once in every report Header and points to the portfolio role. Back to Top targets the current `#top`, after Terms of Use, only in report Footers (including the internal legal reading root on legal pages). Both Landing and report footers render the same icon-only social component exactly once, in the last column; the Contact form does not render it. Social order is LinkedIn, GitHub, Gmail, Discord. Labels remain accessible, with localized tooltips; artwork uses theme rest and copper hover/focus, loops for social and plays once for navigation. Mobile social links form a horizontal row. Reduced motion and inactive tabs stop at the final frame.

Landing, reports and legal pages share one native navigation disclosure at every viewport. The single row contains the logo, language and theme selectors, and the menu at the right. The panel includes contextual section links, the return destination on reports and legal pages, and the three GitHub destinations without a nested menu. The active section remains marked. Native disclosure and static Hamburger/X artwork work without JavaScript or Lottie; optional approved theme variants use UI.assets and never block opening or closing. Reduced motion keeps the static artwork. The header measures `--ui-sticky-offset` and remains sticky during scrolling and retains the visible-locale entry replay contract. The footer uses an identity column and three equal-width navigation, resources and social columns, with equal gutters; tablet keeps the latter three equal and mobile centers the CV action. Identity is logo/name, two shared bio paragraphs and the canonical CV action; no tagline, About heading or watermark. Navigation uses compact artwork links without descriptions or arrows. Resources contains Portfolio, Knowledge Base and Blog; the latter uses the shared development notice rather than a fabricated destination. The legal links remain beside copyright, with Back to Top only on reports. Tablet and mobile reflow without changing order. Editorial optical scales: Home 136%, Award 100%, All Projects 95%, About Me 180%, Contact 80%. Editorial icons use theme-rest/copper-hover. `logo_src` resolves the canonical logo; legal URLs must be real destinations supplied by the builder, not placeholders. No document migration or legal content is generated here.

---

<a id="validation"></a>

### Validation

Run `python3 tests/support.py` with canonical assets and the supported browser. Shell fixtures cover contextual destinations, social placement/order, universal navigation, themes/locales, native fallback and real shared Lottie playback. Local tests are technical checks only. Verify integrated shell composition and GitHub Pages delivery separately.

---

<a id="readme-top-pt-br"></a>

<a id="portugues"></a>

<div align="center">

# Cabeçalho e Rodapé

<p align="center"><a href="../README.pt-BR.md#technical-documentation">← Documentação Técnica</a> | <a href="#english">Read in English</a></p>

*Composição compartilhada do cabeçalho e rodapé, responsabilidades e validação.*

</div>

<div align="center">

[Responsabilidades](#ownership-pt-br) · [Uso](#usage-pt-br) · [Validação](#validation-pt-br)

</div>

---

<a id="ownership-pt-br"></a>

### Responsabilidades

- `components/web/header.html` e `components/web/footer.html`: composição contextual; consomem os componentes canônicos de navegação, botões, localização e redes sociais. `config/brand.json` é responsável pelas URLs institucionais; `config/navigation.json` é responsável pelos IDs das seções da Landing, papéis semânticos, ordem, destinos sociais e rótulos. As traduções estão em `config/translations.json`.
- `styles/header.css` e `styles/footer.css`: layout da estrutura, posicionamento responsivo e geometria óptica editorial dos ícones; consomem as fundações compartilhadas, [movimento](motion.md#portugues), [navegação](navigation.md#portugues) e [botões](buttons.md#portugues).
- `scripts/navigation.js`: mede a altura fixa, encaminha comandos de preferências e sincroniza uma animação opcional aprovada com o estado do expansível nativo. As preferências globais seguem [presentation.pt-BR.md](presentation.md#portugues).
- `components/web/animated_icons.html`, `styles/animated_icons.css`, `scripts/animated_icons.js`: arte compartilhada de links, alternativa estática, intenção de reprodução em hover/foco e movimento reduzido no frame final. O carregamento de recursos e variantes pertence a UI.assets (consulte [presentation.pt-BR.md](presentation.md#portugues)).
- `components/web/footer.html` e `styles/animated_icons.css`: conteúdo Follow & Connect, ações somente com ícones e geometria. O elemento pai controla o posicionamento; não há player ou estado de preferências separado.

Os títulos do rodapé usam as [primitivas editoriais](editorial.md#portugues) compartilhadas; posicionamento e espaçamento permanecem responsabilidades da estrutura.

---

<a id="usage-pt-br"></a>

### Uso

Carregue brand e navigation da mesma versão imutável do Design System. A chave existente `brand_assets` em `config/brand.json` aponta para o repositório Design System; seu nome permanece por compatibilidade com os consumidores atuais. O destino canônico da Landing é `brand.website`. Os papéis de seção home/about/portfolio resolvem IDs em `navigation.sections` por meio de `navigation.landing_href`. Não codifique fragmentos diretamente nem repita URLs. O builder deve verificar as seções de destino reais antes da publicação.

```jinja
{% import 'components/web/header.html' as h %}
{% import 'components/web/footer.html' as f %}
{{ h.landing_header(brand,navigation,logo_src) }}
{{ f.footer(brand,navigation,'',logo_src,privacy_href,terms_href,year=build_year) }}
```

Composição do relatório:

```jinja
{{ h.report_header(brand,navigation,sections,landing_url,logo_src) }}
{{ f.footer(brand,navigation,none,logo_src,privacy_href,terms_href,year=build_year,report=true) }}
```

`build_year` é fornecido pelo Builder, a partir da data de referência; fixtures diretas devem fornecer um ano explícito.

`sections` contém chaves de tradução locais do projeto e hrefs de fragmentos locais, correspondentes aos IDs `data-ui-section`. Para cenários de teste locais, uma URL resolvida da Landing sem fragmento pode ser fornecida a ambas as macros de relatório; `none` seleciona `brand.website`. O logo do rodapé e EP. do Header resolvem o mesmo papel home de Navigation/Home. Back to Portfolio está presente uma vez em cada Header de relatório e aponta para o papel portfolio. Back to Top aponta para o `#top` atual, após Terms of Use, somente nos rodapés dos relatórios (inclusive a área interna de leitura nas páginas legais). Os rodapés da Landing e do relatório renderizam o mesmo componente social apenas com ícones exatamente uma vez, na última coluna; o formulário de contato não o renderiza. A ordem das redes é LinkedIn, GitHub, Gmail, Discord. Os rótulos permanecem acessíveis, com tooltips localizados; a arte usa a cor do tema em repouso e cobre em hover/foco, repete nas redes sociais e reproduz uma vez na navegação. No mobile, os links sociais formam uma linha horizontal. Movimento reduzido e abas inativas param no frame final.

Landing, relatórios e páginas legais compartilham um expansível nativo de navegação em todas as larguras. A linha única contém o logo, seletores de idioma e tema e o menu à direita. O painel reúne links contextuais de seções, retorno nos relatórios e páginas legais e os três destinos GitHub, sem submenu. A seção ativa permanece marcada. O expansível e a arte estática Hamburger/X funcionam sem JavaScript ou Lottie; variantes temáticas opcionais aprovadas usam UI.assets e nunca bloqueiam abertura ou fechamento. Movimento reduzido mantém a arte estática. O cabeçalho mede `--ui-sticky-offset` e permanece visível durante a rolagem e preserva a repetição da entrada por idioma visível. O rodapé usa uma coluna de identidade e três colunas de mesma largura para navegação, recursos e redes sociais, com espaçamentos iguais; tablet mantém as três últimas iguais e mobile centraliza a ação do CV. A identidade consiste em logo/nome, dois parágrafos compartilhados de biografia e a ação canônica do CV; sem tagline, título About ou marca d'água. Navigation usa links compactos com arte, sem descrições ou setas. Resources contém Portfolio, Knowledge Base e Blog; este último usa o aviso compartilhado de desenvolvimento em vez de um destino fictício. Os links legais permanecem ao lado do copyright, com Back to Top somente nos relatórios. Tablet e mobile reorganizam o layout sem alterar a ordem. Escalas ópticas editoriais: Home 136%, Award 100%, All Projects 95%, About Me 180%, Contact 80%. Os ícones editoriais usam a cor do tema em repouso e cobre em hover. `logo_src` resolve o logo canônico; URLs legais devem ser destinos reais fornecidos pelo builder, não placeholders. Nenhuma migração de documentos ou conteúdo legal é gerada aqui.

---

<a id="validation-pt-br"></a>

### Validação

Execute `python3 tests/support.py` com os recursos canônicos e o navegador suportado. Os cenários de teste da estrutura cobrem destinos contextuais, posicionamento/ordem das redes sociais, navegação universal, temas/idiomas, alternativa nativa e reprodução real do Lottie compartilhado. Os testes locais são somente verificações técnicas. Verifique separadamente a composição integrada da estrutura e a disponibilização pelo GitHub Pages.
