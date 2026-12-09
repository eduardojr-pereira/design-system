<a id="readme-top"></a>

<p align="center"><a href="../README.pt-BR.md#technical-documentation">← Documentação Técnica</a> | <a href="./report_sections.md">Read in English</a></p>

<div align="center">

# Seções de relatório

*Seções reutilizáveis de relatório, conclusões, referências e navegação de evidências.*

</div>

<div align="center">

[Slot de conteúdo genérico](#generic-content-slot) · [Conclusão e expansíveis reutilizáveis](#conclusion-and-reusable-disclosure) · [Artifact Explorer](#artifact-explorer)  
[Referências](#references) · [Verificação](#verification) · [Contato](#contact)

</div>

---

Carregue recursos de `config/ui.json` na ordem canônica; use `tools/presentation.py` para referências de mensagens compartilhadas e de conteúdo. Não é necessário um estado de preferências, dicionário ou construtor de páginas específico do relatório. Cada texto visível específico do projeto deve ser uma referência `message('content.…')`, exceto evidências invariantes (nomes de arquivos, identificadores de formato, dados de origem). Textos técnicos/valores CSV são exibidos como produzidos, sem tradução automática. Não vincule texto traduzido a um elemento pai que contenha controles ou marcação filha.

<p align="right"><sub><a href="#readme-top">↑ Voltar ao topo</a></sub></p>

---

<a id="generic-content-slot"></a>

### Slot de conteúdo genérico

`report_sections.section(section, level=2, navigable=none)` compõe o título canônico e o wrapper da seção com conteúdo do chamador. O serviço de conteúdo do relatório prepara chaves de seção, artefatos e especificações de gráficos a partir de metadados do projeto. Conclusion, Outputs e References consomem o mesmo descritor (id, chave do título e chave opcional da descrição); o wrapper é responsável pelo título e atributo de navegação. Com navigable=none, o descritor determina a navegação (padrão true). Composições internas podem definir navigable=false e level=3. Outputs usa a descrição alternativa compartilhada quando nenhuma é declarada. Títulos, conclusões, prévias de evidências, resumos de validação e grupos de referências declaram o perfil de movimento editorial compartilhado nos contêineres externos. Consulte [o contrato do consumidor](report_content.pt-BR.md).

<p align="right"><sub><a href="#readme-top">↑ Voltar ao topo</a></sub></p>

---

<a id="conclusion-and-reusable-disclosure"></a>

### Conclusão e expansíveis reutilizáveis

`report_sections.conclusion(descriptor,items,limitations=none,next_steps=none,level=2,navigable=none, columns=1)` renderiza o título de seção compartilhado e as linhas expansíveis nativas. Forneça itens `{label,comment,body}` não vazios; `body` é uma lista de parágrafos analíticos localizados. A composição padrão de uma coluna utiliza seleção exclusiva e um `comment` localizado permanentemente visível. Com `columns=2`, as linhas são independentes e os comentários aparecem dentro do corpo expandido. Todas as linhas começam fechadas. Mudanças de idioma e tema não reconstroem a lista. `beyond_results(id,limitations=none,next_steps=none,level=3)` compõe um bloco estático opcional com referências localizadas a parágrafos de Limitations e itens localizados de lista não ordenada para Next Steps. Ambas as colunas compartilham a grade canônica e se empilham quando estreitas. Nenhuma coluna usa controles expansíveis. Omita blocos vazios. Outputs é uma seção opcional separada após Conclusion e antes de References; não utiliza expansível.

Linhas indexadas reutilizáveis, Search-to-X e controles de busca são documentados em [expansíveis](disclosure.pt-BR.md). O relatório compõe essas primitivas; não é responsável por seu estado, tratamento de eventos ou estilos.

O layout de expansíveis da conclusão e as divisórias de títulos específicos dos relatórios pertencem a `styles/report_sections.css`; estado, busca e animação genéricos permanecem em `styles/disclosure.css`.

<p align="right"><sub><a href="#readme-top">↑ Voltar ao topo</a></sub></p>

---

<a id="artifact-explorer"></a>

### Artifact Explorer

Use `tools/artifact_preview.py:prepare_artifact(root,relative,allowed,label=None)` para cada arquivo explicitamente autorizado. O serviço de conteúdo do relatório fornece os caminhos relativos permitidos exatos, a raiz confiável de publicação, a URL local resolvida segura e IDs únicos de componentes; nunca deve expor entradas privadas ou construir URLs a partir de query strings. Sem enumeração automática de pastas. Esse auxiliar aceita somente arquivos regulares, dentro da raiz, que não sejam links simbólicos, e utiliza o mesmo contrato de caminhos portáveis de `routing.path_name`: letras ASCII, dígitos, underscores, hífens e segmentos separados por pontos únicos. Espaços, nomes não ASCII, codificação percentual e segmentos inseguros são rejeitados antes da prévia; nenhum arquivo de origem é renomeado. O caminho retornado é relativo à raiz de publicação; resolva-o com `routing.relative_href` para um relatório. O relatório não busca nem executa texto arbitrário. PNG/JPEG/SVG usam elementos de imagem (SVG nunca inline ou object); CSV usa tabela semântica de até cinco linhas de dados e 12 colunas; TXT e JSON exibem código-fonte UTF-8 inerte. Leituras de texto são limitadas a 64 KiB e células CSV a 300 caracteres. Prévias truncadas são identificadas; formatos inválidos/não suportados, incluindo PDF, recebem alternativa localizada de download. Não é fornecido leitor de PDF embutido independente do navegador. Somente evidências autorizadas para download podem entrar neste componente; o builder deve garantir tipos MIME seguros e que nenhum documento ativo seja exposto inline. Uma imagem ausente possui alternativa localizada. Textos alternativos das imagens e rótulos das prévias textuais reutilizam o título do artefato (ou nome do arquivo quando não há título declarado). Links de download combinam a ação localizada com esse título por referências acessíveis nativas; o texto visível e a URL do arquivo original permanecem inalterados; o SVG canônico de download (`navigation.arrow('download')`) fornece o movimento compartilhado em hover/foco, sem superfície de botão. Nenhuma prévia gera novos resultados ou edita dados de origem.

`outputs(descriptor,files,level=2,navigable=none)` compõe um título canônico de seção independente e `artifact_explorer(id,files,level=3)`. Objetos de artefatos preparados podem fornecer `title`, `label` (descrição), `type` e `category` localizados; `path` preserva a identidade original. Opções de tipo e contagens derivam dos arquivos declarados, com o primeiro tipo inicialmente selecionado; opções de categoria são opcionais e definidas pelo consumidor com uma opção All quando há pelo menos duas categorias distintas. Não duplique tipos de artefato como categorias. Tipos compartilhados de artefatos usam `shared.artifacts.figures`, `shared.artifacts.tables` e `shared.artifacts.metrics`; os rótulos de categorias permanecem sob responsabilidade do consumidor. A navegação compartilhada é responsável pela seleção dos filtros; o explorador combina tipo, categoria e busca bilíngue, incluindo caminho/nome/formato originais. A grade editorial 4/8 usa rolagem local da lista e empilhamento responsivo. Selecionar um item atualiza sua prévia. Quando o painel selecionado se torna visível, os keyframes compartilhados de entrada oferecem uma transição curta com tokens existentes, sem atrasar a seleção, modificar a altura natural do layout ou repetir a animação de uma seleção inalterada. Movimento reduzido e links sem aprimoramento permanecem estáticos. A filtragem recupera a última seleção explícita do tipo ativo quando visível; caso contrário, mantém uma prévia visível ou seleciona o primeiro artefato correspondente. Prévias automáticas nunca sobrescrevem essa preferência; uma nova seleção explícita a substitui. As preferências se limitam à instância atual da página. Sem resultados, nenhuma prévia é exibida. Close/Escape limpam explicitamente a consulta; mudanças de idioma/tema preservam item selecionado, consulta, expansão da busca e filtros ativos. Sem JavaScript, os controles de busca e filtragem ficam ocultos e todos os links de prévia/download são acessíveis por âncoras nativas. Sem biblioteca adicional.

<p align="right"><sub><a href="#readme-top">↑ Voltar ao topo</a></sub></p>

---

<a id="references"></a>

### Referências

`references(descriptor,sources=none,topics=none,methods=none,level=2,navigable=none)` é estático, opcional e usa a grade editorial (5/7 quando ambos os grupos existem) com uma divisória canônica, sem superfícies decorativas. `sources` aceita `{label,href,description?,licenses?,overview?}`; somente links reais de licença de datasets, métricas opcionais de visão geral do dataset no formato compartilhado de métricas. `topics` aceita `{label,href}` localizados para áreas oficiais da Knowledge Base; links diagonais compartilhados com cor neutra em repouso. `methods` é uma lista de referências localizadas renderizadas pelas etiquetas monocromáticas de métodos existentes. Technical References ocupa a largura total sem fontes de dados, e todas as colunas se empilham no breakpoint mobile compartilhado. Sem abas, rotação, duplicação de tecnologias ou bloco separado de reprodutibilidade. Notebook e Documentation permanecem no Hero. O builder valida destinos locais e fragmentos; destinos externos e escopo de licenças dos datasets exigem verificação explícita do consumidor antes da publicação.

<p align="right"><sub><a href="#readme-top">↑ Voltar ao topo</a></sub></p>

---

<a id="verification"></a>

### Verificação

Execute `python tests/test_report_sections.py` e `python tests/test_interactive.py` com o ambiente canônico. Os testes cobrem prévias limitadas e rejeição de caminhos, inicialização bilíngue e preservação de estado, alternativas localizadas e rótulos acessíveis, acesso sem scripts, movimento reduzido, contenção em mobile e regressões de busca no catálogo. O cenário de teste usa evidências sintéticas. Verifique os relatórios reais e as URLs públicas separadamente dos cenários sintéticos.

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
