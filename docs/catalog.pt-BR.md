<a id="readme-top"></a>

<p align="center"><a href="../README.pt-BR.md#technical-documentation">← Documentação Técnica</a> | <a href="./catalog.md">Read in English</a></p>

<div align="center">

# Catálogo de projetos e metadados

*Registro de projetos, metadados e validação do catálogo.*

</div>

<div align="center">

[Responsabilidades](#ownership) · [Validação](#validation) · [Contato](#contact)

</div>

---

<a id="ownership"></a>

### Responsabilidades

O `config/registry.json` do consumidor usa schema v3: `schema_version`, `legal` e listas ordenadas `collections`, `topics`, `domains` e `projects`. Cada entrada exige `id`, `source_path`, `collection_id` e `published`. A omissão de `route` resolve para `<source_path>/reports/index.html`; uma rota explícita preserva um destino público independente. Null não é uma rota. Antes de realocar a origem de um projeto publicado, mantenha explicitamente sua rota pública existente se o padrão a alterar. A identidade independe da localização física, coleção e URL. `published` seleciona inclusão no build, não autoriza deploy. `featured_order` pode ser omitido (equivalente a null) ou ser um inteiro positivo único; só projetos incluídos podem ser destacados. A ordem de `projects` define o catálogo, independentemente da ordem dos destaques. O campo opcional `landing_card` define título e subtítulo bilíngues dos cards, independentes dos metadados do relatório. Não há descoberta implícita de diretórios. Cada coleção define `id`, `label` singular bilíngue e `filter_label` bilíngue. O card e o relatório consomem o mesmo `label`; o filtro usa a variante editorial declarada. IDs desconhecidos, duplicados ou reservados (`all`) são rejeitados.

O objeto opcional `landing_card` contém dois valores bilíngues, `title` e `subtitle`, usados exclusivamente na apresentação do catálogo. Os metadados originais permanecem canônicos para o relatório e a busca. Campos desconhecidos, idiomas ausentes e traduções vazias são rejeitados.

O Registry v3 define `domains`, uma lista plana e ordenada de IDs e rótulos bilíngues. Cada projeto pode declarar `primary_domain_id` (ID conhecido ou null; a omissão significa não classificado) e `secondary_domain_ids` (IDs conhecidos, únicos, sem repetir o principal; a omissão significa lista vazia). Nenhum domínio é inferido da coleção, dos temas ou das tecnologias. O filtro Areas usa a união desses domínios nos projetos incluídos; eventuais contagens profissionais devem usar somente o domínio principal, com projetos sem principal contabilizados separadamente como não classificados. Temas e tecnologias permanecem independentes. Novos domínios são dados, não condições do Builder.

Cada projeto incluído no build possui `project.json` (schema v4): referências estáticas `title`, `subtitle` (opcional; omissão ou null) e `description` para `translations.json`, referências de tópicos (`topic_ids`), IDs canônicos de tecnologias, caminhos bilíngues opcionais de `documentation` (utiliza `README.md` e `README.pt-BR.md` por padrão; uma substituição explícita deve fornecer ambos os idiomas) e `notebooks` opcional (array ordenado de caminhos relativos únicos de notebooks; omissão normalizada para `[]`, null é inválido). Esses metadados pertencem ao projeto, não ao Design System. As definições e a ordenação das tecnologias pertencem a `config/badges.json` e `tools/badge_catalog.py`; não há duplicação de metadados visuais. O registro `topics` em `config/registry.json` define IDs únicos, rótulos bilíngues e ordem dos filtros. `topic_ids` contém somente IDs conhecidos e não repetidos; rótulos são resolvidos em memória. Os tópicos permanecem na busca textual e na apresentação dos projetos. `en` e `pt-BR` são obrigatórios. Os caminhos da documentação e do notebook são relativos ao projeto e identificam arquivos existentes; uma referência não autoriza a publicação do conteúdo.

`tools/catalog.py` valida os contratos estruturais e semânticos do registro e dos metadados, os caminhos registrados, a unicidade das chaves JSON, a paridade entre idiomas, os IDs canônicos de tecnologias e as referências a arquivos. A validação genérica de JSON, campos, valores bilíngues e arquivos locais é fornecida por [validation.py](validation.pt-BR.md); os schemas de projetos e a política do registro permanecem no catálogo. Retorna registros ordenados e validados ao [builder](builder.pt-BR.md). Campos desconhecidos, duplicidades, travessia de diretórios e links simbólicos são rejeitados. Resolve as rotas canônicas de relatórios conforme o contrato do registro, mas não copia recursos, renderiza páginas nem executa código analítico. O builder e o módulo de roteamento validam as rotas de páginas declaradas e a navegação entre seções de relatórios. Para relatórios reais, o v4 exige adicionalmente `sections` ordenadas (ID único, referência de rótulo obrigatória, título e descrição opcionais) e uma declaração `report`. Consulte o [contrato de relatórios genéricos](report_content.pt-BR.md) para a composição e os arquivos/gráficos explícitos; não invente caminhos para relatórios ausentes.

As dependências de build têm versões fixadas no `requirements.txt` da raiz; `.github/validation/requirements.txt` inclui essas versões e as dependências adicionais de validação institucional. O Chromium permanece uma dependência de sistema separada. O consumo com versão fixada e o plano derivado em memória são documentados no [contrato do builder](builder.pt-BR.md), não no registro. O registro seleciona os relatórios incluídos no build; a Landing institucional e as páginas legais integram o plano derivado. A inclusão no build não autoriza deploy.

<p align="right"><sub><a href="#readme-top">↑ Voltar ao topo</a></sub></p>

---

<a id="validation"></a>

### Validação

Execute `python3 -B tests/test_catalog.py` a partir do Design System (fixtures isoladas em `~/Downloads`). Para metadados reais, chame `load_projects` com a raiz do consumidor. A validação arquitetural em `tests/support.py` exige que o cabeçalho do código autoral contenha `Responsibility:` e `Boundaries:` em inglês; a responsabilidade pelo JSON é documentada aqui, sem utilizar comentários inválidos.

Cada projeto v4 declara um `translation_namespace` único (slug em minúsculas; `page`, `section`, `project`, `landing` são reservados). O registro rejeita namespaces duplicados; as chaves do dicionário e das métricas de responsabilidade do projeto devem começar com `content.<namespace>.`. As chaves de página geradas e as mensagens compartilhadas permanecem sob suas responsabilidades existentes.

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
