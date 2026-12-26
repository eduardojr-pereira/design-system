<a id="readme-top"></a>

<p align="center"><a href="../README.pt-BR.md#technical-documentation">← Documentação Técnica</a> | <a href="./validation.md">Read in English</a></p>

<div align="center">

# Validação compartilhada durante o build

*Verificações estruturais compartilhadas, validação de schemas e contratos de build.*

</div>

<div align="center">

[Visão Geral](#overview) · [Gates de validação integrada e liberação](#integrated-validation-and-release-gates) · [Contato](#contact)

</div>

---

<a id="overview"></a>

### Visão Geral

`tools/validation.py` fornece o contrato compartilhado de validação durante o build. Utiliza apenas a biblioteca padrão do Python e não depende dos módulos de catálogo, apresentação, recursos ou builder.

| API | Contrato |
|---|---|
| `require(condition, message)` | Gera `ValueError` se uma condição falhar. |
| `read_json(path)` | Lê JSON em UTF-8; rejeita chaves duplicadas em objetos de qualquer nível e as constantes não padronizadas `NaN`, `Infinity` e `-Infinity`. |
| `fields(value, expected, label, *, optional=())` | Exige um dicionário com todas as chaves esperadas e nenhuma chave fora dos conjuntos esperado e opcional. Sem `optional`, exige exatamente as chaves esperadas. Não insere valores padrão nem valida valores. |
| `LOCALES`, `localized(value, label)` | Declaram os idiomas suportados durante o build (`en`, `pt-BR`); validam strings bilíngues não vazias com exatamente essas chaves. |
| `local_file(root, value)` | Resolve um arquivo regular existente dentro de uma raiz confiável fornecida pelo chamador; rejeita caminhos relativos inseguros e componentes de links simbólicos abaixo dessa raiz. |

Schemas específicos de domínio, identificadores de tecnologias, argumentos de mensagens, sintaxe de rotas, caminhos de saída e autorização de artefatos permanecem sob responsabilidade de seus respectivos módulos. Este utilitário não constitui uma sandbox completa do sistema de arquivos, não autoriza publicação nem implementa validação de URLs. Não seleciona a raiz do repositório nem gerencia preferências em tempo de execução.

Os serviços de catálogo, builder, recursos, apresentação, catálogo de badges, renderização de badges e apresentação Plotly importam diretamente as funções compartilhadas. Os leitores de configuração de produção utilizam `read_json`; a apresentação é responsável pela serialização de JSON inerte. A seleção de recursos não importa diretamente o catálogo de projetos nem o mecanismo de apresentação. As raízes relativas ao repositório são resolvidas pelo serviço correspondente, em vez de serem obtidas de um módulo de outro domínio. Não adicione wrappers de compatibilidade nem utilitários genéricos alheios a esse contrato.

Execute `python -B tests/test_validation.py` e `python -B tests/support.py` no ambiente de testes existente. A regressão completa abrange os contratos de domínio e os componentes existentes. Entradas canônicas válidas devem produzir artefatos de build inalterados; erros de schema devem provocar falhas explícitas.

Os schemas formais Draft 2020-12 em `schemas/` descrevem o registro, os metadados dos projetos, o plano do site, as traduções de responsabilidade dos projetos e as especificações gráficas. Os validadores de domínio são a referência para a semântica entre arquivos (unicidade de namespaces, paridade bilíngue, autorização de artefatos, segurança de caminhos, cardinalidade das associações dos gráficos, links e licenciamento). `python -B tools/check_schemas.py --source <portfolio-root>` valida os schemas formais, os documentos registrados e os controles malformados utilizando o pacote `jsonschema` existente em um ambiente de auditoria. Não é uma dependência do builder de produção. O CI integrado instala o manifesto institucional de validação; a verificação local exige que `jsonschema` já esteja disponível, sem instalação implícita pelo validador. Os schemas são contratos estruturais, não substitutos dos validadores de domínio.

<p align="right"><sub><a href="#readme-top">↑ Voltar ao topo</a></sub></p>

---

<a id="integrated-validation-and-release-gates"></a>

### Gates de validação integrada e liberação

O workflow existente `.github/workflows/ci.yml` é o contrato canônico de orquestração. A EP é responsável pelo builder compartilhado, contratos estruturais e entre arquivos, testes de componentes e testes do site real; cada projeto é responsável por suas evidências analíticas, perfis de dependências e validação científica. O Registry é a fonte da identidade, do caminho-fonte e da rota pública do projeto. Não duplique esses caminhos nem a lógica analítica no builder compartilhado.

Utilize um build completo isolado, fora dos repositórios-fonte. O ambiente de testes de referência utiliza Python 3.14.4 e as declarações exatas de `.github/validation/requirements.txt`; execute `pip check`. O Node.js v24.23.0 precisa estar no PATH para os mocks do Contact. Um runtime portátil é suficiente; o executor não o instala. Quando necessário, o executável do navegador é selecionado por `UI_TEST_BROWSER`. O ambiente local auditado e o runner hospedado podem utilizar builds diferentes do navegador.

#### Preparação e testes locais

Na raiz do Design System, crie e ative um ambiente virtual fora dos repositórios-fonte:

```bash
python3 -m venv "$HOME/Downloads/design-system-test-env"
source "$HOME/Downloads/design-system-test-env/bin/activate"
python -m pip install -r .github/validation/requirements.txt
python -m pip check
```

Use Python 3.14.4, Node.js v24.23.0 para os mocks de Contact e Chromium disponível separadamente. Quando necessário, defina `UI_TEST_BROWSER` e registre a versão real do navegador. O executor verifica as versões declaradas nos dois manifestos. A execução de `tests/support.py` sem site integrado pode reportar omissões; isso não comprova aceite integral.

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

Para incluir o layout integrado de Contact, execute `python -B tests/support.py --contact-site "$WORK/site"`. Os testes utilizam fontes reais, componentes canônicos, runtime Lottie fixado e serviços de apresentação; consulte o [guia de Contact](./contact.pt-BR.md) para os mocks e seu escopo. O serviço permanece desativado. Ativação exige validação do backend e aceite de publicação. Testes técnicos não substituem o aceite visual e funcional no GitHub Pages.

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
