<a id="readme-top"></a>

<a id="english"></a>

<div align="center">

# Report sections

<p align="center"><a href="../README.md#technical-documentation">← Technical Documentation</a> | <a href="#portugues">Ler em português</a></p>

*Reusable report sections, conclusions, references and evidence navigation.*

</div>

<div align="center">

[Generic content slot](#generic-content-slot) · [Conclusion and reusable disclosure](#conclusion-and-reusable-disclosure) · [Evidence downloads](#evidence-downloads) · [References](#references) · [Verification](#verification)

</div>

---

Load resources from `config/ui.json` in canonical order; use `tools/presentation.py` for shared and content message references. No report-specific preference, dictionary, or page builder is required. Every project-specific visible string must be a `message('content.…')` reference except invariant evidence (filenames, format identifiers, source data). Technical text/CSV values are displayed as authored, not machine-translated. Do not bind translation text to a parent containing controls or child markup.

---

<a id="generic-content-slot"></a>

### Generic content slot

`report_sections.section(section, level=2, navigable=none)` composes the canonical heading and section wrapper with caller content. The report content service prepares section keys, artifacts and chart specifications from project-owned metadata. Conclusion and References consume the same descriptor (id, title key and optional description key); the wrapper owns the heading and navigation attribute. With navigable=none, the descriptor determines navigation (default true). Nested compositions may set navigable=false and level=3. Report headings, conclusions, evidence downloads, validation summaries and reference groups declare the shared editorial motion profile on their outer wrappers. See [the consumer contract](report_content.md#english).

---

<a id="conclusion-and-reusable-disclosure"></a>

### Conclusion and reusable disclosure

`report_sections.conclusion(descriptor,items,limitations=none,next_steps=none,level=2,navigable=none, columns=1)` renders the shared section heading and native disclosure rows. Supply nonempty `{label,comment,body}` items; `body` is a list of localized analytical paragraphs. The default one-column composition uses exclusive selection and a permanently visible localized `comment`. With `columns=2`, comments appear inside the expanded body. Both variants use the default native details group name `ui-content-disclosure`, so rows with that name are mutually exclusive in browsers that support named groups. All rows start closed; no row is required to remain open. Locale and theme changes do not reconstruct the list.

`beyond_results(id,limitations=none,next_steps=none,level=3)` composes a static optional block with localized paragraph references for Limitations and localized unordered list items for Next Steps.

Both columns share the canonical grid and stack when narrow. Neither column uses disclosure controls. Omit empty blocks.

Reusable indexed rows, Search-to-X and search controls are documented in [disclosure](disclosure.md#english). The report composes these primitives; it does not own their state, event handling or styles.

Report-specific conclusion disclosure layout and heading separators belong to `styles/report_sections.css`; generic disclosure state, search and animation remain in `styles/disclosure.css`.

---

<a id="evidence-downloads"></a>

### Evidence downloads

Place native download links in the scientific section they support. The builder validates explicit resource declarations, regular in-root files, portable paths and local destinations. Use the prepared `report.files` or `report.artifacts` URL; do not enumerate directories, publish private inputs or generate new evidence in the report. Files remain byte-identical to their declared sources. No preview or explorer runtime is required.

---

<a id="references"></a>

### References

`references(descriptor,sources=none,topics=none,methods=none,level=2,navigable=none)` is static, optional and uses the editorial grid (5/7 when both groups exist) with a canonical divider, without decorative surfaces.

`sources` accepts `{label,href,description?,licenses?,note?,overview?}`; actual dataset license links only, optional dataset overview metrics in the shared metric format. `topics` accepts localized `{label,href}` for official Knowledge Base areas; shared diagonal links with neutral rest colour. `methods` is a list of localized references rendered by the existing monochrome method tags.

Technical References occupies full width without data sources, and all columns stack at the shared mobile breakpoint. No tabs, rotation, technology duplication or separate reproducibility block. Notebook and Documentation remain in Hero. The builder validates local destinations and fragments; external destinations and dataset license scope require explicit consumer verification before publication. An optional localized `note` appears after the license badges and before the dataset overview.

---

<a id="verification"></a>

### Verification

Run `python tests/test_report_sections.py` and `python tests/test_interactive.py` with the canonical environment. Tests cover path rejection, authorized downloads, bilingual startup and state preservation, localized fallback and accessible labels, no-script access, reduced motion, mobile containment, and catalogue search regressions. The fixture uses synthetic evidence. Verify real project reports and public URLs separately from synthetic fixtures.

---

<a id="readme-top-pt-br"></a>

<a id="portugues"></a>

<div align="center">

# Seções de relatório

<p align="center"><a href="../README.pt-BR.md#technical-documentation">← Documentação Técnica</a> | <a href="#english">Read in English</a></p>

*Seções reutilizáveis de relatório, conclusões, referências e navegação de evidências.*

</div>

<div align="center">

[Slot de conteúdo genérico](#generic-content-slot-pt-br) · [Conclusão e expansíveis reutilizáveis](#conclusion-and-reusable-disclosure-pt-br) · [Downloads de evidências](#evidence-downloads-pt-br) · [Referências](#references-pt-br) · [Verificação](#verification-pt-br)

</div>

---

Carregue recursos de `config/ui.json` na ordem canônica; use `tools/presentation.py` para referências de mensagens compartilhadas e de conteúdo. Não é necessário um estado de preferências, dicionário ou construtor de páginas específico do relatório. Cada texto visível específico do projeto deve ser uma referência `message('content.…')`, exceto evidências invariantes (nomes de arquivos, identificadores de formato, dados de origem). Textos técnicos/valores CSV são exibidos como produzidos, sem tradução automática. Não vincule texto traduzido a um elemento pai que contenha controles ou marcação filha.

---

<a id="generic-content-slot-pt-br"></a>

### Slot de conteúdo genérico

`report_sections.section(section, level=2, navigable=none)` compõe o título canônico e o wrapper da seção com conteúdo do chamador. O serviço de conteúdo do relatório prepara chaves de seção, artefatos e especificações de gráficos a partir de metadados do projeto. Conclusion e References consomem o mesmo descritor (id, chave do título e chave opcional da descrição); o contêiner define o título e o atributo de navegação. Com `navigable=none`, o descritor determina a navegação (padrão `true`). Composições internas podem definir navigable=false e level=3. Títulos, conclusões, downloads de evidências, resumos de validação e grupos de referências declaram o perfil de movimento editorial compartilhado nos contêineres externos. Consulte [o contrato do consumidor](report_content.md#portugues).

---

<a id="conclusion-and-reusable-disclosure-pt-br"></a>

### Conclusão e expansíveis reutilizáveis

`report_sections.conclusion(descriptor,items,limitations=none,next_steps=none,level=2,navigable=none, columns=1)` renderiza o título de seção compartilhado e as linhas expansíveis nativas. Forneça itens `{label,comment,body}` não vazios; `body` é uma lista de parágrafos analíticos localizados. A composição padrão de uma coluna utiliza seleção exclusiva e um `comment` localizado permanentemente visível. Com `columns=2`, os comentários aparecem dentro do corpo expandido. Ambas as variantes usam o nome padrão `ui-content-disclosure` nos elementos details; portanto, linhas com esse nome são mutuamente exclusivas nos navegadores que suportam grupos nomeados. Todas começam fechadas; nenhuma precisa permanecer aberta. Mudanças de idioma e tema não reconstroem a lista.

`beyond_results(id,limitations=none,next_steps=none,level=3)` compõe um bloco estático opcional com referências localizadas a parágrafos de Limitations e itens localizados de lista não ordenada para Next Steps.

Ambas as colunas compartilham a grade canônica e se empilham quando estreitas. Nenhuma coluna usa controles expansíveis. Omita blocos vazios.

Linhas indexadas reutilizáveis, Search-to-X e controles de busca são documentados em [expansíveis](disclosure.md#portugues). O relatório compõe essas primitivas; não é responsável por seu estado, tratamento de eventos ou estilos.

O layout de expansíveis da conclusão e as divisórias de títulos específicos dos relatórios pertencem a `styles/report_sections.css`; estado, busca e animação genéricos permanecem em `styles/disclosure.css`.

---

<a id="evidence-downloads-pt-br"></a>

### Downloads de evidências

Distribua links nativos de download nas seções científicas correspondentes. O builder valida as declarações explícitas de recursos, arquivos regulares na raiz autorizada, caminhos portáveis e destinos locais. Utilize a URL preparada de `report.files` ou `report.artifacts`; não enumere pastas, publique insumos privados ou gere novas evidências no relatório. Os arquivos permanecem idênticos às fontes declaradas. Nenhum runtime de prévia ou explorador é necessário.

---

<a id="references-pt-br"></a>

### Referências

`references(descriptor,sources=none,topics=none,methods=none,level=2,navigable=none)` é estático, opcional e usa a grade editorial (5/7 quando ambos os grupos existem) com uma divisória canônica, sem superfícies decorativas.

`sources` aceita `{label,href,description?,licenses?,note?,overview?}`; somente links reais de licença de datasets, métricas opcionais de visão geral do dataset no formato compartilhado de métricas. `topics` aceita `{label,href}` localizados para áreas oficiais da Knowledge Base; links diagonais compartilhados com cor neutra em repouso. `methods` é uma lista de referências localizadas renderizadas pelas etiquetas monocromáticas de métodos existentes.

Technical References ocupa a largura total sem fontes de dados, e todas as colunas se empilham no breakpoint mobile compartilhado. Sem abas, rotação, duplicação de tecnologias ou bloco separado de reprodutibilidade. Notebook e Documentation permanecem no Hero. O builder valida destinos locais e fragmentos; destinos externos e escopo de licenças dos datasets exigem verificação explícita do consumidor antes da publicação. A nota opcional localizada (`note`) aparece após os badges de licença e antes da visão geral do dataset.

---

<a id="verification-pt-br"></a>

### Verificação

Execute `python tests/test_report_sections.py` e `python tests/test_interactive.py` com o ambiente canônico. Os testes cobrem rejeição de caminhos, downloads autorizados, inicialização bilíngue e preservação de estado, alternativas localizadas e rótulos acessíveis, acesso sem scripts, movimento reduzido, contenção em telas móveis e regressões de busca no catálogo. O cenário de teste usa evidências sintéticas. Verifique os relatórios reais e as URLs públicas separadamente dos cenários sintéticos.
