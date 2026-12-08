<a id="readme-top"></a>

<p align="center"><a href="../README.pt-BR.md#technical-documentation">← Documentação Técnica</a> | <a href="./report_content.md">Read in English</a></p>

<div align="center">

# Contrato genérico do consumidor de relatório (schema v3)

*Conteúdo de relatório, metadados e recursos de evidência autorizados sob responsabilidade do projeto.*

</div>

<div align="center">

[Responsabilidades](#ownership) · [Metadados e plano do site](#metadata-and-site-plan) · [Slot de conteúdo confiável](#trusted-content-slot)  
[Arquivos e gráficos autorizados](#authorized-files-and-charts) · [Aceite](#acceptance) · [Contrato de evidências dos projetos selecionados](#selected-project-evidence-contract)  
[Contato](#contact)

</div>

---

<a id="ownership"></a>

### Responsabilidades

`project.json` é responsável por metadados, IDs/rótulos/títulos/descrições ordenados de seções e declarações explícitas de recursos. `translations.json` é responsável pelos dicionários de idioma exclusivos do projeto. `content/project_content.html` é responsável pela composição do corpo do relatório usando Jinja confiável e componentes EP existentes. Python específico do projeto pode preparar evidências ou especificações JSON de figuras antes de um build; o builder nunca o importa nem executa. Código de navegador específico do projeto pode implementar uma aplicação no slot de conteúdo declarado; deve utilizar os serviços e eventos canônicos `UI.i18n` e `UI.theme`, sem redefinir armazenamento de preferências, navegação, comportamento de componentes ou estilos compartilhados. Análises de origem, datasets, notebooks e código Python permanecem fora do artefato publicado.

`tools/catalog.py` valida os metadados do projeto e a estrutura de seções. `tools/report_content.py` prepara um contexto de projeto, valida seus arquivos declarados, compõe a macro confiável e verifica a ordem de seções renderizadas e identidade de gráficos. `tools/plotly_presentation.py` e `tools/artifact_preview.py` mantêm a responsabilidade pelas vinculações dos gráficos e prévias limitadas. `tools/routing.py` fornece links de origem e validação de rotas locais; `tools/resources.py` seleciona arquivos compartilhados de runtime; `tools/builder.py` orquestra um único build atômico. A estrutura existente do relatório permanece a única responsável pelo head, cabeçalho, main e rodapé da página. Nenhum nome de projeto, regra de renderização específica de coleção, builder secundário ou substituição de template é necessário.

<p align="right"><sub><a href="#readme-top">↑ Voltar ao topo</a></sub></p>

---

<a id="metadata-and-site-plan"></a>

### Metadados e plano do site

O schema v3 utiliza `title`, `subtitle` (opcional; omissão ou null) e `description` como referências estáticas do namespace de `translations.json`. O nome completo é derivado em memória; `sections` contém referências de rótulo, título e descrição. `topic_ids`, tecnologias e declarações de evidência continuam explícitos em `project.json`. O campo opcional `notebook` pode ser omitido ou null quando ausente; um caminho declarado deve resolver para um notebook existente. Os caminhos da documentação seguem por padrão a convenção bilíngue dos READMEs; declare ambos somente para uma substituição explícita (veja [catálogo](catalog.pt-BR.md)). Exemplo parcial (dados sintéticos):

<details>
<summary><strong>Exemplo de metadados</strong></summary>

```json
{
  "schema_version": 3,
  "translation_namespace": "example",
  "title": "content.example.metadata.title",
  "description": "content.example.metadata.description",
  "sections": [
    {"id":"overview","label":"content.example.metadata.overview.label","title":"content.example.metadata.overview.title"},
    {"id":"results","label":"content.example.metadata.results"}
  ],
  "report": {
    "files": [
      {"path":"outputs/summary.csv","role":"artifact","label":"content.example.summary.label","title":"content.example.summary.title","type":"content.example.artifact.tables","category":"content.example.artifact.observations"}
    ],
    "chart_fallback": "content.example.chart.fallback",
    "charts": [
      {"id":"observations","path":"content/charts/observations.json","label":"content.example.chart.label"}
    ],
    "badges": []
  }
}
```

</details>

`sections` é não vazio e ordenado. `navigable` é um booleano opcional (default `true`); `false` exclui apenas o destino do menu local, não a seção do relatório. O macro `content(sections, report)` recebe um mapa ordenado por ID; consulte `sections["id"]` ou itere sobre `sections.values()`. A composição acompanha a ordem declarada, e os marcadores `data-ui-section` correspondem somente ao subconjunto navegável. IDs semânticos autorais e chaves geradas `content.section.<id>.` usam snake_case estrito. O descritor preparado contém `id` interno e `fragment` público derivado trocando underscores por hífens; para links use `section.fragment`. O fragmento não é um segundo campo autoral. IDs inválidos, duplicados e colisões de destinos são rejeitados; links explícitos usam o fragmento público preparado. Um `title` null é permitido somente na primeira seção e deriva seu valor de `name` do projeto; seu rótulo de navegação permanece explícito. `label` é texto de navegação; quando `title` é omitido, o título utiliza o mesmo rótulo localizado. Declare uma referência explícita para um título distinto; null explícito continua reservado à primeira seção. `description` é uma referência estática opcional do dicionário do projeto; omissão e null explícito são equivalentes. `id` é único, minúsculo e portável; `top` é reservado. `report.files`, `report.charts` e `report.badges` são listas explícitas (vazio é válido). `report.metrics` é um mapa opcional de chaves de tradução numéricas geradas para o contrato de seletores numéricos abaixo. Não deve colidir com chaves de mensagem estáticas ou geradas. Tecnologias são herdadas dos metadados existentes, não repetidas em `report.badges`; badges gráficos adicionais devem ser IDs canônicos ativos. Uma declaração de badge não constitui liberação de licença ou marca. Uma entrada de relatório no plano derivado usa `project` igual ao ID imutável registrado do projeto, `title: null` e `sections: []`; este último evita uma segunda fonte de seções. O registro é responsável pela rota pública, não pelo texto do relatório; os caminhos físicos de origem são independentes. A validação `--complete-site` rejeita cenários de relatório v1 apenas textuais. Metadados v1 permanecem disponíveis apenas para prévias técnicas sintéticas; sites completos exigem v3. O registro autoral usa schema v3; o plano interno é derivado em memória.

<p align="right"><sub><a href="#readme-top">↑ Voltar ao topo</a></sub></p>

---

<a id="trusted-content-slot"></a>

### Slot de conteúdo confiável

O arquivo é `content/project_content.html`, relativo ao projeto. Sua saída no nível superior deve ser vazia. Defina uma macro `content(sections, report)`; imports e outras macros são permitidos. O slot é renderizado uma vez dentro do `<main>` canônico; os IDs ordenados de seção `data-ui-section` devem corresponder exatamente aos metadados. A macro canônica de chamador `report_sections.section(section, level=2)` fornece título localizado e descrição opcional. Hero possui sua composição de introdução dedicada. Conclusion, Outputs e References aceitam o mesmo descritor de seção preparado e delegam ao wrapper canônico de seção de relatório. O título declarado é a fonte do título; Outputs usa a descrição compartilhada somente quando nenhuma descrição é declarada. Não aninhe outra estrutura de documento, injete JS/CSS inline nem duplique marcação de componentes. É um contrato confiável de autoria própria, não um sandbox para Jinja, JS, CSS não confiáveis ou dados arbitrários enviados.

<details>
<summary><strong>Exemplo de conteúdo Jinja</strong></summary>

```jinja
{# Responsibility: Compose project-owned report content.
   Boundaries: No shared UI, page shell, or preference implementation. #}
{% import 'components/web/report_sections.html' as r %}
{% import 'components/web/plotly.html' as p %}
{% import 'components/web/localization.html' as t %}
{% macro content(sections, report) %}
  {% call r.section(sections["overview"], 1) %}
    <p{{ t.binding(report.description) }}>{{ t.value(report.description) }}</p>
  {% endcall %}
  {% call r.section(sections["results"]) %}
    {{ p.prepared_chart(report.charts.observations) }}
    {{ r.artifact_explorer('results-files', report.artifacts) }}
  {% endcall %}
{% endmacro %}
```

</details>

O contexto fornece `report.title`, `report.description` (formato compartilhado de referência de mensagem), `report.technologies` (badges canônicos ordenados), `report.badges` (mapa por ID), `report.links` (origem no repositório, notebook opcional, destinos bilíngues de documentação do mesmo resolvedor da Landing), `report.files` (mapa de caminhos publicáveis relativos ao projeto para URLs relativas ao relatório), `report.artifacts` (prévias limitadas preparadas) e `report.charts` (mapa por ID de gráfico declarado). Valores de título/rótulo/descrição da seção em `sections` são chaves de tradução; chame `message(...)` para obter uma referência. `translations.json` usa o formato existente organizado primeiro por idioma `{"en": {"content.example.key": "..."}, "pt-BR": {"content.example.key": "..."}}`, incluindo as regras existentes de argumentos/plurais. Chaves de seções e páginas geradas não podem ser sobrescritas. Mensagens compartilhadas permanecem no EP. Use separadamente identificadores estáveis de dados e textos localizados de exibição.

<p align="right"><sub><a href="#readme-top">↑ Voltar ao topo</a></sub></p>

---

<a id="authorized-files-and-charts"></a>

### Arquivos e gráficos autorizados

Entradas `report.files` exigem `path` e `role`. O campo opcional `label` é uma chave de tradução da descrição exclusiva de artefatos; omissão e null explícito são equivalentes. Artefatos podem declarar adicionalmente `title` e `type` em conjunto como chaves de mensagem não vazias, com uma chave `category` opcional para uma dimensão temática independente. Omita categorias que apenas repetem os tipos de artefato. Omita `label` quando a descrição não acrescentar informação ao título; preserve descrições científicas ou contextuais relevantes. Reutilize as chaves compartilhadas de tipos de artefato quando aplicável; textos de títulos e categorias específicos do projeto permanecem sob responsabilidade do consumidor. Uma figura e uma tabela que apresentam o mesmo tema analítico podem reutilizar uma chave de título independente do formato; seus caminhos, tipos, vinculações de acessibilidade e identidades de download permanecem independentes. O serviço de relatório os resolve em referências localizadas; chaves de tipo/categoria identificam grupos sem interpretar nomes de arquivos ou projetos. Caminhos originais permanecem invariantes. Declare a seção independente Outputs nos metadados de navegação e componha-a usando `r.outputs(descriptor, report.artifacts)` após Conclusion e antes de References, quando aplicável. Listas explícitas de permissão, arquivos regulares sem links simbólicos e caminhos portáveis são obrigatórios. A saída preserva a estrutura de diretórios relativa ao projeto; nenhum diretório inteiro é copiado. Papéis:

- `artifact`: evidência explicitamente publicável sob `outputs/`; PNG/JPG/JPEG/SVG/CSV/JSON/TXT/PDF/XLSX. O auxiliar canônico de prévia renderiza somente prévias limitadas suportadas; PDF/XLSX usam alternativa de download. O autor deve revisar formatos, proveniência, dados privados e conteúdo ativo antes da aprovação.
- `evidence`: CSV/JSON declarado sob `outputs/`, exclusivo do build, sem descrição ou metadados de exibição. Disponível a seletores numéricos, nunca copiado ou exposto em prévia/download. Valores derivados continuam públicos quando renderizados. Arquivos técnicos não referenciados podem permanecer sem declaração.
- `asset`: arquivos intencionalmente publicáveis sob `content/`; PNG/JPG/JPEG/WEBP/SVG/GIF/MP4/JSON/CSV/TXT. Uma aplicação pode usar `report.files[...]` para URL de um léxico declarado, não um caminho presumido. Busca dinâmica por JS e dependências CSS exigem declarações explícitas e revisão no navegador; o verificador de links HTML estáticos não analisa JS/CSS arbitrários.
- `script` / `style`: `.js` / `.css` específicos do projeto somente sob `content/`. Carregados uma vez, na ordem declarada, após os recursos canônicos do head. Sem JS/CSS inline, runtime externo, cópia de estilos compartilhados ou serviço independente de idioma/tema. Limite os seletores específicos da aplicação à própria raiz. Esse contrato permite aplicações locais no cliente; não fornece backend nem transporte geral de formulários.

Especificações de gráficos permanecem sob `content/charts/` e não são copiadas para a saída pública. Cada entrada de gráfico nomeia um arquivo JSON com `figure`, `translations`, `colors`, `palette` obrigatórios e `config` opcional, correspondente ao adaptador `chart_payload` existente (consulte [Plotly](plotly.pt-BR.md)). `report.chart_fallback` é uma referência opcional de mensagem estática do projeto ou compartilhada, resolvida em ambos os idiomas. Um gráfico sem `fallback` explícito herda essa referência. Uma referência própria substitui o padrão; `fallback: null` preserva o comportamento sem mensagem específica. Sem padrão no relatório, cada gráfico deve declarar `fallback` explicitamente. `p.prepared_chart(spec)` compõe a montagem existente e payload inerte canônico. Cada gráfico declarado deve ocorrer exatamente uma vez; especificações/montagens não declaradas, ausentes, alteradas e duplicadas falham. Somente páginas com gráficos declarados carregam o bundle Plotly fixado (incluindo Selected Projects compacto). O bundle e badges compartilhados aparecem uma vez no artefato. Nenhuma geração de dados, treinamento ou recriação de figuras ocorre dentro do builder. Dados de gráficos preparados são publicados no HTML por design; revise todos os traces e dados de hover/custom quanto à possibilidade de publicação.

<p align="right"><sub><a href="#readme-top">↑ Voltar ao topo</a></sub></p>

---

<a id="acceptance"></a>

### Aceite

Execute `python -B tests/test_report_content.py` e `python -B tests/test_report_content_browser.py`, junto com verificações de builder, roteamento, recursos, catálogo, validação e componentes canônicos. Os cenários de teste exercitam um consumidor analítico, uma aplicação no cliente e um consumidor independente sem editar o builder. Cenários sintéticos não estabelecem o aceite dos relatórios reais. Os consumidores reais incluídos no build são determinados pelo registro validado; o aceite visual é específico de cada candidato. Disponibilização pública, texto legal, transporte de contato, direitos e autorização de deploy exigem validação separada. Consulte [builder](builder.pt-BR.md).

<p align="right"><sub><a href="#readme-top">↑ Voltar ao topo</a></sub></p>

---

<a id="selected-project-evidence-contract"></a>

### Contrato de evidências dos projetos selecionados

**Responsabilidade — `project.json` `showcase`:** selecionar evidências a partir de IDs de gráficos e artefatos de saída existentes declarados do projeto, em ordem de exibição. **Limites:** sem dados de gráficos, valores de métricas copiados, texto institucional, código de runtime ou registro adicional. A ordem `featured_order` não nula do registro determina a ordenação dos destaques; registros publicados com `featured_order` não nulo são elegíveis para a seção Selected Projects independentemente da coleção. Um registro em destaque deve possuir contrato v3 e `frames` e `metrics` não vazios; projetos sem destaque não precisam de showcase.

Cada frame possui `chart` (ID único de `report.charts`) e `caption` (chave de tradução do projeto). `tools/project_evidence.py` compartilha as mesmas entradas validadas de gráficos entre consumidores, gerando somente o payload inerte da página com um ID de montagem único. A apresentação compacta é estática, usa tema/idioma e slideshow existentes e não altera a figura salva. A interatividade completa pertence ao relatório.

Cada métrica de showcase possui apenas `label` (chave de tradução) e `metric` (referência a uma definição em `report.metrics`). A definição canônica possui `format`, `decimals` (0–6), `operation` e `operands`. Operandos referem-se a uma fonte declarada em `outputs/` (`artifact` ou `evidence`): o seletor JSON `{file, keys, divisor}` percorre chaves explícitas de objeto e divide por um fator numérico positivo de normalização; o seletor CSV `{file, match, column}` exige exatamente uma linha correspondente a colunas com valores de string. `value` com um operando e formato `number` renderiza o valor; `relative_change` com dois operandos (atual, anterior) e `signed_percent` renderiza `(current/previous - 1) * 100`, rejeitando denominadores zero e números não finitos. Separadores decimais por idioma são aplicados na apresentação. Nenhuma expressão arbitrária, execução Python, leitura de dataset ou regra de negócio específica do projeto é permitida no EP. Autores do projeto são responsáveis pela seleção e normalizadores, significado das métricas e texto editorial. Entradas de gráficos e arquivos de saída permanecem inalterados; nenhuma regeneração de dados é realizada.

`report.metrics` é a fonte única das definições numéricas compartilhadas pelo relatório e showcase, indexadas por identificadores de mensagens `content.<translation_namespace>.*` com segmentos semânticos snake_case. Definições não contêm `label`; cada consumidor fornece o rótulo de apresentação. Referências desconhecidas, campos inline antigos e colisões com traduções estáticas são rejeitados. A resolução é armazenada em cache em ProjectEvidence durante o build. Valores são resolvidos de fontes de saída declaradas antes da renderização do template, não armazenados em translations.json. Inglês usa vírgula para agrupamento e ponto decimal; português brasileiro inverte os separadores, e valores negativos usam o sinal tipográfico de menos. A interpretação narrativa permanece de autoria do projeto. `report.links.knowledge_base` fornece a base canônica do repositório institucional; o projeto declara seus caminhos específicos de referência.

Refinamento do relatório: tecnologias do Hero e links externos de origem ficam dentro da visão geral delimitada. O ritmo de seções do relatório usa tokens de fundações compartilhados; H1 do relatório é maior que H2 da seção. Métricas opcionais `band=true` e conclusões `columns=2` preservam padrões genéricos. A grade de evidências compõe gráfico e interpretação centralizada verticalmente em larguras desktop, com ordem inversa explícita por consumidor e empilhamento com gráfico primeiro abaixo de desktop. Conclusões de duas colunas usam títulos menores, espaço mínimo equivalente a duas linhas de título e comentários dentro do corpo expansível. Prévias de artefatos exibem caminho original como eyebrow acima de título e descrição compactos; imagens preservam proporções originais. References separa links de fontes e técnicos, com faixa de métodos centralizada em largura total. Links de origem do Hero preservam movimento diagonal nativo e linha inferior neutra ao tema, com cobre em hover e foco por teclado. Os destinos dos badges gerais de licença resolvem as seções aplicáveis do par bilíngue de licenças EP. Preserve o texto MIT local do Portfolio; licenças de datasets permanecem declaradas pelo conteúdo da fonte.

Resumos de validação combinam texto com faixas integradas de métricas no desktop, com um único separador externo e conteúdo empilhado abaixo do breakpoint desktop existente. Espaçamentos de evidências separam gráfico e texto sem linhas verticais adicionais; Artifact Explorer alinha seus painéis ao topo.

Badges gerais de licença de código autoral e conteúdo autoral são herdados conforme a política geral (MIT e CC BY-NC 4.0), com destinos em `LICENSE.md` e `LICENSE.pt-BR.md` do EP. `report.licenses` é a lista preparada de badges herdados ordenados; `report.license_exceptions` mapeia opcionalmente qualquer um dos IDs gerais de badges para motivo não vazio de exclusão. Badges excluídos não podem também ser declarados explicitamente. Dados, mídias e marcas de terceiros não são licenciados por herança; suas declarações e direitos permanecem independentes. Chaves de tradução e métricas numéricas pertencentes ao projeto usam `content.<translation_namespace>.*`; o namespace é declarado em metadados v3 e único no registro.

<p align="right"><sub><a href="#readme-top">↑ Voltar ao topo</a></sub></p>

---

<a id="contact"></a>

<!-- EP-FOOTER:START -->
### Contato

<div align="center">

<a href="https://eduardojr-pereira.github.io/data-science-portfolio/"><img src="https://raw.githubusercontent.com/eduardojr-pereira/ep-brand-assets/main/assets/logos/logo_initials.png" alt="EP logo" height="90"></a>

Vamos nos conectar e trocar ideias e oportunidades.

<a href="mailto:eduardojr.pereira@gmail.com"><img src="https://raw.githubusercontent.com/eduardojr-pereira/ep-brand-assets/main/assets/icons/gmail_icon.svg" alt="Email" height="27"></a>&nbsp;&nbsp;
<a href="https://www.linkedin.com/in/eduardo-jr-pereira/"><img src="https://raw.githubusercontent.com/eduardojr-pereira/ep-brand-assets/main/assets/icons/linkedin_icon.svg" alt="LinkedIn" height="27"></a>&nbsp;&nbsp;
<a href="https://github.com/eduardojr-pereira"><img src="https://raw.githubusercontent.com/eduardojr-pereira/ep-brand-assets/main/assets/icons/github_icon.svg" alt="GitHub" height="27"></a>&nbsp;&nbsp;
<a href="https://discord.com/users/533043855122235393"><img src="https://raw.githubusercontent.com/eduardojr-pereira/ep-brand-assets/main/assets/icons/discord_icon.svg" alt="Discord" height="27"></a>

</div>

<!-- EP-FOOTER:END -->
