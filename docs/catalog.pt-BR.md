<a id="readme-top"></a>

<div align="center">

| [English](./catalog.md) · [Português](./catalog.pt-BR.md) |

# Catálogo de projetos e metadados

*Registro de projetos, metadados e validação do catálogo.*

</div>

<div align="center">

[Responsabilidades](#ownership) · [Validação](#validation) · [Contato](#contact)

</div>

---

<a id="ownership"></a>

## Responsabilidades

O `config/projects.json` do consumidor utiliza o schema v2: uma lista ordenada de registros `{path, featured}`. O caminho identifica a coleção e o projeto; não há campo duplicado de categoria ou slug. O registro é a única entrada que define a inclusão dos projetos e a ordem dos destaques. Não há descoberta implícita de diretórios.

Cada projeto registrado possui `project.json` (schema v1 para entradas exclusivas do catálogo; v2 para relatórios reais): `name` e `description` bilíngues, entradas de tópicos (`id`, `label` bilíngue), IDs canônicos de tecnologias, caminhos bilíngues de `documentation` e `notebook` opcional (null quando ausente). Os títulos e as descrições existentes em inglês são preservados literalmente. Esses metadados pertencem ao projeto, não ao EP Brand. As definições e a ordenação das tecnologias pertencem a `config/badges.json` e `tools/badge_catalog.py`; não há duplicação de metadados visuais. IDs de tópicos repetidos devem ter rótulos idênticos. `en` e `pt-BR` são obrigatórios. Os caminhos da documentação e do notebook são relativos ao projeto e identificam arquivos existentes; uma referência não autoriza a publicação do conteúdo.

`tools/catalog.py` valida os dois schemas, os caminhos registrados, a unicidade das chaves JSON, a paridade entre idiomas, os IDs canônicos de tecnologias e as referências a arquivos. A validação genérica de JSON, campos, valores bilíngues e arquivos locais é fornecida por [validation.py](validation.pt-BR.md); os schemas de projetos e a política do registro permanecem no catálogo. Retorna registros ordenados e validados ao [builder](builder.pt-BR.md). Campos desconhecidos, duplicidades, travessia de diretórios e links simbólicos são rejeitados. Não escolhe rotas públicas, copia recursos, renderiza páginas nem executa código analítico. O builder estrutural e o módulo de roteamento já validam as rotas de páginas declaradas e a navegação entre seções de relatórios. Para relatórios reais, o v2 exige adicionalmente `sections` ordenadas (ID único, rótulo/título bilíngues, descrição opcional) e uma declaração `report`. Consulte o [contrato de relatórios genéricos](report_content.pt-BR.md) para a composição e os arquivos/gráficos explícitos; não invente caminhos para relatórios ausentes.

As dependências de build têm versões fixadas no `requirements.txt` da raiz; `requirements_test.txt` inclui essas versões e os pacotes adicionais de testes de navegador. O Chromium permanece uma dependência de sistema separada. O consumo com versão fixada e o plano explícito de páginas são documentados no [contrato do builder](builder.pt-BR.md), não no registro. O plano de publicação ativo declara a Landing e o relatório Bike Sharing; o Hangman foi adiado e não é um consumidor ativo. O deploy permanece pendente.

<p align="right"><sub><a href="#readme-top">↑ Voltar ao topo</a></sub></p>

---

<a id="validation"></a>

## Validação

Execute `python3 -B tests/test_catalog.py` a partir do EP Brand (fixtures isoladas em `~/Downloads`). Para metadados reais, chame `load_projects` com a raiz do consumidor. A validação arquitetural em `tests/support.py` exige que o cabeçalho do código autoral contenha `Responsibility:` e `Boundaries:` em inglês; a responsabilidade pelo JSON é documentada aqui, sem utilizar comentários inválidos.

Cada projeto v2 declara um `translation_namespace` único (slug em minúsculas; `page`, `section`, `project`, `landing` são reservados). O registro rejeita namespaces duplicados; as chaves do dicionário e das métricas de responsabilidade do projeto devem começar com `content.<namespace>.`. As chaves de página geradas e as mensagens compartilhadas permanecem sob suas responsabilidades existentes.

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
