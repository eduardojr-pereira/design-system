<a id="readme-top"></a>

<a id="english"></a>

<div align="center">

# Project catalog and metadata

<p align="center"><a href="../README.md#technical-documentation">← Technical Documentation</a> | <a href="#portugues">Ler em português</a></p>

*Project registration, metadata and catalog validation.*

</div>

<div align="center">

[Ownership](#ownership) · [Validation](#validation)

</div>

---

<a id="ownership"></a>

### Ownership

The consumer `config/registry.json` uses schema v3: `schema_version`, `legal` and the ordered `collections`, `topics`, `domains` and `projects` lists. Each entry requires `id`, `source_path`, `collection_id` and `published`. An omitted `route` resolves to `<source_path>/reports/index.html`; an explicit route preserves an independent public destination. Null is not a route. Before relocating a published project's source, explicitly retain its existing public route if the default would change it. Identity is independent of source location, collection and public URL. `published` selects build inclusion, not deployment authorization. `featured_order` may be omitted (equivalent to null) or a unique positive integer; only included projects may be featured. The `projects` order controls the catalog independently of feature order. Optional `landing_card` owns bilingual card title and subtitle independently of report metadata. No implicit directory discovery. Each collection declares `id`, a bilingual singular `label` and a bilingual `filter_label`. Cards and reports consume the same `label`; filters consume the declared editorial variant. Unknown, duplicate or reserved (`all`) IDs are rejected.

The optional `landing_card` object contains two bilingual values, `title` and `subtitle`, used only for catalog presentation. Original project metadata remains authoritative for report content and search. Unknown fields, missing locales and empty translations are rejected.

Registry v3 defines `domains`, a flat ordered list of IDs and bilingual labels. Each project may declare `primary_domain_id` (known ID or null; omission means unclassified) and `secondary_domain_ids` (unique known IDs, excluding the primary; omission means an empty list). No domain is inferred from the collection, topics or technologies. Areas uses their union across included projects; professional counts, if implemented, must use only the primary, counting unclassified projects separately. Topics and technologies remain independent. New domains are data, not Builder branches.

Each included project has `project.json` (schema v4): static `title`, optional `subtitle` (omission or null), and `description` references to `translations.json`, topic references (`topic_ids`), canonical technology IDs, optional bilingual `documentation` paths (defaults to `README.md` and `README.pt-BR.md`; an explicit override must provide both locales) and optional `notebooks` (ordered array of unique relative notebook paths; omission normalizes to `[]`, null is invalid). The project owns these metadata, not Design System. Technology definitions and ordering belong to `config/badges.json` and `tools/badge_catalog.py`; no duplicate visual metadata. The `topics` registry in `config/registry.json` owns unique IDs, bilingual labels and filter order. `topic_ids` contains only known, nonduplicated IDs; labels are resolved in memory. Topics remain available in textual search and project presentation. `en` and `pt-BR` are both mandatory. Documentation and notebook paths are relative to the project and identify existing files; a reference is not authorization to publish its contents.

`tools/catalog.py` validates registry and metadata structural and semantic contracts, registered paths, JSON uniqueness, locale parity, canonical technology IDs and file references. Generic JSON, field, bilingual value and local-file validation are supplied by [validation.py](validation.md#english); project schemas and registry policy stay in the catalog. It returns ordered validated records to the [builder](builder.md#english). Unknown fields, duplicates, traversal and symlinks are rejected. It resolves canonical report routes according to the registry contract, but does not copy assets, render pages or execute analytical code. The builder and routing module validate declared page routes and report section navigation. For real reports v4 requires ordered `sections` (unique ID, required label reference, optional title and description) and a `report` declaration. See the [generic report contract](report_content.md#english) for composition and explicit files/charts; do not invent paths to absent reports.

Build dependencies are pinned in root `requirements.txt`; `.github/validation/requirements.txt` includes those pins and the additional institutional validation dependencies. Chromium remains a separate system dependency. Version-pinned consumption and the derived in-memory plan are documented in [the builder contract](builder.md#english), not in the registry. The registry selects reports included in the build; the institutional Landing and legal pages belong to the derived plan. Build inclusion does not authorize deployment.

---

<a id="validation"></a>

### Validation

Run `python3 -B tests/test_catalog.py` from Design System (isolated fixtures in `~/Downloads`). For real metadata, call `load_projects` with the consumer root. The architectural validation in `tests/support.py` requires the first-party source header to contain `Responsibility:` and `Boundaries:` in English; JSON ownership is documented here instead of using invalid comments.

Every v4 project declares a unique `translation_namespace` (lowercase slug; `page`, `section`, `project`, `landing` are reserved). The registry rejects duplicate namespaces; project-owned dictionary and metric keys must begin with `content.<namespace>.`. Generated page keys and shared messages retain their existing owners.

---

<a id="readme-top-pt-br"></a>

<a id="portugues"></a>

<div align="center">

# Catálogo de projetos e metadados

<p align="center"><a href="../README.pt-BR.md#technical-documentation">← Documentação Técnica</a> | <a href="#english">Read in English</a></p>

*Registro de projetos, metadados e validação do catálogo.*

</div>

<div align="center">

[Responsabilidades](#ownership-pt-br) · [Validação](#validation-pt-br)

</div>

---

<a id="ownership-pt-br"></a>

### Responsabilidades

O `config/registry.json` do consumidor usa schema v3: `schema_version`, `legal` e listas ordenadas `collections`, `topics`, `domains` e `projects`. Cada entrada exige `id`, `source_path`, `collection_id` e `published`. A omissão de `route` resolve para `<source_path>/reports/index.html`; uma rota explícita preserva um destino público independente. Null não é uma rota. Antes de realocar a origem de um projeto publicado, mantenha explicitamente sua rota pública existente se o padrão a alterar. A identidade independe da localização física, coleção e URL. `published` seleciona inclusão no build, não autoriza deploy. `featured_order` pode ser omitido (equivalente a null) ou ser um inteiro positivo único; só projetos incluídos podem ser destacados. A ordem de `projects` define o catálogo, independentemente da ordem dos destaques. O campo opcional `landing_card` define título e subtítulo bilíngues dos cards, independentes dos metadados do relatório. Não há descoberta implícita de diretórios. Cada coleção define `id`, `label` singular bilíngue e `filter_label` bilíngue. O card e o relatório consomem o mesmo `label`; o filtro usa a variante editorial declarada. IDs desconhecidos, duplicados ou reservados (`all`) são rejeitados.

O objeto opcional `landing_card` contém dois valores bilíngues, `title` e `subtitle`, usados exclusivamente na apresentação do catálogo. Os metadados originais permanecem canônicos para o relatório e a busca. Campos desconhecidos, idiomas ausentes e traduções vazias são rejeitados.

O Registry v3 define `domains`, uma lista plana e ordenada de IDs e rótulos bilíngues. Cada projeto pode declarar `primary_domain_id` (ID conhecido ou null; a omissão significa não classificado) e `secondary_domain_ids` (IDs conhecidos, únicos, sem repetir o principal; a omissão significa lista vazia). Nenhum domínio é inferido da coleção, dos temas ou das tecnologias. O filtro Areas usa a união desses domínios nos projetos incluídos; eventuais contagens profissionais devem usar somente o domínio principal, com projetos sem principal contabilizados separadamente como não classificados. Temas e tecnologias permanecem independentes. Novos domínios são dados, não condições do Builder.

Cada projeto incluído no build possui `project.json` (schema v4): referências estáticas `title`, `subtitle` (opcional; omissão ou null) e `description` para `translations.json`, referências de tópicos (`topic_ids`), IDs canônicos de tecnologias, caminhos bilíngues opcionais de `documentation` (utiliza `README.md` e `README.pt-BR.md` por padrão; uma substituição explícita deve fornecer ambos os idiomas) e `notebooks` opcional (array ordenado de caminhos relativos únicos de notebooks; omissão normalizada para `[]`, null é inválido). Esses metadados pertencem ao projeto, não ao Design System. As definições e a ordenação das tecnologias pertencem a `config/badges.json` e `tools/badge_catalog.py`; não há duplicação de metadados visuais. O registro `topics` em `config/registry.json` define IDs únicos, rótulos bilíngues e ordem dos filtros. `topic_ids` contém somente IDs conhecidos e não repetidos; rótulos são resolvidos em memória. Os tópicos permanecem na busca textual e na apresentação dos projetos. `en` e `pt-BR` são obrigatórios. Os caminhos da documentação e do notebook são relativos ao projeto e identificam arquivos existentes; uma referência não autoriza a publicação do conteúdo.

`tools/catalog.py` valida os contratos estruturais e semânticos do registro e dos metadados, os caminhos registrados, a unicidade das chaves JSON, a paridade entre idiomas, os IDs canônicos de tecnologias e as referências a arquivos. A validação genérica de JSON, campos, valores bilíngues e arquivos locais é fornecida por [validation.py](validation.md#portugues); os schemas de projetos e a política do registro permanecem no catálogo. Retorna registros ordenados e validados ao [builder](builder.md#portugues). Campos desconhecidos, duplicidades, travessia de diretórios e links simbólicos são rejeitados. Resolve as rotas canônicas de relatórios conforme o contrato do registro, mas não copia recursos, renderiza páginas nem executa código analítico. O builder e o módulo de roteamento validam as rotas de páginas declaradas e a navegação entre seções de relatórios. Para relatórios reais, o v4 exige adicionalmente `sections` ordenadas (ID único, referência de rótulo obrigatória, título e descrição opcionais) e uma declaração `report`. Consulte o [contrato de relatórios genéricos](report_content.md#portugues) para a composição e os arquivos/gráficos explícitos; não invente caminhos para relatórios ausentes.

As dependências de build têm versões fixadas no `requirements.txt` da raiz; `.github/validation/requirements.txt` inclui essas versões e as dependências adicionais de validação institucional. O Chromium permanece uma dependência de sistema separada. O consumo com versão fixada e o plano derivado em memória são documentados no [contrato do builder](builder.md#portugues), não no registro. O registro seleciona os relatórios incluídos no build; a Landing institucional e as páginas legais integram o plano derivado. A inclusão no build não autoriza deploy.

---

<a id="validation-pt-br"></a>

### Validação

Execute `python3 -B tests/test_catalog.py` a partir do Design System (fixtures isoladas em `~/Downloads`). Para metadados reais, chame `load_projects` com a raiz do consumidor. A validação arquitetural em `tests/support.py` exige que o cabeçalho do código autoral contenha `Responsibility:` e `Boundaries:` em inglês; a responsabilidade pelo JSON é documentada aqui, sem utilizar comentários inválidos.

Cada projeto v4 declara um `translation_namespace` único (slug em minúsculas; `page`, `section`, `project`, `landing` são reservados). O registro rejeita namespaces duplicados; as chaves do dicionário e das métricas de responsabilidade do projeto devem começar com `content.<namespace>.`. As chaves de página geradas e as mensagens compartilhadas permanecem sob suas responsabilidades existentes.
