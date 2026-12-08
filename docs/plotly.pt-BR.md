<a id="readme-top"></a>

<p align="center"><a href="../README.pt-BR.md#technical-documentation">← Documentação Técnica</a> | <a href="./plotly.md">Read in English</a></p>

<div align="center">

# Adaptador de apresentação Plotly

*Integração de gráficos, localização, adaptação de temas e validação.*

</div>

<div align="center">

[Contrato de integração](#integration-contract) · [Tradução e identidade dos dados](#translation-and-data-identity) · [Estilos e atualizações](#styling-and-updates)  
[Validação](#validation) · [Composição editorial de gráficos](#editorial-chart-composition) · [Contato](#contact)

</div>

---

`tools/plotly_presentation.py`, `components/web/plotly.html`, `scripts/plotly.js` e `styles/plotly.css` formam o adaptador opcional de gráficos. O relatório é responsável por sua figura real e traduções de conteúdo. O adaptador consome `UI.theme.current()` e `UI.i18n.current()` e escuta os eventos existentes de confirmação de estado. Nunca é responsável por uma preferência, lê o idioma do navegador ou altera valores analíticos.

<p align="right"><sub><a href="#readme-top">↑ Voltar ao topo</a></sub></p>

---

<a id="integration-contract"></a>

### Contrato de integração

O builder canônico suporta um runtime Plotly.js compartilhado opcional por página com gráficos. Os relatórios o selecionam por meio de gráficos declarados e `p.prepared_chart(spec)` (consulte [contrato de relatório](report_content.pt-BR.md)). Builds comuns sem consumidor declarado de gráficos não copiam o runtime. O adaptador não consulta uma CDN nem introduz outro runtime. Use os títulos editoriais compartilhados e as primitivas de figuras/superfícies analíticas fora do ponto de montagem. Forneça um ID único a cada gráfico. O adaptador usa `responsive: true` e `displaylogo: false` por padrão; declare `config` apenas para opções adicionais ou substituições. O runtime do navegador sempre impõe responsividade e suas próprias opções de idioma/modo compacto. Mantenha explícita a paleta do projeto. Exemplo:

<details>
<summary><strong>Exemplo de integração Python e Jinja</strong></summary>

```python
import json
from plotly_presentation import chart_payload

spec = chart_payload(
    'demand', json.loads(fig.to_json()), local=translations,
    translations={
        'layout': {
            'title.text': 'content.chart.title',
            'xaxis.title.text': 'content.chart.axis',
            'xaxis.ticktext': ['content.work', 'content.holiday'],
            'updatemenus[0].buttons[0].label': 'content.chart.show',
        },
        'traces': [{'index': 0, 'fields': {
            'name': 'content.chart.series',
            'text': ['content.work', 'content.holiday'],
            'hovertemplate': 'content.chart.hover',
        }}],
    },
    palette='ep-muted-pastel',
    colors=[{'trace': 0, 'path': 'marker.color',
             'palette': 'ep-muted-pastel', 'index': 0}],
)
```

```jinja
{% import 'components/web/plotly.html' as p %}
{{ p.chart('demand', message('content.chart.accessible_label'), message('content.chart.fallback')) }}
{{ spec }}
```

</details>

`chart_payload` retorna JSON inerte codificado com segurança. Forneça dados e layout da figura compatíveis com JSON, não uma exportação HTML arbitrária de Plotly. Frames animados necessitam de integração separada no projeto. O runtime descobre pontos de montagem após a confirmação inicial do idioma, em eventos globais de preferência/redimensionamento, quando um runtime tardio fica disponível pela primeira vez ou em um `await UI.plotly.refresh()` explícito após carregamento dinâmico do ponto de montagem/runtime. Mudanças de evidência agendam somente gráficos registrados na raiz de evidência emissora; novas montagens dinâmicas ainda requerem descoberta explícita. Mantenha as especificações imutáveis durante a vida útil de cada montagem. A renderização inicial usa o idioma/tema global já resolvido; a alternativa permanece visível até uma montagem bem-sucedida. A largura fixa de entrada é removida para contêineres responsivos; a altura definida pelo autor é mantida.

<p align="right"><sub><a href="#readme-top">↑ Voltar ao topo</a></sub></p>

---

<a id="translation-and-data-identity"></a>

### Tradução e identidade dos dados

Use os mesmos dicionários `content.*` organizados primeiro por idioma e chaves de mensagens do restante do relatório. Todas as vinculações fornecidas devem existir em ambos os idiomas. `chart_payload` aceita somente campos de apresentação, não dados, intervalos, filtros ou visibilidade. Consulte `LAYOUT_TEXT` e `TRACE_TEXT` para os campos suportados. Títulos de eixos, rótulos de ticks, anotações, títulos/nomes de legenda, templates de hover/texto de traces, rótulos de dropdown, botões de seleção de intervalo e rótulos de slider usam vinculações explícitas. Forneça todos os campos traduzíveis; campos omitidos são invariantes e não serão inferidos. Tokens Plotly `%{x}`, `%{text}`, `%{y:.2f}` permanecem intocados pelo formatador compartilhado de mensagens. Use valores estáveis de categoria com `tickvals`/`ticktext` traduzido e `text` de apresentação por ponto com `%{text}` em hover; não substitua IDs de categoria subjacentes. Legendas de gráficos pie/sunburst que derivam rótulos diretamente dos dados, argumentos de menus dinâmicos que carregam valores localizados e figuras animadas necessitam integração explícita no nível do projeto, em vez de reescrever identidades dos dados. Campos escalares exigem chaves de mensagens escalares; ticktext exige um array. Comprimentos dos arrays são conferidos em relação a tickvals declarados ou coordenadas planas inequívocas dos pontos quando disponíveis. Outras dimensões exigem validação do consumidor. O projeto é responsável pela redação significativa e cobertura de tradução. Reutilize uma chave de mensagem entre ticks, textos dos pontos, nomes das séries ou vinculações de hover quando expressarem o mesmo conceito e formato de apresentação. Mantenha significados distintos e textos de autoria independente separados, mesmo quando o texto atual coincidir. Nunca infira significado compartilhado apenas pela igualdade textual. Nomes estáveis de modelos também podem reutilizar chaves semânticas do projeto, independentes dos gráficos; títulos, rótulos de métricas e formatos de hover específicos de contexto permanecem independentes.

Para a modebar nativa de Plotly e formatação de datas/números, o adaptador carrega a localização brasileira oficial uma vez por meio do cache canônico de recursos JSON e registra uma vez por runtime. Sem payload de idioma por gráfico. Fonte: transcrição JSON de `plotly/plotly.js` v3.3.1, `lib/locales/pt-br.js`, blob upstream `9a85104b0627a11f7f984b2d2ecdec502c2e957d`; [aviso MIT](../LICENSE.pt-BR.md#mit), blob da licença upstream original `13ffac3c942fd6f6e8af7d4e58860bb306db3e2f`. O inglês é o idioma nativo de Plotly. A cobertura de localização upstream é limitada ao seu dicionário; rótulos específicos do projeto usam o dicionário central. Não se introduz uma segunda preferência de tradução.

<p align="right"><sub><a href="#readme-top">↑ Voltar ao topo</a></sub></p>

---

<a id="styling-and-updates"></a>

### Estilos e atualizações

Tokens institucionais definem tipografia, superfícies paper/plot, grade, eixos, legenda, hover, controles e bordas. Paletas analíticas são distintas. `palette` categórica opcional define a colorway a partir de `config/colormaps.json`; vinculações explícitas `colors` resolvem índices categóricos ou listas de índices, ou referências contínuas `colorscale`. Preserve as cores definidas pelo autor a menos que seja fornecida uma vinculação explícita; não recolora indiscriminadamente categorias semânticas. Uma escala contínua permanece a mesma entre temas. `colors` suporta caminhos marker/line/fill e colorscales marker/trace. A semântica dos dados do projeto, codificação redundante e escolha de paleta são definidas no relatório.

Após o `newPlot` inicial, mudanças de tema e texto usam `Plotly.relayout` e `Plotly.restyle` no gráfico existente. Mudanças de idioma da configuração nativa usam `Plotly.react` com dados/layout ativos, não a especificação original. Não ocorrem newPlot, purge, substituição de arrays de dados ou redefinições explícitas de zoom/menu/visibilidade/seleção nas mudanças de tema/idioma. O trabalho é serializado por gráfico e consolidado nas preferências globais mais recentes; uma falha invalida o estado de apresentação registrado para aquele gráfico, não bloqueia os demais e pode ser repetida em uma atualização posterior mesmo quando o usuário retorna à última preferência bem-sucedida. O escopo testado são os gráficos cartesianos e seus controles; verifique cada figura real do projeto e tipos incomuns de gráficos antes da publicação.

<p align="right"><sub><a href="#readme-top">↑ Voltar ao topo</a></sub></p>

---

<a id="validation"></a>

### Validação

Execute `python tests/test_plotly.py` no ambiente existente com Plotly, Jinja2, Playwright e um navegador compatível com Chromium. A suíte carrega o bundle Plotly.js real instalado após o DOM estar pronto; cobre tradução da modebar nativa, hover localizado, paleta do tema, identidades de categorias, alternâncias repetidas, seleção/zoom/menu/visibilidade, isolamento de falhas, largura responsiva e alternativa sem JS. Execute `test_presentation.py` porque o formatador compartilhado exclui a sintaxe nativa `%{...}`. Bike Sharing e Credit Risk Modeling declaram, respectivamente, 16 e 14 especificações gráficas salvas. Revalide traduções dos gráficos, responsividade e disponibilização pública para o lançamento; somente os testes de componentes não estabelecem esses resultados.

O runtime compartilhado opcional é `assets/vendor/plotly/plotly.min.js` (4.1.1, bytes exatos de Plotly.py 7.1.0). `resource_paths(..., plotly_runtime=True)` o seleciona; `copy_resources` exige a mesma seleção. Consumidores devem incluir explicitamente sua URL resolvida. Builds sem gráficos não necessitam do runtime. Os gráficos declarados nos relatórios o selecionam. A licença MIT existente do fornecedor corresponde à licença da tag upstream. O adaptador normaliza o link do logo da modebar do runtime fixado e remove seu ID decorativo repetido de grupo não referenciado após plotagens e redesenhos, sem alterar o código ou identidade visual do fornecedor.

<p align="right"><sub><a href="#readme-top">↑ Voltar ao topo</a></sub></p>

---

<a id="editorial-chart-composition"></a>

### Composição editorial de gráficos

Gráficos preparados de relatório renderizam seu rótulo localizado como o Analytical Subheading externo canônico. O adaptador suprime o título interno duplicado de Plotly para essa variante.

O argumento editorial opcional de chart() habilita a mesma apresentação em outras composições.

Gráficos editoriais consomem o fundo da seção e a tipografia Inter canônica. Paletas científicas e todos os dados de traces permanecem inalterados.

A geometria inicial reserva espaços separados para a modebar nativa, legenda e controles de intervalo/atualização. O adaptador não remove controles nativos nem reescreve seus argumentos.

Eixos usam margens automáticas. Barras horizontais categóricas simples adaptam a quebra dos rótulos, as margens e a altura à largura real do contêiner, sem alterar os valores das categorias nem as barras de erro. Todos os gráficos editoriais usam a largura real do contêiner; layouts estreitos reduzem margens, empilham seletores de intervalo e menus nativos e rotacionam rótulos dos mapas de calor conforme necessário. Uma escala de cores nativa mantém orientação horizontal estável abaixo da plotagem em todas as larguras para evitar artefatos do Plotly 4.1.1 ao trocar a orientação. Atualizações de geometria não alteram intervalos, valores, visibilidade ou seleção do menu. A área visível mantém a contenção do transbordamento como fallback, sem largura mínima imposta.

A geometria é estabelecida no momento da montagem e adaptada quando a largura muda. As atualizações existentes de tema e idioma preservam o estado ativo de Plotly e não redefinem intervalos, visibilidade ou seleções. A geometria editorial é medida após qualquer atualização assíncrona do idioma nativo; a largura registrada é a largura aplicada, e mudanças durante a atualização são reconciliadas.

O espaço exato dos controles, a quebra de linhas da legenda, os rótulos localizados e o comportamento responsivo exigem validação visual integrada final.

Títulos editoriais são centralizados acima da área visível do gráfico. A geometria superior é compacta e reserva linhas separadas para legendas e controles; o preenchimento nativo hover/ativo de menus é mapeado para o destaque do tema e texto sobre destaque na folha de estilos canônica (runtime fixado do fornecedor). Gráficos compactos da Landing preservam sua própria geometria.

Cores de estado de menus nativos: o preenchimento ativo do fornecedor é mapeado para o destaque somente fora de hover. Hover usa tokens de superfície/texto como par; a seta do cabeçalho sempre usa o token de texto do tema. Teste as transições reais do ponteiro nos dois temas, incluindo a opção ativa.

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
