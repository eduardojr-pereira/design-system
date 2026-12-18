<a id="readme-top"></a>

<p align="center"><a href="../README.pt-BR.md#technical-documentation">← Documentação Técnica</a> | <a href="./report_sections.md">Read in English</a></p>

<div align="center">

# Seções de relatório

*Seções reutilizáveis de relatório, conclusões, referências e navegação de evidências.*

</div>

<div align="center">

[Slot de conteúdo genérico](#generic-content-slot) · [Conclusão e expansíveis reutilizáveis](#conclusion-and-reusable-disclosure) · [Downloads de evidências](#evidence-downloads)  
[Referências](#references) · [Verificação](#verification) · [Contato](#contact)

</div>

---

Carregue recursos de `config/ui.json` na ordem canônica; use `tools/presentation.py` para referências de mensagens compartilhadas e de conteúdo. Não é necessário um estado de preferências, dicionário ou construtor de páginas específico do relatório. Cada texto visível específico do projeto deve ser uma referência `message('content.…')`, exceto evidências invariantes (nomes de arquivos, identificadores de formato, dados de origem). Textos técnicos/valores CSV são exibidos como produzidos, sem tradução automática. Não vincule texto traduzido a um elemento pai que contenha controles ou marcação filha.

<p align="right"><sub><a href="#readme-top">↑ Voltar ao topo</a></sub></p>

---

<a id="generic-content-slot"></a>

### Slot de conteúdo genérico

`report_sections.section(section, level=2, navigable=none)` compõe o título canônico e o wrapper da seção com conteúdo do chamador. O serviço de conteúdo do relatório prepara chaves de seção, artefatos e especificações de gráficos a partir de metadados do projeto. Conclusion e References consomem o mesmo descritor (id, chave do título e chave opcional da descrição); o wrapper é responsável pelo título e atributo de navegação. Com navigable=none, o descritor determina a navegação (padrão true). Composições internas podem definir navigable=false e level=3. Títulos, conclusões, downloads de evidências, resumos de validação e grupos de referências declaram o perfil de movimento editorial compartilhado nos contêineres externos. Consulte [o contrato do consumidor](report_content.pt-BR.md).

<p align="right"><sub><a href="#readme-top">↑ Voltar ao topo</a></sub></p>

---

<a id="conclusion-and-reusable-disclosure"></a>

### Conclusão e expansíveis reutilizáveis

`report_sections.conclusion(descriptor,items,limitations=none,next_steps=none,level=2,navigable=none, columns=1)` renderiza o título de seção compartilhado e as linhas expansíveis nativas. Forneça itens `{label,comment,body}` não vazios; `body` é uma lista de parágrafos analíticos localizados. A composição padrão de uma coluna utiliza seleção exclusiva e um `comment` localizado permanentemente visível. Com `columns=2`, as linhas são independentes e os comentários aparecem dentro do corpo expandido. Todas as linhas começam fechadas. Mudanças de idioma e tema não reconstroem a lista. `beyond_results(id,limitations=none,next_steps=none,level=3)` compõe um bloco estático opcional com referências localizadas a parágrafos de Limitations e itens localizados de lista não ordenada para Next Steps. Ambas as colunas compartilham a grade canônica e se empilham quando estreitas. Nenhuma coluna usa controles expansíveis. Omita blocos vazios.

Linhas indexadas reutilizáveis, Search-to-X e controles de busca são documentados em [expansíveis](disclosure.pt-BR.md). O relatório compõe essas primitivas; não é responsável por seu estado, tratamento de eventos ou estilos.

O layout de expansíveis da conclusão e as divisórias de títulos específicos dos relatórios pertencem a `styles/report_sections.css`; estado, busca e animação genéricos permanecem em `styles/disclosure.css`.

<p align="right"><sub><a href="#readme-top">↑ Voltar ao topo</a></sub></p>

---

<a id="evidence-downloads"></a>

### Downloads de evidências

Distribua links nativos de download nas seções científicas correspondentes. O builder valida as declarações explícitas de recursos, arquivos regulares na raiz autorizada, caminhos portáveis e destinos locais. Utilize a URL preparada de `report.files` ou `report.artifacts`; não enumere pastas, publique insumos privados ou gere novas evidências no relatório. Os arquivos permanecem idênticos às fontes declaradas. Nenhum runtime de prévia ou explorador é necessário.

<p align="right"><sub><a href="#readme-top">↑ Voltar ao topo</a></sub></p>

---

<a id="references"></a>

### Referências

`references(descriptor,sources=none,topics=none,methods=none,level=2,navigable=none)` é estático, opcional e usa a grade editorial (5/7 quando ambos os grupos existem) com uma divisória canônica, sem superfícies decorativas. `sources` aceita `{label,href,description?,licenses?,note?,overview?}`; somente links reais de licença de datasets, métricas opcionais de visão geral do dataset no formato compartilhado de métricas. `topics` aceita `{label,href}` localizados para áreas oficiais da Knowledge Base; links diagonais compartilhados com cor neutra em repouso. `methods` é uma lista de referências localizadas renderizadas pelas etiquetas monocromáticas de métodos existentes. Technical References ocupa a largura total sem fontes de dados, e todas as colunas se empilham no breakpoint mobile compartilhado. Sem abas, rotação, duplicação de tecnologias ou bloco separado de reprodutibilidade. Notebook e Documentation permanecem no Hero. O builder valida destinos locais e fragmentos; destinos externos e escopo de licenças dos datasets exigem verificação explícita do consumidor antes da publicação. A nota opcional localizada (`note`) aparece após os badges de licença e antes da visão geral do dataset.

<p align="right"><sub><a href="#readme-top">↑ Voltar ao topo</a></sub></p>

---

<a id="verification"></a>

### Verificação

Execute `python tests/test_report_sections.py` e `python tests/test_interactive.py` com o ambiente canônico. Os testes cobrem rejeição de caminhos, downloads autorizados, inicialização bilíngue e preservação de estado, alternativas localizadas e rótulos acessíveis, acesso sem scripts, movimento reduzido, contenção em mobile e regressões de busca no catálogo. O cenário de teste usa evidências sintéticas. Verifique os relatórios reais e as URLs públicas separadamente dos cenários sintéticos.

<p align="right"><sub><a href="#readme-top">↑ Voltar ao topo</a></sub></p>

---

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
