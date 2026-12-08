<a id="readme-top"></a>

<p align="center"><a href="../README.pt-BR.md#technical-documentation">← Documentação Técnica</a> | <a href="./builder.md">Read in English</a></p>

<div align="center">

# Contrato do builder estático

*Composição de páginas estáticas, distribuição de recursos e validação estrutural.*

</div>

<div align="center">

[Responsabilidades](#ownership) · [Entrada e saída](#input-and-output) · [Validação estrutural do site completo](#complete-site-structural-gate)  
[Consumo imutável](#immutable-consumption) · [Validação](#validation) · [Contato](#contact)

</div>

---

<a id="ownership"></a>

### Responsabilidades

`tools/builder.py` é o único orquestrador: consome o registro validado de [catalog.py](../tools/catalog.py), um plano de páginas derivado em memória e os [serviços de apresentação](presentation.pt-BR.md) canônicos. `tools/routing.py` resolve rotas relativas e valida IDs dos documentos gerados e destinos locais. `tools/resources.py` é responsável pela lista de runtimes permitidos, dependências de recursos CSS e cópia única dos recursos canônicos. Os templates em `templates/` estendem `base.html`; `landing.html` e `report.html` consomem as macros existentes da estrutura. O template base suporta documentos simples e uma composição bilíngue mínima de seções. O [contrato genérico de relatório](report_content.pt-BR.md) adiciona o slot confiável de conteúdo do projeto, gráficos declarados e recursos explícitos; não aprova layouts individuais dos consumidores.

O builder e o serviço de recursos consomem [validation.py](validation.pt-BR.md) diretamente para validação compartilhada; o serviço de recursos não depende do catálogo de projetos ou mecanismo de apresentação. Políticas de schema e URL do domínio permanecem sob responsabilidade de seus respectivos componentes.

<p align="right"><sub><a href="#readme-top">↑ Voltar ao topo</a></sub></p>

---

<a id="input-and-output"></a>

### Entrada e saída

O diretório `--source` contém `config/registry.json`, a única configuração autoral de publicação. O builder deriva o plano em memória. A API Python aceita planos sintéticos explícitos para testes; a CLI não aceita um segundo arquivo de configuração. Contrato interno do plano v1:

- Raiz: `schema_version: 1`, `legal` com `privacy` e `terms` (rotas distintas declaradas de páginas simples), e `pages` ordenadas; `landing_content: true` opcional seleciona o conteúdo institucional canônico.
- Cada página possui exatamente `route`, `kind`, `project`, `title`, `sections`. Rotas são caminhos relativos `.html` sem travessia de diretórios, o caminho reservado `shared/`, queries ou URLs absolutas. É obrigatória uma Landing em `index.html`. Tipos: `landing`, `report`, `plain`. Um relatório identifica um projeto registrado por `project` e define `title` como null (o título vem dos metadados); outras páginas definem `project` como null. Quando o conteúdo institucional é selecionado, a Landing e páginas legais definem `title: null` e `sections: []`; o builder resolve títulos e seções legais do EP Brand e IDs das seções da Landing a partir de navigation. Cenários técnicos de teste e outras páginas simples fornecem títulos bilíngues e seções explícitas.
- Cada seção possui exatamente `id`, `title`, `paragraphs`. IDs são únicos por página, com `top` reservado à estrutura do relatório. Seções da Landing seguem os IDs e a ordem canônicos de navigation, e seus títulos são null (rótulos vêm de navigation). Outras seções fornecem títulos bilíngues. Parágrafos são uma lista de objetos com exatamente strings `en` e `pt-BR` não vazias. O texto passa por escape, não é HTML executável arbitrário. Vinculações de conteúdo usam o serviço de apresentação.
- Não se fabrica texto legal padrão. As rotas de relatórios são resolvidas pelo catálogo a partir do registro, incluindo seu padrão convencional. As minutas legais institucionais são selecionadas explicitamente do EP Brand, enquanto o plano é responsável por seus destinos. Os testes usam documentos simples sintéticos exclusivamente para exercitar o contrato de roteamento. Um relatório real usa schema v3 de metadados de projeto e `sections: []` no plano. Sua ordem de seções, corpo, traduções e recursos explicitamente declarados vêm do [contrato do consumidor de relatório](report_content.pt-BR.md). Uma entrada no registro não é permissão para publicar notebooks, código-fonte, datasets ou outputs. Somente arquivos revisados e explicitamente declarados por um relatório real podem ser copiados; conteúdo de teste e conteúdo legal de produção são distintos.

O builder rejeita colisões de arquivos/diretórios de páginas antes da renderização e valida rotas, IDs de seção, todas as vinculações estáticas, referências locais `href`/`src`/variantes de imagem, fragmentos e IDs duplicados de documentos. Destinos externos de âncoras HTTPS/mailto são permitidos, não consultados. O contrato de roteamento estático também valida referências locais `poster` e `cite` e fragmentos SVG `xlink:href` do mesmo documento. Atributos duplicados, elementos base, documentos ativos embutidos, meta refresh e mecanismos de destino não suportados (incluindo `srcset`, `ping` e ações explícitas de formulário) são rejeitados; novos mecanismos exigem um contrato explícito de consumidor. Essa verificação não é um sanitizador HTML nem auditoria MIME/conteúdo; templates confiáveis, conteúdo com escape e recursos autorizados continuam necessários. Dependências CSS permanecem responsabilidade do serviço de recursos. Recursos canônicos de runtime são preparados em uma única árvore `shared/`: CSS/JS do manifesto, recursos Lottie fixados, localização Plotly, dependências de fontes CSS, favicon/webclip/logo (caminhos de responsabilidade de `resources.shell_images`) e licenças aplicáveis. O seletor de recursos distribui `LICENSE.md` e `LICENSE.pt-BR.md` consolidados em `shared/`, preservando os avisos aplicáveis de copyright e permissão de terceiros. O builder valida ambos os destinos das licenças. Esses avisos acompanham o artefato técnico; sua presença não resolve direitos pendentes de artes ou marcas de terceiros para publicação. A cópia de recursos verifica previamente todos os destinos e rejeita links simbólicos no caminho de saída, nos diretórios pais de destino ou nos arquivos de destino antes de qualquer cópia. Artes de origem e badges inativos ou não solicitados, código Python e configurações não são copiados. A mídia institucional é copiada uma vez da árvore canônica de recursos quando selecionada; recursos dos consumidores são copiados apenas a partir de declarações explícitas de relatório; templates de origem e especificações de entrada de gráficos são exclusivos do build. Não se introduz busca externa em runtime.

A saída deve ser um novo diretório isolado fora de ambos os repositórios de origem; seu diretório pai deve existir. Um diretório temporário irmão é utilizado e movido somente após validação. Saídas existentes nunca são sobrescritas. O builder cria `.nojekyll`, mas não cria workflow nem publica. A mesma versão, entradas e ano de referência produzem conteúdos de arquivo idênticos; timestamps não são garantia de reprodutibilidade. O Builder resolve a data UTC atual uma única vez por padrão. Informe `--build-date YYYY-MM-DD` (ou `build_date=date(...)` na API Python) para reproduzir uma data de referência escolhida; somente o ano de copyright é repassado ao rodapé.

<p align="right"><sub><a href="#readme-top">↑ Voltar ao topo</a></sub></p>

---

<a id="complete-site-structural-gate"></a>

### Validação estrutural do site completo

Use `--complete-site` para um candidato integrado. O plano derivado seleciona conteúdo institucional com `landing_content: true`. O builder exige conteúdo institucional canônico da Landing, um relatório para cada projeto incluído no build na rota canônica resolvida do registro, e as duas rotas legais canônicas. Cada relatório deve usar o contrato v3 do slot de conteúdo, não o cenário técnico v1 de texto. Links de relatórios declarados nos cards da Landing são resolvidos do plano e validados como destinos locais. Âncoras HTTPS absolutas dentro do prefixo do site institucional são verificadas contra o mesmo artefato gerado, incluindo fragmentos. Prévias técnicas parciais continuam suportadas, mas não são candidatas à publicação. Essa validação estabelece somente cobertura estrutural: conteúdo analítico real, aprovação legal, transporte do formulário, direitos de artes, compatibilidade das rotas públicas, aceite no navegador e autorização Git permanecem requisitos de lançamento separados. Não trate cenários de teste como páginas publicáveis.

<p align="right"><sub><a href="#readme-top">↑ Voltar ao topo</a></sub></p>

---

<a id="immutable-consumption"></a>

### Consumo imutável

Checkouts locais, planos e artefatos gerados usados em trabalhos temporários pertencem a `~/Downloads`. O chamador fixa o SHA Git completo do EP Brand e verifica o checkout antes de invocar o builder. O builder não clona, realiza checkout, instala dependências ou executa operações Git. Por exemplo, com `EP_REF` definido para um commit aprovado completo de 40 caracteres e `SOURCE`, `OUTPUT` definidos explicitamente:

<details>
<summary><strong>Comandos de build e reprodução</strong></summary>

```bash
checkout="$HOME/Downloads/ep-brand-build-$EP_REF"
git clone --no-checkout https://github.com/eduardojr-pereira/ep-brand-assets.git "$checkout"
git -C "$checkout" checkout --detach "$EP_REF"
test "$(git -C "$checkout" rev-parse HEAD)" = "$EP_REF"
test -z "$(git -C "$checkout" status --porcelain)"
python3 -m venv "$HOME/Downloads/ep-brand-build-env"
"$HOME/Downloads/ep-brand-build-env/bin/python" -m pip install -r "$checkout/requirements.txt"
"$HOME/Downloads/ep-brand-build-env/bin/python" -m pip check
"$HOME/Downloads/ep-brand-build-env/bin/python" -B "$checkout/tools/builder.py" --source "$SOURCE" --output "$OUTPUT"
```

</details>

Não consuma branches mutáveis no momento do build. Não crie cópia permanente da biblioteca dentro do consumidor. O Portfolio possui workflow de publicação manual; o SHA imutável aprovado do EP e autorização explícita de deploy são necessários na etapa de publicação. Resultado de teste técnico local não é publicação ou aceite visual.

<p align="right"><sub><a href="#readme-top">↑ Voltar ao topo</a></sub></p>

---

<a id="validation"></a>

### Validação

A partir do EP Brand, execute `python -B tests/test_routing.py`, `python -B tests/test_resources.py` e `python -B tests/test_builder.py`. Os testes usam cenários temporários em Downloads e recursos canônicos reais quando executados no repositório. As verificações de arquitetura existentes exigem `Responsibility:` e `Boundaries:`. A regressão completa no navegador utiliza o ambiente separado `requirements_test.txt`; revisão do build integrado e aprovação de lançamento são etapas distintas. As versões fixadas de pacotes Python não fixam o SO, binário do navegador ou hashes das wheels.

O orquestrador compartilha um único registro e catálogo de badges validados com a Landing e relatórios; um cache de evidências de projeto limitado ao build lê traduções declaradas e entradas de gráficos uma vez. A Landing seleciona montagens compactas de gráficos dos metadados do projeto em vez de copiar imagens de evidências do consumidor. Os artefatos declarados do relatório são copiados uma vez em seus caminhos declarados.

#### Reutilização de configurações no escopo do build

O builder compartilha o dicionário de traduções validado, identidade de marca, conteúdo institucional, catálogo de badges e manifesto de dependências de UI com os consumidores durante uma renderização/build. Vinculações de tradução por página e projeto permanecem isoladas. A seleção de recursos é revalidada antes da cópia; não se introduz cache global mutável nem política específica de projeto. Auxiliares independentes mantêm sua validação e comportamento padrão de carregamento.

CSS exclusivo da Landing e scripts deferidos são declarados em `config/ui.json` sob `conditional.landing`; o builder os resolve para a Landing institucional e o copiador de recursos valida o mesmo contrato. Dados de paletas e badges são compartilhados no contexto do build, sem cache global.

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
