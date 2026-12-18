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

O notebook é responsável por cada figura Plotly nativa e pelos resultados analíticos. O report carrega o JSON em inglês e o JSON traduzido PT-BR pelos caminhos declarados. Não há necessidade de schema gráfico intermediário nem adaptador de notebook.

<a id="integration-contract"></a>
### Contrato de integração

Use Plotly Python no notebook, mostre as figuras pertinentes e exporte JSON nativo com `paper_bgcolor` e `plot_bgcolor` transparentes. Declare o caminho EN em `project.json`; o arquivo PT-BR correspondente fica no subdiretório `pt-BR/`. O consumidor existente `ProjectEvidence.chart()` valida os arquivos e os codifica como JSON inerte. O report utiliza `p.prepared_chart(spec)` (ver [contrato de reports](report_content.pt-BR.md)). O builder seleciona o runtime local compartilhado quando há gráficos declarados. Não exige CDN.

<a id="translation-and-data-identity"></a>
### Tradução e identidade dos dados

Mensagens de interface compartilhadas pertencem a `config/translations.json` do Design System (inclusive o aviso de gráfico indisponível). Rótulos científicos específicos permanecem no `translations.json` existente de cada projeto, preservando contexto e proveniência. Não crie outro dicionário nem centralize rótulos sem relação apenas porque seus textos coincidem. As duas figuras nativas são os insumos do runtime; os catálogos são as fontes de tradução.

Use os catálogos de mensagens existentes para produzir somente a variante linguística faltante. Traduza textos de apresentação, preservando valores analíticos, IDs de categorias, ordem de traces, customdata, cores e parâmetros de interação. Preserve os tokens de hover. O navegador usa as duas figuras nativas e aplica diferenças de texto pelas APIs do Plotly. Não é necessária variante por tema.

<a id="styling-and-updates"></a>
### Estilo e atualizações

O runtime segue as preferências existentes de idioma e tema. No fluxo padrão, gráficos compactos usam `staticPlot: true`. Após `Plotly.newPlot()`, o adaptador utiliza `Plotly.react()`, `Plotly.relayout()` e `Plotly.restyle()` para idioma e contraste. As figuras permanecem transparentes e as cores científicas são preservadas. O título visível vem do cabeçalho da seção. No fluxo padrão, o redimensionamento é nativo e as atualizações são serializadas por figura. Valide a preservação da seleção, intervalos, menus e visibilidade antes da publicação.

Nas montagens editoriais com problemas comprovados de largura, o adaptador compõe o layout nativo do idioma vigente antes da renderização na largura medida. Redistribui margens, legendas e escalas visíveis de heatmaps em montagens de até 480 px; a figura de sensibilidade mantém os quatro painéis em ordem vertical nas montagens estreitas. A reconstrução nativa limpa restaura o layout autoral largo e preserva intervalos cartesianos explícitos, visibilidade dos traces, pontos selecionados e modo de arraste. Rótulos categóricos estreitos podem quebrar linha entre palavras existentes; o texto localizado original e os arrays científicos permanecem intactos. Montagens compactas e não afetadas usam o fluxo padrão. Valide transições e estado interativo antes da publicação.

<a id="validation"></a>
### Validação

Execute `python -B tools/check_schemas.py --source <portfolio>` para validar figuras nativas, `python -B tests/test_report_content.py` para controles do consumidor e `python -B tests/test_plotly.py` com o navegador configurado para regressão real. O runtime opcional compartilhado é `assets/vendor/plotly/plotly.min.js` (4.1.1, bytes de Plotly.py 7.1.0); ver [licença MIT](../LICENSE.pt-BR.md#mit). A validação de schema verifica a estrutura. Confira a equivalência científica separadamente, comparando valores, ordem dos traços e identificadores entre idiomas.

<a id="editorial-chart-composition"></a>
### Composição editorial de gráficos

Use o cabeçalho de seção e a montagem gráfica existentes. Preserve o fallback acessível, evite títulos duplicados e valide telas estreitas, rótulos densos e controles nativos. Sem cards adicionais ou cópias por tema.

Para a modebar nativa de Plotly e formatação de datas/números, o adaptador carrega a localização brasileira oficial uma vez por meio do cache canônico de recursos JSON e registra uma vez por runtime. Sem payload de idioma por gráfico. Fonte: transcrição JSON de `plotly/plotly.js` v3.3.1, `lib/locales/pt-br.js`, blob upstream `9a85104b0627a11f7f984b2d2ecdec502c2e957d`; [aviso MIT](../LICENSE.pt-BR.md#mit), blob da licença upstream original `13ffac3c942fd6f6e8af7d4e58860bb306db3e2f`. O inglês é o idioma nativo de Plotly. A cobertura de localização upstream é limitada ao seu dicionário; rótulos específicos do projeto usam o dicionário central. Não se introduz uma segunda preferência de tradução.

<a id="contact"></a>

<!-- EP-FOOTER:START -->
### Contato

<div align="center">

<a href="https://eduardojr-pereira.github.io/data-science-portfolio/"><img src="https://raw.githubusercontent.com/eduardojr-pereira/design-system/main/assets/logos/logo_initials.png" alt="EP logo" height="90"></a>

Vamos nos conectar e trocar ideias e oportunidades.

<a href="mailto:eduardojr.pereira@gmail.com"><img src="https://raw.githubusercontent.com/eduardojr-pereira/design-system/main/assets/icons/gmail_icon.svg" alt="Email" height="27"></a>&nbsp;&nbsp;
<a href="https://www.linkedin.com/in/eduardo-jr-pereira/"><img src="https://raw.githubusercontent.com/eduardojr-pereira/design-system/main/assets/icons/linkedin_icon.svg" alt="LinkedIn" height="27"></a>&nbsp;&nbsp;
<a href="https://github.com/eduardojr-pereira"><img src="https://raw.githubusercontent.com/eduardojr-pereira/design-system/main/assets/icons/github_icon.svg" alt="GitHub" height="27"></a>&nbsp;&nbsp;
<a href="https://discord.com/users/533043855122235393"><img src="https://raw.githubusercontent.com/eduardojr-pereira/design-system/main/assets/icons/discord_icon.svg" alt="Discord" height="27"></a>

</div>

<!-- EP-FOOTER:END -->
