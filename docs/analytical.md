<a id="readme-top"></a>

<a id="english"></a>

<div align="center">

# Analytical components

<p align="center"><a href="../README.md#technical-documentation">← Technical Documentation</a> | <a href="#portugues">Ler em português</a></p>

*Shared report primitives for metrics, evidence compositions and editorial tables.*

</div>

<div align="center">

[Editorial indicators](#editorial-indicators) · [Integrated evidence composition](#integrated-evidence-composition) · [Editorial tables](#editorial-tables)

</div>

---

Optional primitives for report content; no imposed report grid, data processing, chart engine or builder. Import `components/web/analytical.html` with the canonical Jinja environment. Use the shared resource manifest. A project can also supply ordinary semantic HTML directly. Do not duplicate the shared CSS in project content.

<details>
<summary><strong>Macro contracts</strong></summary>

| Macro | Contract |
|---|---|
| `grid(columns=2, evidence=false, reverse=false, section_motion=false)` | Call block using the canonical editorial grid. One, two or three equal columns, adapted to the shared responsive grid. |
| `metrics(items, compact=false, section_motion=false, protagonist=false, group=none, balanced=false, band=false, integrated=false)` | List of `{value,label,note?,accent?}`. Supports editorial strips, compact compositions and an optional first protagonist. Values, labels and notes may be localized references. Accent applies only to an explicitly selected protagonist. Empty lists are omitted. `balanced` balances a three-item layout; `band` adds the bounded centered presentation; `integrated` uses the surrounding summary rule instead of a separate band rule. |
| `prose(section_motion=false)` | Call block for paragraphs, lists and other semantic text. |
| `figure(caption=none)` | Call block for a plot or other figure with optional localized caption. Plot and application code/data remain consumer-owned; no automatic resizing or theme adapter here. |
| `image_figure(image, caption=none)` | Static figure with required `src` and localized `alt`. The image source remains fixed. |
| `data_table(caption, columns, rows, note=none, source=none, highlight_rows=none, highlight_cells=none, editorial=true)` | Native semantic table with a localized caption, columns `{label,numeric?,row_header?}` and ordered rows. Optional localized note/source and explicit zero-based row/cell highlights. Editorial heading enabled by default. Numeric formatting is consumer-owned. Empty columns omit the table. |

</details>

The All Projects catalogue consumes `ui-editorial-grid ui-grid--three` and `ui-surface` directly; Selected Projects consumes `metrics(...,true)`. These primitives preserve the approved canonical geometry used by Selected Projects and All Projects. Analytical surfaces do not inherit catalogue hover motion. Figures, tables and prose may be used without a surface; interactive applications can use a surface or free composition. Reuse `interactive.evidence()` for image evidence playback, Navigation for links and Buttons for actions. Do not add separate chart/table/application cards, per-project palettes, independent preference state or duplicate Evidence controls. Plotly, Conclusion and References consume the integrated canonical components documented in their respective contracts.

Supply translated content through the existing presentation dictionary and `message(key)`. Do not use fixture numbers as project results. Table values and units, captions, figure alt text, accessible controls and plot behavior are the consumer's responsibility. An empty table body is valid only when the consumer intentionally supplies headers without observations; provide explanatory text in the surrounding content when applicable.

Verification: `python tests/test_analytical.py` and `python tests/test_interactive.py`. Browser fixtures use synthetic evidence and require the canonical fonts. Test both themes, language change, table semantics and contained overflow, shared metric/card geometry, responsive columns and no-JavaScript fallback. This is technical validation, not integrated visual acceptance or publication.

---

<a id="editorial-indicators"></a>

### Editorial indicators

The metric component supports two narrative compositions:

- An editorial strip of related indicators.
- An asymmetric composition with the first metric as protagonist.

The existing compact variant is retained for narrow evidence
compositions. All variants share the same metric markup and
typographic roles.

Primary KPI sizes follow the approved 40/48/64/80px reference
scale. Secondary values reuse the Editorial Heading token.
Labels use Small Text and notes use Caption. The protagonist
label reuses the canonical Eyebrow component.

Numbers use the principal text colour unless the consumer
explicitly selects copper for exceptional analytical emphasis.
Colour must not imply a positive or negative result.

#### Structural dividers

Both editorial compositions use the same canonical one-pixel
border token for horizontal and vertical rules.

Horizontal rules organize rows. Vertical rules separate adjacent
columns and sit at the midpoint of the inter-column gutter.
When indicators stack, vertical rules at the outer grid edge
are clipped, leaving horizontal separation.

No exterior frame, individual metric background, decorative
card or independent divider colour is introduced.

The metric group fills its allocated inline width, including inside start-aligned reference source compositions. Component width determines the number of columns. The initial
container thresholds are 20rem for compact metrics and balanced groups of three (two above, one centered below), 28rem for
standard two-column metrics (integrated noncompact bands with at least three items switch directly from one to three columns at 28rem) and 50rem for three-column or
asymmetric compositions.

Project content owns values, units, periods and protagonist
selection. No numerical analysis occurs in the component.

Verify integrated Landing and project report compositions separately from component tests and public delivery.

---

<a id="integrated-evidence-composition"></a>

### Integrated evidence composition

The canonical grid accepts evidence=true for one analytical
figure followed by its interpretation. At widths of at least 64rem, the pair uses an asymmetric 8/4-column composition with the editorial gutter, not an additional vertical rule. `reverse=true` reverses the desktop placement while preserving chart-first source order and narrow-screen stacking.

At smaller sizes the figure and interpretation stack, preserving
the available chart width. Ordinary comparative grids remain
available through the existing columns argument.

Report sections use the shared 24px content rhythm. The section
heading does not introduce a duplicate bottom margin in this
composition.

---

<a id="editorial-tables"></a>

### Editorial tables

Tables use the canonical Analytical Subheading as the external
title while retaining their native accessible caption.

The editorial presentation uses the section background without
individual cards, zebra patterns, exterior frames or vertical
dividers.

Typography and spacing:

- Column headers: Inter 600, 12px.
- Data: Inter 400, 14px.
- Explicit highlights: Inter 600, 14px.
- Notes and sources: Caption, 12px.
- Cell padding: 12px vertically and 16px horizontally.
- Horizontal dividers: canonical one-pixel border token.

Text aligns to the start; numeric values align to the end and
use tabular figures where supported.

Highlights require explicit consumer selection through
highlight_rows or highlight_cells. They are never inferred from
the ordering, magnitude or sign of numerical results.

Use `editorial=false` for a compact table with a visible native caption.

Horizontal scrolling remains local to the accessible table
viewport. No independent sorting, filtering or pagination
controller is introduced in this implementation.

All data, numerical precision, localized formatting and
analytical interpretation remain consumer-owned.

Integrated metric bands suppress cell-top rules because the surrounding summary owns its horizontal dividers. All values and units remain consumer-supplied.

---

<a id="readme-top-pt-br"></a>

<a id="portugues"></a>

<div align="center">

# Componentes analíticos

<p align="center"><a href="../README.pt-BR.md#technical-documentation">← Documentação Técnica</a> | <a href="#english">Read in English</a></p>

*Primitivas compartilhadas de relatório para métricas, composições de evidências e tabelas editoriais.*

</div>

<div align="center">

[Indicadores editoriais](#editorial-indicators-pt-br) · [Composição integrada de evidências](#integrated-evidence-composition-pt-br) · [Tabelas editoriais](#editorial-tables-pt-br)

</div>

---

Primitivas opcionais para conteúdo de relatório; sem imposição de grade de relatório, processamento de dados, mecanismo de gráficos ou builder. Importe `components/web/analytical.html` com o ambiente canônico do Jinja. Use o manifesto de recursos compartilhado. Um projeto também pode fornecer HTML semântico comum diretamente. Não duplique o CSS compartilhado no conteúdo do projeto.

<details>
<summary><strong>Contratos das macros</strong></summary>

| Macro | Contrato |
|---|---|
| `grid(columns=2, evidence=false, reverse=false, section_motion=false)` | Bloco call que usa a grade editorial canônica. Uma, duas ou três colunas iguais, adaptadas à grade responsiva compartilhada. |
| `metrics(items, compact=false, section_motion=false, protagonist=false, group=none, balanced=false, band=false, integrated=false)` | Lista de `{value,label,note?,accent?}`. Suporta faixas editoriais, composições compactas e um primeiro indicador protagonista opcional. Valores, rótulos e notas podem ser referências localizadas. O destaque se aplica somente a um protagonista explicitamente selecionado. Listas vazias são omitidas. `balanced` equilibra um layout de três itens; `band` adiciona a apresentação centralizada delimitada; `integrated` usa a linha divisória do resumo circundante em vez de uma linha de faixa separada. |
| `prose(section_motion=false)` | Bloco call para parágrafos, listas e outros textos semânticos. |
| `figure(caption=none)` | Bloco call para gráfico ou outra figura com legenda localizada opcional. O código/dados do gráfico e da aplicação permanecem sob responsabilidade do consumidor; sem redimensionamento automático ou adaptador de tema aqui. |
| `image_figure(image, caption=none)` | Figura estática com `src` e `alt` localizado obrigatórios. A origem da imagem permanece fixa. |
| `data_table(caption, columns, rows, note=none, source=none, highlight_rows=none, highlight_cells=none, editorial=true)` | Tabela semântica nativa com legenda localizada, colunas `{label,numeric?,row_header?}` e linhas ordenadas. Nota/fonte localizada opcional e destaques explícitos de linhas/células com índices iniciados em zero. Título editorial habilitado por padrão. A formatação numérica pertence ao consumidor. Colunas vazias omitem a tabela. |

</details>

O catálogo All Projects consome `ui-editorial-grid ui-grid--three` e `ui-surface` diretamente; Selected Projects consome `metrics(...,true)`. Essas primitivas preservam a geometria canônica aprovada utilizada por Selected Projects e All Projects. Superfícies analíticas não herdam o movimento de hover do catálogo. Figuras, tabelas e textos podem ser usados sem superfície; aplicações interativas podem usar superfície ou composição livre. Reutilize `interactive.evidence()` para reprodução de evidências de imagem, Navigation para links e Buttons para ações. Não adicione cards separados para gráficos/tabelas/aplicações, paletas por projeto, estados independentes de preferências ou controles de Evidence duplicados. Plotly, Conclusion e References consomem os componentes canônicos integrados documentados em seus respectivos contratos.

Forneça conteúdo traduzido por meio do dicionário de apresentação existente e `message(key)`. Não use números de cenários de teste como resultados de projeto. Valores e unidades de tabelas, legendas, texto alternativo de figuras, controles acessíveis e comportamento dos gráficos são responsabilidade do consumidor. Um corpo de tabela vazio só é válido quando o consumidor fornece intencionalmente cabeçalhos sem observações; forneça texto explicativo no conteúdo circundante quando aplicável.

Verificação: `python tests/test_analytical.py` e `python tests/test_interactive.py`. Cenários de teste no navegador usam evidências sintéticas e exigem as fontes canônicas. Teste ambos os temas, mudança de idioma, semântica das tabelas e contenção do transbordamento, geometria compartilhada de métricas/cards, colunas responsivas e alternativa sem JavaScript. Trata-se de validação técnica, não de aceite visual integrado ou publicação.

---

<a id="editorial-indicators-pt-br"></a>

### Indicadores editoriais

O componente de métricas suporta duas composições narrativas:

- Uma faixa editorial de indicadores relacionados.
- Uma composição assimétrica com a primeira métrica como protagonista.

A variante compacta existente é mantida para composições estreitas de evidências. Todas as variantes compartilham a mesma marcação de métricas e os papéis tipográficos.

As dimensões dos KPIs principais seguem a escala de referência aprovada de 40/48/64/80px. Os valores secundários reutilizam o token Editorial Heading. Os rótulos usam Small Text e as notas usam Caption. O rótulo protagonista reutiliza o componente canônico Eyebrow.

Os números usam a cor principal do texto, a menos que o consumidor selecione explicitamente cobre para ênfase analítica excepcional. A cor não deve implicar resultado positivo ou negativo.

#### Divisórias estruturais

Ambas as composições editoriais usam o mesmo token canônico de borda de um pixel para linhas horizontais e verticais.

As linhas horizontais organizam as linhas de conteúdo. As verticais separam colunas adjacentes e ficam no ponto médio do espaçamento entre colunas. Quando os indicadores se empilham, as linhas verticais na borda externa da grade são recortadas, mantendo a separação horizontal.

Não se introduzem moldura externa, fundo individual de métrica, card decorativo ou cor independente de divisória.

O grupo de métricas ocupa a largura inline que lhe foi atribuída, inclusive em composições de fontes de referência alinhadas ao início. A largura do componente determina o número de colunas. Os limiares iniciais do contêiner são 20rem para métricas compactas e grupos equilibrados de três (duas acima e uma centralizada abaixo), 28rem para métricas padrão de duas colunas (faixas integradas não compactas com pelo menos três itens passam de uma para três colunas em 28rem) e 50rem para composições de três colunas ou assimétricas.

O conteúdo do projeto é responsável por valores, unidades, períodos e seleção do protagonista. Nenhuma análise numérica ocorre no componente.

Verifique as composições integradas da Landing e dos relatórios de projetos separadamente dos testes de componentes e da disponibilização pública.

---

<a id="integrated-evidence-composition-pt-br"></a>

### Composição integrada de evidências

A grade canônica aceita evidence=true para uma figura analítica seguida de sua interpretação. Em larguras de pelo menos 64rem, o par utiliza uma composição assimétrica de 8/4 colunas com o espaçamento editorial, não uma linha vertical adicional. `reverse=true` inverte o posicionamento no desktop enquanto preserva a ordem de origem com o gráfico primeiro e o empilhamento em telas estreitas.

Em dimensões menores, a figura e a interpretação se empilham, preservando a largura disponível do gráfico. Grades comparativas comuns continuam disponíveis por meio do argumento columns existente.

As seções de relatório usam o ritmo compartilhado de conteúdo de 24px. O título da seção não introduz margem inferior duplicada nessa composição.

---

<a id="editorial-tables-pt-br"></a>

### Tabelas editoriais

As tabelas utilizam o Analytical Subheading canônico como título externo, preservando sua legenda acessível nativa.

A apresentação editorial usa o fundo da seção sem cards individuais, padrões zebrados, molduras externas ou divisórias verticais.

Tipografia e espaçamento:

- Cabeçalhos de coluna: Inter 600, 12px.
- Dados: Inter 400, 14px.
- Destaques explícitos: Inter 600, 14px.
- Notas e fontes: Caption, 12px.
- Preenchimento das células: 12px verticalmente e 16px horizontalmente.
- Divisórias horizontais: token canônico de borda de um pixel.

O texto se alinha ao início; valores numéricos se alinham ao final e usam algarismos tabulares quando suportados.

Destaques exigem seleção explícita pelo consumidor por meio de highlight_rows ou highlight_cells. Nunca são inferidos pela ordem, magnitude ou sinal dos resultados numéricos.

Use `editorial=false` para uma tabela compacta com legenda nativa visível.

A rolagem horizontal permanece local à área visível acessível da tabela. Não se introduz controlador independente de ordenação, filtragem ou paginação nesta implementação.

Todos os dados, precisão numérica, formatação localizada e interpretação analítica permanecem sob responsabilidade do consumidor.

Faixas de métricas integradas suprimem linhas superiores das células porque o resumo circundante é responsável por suas divisórias horizontais. Todos os valores e unidades permanecem fornecidos pelo consumidor.
