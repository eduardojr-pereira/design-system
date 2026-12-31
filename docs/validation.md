<a id="readme-top"></a>

<a id="english"></a>

<div align="center">

# Shared build-time validation

<p align="center"><a href="../README.md#technical-documentation">← Technical Documentation</a> | <a href="#portugues">Ler em português</a></p>

*Common validation contracts and integrated build verification.*

</div>

---

<a id="overview"></a>

### Validation API

`tools/validation.py` provides the shared build-time validation contract. It uses only the Python standard library and has no dependency on the catalog, presentation, resources or builder modules.

| API | Contract |
|---|---|
| `require(condition, message)` | Raise `ValueError` if a condition fails. |
| `read_json(path)` | Read UTF-8 JSON; reject duplicate object keys at any depth and the nonstandard constants `NaN`, `Infinity` and `-Infinity`. |
| `fields(value, expected, label, *, optional=())` | Require a dictionary with every expected key and no keys outside the expected and optional sets. Without `optional`, require exactly the expected keys. Does not insert defaults or validate values. |
| `LOCALES`, `localized(value, label)` | Declare supported build-time locales (`en`, `pt-BR`); validate nonempty bilingual strings with exactly these keys. |
| `local_file(root, value)` | Resolve an existing regular file inside a caller-supplied trusted root; reject unsafe relative paths and symlink components below that root. |

Domain-specific schemas, technology identities, message arguments, route syntax, output paths and artifact authorization remain with their respective owners. This helper is not a complete filesystem sandbox and does not authorize publication or implement URL validation. It does not select a repository root or manage runtime preferences.

The catalog, builder, resources, presentation, badge catalog and Plotly presentation services import the common functions directly. Production configuration readers use `read_json`; presentation owns inert JSON serialization. Resource selection does not directly import the project catalog or presentation engine. Repository-relative roots are resolved by the respective service rather than obtained from an unrelated domain module. Do not add compatibility wrappers or unrelated general-purpose helpers.

Run `python -B tests/test_validation.py` and `python -B tests/support.py` in the existing test environment. The full regression covers domain contracts and existing components. Valid canonical input must produce unchanged build artifacts; schema errors must fail explicitly.

Formal Draft 2020-12 schemas in `schemas/` describe registry, project metadata, site plan, project-owned translations and chart specifications. Domain validators are authoritative for cross-file semantics (namespace uniqueness, bilingual parity, artifact authorization, path safety, chart binding cardinality, links and licensing). `python -B tools/check_schemas.py --source <portfolio-root>` validates the formal schemas, registered documents and malformed controls using the existing `jsonschema` package in an audit environment. It is not a dependency of the production builder. Integrated CI installs the institutional validation manifest; local validation requires `jsonschema` to be available, without implicit installation by the validator. The schemas are structural contracts, not a replacement for those domain validators.

---

<a id="integrated-validation-and-release-gates"></a>

### Integrated validation and release gates

The existing [CI workflow](../.github/workflows/ci.yml) is the canonical orchestration contract. It runs the canonical suite on manual dispatch, push and pull requests targeting `main`, with an immutable Portfolio revision; it does not deploy. EP owns the shared builder, structural and cross-file contracts, component tests and real-site browser tests; each project owns its analytical evidence, dependency profiles and scientific validation. The registry owns project identity, source path and public route. Do not duplicate those paths or analytical logic in the shared builder.

Use an isolated complete build outside both source repositories. Match the Python 3.14.4 and Node.js v24.23.0 reference runtimes in the CI workflow, install the exact declarations in `.github/validation/requirements.txt` and run `pip check`. Keep Node.js on PATH for the Contact mocks; the runner does not install it. Provide Chromium separately, set `UI_TEST_BROWSER` when needed and record its version. The local browser build may differ from hosted CI.

#### Local setup and tests

From the Design System root, create and activate a virtual environment outside the source repositories:

```bash
python3 -m venv "$HOME/Downloads/design-system-test-env"
source "$HOME/Downloads/design-system-test-env/bin/activate"
python -m pip install -r .github/validation/requirements.txt
python -m pip check
```

The runner verifies package versions declared in both manifests. Running `tests/support.py` without the integrated site may skip tests. Treat the following commands as partial checks, not full acceptance. Browser tests synchronize on the relevant observable state, such as the native disclosure event, geometry or animation endpoint. A bounded observation interval is appropriate when checking movement or sustained stability, not as a substitute for a state transition.

