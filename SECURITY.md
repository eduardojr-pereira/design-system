<a id="english"></a>

<div align="center">

# Security Policy

<p align="center"><a href="#portugues">Ler em português</a></p>

<p align="center">
<a href="https://github.com/eduardojr-pereira/design-system/actions/workflows/github-code-scanning/codeql"><img src="https://raw.githubusercontent.com/eduardojr-pereira/design-system/main/assets/badges/security/codeql_enabled.svg" alt="CodeQL — Enabled"></a>
<a href="https://docs.github.com/en/code-security/tutorials/secure-your-dependencies/dependabot-quickstart"><img src="https://raw.githubusercontent.com/eduardojr-pereira/design-system/main/assets/badges/security/dependabot_enabled.svg" alt="Dependabot — Enabled"></a>
<a href="https://github.com/eduardojr-pereira/design-system/security/advisories/new"><img src="https://raw.githubusercontent.com/eduardojr-pereira/design-system/main/assets/badges/security/private_reporting_enabled.svg" alt="Private Reporting — Enabled"></a>
</p>

*How to report security concerns and help protect the integrity of this repository.*

</div>

---

### Scope

This policy covers the shared design system, including web components, client-side scripts, build tools, workflow configuration, and dependencies maintained in this repository.

Report security issues that affect this repository. For issues in third-party software, report them to the upstream maintainer as well, where appropriate. Ordinary bugs and academic or analytical corrections are not security vulnerabilities.

For those non-security issues, follow the [Contribution Guidelines](./CONTRIBUTING.md#english). If you suspect a security risk, use the private channel below.

---

### Safe Usage

Review scripts, dependencies and build inputs before execution. Build and test in isolated environments with trusted source revisions; use authorized assets and do not expose credentials or sensitive information in configuration, logs or generated artifacts.

---

<a id="reporting-a-vulnerability"></a>

### Reporting Vulnerabilities

Use GitHub's [private vulnerability reporting](https://github.com/eduardojr-pereira/design-system/security/advisories/new) feature to submit a report privately. Include the following details when available.

| Field | What to include |
| --- | --- |
| Affected component | Component, file, dependency, version or commit. |
| Description | What you observed and under which conditions. |
| Impact | Data, systems or users that could be affected. |
| Reproduction | Steps to reproduce the issue safely in an authorized environment. |
| Evidence | Redacted logs or screenshots and the CWE identifier, if known. |

> [!CAUTION]
> Do not post vulnerabilities, credentials, personal data, or exploit details in public issues, discussions, or pull requests. Remove sensitive information even from private reports.

---

### Vulnerability Management

CodeQL and Dependabot support the review of code and dependencies. Assess findings according to impact, exposure, affected components and available remediation options. Consider compatibility with the validated consumers and the shared build contract when evaluating changes.

Dependabot proposes Python version updates monthly, with at most one open Python version-update pull request per repository. Compatible updates for the same dependency are grouped across configured directories when supported. Security updates are handled separately. Review proposed changes in pull requests and validate compatibility and reproducibility before merging; do not merge automatically.

---

### Responsible Disclosure

Avoid accessing, modifying, or disclosing other people's data or disrupting services. Do not test against systems without authorization. Share only the minimum evidence needed to demonstrate the issue. Coordinate any public disclosure with the maintainer through the private report.

Reports are reviewed on a best-effort basis, using the assessment criteria above. This policy does not establish a guaranteed response time or a bug bounty program.

---

<a id="portugues"></a>

<div align="center">

# Política de Segurança

<p align="center"><a href="#english">Read in English</a></p>

<p align="center">
<a href="https://github.com/eduardojr-pereira/design-system/actions/workflows/github-code-scanning/codeql"><img src="https://raw.githubusercontent.com/eduardojr-pereira/design-system/main/assets/badges/security/codeql_enabled.svg" alt="CodeQL — Enabled"></a>
<a href="https://docs.github.com/en/code-security/tutorials/secure-your-dependencies/dependabot-quickstart"><img src="https://raw.githubusercontent.com/eduardojr-pereira/design-system/main/assets/badges/security/dependabot_enabled.svg" alt="Dependabot — Enabled"></a>
<a href="https://github.com/eduardojr-pereira/design-system/security/advisories/new"><img src="https://raw.githubusercontent.com/eduardojr-pereira/design-system/main/assets/badges/security/private_reporting_enabled.svg" alt="Private Reporting — Enabled"></a>
</p>

*Como comunicar problemas de segurança e contribuir para a proteção e a integridade deste repositório.*

</div>

---

### Escopo

Esta política abrange o Design System compartilhado, incluindo componentes web, scripts do lado do cliente, ferramentas de build, configuração de workflows e dependências mantidas neste repositório.

Relate problemas de segurança que afetem este repositório. Para problemas em software de terceiros, informe também o mantenedor original quando apropriado. Bugs comuns e correções acadêmicas ou analíticas não são vulnerabilidades.

Para esses casos sem impacto na segurança, siga as [Diretrizes de Contribuição](./CONTRIBUTING.md#portugues). Em caso de suspeita de risco à segurança, use o canal privado abaixo.

---

### Uso Seguro

Revise scripts, dependências e entradas do build antes da execução. Realize builds e testes em ambientes isolados, com revisões de fontes confiáveis; utilize ativos autorizados e não exponha credenciais ou informações sensíveis em configurações, logs ou artefatos gerados.

---

<a id="reporting-a-vulnerability-pt-br"></a>

### Relato de Vulnerabilidades

[Comunique a vulnerabilidade em privado pelo GitHub](https://github.com/eduardojr-pereira/design-system/security/advisories/new). Inclua as informações abaixo quando disponíveis.

| Campo | O que incluir |
| --- | --- |
| Componente afetado | Componente, arquivo, dependência, versão ou commit. |
| Descrição | O que você observou e em quais condições. |
| Impacto | Dados, sistemas ou usuários que podem ser afetados. |
| Reprodução | Etapas para reproduzir o problema com segurança em um ambiente autorizado. |
| Evidências | Logs ou capturas de tela sem dados sensíveis e o identificador CWE, se conhecido. |

> [!CAUTION]
> Não divulgue vulnerabilidades, credenciais, dados pessoais ou detalhes de exploração em issues, discussões ou pull requests públicos. Remova informações sensíveis até mesmo dos relatos privados.

---

### Gestão de Vulnerabilidades

CodeQL e Dependabot apoiam a revisão do código e das dependências. Avalie os achados conforme impacto, exposição, componentes afetados e opções de correção disponíveis. Ao avaliar alterações, considere a compatibilidade com os consumidores validados e o contrato de build compartilhado.

O Dependabot propõe atualizações de versões de dependências Python mensalmente, com no máximo um pull request aberto de atualização de versão Python por repositório. Atualizações compatíveis da mesma dependência são agrupadas entre os diretórios configurados quando houver suporte. As atualizações de segurança são tratadas separadamente. Revise as alterações propostas em pull requests e valide a compatibilidade e a reprodutibilidade antes do merge; não faça merge automático.

---

### Divulgação Responsável

Não acesse, modifique ou divulgue dados de outras pessoas nem interrompa serviços. Não teste sistemas sem autorização. Compartilhe apenas a evidência mínima necessária para demonstrar o problema. Coordene a divulgação pública com o mantenedor pelo canal privado do relato.

Os relatos são avaliados conforme a disponibilidade, seguindo os critérios de avaliação acima. Esta política não estabelece prazo garantido de resposta nem programa de recompensas por vulnerabilidades.
