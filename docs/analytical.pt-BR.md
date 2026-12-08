<a id="readme-top"></a>

<p align="center"><a href="../README.pt-BR.md#technical-documentation">← Documentação Técnica</a> | <a href="./analytical.md">Read in English</a></p>

<div align="center">

# Componentes analíticos

*Primitivas compartilhadas de relatório para métricas, composições de evidências e tabelas editoriais.*

</div>

<div align="center">

[Indicadores editoriais](#editorial-indicators) · [Composição integrada de evidências](#integrated-evidence-composition) · [Tabelas editoriais](#editorial-tables)  
[Contato](#contact)

</div>

---

Primitivas opcionais para conteúdo de relatório; sem imposição de grade de relatório, processamento de dados, mecanismo de gráficos ou builder. Importe `components/web/analytical.html` com o ambiente canônico do Jinja. Use o manifesto de recursos compartilhado. Um projeto também pode fornecer HTML semântico comum diretamente. Não duplique o CSS compartilhado no conteúdo do projeto.

<details>
<summary><strong>Contratos das macros</strong></summary>

| Macro | Contrato |
|---|---|
| `surface()` | Bloco call do Jinja, superfície opcional para conteúdo arbitrário; mesmo preenchimento de 22px, raio de 16px, borda e sombra de All Projects. Somente o catálogo adiciona seu hover interativo. |
| `grid(columns=2, evidence=false, reverse=false, section_motion=false)` | Bloco call que usa a grade editorial canônica. Uma, duas ou três colunas iguais, adaptadas à grade responsiva compartilhada. |
| `metrics(items, compact=false, section_motion=false, protagonist=false, group=none, balanced=false, band=false, integrated=false)` | Lista de `{value,label,note?,accent?}`. Suporta faixas editoriais, composições compactas e um primeiro indicador protagonista opcional. Valores, rótulos e notas podem ser referências localizadas. O destaque se aplica somente a um protagonista explicitamente selecionado. Listas vazias são omitidas. `balanced` equilibra um layout de três itens; `band` adiciona a apresentação centralizada delimitada; `integrated` usa a linha divisória do resumo circundante em vez de uma linha de faixa separada. |
| `divider()` | Linha horizontal semântica que usa o token compartilhado de borda. |
| `prose(section_motion=false)` | Bloco call para parágrafos, listas e outros textos semânticos. |
| `callout(title=none)` | Bloco call aside com título secundário compartilhado opcional. Ênfase neutra, não um estado de validação inferido automaticamente. |
| `figure(caption=none)` | Bloco call para gráfico ou outra figura com legenda localizada opcional. O código/dados do gráfico e da aplicação permanecem sob responsabilidade do consumidor; sem redimensionamento automático ou adaptador de tema aqui. |
| `image_figure(image, caption=none)` | Figura estática com `src`, `alt` obrigatórios, pares opcionais `light`/`dark` ou `en_src`/`pt_br_src`. O serviço central de recursos alterna as variantes. |
| `data_table(caption, columns, rows, note=none, source=none, highlight_rows=none, highlight_cells=none, editorial=true)` | Tabela semântica nativa com legenda localizada, colunas `{label,numeric?,row_header?}` e linhas ordenadas. Nota/fonte localizada opcional e destaques explícitos de linhas/células com índices iniciados em zero. Título editorial habilitado por padrão. A formatação numérica pertence ao consumidor. Colunas vazias omitem a tabela. |

</details>

O catálogo All Projects consome `ui-editorial-grid ui-grid--three` e `ui-surface` diretamente; Selected Projects consome `metrics(...,true)`. Essas primitivas preservam a geometria canônica aprovada utilizada por Selected Projects e All Projects. Superfícies analíticas não herdam o movimento de hover do catálogo. Figuras, tabelas e textos podem ser usados sem superfície; aplicações interativas podem usar superfície ou composição livre. Reutilize `interactive.evidence()` para reprodução de evidências de imagem, Navigation para links e Buttons para ações. Não adicione cards separados para gráficos/tabelas/aplicações, paletas por projeto, estados independentes de preferências ou controles de Evidence duplicados. Plotly, Conclusion e References consomem os componentes canônicos integrados documentados em seus respectivos contratos.

Forneça conteúdo traduzido por meio do dicionário de apresentação existente e `message(key)`. Não use números de cenários de teste como resultados de projeto. Valores e unidades de tabelas, legendas, texto alternativo de figuras, controles acessíveis e comportamento dos gráficos são responsabilidade do consumidor. Um corpo de tabela vazio só é válido quando o consumidor fornece intencionalmente cabeçalhos sem observações; forneça texto explicativo no conteúdo circundante quando aplicável.

Verificação: `python tests/test_analytical.py` e `python tests/test_interactive.py`. Cenários de teste no navegador usam evidências sintéticas e exigem as fontes canônicas. Teste ambos os temas, mudança de idioma, semântica das tabelas e contenção do transbordamento, geometria compartilhada de métricas/cards, colunas responsivas e alternativa sem JavaScript. Trata-se de validação técnica, não de aceite visual integrado ou publicação.

<p align="right"><sub><a href="#readme-top">↑ Voltar ao topo</a></sub></p>

---

<a id="editorial-indicators"></a>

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

O grupo de métricas ocupa a largura inline que lhe foi atribuída, inclusive em composições de fontes de referência alinhadas ao início. A largura do componente determina o número de colunas. Os limiares iniciais do contêiner são 20rem para métricas compactas, 28rem para métricas padrão de duas colunas e 50rem para composições de três colunas ou assimétricas.

O conteúdo do projeto é responsável por valores, unidades, períodos e seleção do protagonista. Nenhuma análise numérica ocorre no componente.

Verifique as composições integradas da Landing e dos relatórios de projetos separadamente dos testes de componentes e da disponibilização pública.

<p align="right"><sub><a href="#readme-top">↑ Voltar ao topo</a></sub></p>

---

<a id="integrated-evidence-composition"></a>

### Composição integrada de evidências

A grade canônica aceita evidence=true para uma figura analítica seguida de sua interpretação. Em larguras de pelo menos 64rem, o par utiliza uma composição assimétrica de 8/4 colunas com o espaçamento editorial, não uma linha vertical adicional. `reverse=true` inverte o posicionamento no desktop enquanto preserva a ordem de origem com o gráfico primeiro e o empilhamento em telas estreitas.

Em dimensões menores, a figura e a interpretação se empilham, preservando a largura disponível do gráfico. Grades comparativas comuns continuam disponíveis por meio do argumento columns existente.

As seções de relatório usam o ritmo compartilhado de conteúdo de 24px. O título da seção não introduz margem inferior duplicada nessa composição.

<p align="right"><sub><a href="#readme-top">↑ Voltar ao topo</a></sub></p>

---

<a id="editorial-tables"></a>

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

O Artifact Explorer usa o mesmo componente de tabela com editorial=false para manter uma legenda nativa visível compacta dentro da hierarquia de prévia de arquivos existente.

A rolagem horizontal permanece local à área visível acessível da tabela. Não se introduz controlador independente de ordenação, filtragem ou paginação nesta implementação.

Todos os dados, precisão numérica, formatação localizada e interpretação analítica permanecem sob responsabilidade do consumidor.

Faixas de métricas integradas suprimem linhas superiores das células porque o resumo circundante é responsável por suas divisórias horizontais. Todos os valores e unidades permanecem fornecidos pelo consumidor.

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