```bash
python -B tests/support.py
python -B tests/test_validation.py
```

To prepare an isolated output, set `PORTFOLIO_ROOT` to the previously verified Portfolio revision:

```bash
export PORTFOLIO_ROOT="../data-science-portfolio"
WORK=$(mktemp -d "$HOME/Downloads/ep-portfolio-XXXXXX") &&
python -B tools/builder.py --source "$PORTFOLIO_ROOT" \
  --output "$WORK/site" --complete-site
```

To include the integrated Contact layout, run `python -B tests/support.py --contact-site "$WORK/site"`. Tests use the actual fonts, canonical components, pinned Lottie runtime and presentation services; see the [Contact guide](./contact.md#english) for mocks and their scope. The service remains disabled. Activation requires backend validation and publication acceptance. Technical checks do not replace visual and functional acceptance on GitHub Pages.

The integrated gate runs the following existing entry points, in accordance with the CI workflow:

1. `tools/builder.py --source PORTFOLIO_ROOT --output SITE --complete-site` (no deployment).
2. `tests/support.py --contact-site SITE` (all component suites, integrated Contact layout and both Node mocks; any `SKIP:` is a failure of full acceptance).
3. `tools/check_schemas.py --source PORTFOLIO_ROOT` (structural contracts and negative controls).
4. Bike Sharing `tests/test_chart_specs.py --project .` (23 tests against datasets, native figures and saved evidence), and Credit Risk `tests/test_saved_evidence.py` (dataset and notebook integrity, 14 native figures reconstructed from aggregate tables, and 20 tables reconciled with saved HTML). These are explicitly authorized project-specific entry points; registry membership alone does not authorize script execution.
5. `tests/test_report_content_browser.py --site SITE --source PORTFOLIO_ROOT` (all published reports across supported viewports, languages and themes; shared Landing and legal pages checked once). Derive report routes, chart counts and the selected project count from validated project records, not a second authored list. Scientific evidence verification remains separate from shared browser coverage.
6. Source preservation checks, including untracked files, and comparison of generated files against the accepted build when an exact baseline is available.

Use Python with `-B` for the Python entry points. The gate validates stored analytical evidence without executing notebooks or fitting estimators. A separate, authorized analytical run is required to generate new evidence. Local dry-runs against already installed packages do not establish clean installation or hosted CI success. Local CI-equivalent checks are not a GitHub Actions run.

Record the actual compatible Design System and Portfolio commit SHAs before integration; configure the approved Portfolio SHA in `PORTFOLIO_COMMIT` before dispatching or merging the CI workflow. Never use an invented SHA or a mutable branch as a substitute for a validated integration reference. A successful CI run is not permission to deploy. Record the reviewed Design System SHA in the Portfolio's `.github/design-system.sha` file before integration; CI and Pages read that pin and derive `DESIGN_COMMIT` at runtime. Pages accepts only the `publish` input, not a source revision supplied at dispatch. The Portfolio Pages workflow is dispatched with `publish=false` for release verification; publication requires separate authorization. Before uploading a publish-enabled Pages artifact, the workflow checks the built report source-link attributes and verifies HTTP 200 for the deduplicated Notebook and bilingual Documentation destinations derived from the validated project records. This network check is separate from the builder, offline tests and dry-run releases; it does not verify the deployed page or simulate browser clicks.

Keep changes proportional: extend existing owners and tests before introducing new modules. Use English code and comments, idiomatic conventions (`snake_case` for Python, filenames and internal semantic IDs; `PascalCase` for classes; `camelCase` in JavaScript; CSS kebab-case/BEM), and preserve established public routes and fragments. Existing public contracts take precedence over cosmetic renaming. Responsibility and Boundaries headers describe ownership and exclusions, not implementation details duplicated from code.

---

### CLA-IV focused validation

Compare isolated builds with the same consumer and reference date: identical HTML after removal of the new meta, unchanged resource inventory, and only the two approved Q82 WebP resource replacements. Compare all 38 catalog tests before/after, with unchanged assertions and 14 subTest sites. The CSP gate exercises native charts, locale/theme, PNG export, local animations, synthetic contact and negative controls without production requests. Plotly stylesheet hashes and narrow exceptions must be confirmed by browser execution; failures block acceptance, not automatic relaxation. On 2026-12-30, cumulative IV-V01–V08 passed: 38/38 tests before and after, 12/12 resource checks, 12 pages and 193 generated files, 64 charts and native PNG export. R2 resolved the initial blob image restriction solely in img-src on the nine chart reports; no earlier passing catalog or resource checks were rerun. Synthetic contact and negative controls passed without real transmissions. CLA-IV.04 applied 11/11 files locally and preserved all 29 earlier paths; checkpoint CLA_IV_R2_LOCAL_APPLIED. Production and publication were not validated or performed.

CLA-INT.03.03: PR #27 CI failed at a string predicate in Playwright `wait_for_function()` under CSP. The controlled matrix reproduced the expression restriction (three expected blocks); native function predicates, locators and experimental polling passed. The original synthetic fixture passed locally, so the exact CI failure was not reproduced. The integrated experimental run recorded 115 successes and a 12-page build. Use native function predicates for the six affected expressions, preserving conditions and timeouts without CSP relaxation or additional polling. Final canonical CI acceptance remains required.

---

<a id="readme-top-pt-br"></a>

<a id="portugues"></a>

<div align="center">

# Validação compartilhada durante o build

<p align="center"><a href="../README.pt-BR.md#technical-documentation">← Documentação Técnica</a> | <a href="#english">Read in English</a></p>

*Contratos comuns de validação e verificação integrada do build.*

</div>

---

<a id="overview-pt-br"></a>

### API de validação

`tools/validation.py` fornece o contrato compartilhado de validação durante o build. Utiliza apenas a biblioteca padrão do Python e não depende dos módulos de catálogo, apresentação, recursos ou builder.

| API | Contrato |
|---|---|
| `require(condition, message)` | Gera `ValueError` se uma condição falhar. |
| `read_json(path)` | Lê JSON em UTF-8; rejeita chaves duplicadas em objetos de qualquer nível e as constantes não padronizadas `NaN`, `Infinity` e `-Infinity`. |
| `fields(value, expected, label, *, optional=())` | Exige um dicionário com todas as chaves esperadas e nenhuma chave fora dos conjuntos esperado e opcional. Sem `optional`, exige exatamente as chaves esperadas. Não insere valores padrão nem valida valores. |
| `LOCALES`, `localized(value, label)` | Declaram os idiomas suportados durante o build (`en`, `pt-BR`); validam strings bilíngues não vazias com exatamente essas chaves. |
| `local_file(root, value)` | Resolve um arquivo regular existente dentro de uma raiz confiável fornecida pelo chamador; rejeita caminhos relativos inseguros e componentes de links simbólicos abaixo dessa raiz. |

Schemas específicos de domínio, identificadores de tecnologias, argumentos de mensagens, sintaxe de rotas, caminhos de saída e autorização de artefatos permanecem sob responsabilidade de seus respectivos módulos. Este utilitário não constitui uma sandbox completa do sistema de arquivos, não autoriza publicação nem implementa validação de URLs. Não seleciona a raiz do repositório nem gerencia preferências em tempo de execução.

Os serviços de catálogo, builder, recursos, apresentação, catálogo de badges e apresentação Plotly importam diretamente as funções compartilhadas. Os leitores de configuração de produção utilizam `read_json`; a apresentação é responsável pela serialização de JSON inerte. A seleção de recursos não importa diretamente o catálogo de projetos nem o mecanismo de apresentação. As raízes relativas ao repositório são resolvidas pelo serviço correspondente, em vez de serem obtidas de um módulo de outro domínio. Não adicione wrappers de compatibilidade nem utilitários genéricos alheios a esse contrato.

Execute `python -B tests/test_validation.py` e `python -B tests/support.py` no ambiente de testes existente. A regressão completa abrange os contratos de domínio e os componentes existentes. Entradas canônicas válidas devem produzir artefatos de build inalterados; erros de schema devem provocar falhas explícitas.

Os schemas formais Draft 2020-12 em `schemas/` descrevem o registro, os metadados dos projetos, o plano do site, as traduções de responsabilidade dos projetos e as especificações gráficas. Os validadores de domínio são a referência para a semântica entre arquivos (unicidade de namespaces, paridade bilíngue, autorização de artefatos, segurança de caminhos, cardinalidade das associações dos gráficos, links e licenciamento). `python -B tools/check_schemas.py --source <portfolio-root>` valida os schemas formais, os documentos registrados e os controles malformados utilizando o pacote `jsonschema` existente em um ambiente de auditoria. Não é uma dependência do builder de produção. O CI integrado instala o manifesto institucional de validação; a verificação local exige que `jsonschema` já esteja disponível, sem instalação implícita pelo validador. Os schemas são contratos estruturais, não substitutos dos validadores de domínio.

---

<a id="integrated-validation-and-release-gates-pt-br"></a>

### Gates de validação integrada e liberação

O [workflow de CI](../.github/workflows/ci.yml) existente é o contrato canônico de orquestração. Executa a suíte canônica em acionamento manual, push e pull request para `main`, com revisão imutável do Portfolio; não realiza deploy. A EP é responsável pelo builder compartilhado, contratos estruturais e entre arquivos, testes de componentes e testes do site real; cada projeto é responsável por suas evidências analíticas, perfis de dependências e validação científica. O Registry é a fonte da identidade, do caminho-fonte e da rota pública do projeto. Não duplique esses caminhos nem a lógica analítica no builder compartilhado.

Use um build completo isolado, fora dos dois repositórios de origem. Siga as versões de referência do workflow de CI (Python 3.14.4 e Node.js v24.23.0), instale as dependências exatas de `.github/validation/requirements.txt` e execute `pip check`. Mantenha Node.js no PATH para as simulações de Contact; o executor não o instala. Disponibilize Chromium separadamente, defina `UI_TEST_BROWSER` quando necessário e registre a versão do navegador. O build local do navegador pode diferir do ambiente de CI.

#### Preparação e testes locais

Na raiz do Design System, crie e ative um ambiente virtual fora dos repositórios-fonte:

```bash
python3 -m venv "$HOME/Downloads/design-system-test-env"
source "$HOME/Downloads/design-system-test-env/bin/activate"
python -m pip install -r .github/validation/requirements.txt
python -m pip check
```

O executor verifica as versões dos pacotes declarados nos dois manifestos. Executar `tests/support.py` sem o site integrado pode indicar testes ignorados. Os comandos a seguir são verificações parciais, não comprovam o aceite integral. Os testes de navegador sincronizam-se com estados observáveis, como o evento do expansível nativo, a geometria ou o fim da animação. Um intervalo de observação delimitado é adequado para verificar movimento ou estabilidade mantida, não para substituir uma transição de estado.

```bash
python -B tests/support.py
python -B tests/test_validation.py
```

Para preparar uma saída isolada, ajuste `PORTFOLIO_ROOT` para a revisão do Portfolio previamente verificada:

```bash
export PORTFOLIO_ROOT="../data-science-portfolio"
WORK=$(mktemp -d "$HOME/Downloads/ep-portfolio-XXXXXX") &&
python -B tools/builder.py --source "$PORTFOLIO_ROOT" \
  --output "$WORK/site" --complete-site
```

Para incluir o layout integrado de Contact, execute `python -B tests/support.py --contact-site "$WORK/site"`. Os testes utilizam fontes reais, componentes canônicos, runtime Lottie fixado e serviços de apresentação; consulte o [guia de Contact](./contact.md#portugues) para os mocks e seu escopo. O serviço permanece desativado. Ativação exige validação do backend e aceite de publicação. Testes técnicos não substituem o aceite visual e funcional no GitHub Pages.

O gate integrado executa os seguintes pontos de entrada existentes, conforme o workflow de CI:

1. `tools/builder.py --source PORTFOLIO_ROOT --output SITE --complete-site` (sem deploy).
2. `tests/support.py --contact-site SITE` (todas as suítes de componentes, layout integrado do Contact e ambos os mocks Node; qualquer `SKIP:` impede o aceite integral).
3. `tools/check_schemas.py --source PORTFOLIO_ROOT` (contratos estruturais e controles negativos).
4. `tests/test_chart_specs.py --project .` do Bike Sharing (23 testes de datasets, figuras nativas e evidências armazenadas) e `tests/test_saved_evidence.py` do Credit Risk (integridade de dataset e notebook, 14 figuras nativas reconstruídas a partir das tabelas agregadas e 20 tabelas reconciliadas com o HTML armazenado). São pontos de entrada científicos específicos e explicitamente autorizados; o cadastro no Registry não autoriza por si só a execução de scripts.
5. `tests/test_report_content_browser.py --site SITE --source PORTFOLIO_ROOT` (todos os relatórios publicados nas larguras, idiomas e temas suportados; Landing e páginas legais compartilhadas verificadas uma vez). Derive rotas, quantidades de gráficos e de projetos destacados dos registros validados, não de uma segunda lista autoral. A verificação das evidências científicas permanece separada da cobertura compartilhada em navegador.
6. Verificações de preservação das fontes, inclusive arquivos não rastreados, e comparação dos arquivos gerados com o build aceito quando houver baseline exata disponível.

Utilize Python com `-B` nos pontos de entrada Python. O gate valida evidências analíticas armazenadas sem executar notebooks nem ajustar estimadores. A geração de novas evidências exige execução analítica separada e autorizada. Dry-runs locais contra pacotes já instalados não comprovam instalação limpa nem sucesso do CI hospedado. Verificações locais equivalentes ao CI não constituem execução no GitHub Actions.

Registre os SHAs reais e compatíveis do Design System e do Portfolio antes da integração; configure o SHA aprovado do Portfolio em `PORTFOLIO_COMMIT` antes de disparar ou mesclar o workflow de CI. Nunca utilize um SHA inventado nem uma branch mutável como substituto de uma referência de integração validada. Sucesso no CI não autoriza deploy. Registre o SHA revisado do Design System no arquivo `.github/design-system.sha` do Portfolio antes da integração; os workflows CI e Pages leem esse pin e derivam `DESIGN_COMMIT` em tempo de execução. Pages aceita apenas a entrada `publish`, não uma revisão de fonte informada no disparo. O workflow Pages do Portfolio é disparado com `publish=false` para verificação da release; a publicação exige autorização separada. Antes de enviar o artefato Pages com publicação habilitada, o workflow confere os atributos dos links de origem nos relatórios gerados e verifica HTTP 200 nos destinos únicos de Notebook e Documentation nos dois idiomas, derivados dos registros validados dos projetos. Esse controle de rede é separado do builder, dos testes offline e dos dry-runs; não verifica a página implantada nem simula cliques no navegador.

Mantenha as mudanças proporcionais: amplie os responsáveis e testes existentes antes de introduzir novos módulos. Utilize código e comentários em inglês e convenções idiomáticas (`snake_case` para Python, nomes de arquivos e IDs semânticos internos; `PascalCase` para classes; `camelCase` em JavaScript; CSS kebab-case/BEM), preservando rotas e fragmentos públicos estabelecidos. Contratos públicos existentes prevalecem sobre renomeações cosméticas. Cabeçalhos Responsibility e Boundaries descrevem responsabilidades e limites, não detalhes de implementação duplicados do código.

### Validação dirigida CLA-IV

Compare builds isolados com o mesmo consumidor e data de referência: HTML idêntico após retirar a nova meta, inventário de recursos inalterado e somente os dois recursos WebP Q82 aprovados substituídos. Compare os 38 testes do catálogo antes/depois, com asserts e 14 locais subTest preservados. O gate CSP exercita gráficos nativos, idioma/tema, exportação PNG, animações locais, contato sintético e controles negativos sem requisições de produção. Hashes dos estilos Plotly e exceções restritas exigem confirmação em navegador; falhas bloqueiam o aceite, sem relaxamento automático. Em 30/12/2026, IV-V01–V08 passaram cumulativamente: 38/38 testes antes e depois, 12/12 verificações de recursos, 12 páginas e 193 arquivos gerados, 64 gráficos e exportação PNG nativa. R2 corrigiu a restrição inicial de imagens blob exclusivamente em img-src nos nove relatórios com gráficos; as verificações anteriores de catálogo e recursos já aprovadas não foram repetidas. Contato sintético e controles negativos passaram sem transmissões reais. CLA-IV.04 aplicou 11/11 arquivos localmente e preservou os 29 caminhos anteriores; checkpoint CLA_IV_R2_LOCAL_APPLIED. Não houve validação em produção nem publicação.

CLA-INT.03.03: o CI do PR #27 falhou em um predicado textual de `wait_for_function()` do Playwright sob CSP. A matriz controlada reproduziu a restrição de expressões (três bloqueios esperados); predicados em funções nativas, locators e polling experimental passaram. A fixture sintética original passou localmente, portanto a falha exata do CI não foi reproduzida. A execução experimental integrada registrou 115 sucessos e um build de 12 páginas. Utilize predicados em funções nativas nas seis expressões afetadas, preservando condições e timeouts sem relaxar a CSP ou adicionar polling. O aceite final do CI canônico permanece obrigatório.
