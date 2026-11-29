<a id="readme-top"></a>

<div align="center">

| [English](./validation.md) · [Português](./validation.pt-BR.md) |

# Validação compartilhada durante o build

*Verificações estruturais compartilhadas, validação de schemas e contratos de build.*

</div>

---

`tools/validation.py` fornece o contrato compartilhado de validação durante o build. Utiliza apenas a biblioteca padrão do Python e não depende dos módulos de catálogo, apresentação, recursos ou builder.

| API | Contrato |
|---|---|
| `require(condition, message)` | Gera `ValueError` se uma condição falhar. |
| `read_json(path)` | Lê JSON em UTF-8; rejeita chaves duplicadas em objetos de qualquer nível e as constantes não padronizadas `NaN`, `Infinity` e `-Infinity`. |
| `fields(value, expected, label)` | Exige um dicionário com exatamente as chaves esperadas. |
| `LOCALES`, `localized(value, label)` | Declaram os idiomas suportados durante o build (`en`, `pt-BR`); validam strings bilíngues não vazias com exatamente essas chaves. |
| `local_file(root, value)` | Resolve um arquivo regular existente dentro de uma raiz confiável fornecida pelo chamador; rejeita caminhos relativos inseguros e componentes de links simbólicos abaixo dessa raiz. |

As regras originais de validação do catálogo são preservadas. Schemas específicos de domínio, identificadores de tecnologias, argumentos de mensagens, sintaxe de rotas, caminhos de saída e autorização de artefatos permanecem sob responsabilidade de seus respectivos módulos. Este utilitário não constitui uma sandbox completa do sistema de arquivos, não autoriza publicação nem implementa validação de URLs. Não seleciona a raiz do repositório nem gerencia preferências em tempo de execução.

Os serviços de catálogo, builder, recursos, apresentação, catálogo de badges, renderização de badges e apresentação Plotly importam diretamente as funções compartilhadas. Os leitores de configuração de produção utilizam `read_json`; a apresentação continua responsável pela serialização de JSON inerte. A seleção de recursos não importa mais o catálogo de projetos nem o mecanismo de apresentação. As raízes relativas ao repositório são resolvidas pelo serviço correspondente, em vez de serem obtidas de um módulo de outro domínio. Não adicione wrappers de compatibilidade nem utilitários genéricos alheios a esse contrato.

Execute `python -B tests/test_validation.py` e `python -B tests/support.py` no ambiente de testes existente. A regressão completa abrange os contratos de domínio e os componentes existentes. Entradas canônicas válidas devem produzir artefatos de build inalterados; erros de schema devem provocar falhas explícitas.

Os schemas formais Draft 2020-12 em `schemas/` descrevem o registro, os metadados dos projetos, o plano do site, as traduções de responsabilidade dos projetos e as especificações gráficas. Os validadores de domínio existentes continuam sendo a referência para a semântica entre arquivos (unicidade de namespaces, paridade bilíngue, autorização de artefatos, segurança de caminhos, cardinalidade das associações dos gráficos, links e licenciamento). `python -B tools/check_schemas.py --source <portfolio-root>` valida os schemas formais, os documentos registrados e os controles malformados utilizando o pacote `jsonschema` existente em um ambiente de auditoria. Não é uma dependência do builder de produção nem do ambiente de build com versões fixadas; se estiver indisponível, a validação formal fica bloqueada, sem instalar nada. Os schemas são contratos estruturais, não substitutos dos validadores de domínio.

<p align="right"><sub><a href="#readme-top">↑ Voltar ao topo</a></sub></p>

---

<a id="contact"></a>

<!-- EP-FOOTER:START -->
## Contato

<div align="center">

<a href="https://eduardojr-pereira.github.io/data-science-portfolio/"><img src="https://raw.githubusercontent.com/eduardojr-pereira/ep-brand-assets/main/assets/logos/logo_initials.png" alt="EP logo" height="90"></a>

Vamos nos conectar e trocar ideias e oportunidades.

<a href="mailto:eduardojr.pereira@gmail.com"><img src="https://raw.githubusercontent.com/eduardojr-pereira/ep-brand-assets/main/assets/icons/gmail_icon.svg" alt="Email" height="27"></a>&nbsp;&nbsp;
<a href="https://www.linkedin.com/in/eduardo-jr-pereira/"><img src="https://raw.githubusercontent.com/eduardojr-pereira/ep-brand-assets/main/assets/icons/linkedin_icon.svg" alt="LinkedIn" height="27"></a>&nbsp;&nbsp;
<a href="https://github.com/eduardojr-pereira"><img src="https://raw.githubusercontent.com/eduardojr-pereira/ep-brand-assets/main/assets/icons/github_icon.svg" alt="GitHub" height="27"></a>&nbsp;&nbsp;
<a href="https://discord.com/users/533043855122235393"><img src="https://raw.githubusercontent.com/eduardojr-pereira/ep-brand-assets/main/assets/icons/discord_icon.svg" alt="Discord" height="27"></a>

</div>

<!-- EP-FOOTER:END -->
