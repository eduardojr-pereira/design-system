<a id="readme-top"></a>

<a id="english"></a>

<div align="center">

# Static builder contract

<p align="center"><a href="../README.md#technical-documentation">← Technical Documentation</a> | <a href="#portugues">Ler em português</a></p>

*Static page composition, resource distribution and structural validation.*

</div>

---

<a id="ownership"></a>

### Ownership

`tools/builder.py` is the single orchestrator: it consumes the validated registry from [catalog.py](../tools/catalog.py), a derived in-memory page plan, and the canonical [presentation services](presentation.md#english). `tools/routing.py` resolves relative routes and validates generated document IDs and local destinations. `tools/resources.py` owns the runtime allowlist, CSS asset dependencies and the single copy of canonical resources. Templates under `templates/` extend `base.html`; `landing.html` and `report.html` consume existing shell macros. The base template supports plain documents and a minimal bilingual section composition. The [generic report contract](report_content.md#english) adds the trusted project content slot, declared charts and explicit resources; it does not approve individual consumer layouts.

The builder and resource service import `tools/validation.py` directly (see the [shared validation guide](validation.md#english)); the resource service does not depend on the project catalog or presentation engine. Domain schema and URL policies remain with their owners.

```mermaid
flowchart TD
  R["Consumer registry.json (v4)"] --> C["catalog.py"]
  C -->|Validated registry and project records| B["builder.py"]
  B -->|Shared context and evidence| L["landing.py"]
  B -->|Shared context and evidence| P["report_content.py"]
  L --> T["Templates and presentation"]
  P --> T
  B --> V["routing.py / validation.py"]
  B --> A["resources.py"]
  T --> O["Validated static site"]
  V --> O
  A --> O
```

The builder owns orchestration and injects the validated records into the Landing and report services independently. The primary domain label is resolved by the catalog; neither consumer rereads or reclassifies the registry. The evidence cache is build-scoped. The diagram shows data and composition flow, not a Python import graph.

---

<a id="input-and-output"></a>

### Input and output

Point `--source` at the consumer directory containing `config/registry.json`, the canonical publication configuration. The builder derives the plan in memory. The Python API accepts explicit synthetic plans for tests; the CLI does not accept a second configuration file. Internal plan v1 contract:

- Root: `schema_version: 1`, `legal` with `privacy` and `terms` (distinct declared plain-page routes), and ordered `pages`; optional `landing_content: true` selects canonical institutional content.
- Each page has exactly `route`, `kind`, `project`, `title`, `sections`. Routes are relative `.html` paths without traversal, reserved `shared/`, queries or absolute URLs. One landing at `index.html` is required. Kinds: `landing`, `report`, `plain`. A report identifies one registered project via `project` and sets `title` to null (title comes from its metadata); other pages set `project` to null. When institutional content is selected, landing and legal pages set `title: null` and `sections: []`; the builder resolves titles and legal sections from Design System and landing section IDs from navigation. Technical landing and plain pages provide bilingual titles and explicit sections.
- Each section has exactly `id`, `title`, `paragraphs`. IDs are unique per page, with `top` reserved for the report shell. Landing sections follow the canonical navigation IDs and order, and their titles are null (labels come from navigation). Other sections supply bilingual titles. Paragraphs are a list of objects with exactly `en` and `pt-BR` nonempty strings. Text is escaped, not arbitrary executable HTML. Content bindings use the presentation service.
- No default legal text is fabricated. Report routes are resolved by the catalog from the registry, including its conventional default. The institutional legal drafts are explicitly selected from Design System, while the plan owns their destinations. The tests use synthetic plain documents solely to exercise the routing contract. Every report uses project metadata schema v5 and `sections: []` in the plan. Its section order, body, translations and explicitly declared assets come from the [report consumer contract](report_content.md#english). A registry entry is not permission to publish notebooks, source, datasets, or outputs. Only reviewed files explicitly declared by a real report are eligible for copying; test content and production legal content are distinct.

The builder rejects page file/directory collisions before rendering and validates routes, section IDs, all static bindings, local `href`/`src`/image-variant references, fragments and duplicate document IDs. External HTTPS/mailto anchor destinations are allowed, not fetched.

The static routing contract also validates local `poster` and `cite` references and same-document `xlink:href` SVG fragments. Duplicate attributes, base elements, active embedded documents, meta refresh and unsupported destination mechanisms (including `srcset`, `ping` and explicit form actions) are rejected; new mechanisms require an explicit consumer contract.

This check is not an HTML sanitizer or MIME/content audit; trusted templates, escaped content and authorized assets remain required. CSS dependencies remain the resource service's responsibility.

Canonical runtime assets are staged in one `shared/` tree: manifest CSS/JS, pinned Lottie resources, Plotly locale, CSS font dependencies, favicon/webclip/logo (paths owned by `resources.shell_images`) and applicable licenses.

The resource selector distributes the consolidated bilingual `LICENSE.md` under `shared/`, retaining the applicable third-party copyright and permission notices. The institutional loader validates both localized license anchors. The repository retains `LICENSE.pt-BR.md` only as a compatibility link for historical published URLs; it is not distributed by new builds. These notices accompany the technical artifact; their presence does not clear outstanding third-party artwork or trademark rights for publication. Resource copying preflights all destinations and rejects symbolic links in the output path, destination parents or destination files before any copy.

Source artwork and inactive or unrequested badges, Python code and configs are not copied. Institutional media is copied once from the canonical assets tree when selected; consumer resources are copied only from explicit report declarations; source templates and chart input specifications are build-only. No external runtime fetch is introduced.

Output must be a new isolated directory outside both source repositories; the parent must already exist. A temporary sibling is used and moved only after validation. Existing outputs are never overwritten.

The builder creates `.nojekyll` but does not create a workflow or publish. Same version, inputs and reference year produce identical file contents; timestamps are not a reproducibility guarantee. The Builder resolves the current UTC date once by default. Set `--build-date YYYY-MM-DD` (or `build_date=date(...)` in the Python API) to reproduce a chosen reference date; only the copyright year is passed to the footer.

---

<a id="complete-site-structural-gate"></a>

### Complete-site structural gate

Use `--complete-site` for an integrated candidate. The derived plan selects institutional content with `landing_content: true`. The builder requires canonical institutional landing content, one report for every included project at its canonical resolved registry route, and the two canonical legal routes. Each report uses the v5 content-slot contract. Declared report links in landing cards are resolved from the plan and validated as local destinations. Absolute HTTPS anchors inside the institutional website prefix are checked against the same generated artifact, including fragments. Partial technical previews remain supported, but are not deployable release candidates. This gate establishes structural coverage only: real analytical content, legal approval, form transport, artwork rights, public-route compatibility, browser acceptance, and Git authorization remain separate release requirements. Do not treat test fixtures as publishable pages.

---

<a id="immutable-consumption"></a>

### Immutable consumption

Documentation links to continuously maintained shared resources may follow `main`; builds and snapshots must use the approved immutable revision.

Local checkouts, plans and generated artifacts used for temporary work belong under `~/Downloads`. The caller pins the full Design System Git SHA and verifies the checkout before invoking the builder. The builder does not clone, checkout, install dependencies or perform Git operations. For example, with `EP_REF` set to an approved full 40-character commit and `SOURCE`, `OUTPUT` set explicitly:

<details>
<summary><strong>Build and reproduction commands</strong></summary>

```bash
checkout="$HOME/Downloads/design-system-build-$EP_REF"
git clone --no-checkout https://github.com/eduardojr-pereira/design-system.git "$checkout"
git -C "$checkout" checkout --detach "$EP_REF"
test "$(git -C "$checkout" rev-parse HEAD)" = "$EP_REF"
test -z "$(git -C "$checkout" status --porcelain)"
python3 -m venv "$HOME/Downloads/design-system-build-env"
"$HOME/Downloads/design-system-build-env/bin/python" -m pip install -r "$checkout/requirements.txt"
"$HOME/Downloads/design-system-build-env/bin/python" -m pip check
"$HOME/Downloads/design-system-build-env/bin/python" -B "$checkout/tools/builder.py" --source "$SOURCE" --output "$OUTPUT"
```

</details>

Do not consume mutable branches at build time. Do not create a permanent library copy inside the consumer. The Portfolio has a manual publication workflow; the approved immutable EP SHA and explicit deployment authorization are required in the publication stage. Local technical test output is not publication or visual acceptance.

---

<a id="validation"></a>

### Validation

From Design System, run `python -B tests/test_routing.py`, `python -B tests/test_resources.py` and `python -B tests/test_builder.py`. Tests use temporary fixtures under Downloads and actual canonical resources when run in the repository. The existing architecture checks enforce `Responsibility:` and `Boundaries:`. Full browser regression uses the separate `.github/validation/requirements.txt` environment; integrated build review and release approval are distinct steps. The Python package pins do not fix the OS, browser binary or wheel hashes.

#### Build-scoped configuration reuse

The builder shares one validated registry, translation dictionary, brand identity, institutional content, badge catalog and UI dependency manifest with Landing and reports during a render/build. A build-local project evidence cache reads declared translations and chart inputs once. The Landing selects compact chart mounts from project metadata rather than copying consumer evidence images. Declared report artifacts are copied once at their declared paths. Per-page and per-project translation bindings remain isolated. Resource selection is revalidated before copying; no global mutable cache or project-specific policy is introduced. Standalone helpers retain their validation and default loading behavior.

Landing-only CSS and deferred scripts are declared in `config/ui.json` under `conditional.landing`; the builder resolves them for the institutional landing and the resource copier validates the same contract. Technology and licence metadata are shared within the build context, not cached globally.

---

### Document security policy

The canonical base template emits one enforcing CSP meta before resource loads. The builder supplies declared chart consumers and validated contact configuration to presentation. Scripts are local except Turnstile on a ready Landing, which permits only the challenge origin for scripts/frames and the exact Worker origin for connections. Native form submission, objects, base changes and workers are blocked. Plotly style elements use hashes tied to the pinned runtime; only heatmap reports permit inline style attributes. Chart reports permit data images for rendering and blob images for native PNG export, exclusively in img-src. Executable inline scripts, eval, wildcard hosts and blob sources in every other directive are prohibited. Focused browser acceptance passed in CLA-IV R2 on all 12 pages, including native PNG export and synthetic contact with zero real transmissions. The accepted changes were applied locally under CLA-IV.04. Meta CSP cannot enforce frame-ancestors or Report-Only; provider acceptance and publication remain separate.

---

<a id="readme-top-pt-br"></a>

<a id="portugues"></a>

<div align="center">

# Contrato do builder estático

<p align="center"><a href="../README.pt-BR.md#technical-documentation">← Documentação Técnica</a> | <a href="#english">Read in English</a></p>

*Composição de páginas estáticas, distribuição de recursos e validação estrutural.*

</div>

---

<a id="ownership-pt-br"></a>

### Responsabilidades

`tools/builder.py` é o único orquestrador: consome o registro validado de [catalog.py](../tools/catalog.py), um plano de páginas derivado em memória e os [serviços de apresentação](presentation.md#portugues) canônicos. `tools/routing.py` resolve rotas relativas e valida IDs dos documentos gerados e destinos locais. `tools/resources.py` é responsável pela lista de runtimes permitidos, dependências de recursos CSS e cópia única dos recursos canônicos. Os templates em `templates/` estendem `base.html`; `landing.html` e `report.html` consomem as macros existentes da estrutura. O template base suporta documentos simples e uma composição bilíngue mínima de seções. O [contrato genérico de relatório](report_content.md#portugues) adiciona o slot confiável de conteúdo do projeto, gráficos declarados e recursos explícitos; não aprova layouts individuais dos consumidores.

O builder e o serviço de recursos importam `tools/validation.py` diretamente (consulte o [guia de validação compartilhada](validation.md#portugues)); o serviço de recursos não depende do catálogo de projetos ou mecanismo de apresentação. Políticas de schema e URL do domínio permanecem sob responsabilidade de seus respectivos componentes.

```mermaid
flowchart TD
  R["registry.json do consumidor (v4)"] --> C["catalog.py"]
  C -->|Registro e projetos validados| B["builder.py"]
  B -->|Contexto e evidências compartilhados| L["landing.py"]
  B -->|Contexto e evidências compartilhados| P["report_content.py"]
  L --> T["Templates e apresentação"]
  P --> T
  B --> V["routing.py / validation.py"]
  B --> A["resources.py"]
  T --> O["Site estático validado"]
  V --> O
  A --> O
```

O builder é responsável pela orquestração e injeta os registros validados nos serviços independentes de Landing e relatórios. O catálogo resolve o rótulo do domínio principal; nenhum consumidor relê ou reclassifica o registro. O cache de evidências é limitado ao build. O diagrama representa o fluxo de dados e composição, não um grafo de imports Python.

---

<a id="input-and-output-pt-br"></a>

### Entrada e saída

Aponte `--source` para o diretório do consumidor que contém `config/registry.json`, a única configuração autoral de publicação. O builder deriva o plano em memória. A API Python aceita planos sintéticos explícitos para testes; a CLI não aceita um segundo arquivo de configuração. Contrato interno do plano v1:

- Raiz: `schema_version: 1`, `legal` com `privacy` e `terms` (rotas distintas declaradas de páginas simples), e `pages` ordenadas; `landing_content: true` opcional seleciona o conteúdo institucional canônico.
- Cada página possui exatamente `route`, `kind`, `project`, `title`, `sections`. Rotas são caminhos relativos `.html` sem travessia de diretórios, o caminho reservado `shared/`, queries ou URLs absolutas. É obrigatória uma Landing em `index.html`. Tipos: `landing`, `report`, `plain`. Um relatório identifica um projeto registrado por `project` e define `title` como null (o título vem dos metadados); outras páginas definem `project` como null. Quando o conteúdo institucional é selecionado, a Landing e páginas legais definem `title: null` e `sections: []`; o builder resolve títulos e seções legais do Design System e IDs das seções da Landing a partir de navigation. A Landing técnica e páginas simples fornecem títulos bilíngues e seções explícitas.
- Cada seção possui exatamente `id`, `title`, `paragraphs`. IDs são únicos por página, com `top` reservado à estrutura do relatório. Seções da Landing seguem os IDs e a ordem canônicos de navigation, e seus títulos são null (rótulos vêm de navigation). Outras seções fornecem títulos bilíngues. Parágrafos são uma lista de objetos com exatamente strings `en` e `pt-BR` não vazias. O texto passa por escape, não é HTML executável arbitrário. Vinculações de conteúdo usam o serviço de apresentação.
- Não se fabrica texto legal padrão. As rotas de relatórios são resolvidas pelo catálogo a partir do registro, incluindo seu padrão convencional. As minutas legais institucionais são selecionadas explicitamente do Design System, enquanto o plano é responsável por seus destinos. Os testes usam documentos simples sintéticos exclusivamente para exercitar o contrato de roteamento. Todo relatório usa schema v5 de metadados de projeto e `sections: []` no plano. Sua ordem de seções, corpo, traduções e recursos explicitamente declarados vêm do [contrato do consumidor de relatório](report_content.md#portugues). Uma entrada no registro não é permissão para publicar notebooks, código-fonte, datasets ou outputs. Somente arquivos revisados e explicitamente declarados por um relatório real podem ser copiados; conteúdo de teste e conteúdo legal de produção são distintos.

O builder rejeita colisões de arquivos/diretórios de páginas antes da renderização e valida rotas, IDs de seção, todas as vinculações estáticas, referências locais `href`/`src`/variantes de imagem, fragmentos e IDs duplicados de documentos. Destinos externos de âncoras HTTPS/mailto são permitidos, não consultados.

O contrato de roteamento estático também valida referências locais `poster` e `cite` e fragmentos SVG `xlink:href` do mesmo documento. Atributos duplicados, elementos base, documentos ativos embutidos, meta refresh e mecanismos de destino não suportados (incluindo `srcset`, `ping` e ações explícitas de formulário) são rejeitados; novos mecanismos exigem um contrato explícito de consumidor.

Essa verificação não é um sanitizador HTML nem auditoria MIME/conteúdo; templates confiáveis, conteúdo com escape e recursos autorizados continuam necessários. Dependências CSS permanecem responsabilidade do serviço de recursos.

Recursos canônicos de runtime são preparados em uma única árvore `shared/`: CSS/JS do manifesto, recursos Lottie fixados, localização Plotly, dependências de fontes CSS, favicon/webclip/logo (caminhos de responsabilidade de `resources.shell_images`) e licenças aplicáveis.

O seletor de recursos distribui o `LICENSE.md` bilíngue consolidado em `shared/`, preservando os avisos aplicáveis de copyright e permissão de terceiros. O carregador institucional valida ambas as âncoras localizadas das licenças. O repositório mantém `LICENSE.pt-BR.md` apenas como link de compatibilidade para URLs históricas publicadas; ele não é distribuído por novos builds. Esses avisos acompanham o artefato técnico; sua presença não resolve direitos pendentes de artes ou marcas de terceiros para publicação.

A cópia de recursos verifica previamente todos os destinos e rejeita links simbólicos no caminho de saída, nos diretórios pais de destino ou nos arquivos de destino antes de qualquer cópia.

Artes de origem e badges inativos ou não solicitados, código Python e configurações não são copiados. A mídia institucional é copiada uma vez da árvore canônica de recursos quando selecionada; recursos dos consumidores são copiados apenas a partir de declarações explícitas de relatório; templates de origem e especificações de entrada de gráficos são exclusivos do build. Não se introduz busca externa em runtime.

A saída deve ser um novo diretório isolado fora de ambos os repositórios de origem; seu diretório pai deve existir. Um diretório temporário irmão é utilizado e movido somente após validação. Saídas existentes nunca são sobrescritas.

O builder cria `.nojekyll`, mas não cria workflow nem publica. A mesma versão, entradas e ano de referência produzem conteúdos de arquivo idênticos; timestamps não são garantia de reprodutibilidade. O Builder resolve a data UTC atual uma única vez por padrão. Informe `--build-date YYYY-MM-DD` (ou `build_date=date(...)` na API Python) para reproduzir uma data de referência escolhida; somente o ano de copyright é repassado ao rodapé.

---

<a id="complete-site-structural-gate-pt-br"></a>

### Validação estrutural do site completo

Use `--complete-site` para um candidato integrado. O plano derivado seleciona conteúdo institucional com `landing_content: true`. O builder exige conteúdo institucional canônico da Landing, um relatório para cada projeto incluído no build na rota canônica resolvida do registro, e as duas rotas legais canônicas. Cada relatório usa o contrato v5 do slot de conteúdo. Links de relatórios declarados nos cards da Landing são resolvidos do plano e validados como destinos locais. Âncoras HTTPS absolutas dentro do prefixo do site institucional são verificadas contra o mesmo artefato gerado, incluindo fragmentos. Prévias técnicas parciais continuam suportadas, mas não são candidatas à publicação. Essa validação estabelece somente cobertura estrutural: conteúdo analítico real, aprovação legal, transporte do formulário, direitos de artes, compatibilidade das rotas públicas, aceite no navegador e autorização Git permanecem requisitos de lançamento separados. Não trate cenários de teste como páginas publicáveis.

---

<a id="immutable-consumption-pt-br"></a>

### Consumo imutável

Referências documentais a recursos compartilhados continuamente mantidos podem acompanhar a `main`; builds e snapshots devem usar a revisão imutável aprovada.

Checkouts locais, planos e artefatos gerados usados em trabalhos temporários pertencem a `~/Downloads`. O chamador fixa o SHA Git completo do Design System e verifica o checkout antes de invocar o builder. O builder não clona, realiza checkout, instala dependências ou executa operações Git. Por exemplo, com `EP_REF` definido para um commit aprovado completo de 40 caracteres e `SOURCE`, `OUTPUT` definidos explicitamente:

<details>
<summary><strong>Comandos de build e reprodução</strong></summary>

```bash
checkout="$HOME/Downloads/design-system-build-$EP_REF"
git clone --no-checkout https://github.com/eduardojr-pereira/design-system.git "$checkout"
git -C "$checkout" checkout --detach "$EP_REF"
test "$(git -C "$checkout" rev-parse HEAD)" = "$EP_REF"
test -z "$(git -C "$checkout" status --porcelain)"
python3 -m venv "$HOME/Downloads/design-system-build-env"
"$HOME/Downloads/design-system-build-env/bin/python" -m pip install -r "$checkout/requirements.txt"
"$HOME/Downloads/design-system-build-env/bin/python" -m pip check
"$HOME/Downloads/design-system-build-env/bin/python" -B "$checkout/tools/builder.py" --source "$SOURCE" --output "$OUTPUT"
```

</details>

Não consuma branches mutáveis no momento do build. Não crie cópia permanente da biblioteca dentro do consumidor. O Portfolio possui workflow de publicação manual; o SHA imutável aprovado do EP e autorização explícita de deploy são necessários na etapa de publicação. Resultado de teste técnico local não é publicação ou aceite visual.

---

<a id="validation-pt-br"></a>

### Validação

A partir do Design System, execute `python -B tests/test_routing.py`, `python -B tests/test_resources.py` e `python -B tests/test_builder.py`. Os testes usam cenários temporários em Downloads e recursos canônicos reais quando executados no repositório. As verificações de arquitetura existentes exigem `Responsibility:` e `Boundaries:`. A regressão completa no navegador utiliza o ambiente separado `.github/validation/requirements.txt`; revisão do build integrado e aprovação de lançamento são etapas distintas. As versões fixadas de pacotes Python não fixam o SO, binário do navegador ou hashes das wheels.

#### Reutilização de configurações no escopo do build

O builder compartilha um único registro validado, dicionário de traduções, identidade de marca, conteúdo institucional, catálogo de badges e manifesto de dependências de UI com a Landing e os relatórios durante a renderização/build. O cache de evidências limitado ao build lê traduções declaradas e entradas de gráficos uma vez. A Landing seleciona montagens compactas de gráficos dos metadados do projeto em vez de copiar imagens de evidências do consumidor. Os artefatos declarados dos relatórios são copiados uma vez nos caminhos declarados. As vinculações de tradução por página e projeto permanecem isoladas. A seleção de recursos é revalidada antes da cópia; não se introduz cache global mutável nem política específica de projeto. Auxiliares independentes mantêm sua validação e comportamento padrão de carregamento.

CSS exclusivo da Landing e scripts deferidos são declarados em `config/ui.json` sob `conditional.landing`; o builder os resolve para a Landing institucional e o copiador de recursos valida o mesmo contrato. Metadados de tecnologias e licenças são compartilhados no contexto do build, sem cache global.

### Política de segurança do documento

O template base canônico emite uma meta CSP de imposição antes dos recursos. O builder fornece consumidores de gráficos declarados e a configuração validada de contato à apresentação. Scripts são locais, exceto Turnstile na Landing habilitada, que permite somente a origem do desafio para scripts/frames e a origem exata do Worker para conexões. Submissão nativa, objetos, alteração da base e workers são bloqueados. Elementos style do Plotly usam hashes vinculados ao runtime fixado; somente relatórios com mapas de calor permitem atributos style inline. Relatórios com gráficos permitem imagens data para renderização e blob para exportação PNG nativa, exclusivamente em img-src. Scripts executáveis inline, eval, hosts curingas e origens blob em qualquer outra diretiva são proibidos. O aceite dirigido em navegador passou na CLA-IV R2 nas 12 páginas, incluindo exportação PNG nativa e contato sintético com zero transmissões reais. As alterações aceitas foram aplicadas localmente conforme CLA-IV.04. Meta CSP não impõe frame-ancestors nem Report-Only; aceite do provedor e publicação permanecem separados.
