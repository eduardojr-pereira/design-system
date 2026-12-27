<a id="english"></a>

<div align="center">

# Contribution Guidelines

<p align="center"><a href="#portugues">Ler em português</a></p>

<p align="center">
<a href="https://github.com/eduardojr-pereira/design-system/issues"><img src="https://raw.githubusercontent.com/eduardojr-pereira/design-system/main/assets/badges/contributions/issues_open.svg" alt="Issues — Open"></a>
<a href="https://github.com/eduardojr-pereira/design-system/pulls"><img src="https://raw.githubusercontent.com/eduardojr-pereira/design-system/main/assets/badges/contributions/prs_welcome.svg" alt="PRs — Welcome"></a>
</p>

*How to contribute to this repository while maintaining technical quality, consistency and reproducibility.*

</div>

---

### Scope

Contributions to components, design tokens, build tools, documentation and reproducibility are welcome. Respect shared interfaces, original references and [applicable licenses](./LICENSE.md#english).

---

<a id="development-environment"></a>
<a id="setup"></a>

### Setup and Installation

Use a complete checkout and a virtual environment outside the source repositories. The root [`requirements.txt`](./requirements.txt) declares build-time dependencies. The separate [validation manifest](./.github/validation/requirements.txt) includes the build requirements and declares the additional test dependencies.

#### 1. Get the repository

Run outside an existing checkout.

```bash
git clone https://github.com/eduardojr-pereira/design-system.git
cd design-system
```

#### 2. Prepare the build environment

Linux or macOS shell:

```bash
python3 -m venv "$HOME/.venvs/design-system-build"
source "$HOME/.venvs/design-system-build/bin/activate"
python -m pip install -r requirements.txt
python -m pip check
```

For validation, use a separate environment and follow the [integrated validation guide](./docs/validation.md#integrated-validation-and-release-gates). It documents the reference Python and Node.js versions, Chromium setup, pinned Portfolio revision, isolated build and regression entry points. Follow the [CI workflow](./.github/workflows/ci.yml) for the complete gate; a build-only installation does not establish validation.

---

### Contribution Workflow

Before proposing a change, review existing [issues](https://github.com/eduardojr-pereira/design-system/issues) and [pull requests](https://github.com/eduardojr-pereira/design-system/pulls) to avoid duplication. To report vulnerabilities, follow the [Security Policy](./SECURITY.md#english).

#### Issues

Use descriptive titles and provide enough information to understand, assess and, where applicable, reproduce the issue.

Recommended structure:

| Field | Content |
| --- | --- |
| Context | Background and materials involved. |
| Description | Problem or proposed improvement. |
| Expected behavior | Expected behavior or outcome. |
| Additional information | Relevant environment details, evidence and references, where applicable. |

#### Pull Requests

Create a dedicated branch, keep changes within the proposed scope and review the diff before committing. Stage only the intended files using explicit paths and use descriptive commit messages.

Recommended structure:

| Field | Content |
| --- | --- |
| Summary | Purpose and motivation of the contribution. |
| Changes | Main changes introduced. |
| Validation | Checks performed, results and any limitations. |

Link the pull request to the corresponding issue when applicable.

#### GitHub CLI

Contributions can also be submitted from the terminal using the [GitHub CLI](https://cli.github.com/).

To open an issue:

```bash
gh issue create --title "Title" --body "Description"
```

To open a pull request from a published branch:

```bash
gh pr create --base main --title "Title" --body "Description"
```

Follow the recommended structures above when writing the respective descriptions.

---

### Documentation Standards

Maintain the organization of components and consistency between English and Brazilian Portuguese versions. Preserve established public routes, anchors, contracts and precise technical terminology.

Extend the responsible modules and their tests before introducing parallel implementations. Keep reusable design tokens, assets, components and localized messages in their canonical locations. Keep technical details in the relevant guide; use the [validation guide](./docs/validation.md#english) for shared checks.

Identify the checks actually performed, their results and any limitations in the pull request. Distinguish structural checks from browser acceptance and scientific validation owned by consumer projects.

---

### Publication Guidelines

Before proposing a change to assets, components or generated artifacts, check:

- Source provenance, attribution and applicable rights of use and redistribution.
- Absence of credentials, personal data and restricted material.
- Compatibility with the approved consumer revision and preservation of source trees.
- Release gates and any outstanding rights reviews; a successful technical check does not authorize publication.

The rules in `.gitignore` do not apply to files already tracked by Git; tracked materials must also be reviewed for publication.

> [!CAUTION]
> The presence of a file in the repository does not establish permission to publish it.

Consult the [applicable licenses](./LICENSE.md#english), [validation guide](./docs/validation.md#integrated-validation-and-release-gates) and [Security Policy](./SECURITY.md#english).

---

<a id="portugues"></a>

<div align="center">

# Diretrizes de Contribuição

<p align="center"><a href="#english">Read in English</a></p>

<p align="center">
<a href="https://github.com/eduardojr-pereira/design-system/issues"><img src="https://raw.githubusercontent.com/eduardojr-pereira/design-system/main/assets/badges/contributions/issues_open.svg" alt="Issues — Open"></a>
<a href="https://github.com/eduardojr-pereira/design-system/pulls"><img src="https://raw.githubusercontent.com/eduardojr-pereira/design-system/main/assets/badges/contributions/prs_welcome.svg" alt="PRs — Welcome"></a>
</p>

*Como contribuir para este repositório, preservando a qualidade técnica, a consistência e a reprodutibilidade.*

</div>

---

### Escopo

Contribuições para componentes, tokens de design, ferramentas de build, documentação e reprodutibilidade são bem-vindas. Respeite as interfaces compartilhadas, as referências originais e as [licenças aplicáveis](./LICENSE.md#portugues).

---

<a id="ambiente-de-desenvolvimento"></a>
<a id="setup-pt-br"></a>

### Instalação e Configuração

Utilize um checkout completo e um ambiente virtual fora dos repositórios-fonte. O [`requirements.txt`](./requirements.txt) da raiz declara as dependências de build. O [manifesto de validação](./.github/validation/requirements.txt) separado inclui os requisitos de build e declara as dependências adicionais de testes.

#### 1. Obtenha o repositório

Execute fora de um checkout existente.

```bash
git clone https://github.com/eduardojr-pereira/design-system.git
cd design-system
```

#### 2. Prepare o ambiente de build

Terminal Linux ou macOS:

```bash
python3 -m venv "$HOME/.venvs/design-system-build"
source "$HOME/.venvs/design-system-build/bin/activate"
python -m pip install -r requirements.txt
python -m pip check
```

Para validação, utilize um ambiente separado e siga o [guia de validação integrada](./docs/validation.md#integrated-validation-and-release-gates-pt-br). Ele documenta as versões de referência do Python e Node.js, a configuração do Chromium, a revisão fixada do Portfolio, o build isolado e os pontos de entrada da regressão. Siga o [workflow de CI](./.github/workflows/ci.yml) para o gate completo; a instalação exclusiva do ambiente de build não comprova a validação.

---

### Fluxo de Contribuição

Antes de propor uma alteração, consulte as [issues](https://github.com/eduardojr-pereira/design-system/issues) e os [pull requests](https://github.com/eduardojr-pereira/design-system/pulls) existentes para evitar duplicações. Para comunicar vulnerabilidades, siga a [Política de Segurança](./SECURITY.md#portugues).

#### Issues

Utilize títulos objetivos e forneça informações suficientes para compreender, avaliar e, quando aplicável, reproduzir o problema.

Estrutura recomendada:

| Campo | Conteúdo |
| --- | --- |
| Context | Contexto e materiais envolvidos. |
| Description | Descrição do problema ou da melhoria proposta. |
| Expected behavior | Comportamento ou resultado esperado. |
| Additional information | Ambiente, evidências e referências relevantes, quando aplicável. |

#### Pull Requests

Crie uma branch dedicada, mantenha as alterações restritas ao escopo proposto e revise as diferenças antes de registrar commits. Adicione apenas os arquivos pretendidos, utilizando caminhos explícitos, e empregue mensagens de commit descritivas.

Estrutura recomendada:

| Campo | Conteúdo |
| --- | --- |
| Summary | Objetivo e motivação da contribuição. |
| Changes | Principais alterações realizadas. |
| Validation | Verificações executadas, resultados e eventuais limitações. |

Quando aplicável, vincule o pull request à issue correspondente.

#### GitHub CLI

As contribuições também podem ser realizadas pelo terminal, utilizando o [GitHub CLI](https://cli.github.com/).

Para abrir uma issue:

```bash
gh issue create --title "Title" --body "Description"
```

Para abrir um pull request a partir de uma branch publicada:

```bash
gh pr create --base main --title "Title" --body "Description"
```

Utilize as estruturas recomendadas acima no corpo das respectivas contribuições.

---

### Padrões de Documentação

Mantenha a organização dos componentes e a consistência entre as versões em inglês e português brasileiro. Preserve rotas públicas, âncoras, contratos estabelecidos e a precisão da terminologia técnica.

Amplie os módulos responsáveis e seus testes antes de introduzir implementações paralelas. Mantenha tokens de design, ativos, componentes reutilizáveis e mensagens localizadas em seus locais canônicos. Mantenha os detalhes técnicos no guia correspondente; utilize o [guia de validação](./docs/validation.md#portugues) para as verificações compartilhadas.

Identifique no pull request as verificações efetivamente executadas, seus resultados e limitações. Diferencie as verificações estruturais da homologação em navegador e da validação científica de responsabilidade dos projetos consumidores.

---

### Diretrizes de Publicação

Antes de propor alterações em ativos, componentes ou artefatos gerados, verifique:

- A proveniência, as atribuições e os direitos de uso e redistribuição aplicáveis.
- A ausência de credenciais, dados pessoais e materiais de acesso restrito.
- A compatibilidade com a revisão aprovada do consumidor e a preservação das árvores de fontes.
- Os gates de liberação e as revisões de direitos pendentes; êxito técnico não autoriza a publicação.

As regras do `.gitignore` não se aplicam a arquivos já rastreados pelo Git, que também devem ser avaliados antes da publicação.

> [!CAUTION]
> A presença de um arquivo no repositório não comprova que sua publicação esteja autorizada.

Consulte as [licenças aplicáveis](./LICENSE.md#portugues), o [guia de validação](./docs/validation.md#integrated-validation-and-release-gates-pt-br) e a [Política de Segurança](./SECURITY.md#portugues).
