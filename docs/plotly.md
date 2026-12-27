<a id="readme-top"></a>

<a id="english"></a>

<div align="center">

# Plotly presentation adapter

<p align="center"><a href="../README.md#technical-documentation">← Technical Documentation</a> | <a href="#portugues">Ler em português</a></p>

*Chart integration, localization, theme adaptation and validation.*

</div>

<div align="center">

[Integration contract](#integration-contract) · [Translation and data identity](#translation-and-data-identity) · [Styling and updates](#styling-and-updates) · [Validation](#validation) · [Editorial chart composition](#editorial-chart-composition)

</div>

---

The notebook owns each native Plotly figure and its analytical outputs. The report loads the English JSON and the translated PT-BR JSON through declared chart paths. No intermediate chart schema or notebook adapter is required.

<a id="integration-contract"></a>
### Integration contract

Use Plotly Python in the notebook, show each relevant figure and export the native JSON with transparent `paper_bgcolor` and `plot_bgcolor`. Declare the English path in `project.json`; the corresponding PT-BR file is in the `pt-BR/` subdirectory. The existing `ProjectEvidence.chart()` consumer validates these files and encodes them as inert JSON. The report uses `p.prepared_chart(spec)` (see [report contract](report_content.md#english)). The builder selects the shared local runtime only when declared charts require it. No CDN is required.

<a id="translation-and-data-identity"></a>
### Translation and data identity

Shared UI messages belong to `config/translations.json` in the Design System (including the chart fallback). Project-specific scientific labels remain in each project’s existing `translations.json`, where their context and provenance are maintained. Do not create another dictionary or centralize unrelated labels merely because their strings match. The two native figures are the runtime inputs; the catalogs are the translation sources.

Use the existing locale-first message catalogs to produce only the missing language variant. Translate display text, keeping analytical values, category IDs, trace order, customdata, colors and interaction parameters unchanged. Preserve Plotly hover tokens.

The browser uses the two native figures and applies localized text differences through Plotly APIs. No separate theme variant is needed.

<a id="styling-and-updates"></a>
### Styling and updates

The runtime follows the existing language and theme preferences. On the standard path, compact charts use `staticPlot: true`. After `Plotly.newPlot()`, the adapter uses `Plotly.react()`, `Plotly.relayout()` and `Plotly.restyle()` for locale and contrast changes. Figures remain transparent; authored scientific colors are preserved. The section heading supplies the visible chart title. Standard mounts use native resize, and each graph serializes its updates. Validate the preservation of selection, range, menu and trace visibility in the browser before release.

For editorial mounts with demonstrated narrow-width issues, the adapter composes the native layout from the current locale before rendering at the measured width. It rearranges margins, legends and visible heatmap colorbars at mount widths up to 480 px; the sensitivity figure retains its four panels in vertical order on narrow mounts.

A clean native reconstruction restores the authored wide layout and carries explicit Cartesian ranges, trace visibility, selected points and drag mode. Narrow categorical axis labels may wrap at existing word boundaries; the original localized text and scientific arrays are unchanged. Compact and unaffected mounts use the standard update path. Validate transitions and interaction state before release.

<a id="validation"></a>
### Validation

Run `python -B tools/check_schemas.py --source <portfolio>` for native Plotly figure validation, `python -B tests/test_report_content.py` for consumer controls, and `python -B tests/test_plotly.py` with the configured browser for actual interaction regression. The shared optional runtime is `assets/vendor/plotly/plotly.min.js` (4.1.1, bytes from Plotly.py 7.1.0); see [MIT notice](../LICENSE.md#mit). Schema validation checks structure. Verify scientific equivalence separately by comparing values, trace order and identifiers across locales.

<a id="editorial-chart-composition"></a>
### Editorial chart composition

Use the existing section heading and chart mount. Keep the static fallback accessible, avoid duplicate chart titles and validate narrow viewports, dense labels and native controls. No extra cards or theme-specific figure copies.

For native Plotly modebar and date/number formatting, the adapter loads the official Brazilian locale once through the canonical JSON asset cache and registers once per runtime. No per-chart locale payload. Source: JSON transcription of `plotly/plotly.js` v3.3.1, `lib/locales/pt-br.js`, upstream blob `9a85104b0627a11f7f984b2d2ecdec502c2e957d`; [MIT notice](../LICENSE.md#mit), original upstream license blob `13ffac3c942fd6f6e8af7d4e58860bb306db3e2f`. English is Plotly's built-in locale. Upstream locale coverage is limited to its dictionary; project-specific labels use the project dictionary. No second translation preference is introduced.

---

<a id="readme-top-pt-br"></a>

<a id="portugues"></a>

<div align="center">

# Adaptador de apresentação Plotly

<p align="center"><a href="../README.pt-BR.md#technical-documentation">← Documentação Técnica</a> | <a href="#english">Read in English</a></p>

*Integração de gráficos, localização, adaptação de temas e validação.*

</div>

<div align="center">

[Contrato de integração](#integration-contract-pt-br) · [Tradução e identidade dos dados](#translation-and-data-identity-pt-br) · [Estilos e atualizações](#styling-and-updates-pt-br) · [Validação](#validation-pt-br) · [Composição editorial de gráficos](#editorial-chart-composition-pt-br)

</div>

---

O notebook é responsável por cada figura Plotly nativa e pelos resultados analíticos. O relatório carrega o JSON em inglês e a variante em português brasileiro pelos caminhos declarados. Não há necessidade de schema gráfico intermediário nem adaptador de notebook.

<a id="integration-contract-pt-br"></a>
### Contrato de integração

Use Plotly Python no notebook, mostre as figuras pertinentes e exporte JSON nativo com `paper_bgcolor` e `plot_bgcolor` transparentes. Declare o caminho EN em `project.json`; o arquivo PT-BR correspondente fica no subdiretório `pt-BR/`. O consumidor existente `ProjectEvidence.chart()` valida os arquivos e os codifica como JSON inerte. O relatório usa `p.prepared_chart(spec)` (ver [contrato de relatórios](report_content.md#portugues)). O builder seleciona o runtime local compartilhado quando há gráficos declarados. Não exige CDN.

<a id="translation-and-data-identity-pt-br"></a>
### Tradução e identidade dos dados

Mensagens de interface compartilhadas pertencem a `config/translations.json` do Design System (inclusive o aviso de gráfico indisponível). Rótulos científicos específicos permanecem no `translations.json` existente de cada projeto, preservando contexto e proveniência. Não crie outro dicionário nem centralize rótulos sem relação apenas porque seus textos coincidem. As duas figuras nativas são os insumos do runtime; os catálogos são as fontes de tradução.

Use os catálogos de mensagens existentes para produzir somente a variante linguística faltante. Traduza textos de apresentação, preservando valores analíticos, IDs de categorias, ordem dos traços, `customdata`, cores e parâmetros de interação. Preserve os tokens de hover.

O navegador usa as duas figuras nativas e aplica diferenças de texto pelas APIs do Plotly. Não é necessária variante por tema.

<a id="styling-and-updates-pt-br"></a>
### Estilo e atualizações

O runtime segue as preferências existentes de idioma e tema. No fluxo padrão, gráficos compactos usam `staticPlot: true`. Após `Plotly.newPlot()`, o adaptador utiliza `Plotly.react()`, `Plotly.relayout()` e `Plotly.restyle()` para idioma e contraste. As figuras permanecem transparentes e as cores científicas são preservadas. O título visível vem do cabeçalho da seção. No fluxo padrão, o redimensionamento é nativo e as atualizações são serializadas por figura. Valide a preservação da seleção, intervalos, menus e visibilidade antes da publicação.

Nas montagens editoriais com problemas comprovados de largura, o adaptador compõe o layout nativo do idioma vigente antes da renderização na largura medida. Redistribui margens, legendas e escalas visíveis de heatmaps em montagens de até 480 px; a figura de sensibilidade mantém os quatro painéis em ordem vertical nas montagens estreitas.

A reconstrução nativa limpa restaura o layout autoral largo e preserva intervalos cartesianos explícitos, visibilidade dos traços, pontos selecionados e modo de arraste. Rótulos categóricos estreitos podem quebrar linha entre palavras existentes; o texto localizado original e os arrays científicos permanecem intactos. Montagens compactas e não afetadas usam o fluxo padrão. Valide transições e estado interativo antes da publicação.

<a id="validation-pt-br"></a>
### Validação

Execute `python -B tools/check_schemas.py --source <portfolio>` para validar figuras nativas, `python -B tests/test_report_content.py` para controles do consumidor e `python -B tests/test_plotly.py` com o navegador configurado para regressão real. O runtime opcional compartilhado é `assets/vendor/plotly/plotly.min.js` (4.1.1, bytes de Plotly.py 7.1.0); ver [licença MIT](../LICENSE.md#mit-pt-br). A validação de schema verifica a estrutura. Confira a equivalência científica separadamente, comparando valores, ordem dos traços e identificadores entre idiomas.

<a id="editorial-chart-composition-pt-br"></a>
### Composição editorial de gráficos

Use o cabeçalho de seção e a contêiner do gráfico existente. Preserve o fallback acessível, evite títulos duplicados e valide telas estreitas, rótulos densos e controles nativos. Sem cards adicionais ou cópias por tema.

Para a modebar nativa de Plotly e formatação de datas/números, o adaptador carrega a localização brasileira oficial uma vez por meio do cache canônico de recursos JSON e registra uma vez por runtime. Sem payload de idioma por gráfico. Fonte: transcrição JSON de `plotly/plotly.js` v3.3.1, `lib/locales/pt-br.js`, blob upstream `9a85104b0627a11f7f984b2d2ecdec502c2e957d`; [aviso MIT](../LICENSE.md#mit-pt-br), blob da licença upstream original `13ffac3c942fd6f6e8af7d4e58860bb306db3e2f`. O inglês é o idioma nativo de Plotly. A cobertura de localização upstream é limitada ao seu dicionário; rótulos específicos do projeto usam o dicionário do projeto. Não se introduz uma segunda preferência de tradução.
