<a id="readme-top"></a>

<p align="center"><a href="../README.pt-BR.md#technical-documentation">← Documentação Técnica</a> | <a href="./presentation.md">Read in English</a></p>

<div align="center">

# Temas, internacionalização e recursos compartilhados

*Serviços canônicos de tema, idioma e recursos compartilhados.*

</div>

<div align="center">

[Responsabilidades e contrato de carregamento](#ownership-and-loading-contract) · [Referências de tradução](#translation-references) · [Recursos compartilhados e Lottie](#shared-assets-and-lottie)  
[Validação](#validation) · [Contato](#contact)

</div>

---

<a id="ownership-and-loading-contract"></a>

### Responsabilidades e contrato de carregamento

<details>
<summary><strong>Responsabilidades dos componentes</strong></summary>

| Responsável | Responsabilidade |
|---|---|
| `styles/foundations.css` | Paleta semântica e tipografia, sem estado de preferências. |
| `scripts/theme.js` | Uma preferência de tema, aplicação antecipada, persistência, evento. |
| `scripts/i18n.js` | Uma preferência de idioma, consulta de mensagens, formatação de plurais/números, vinculações de texto e atributos, evento. |
| `config/translations.json` | Mensagens EN/PT-BR compartilhadas. |
| `components/web/localization.html` | Primitivas declarativas de vinculação Jinja, sem dicionários locais. |
| `scripts/assets.js` | Resolução canônica de URLs, cache de origem/player, ciclo de vida do Lottie. |
| `tools/presentation.py` | Referências de mensagens validadas, configuração de página e tags de recursos do head para builder/testes. |
| `config/ui.json` | Ordem de dependências e registro de recursos/runtime de animação fixado. |

</details>

`head_resources(resource_base, local)` emite configuração e scripts síncronos de tema/i18n/movimento antes dos estilos, depois os scripts deferidos dos componentes. A base de recursos deve referir-se a uma única versão da biblioteca canônica (por exemplo, `./` ou `../`). É fornecida pelo [builder](builder.pt-BR.md); não codifique uma URL mutável de `main`. `brand.json` é responsável pelo `asset_root` relativo. O auxiliar não constrói página nem copia recursos. `static_message` valida referências de mensagens sem argumentos em ambos os idiomas; `inert_json` serializa com segurança dados de script para configuração da página e especificações de gráficos. A publicação permanece uma responsabilidade separada do consumidor. A Landing institucional e as páginas legais não carregam o CSS de seções de relatório nem o script do explorador de artefatos; páginas legais e Landing sem quadros de gráficos também omitem o adaptador Plotly. O site completo continua distribuindo esses recursos compartilhados para os relatórios.

A precedência de idioma é uma escolha explícita armazenada (`ui.locale`), primeiro idioma suportado do navegador (en ou pt mapeado para en/PT-BR), depois inglês. A precedência de tema é uma escolha explícita armazenada (`ui.theme`), depois a preferência do sistema. Com armazenamento indisponível, ambos os controladores permanecem utilizáveis em memória. O idioma inicial do navegador é definido antes do body; uma página inicialmente em idioma diferente do inglês oculta a alternativa não traduzida até a tradução síncrona em DOMContentLoaded, sem timeout arbitrário. Sem JavaScript, o HTML em inglês e seu tema padrão permanecem visíveis. O armazenamento de tema e idioma é compartilhado por páginas da mesma origem. Outras origens não compartilham armazenamento. `UI.theme.set('light'|'dark')` e `UI.i18n.set('en'|'pt-BR')` são os únicos setters; `current()` lê cada estado. `UI.i18n.isReady()` indica que as vinculações iniciais do DOM foram aplicadas (incluindo a alternativa em inglês em caso de falha inicial); consumidores tardios podem inicializar imediatamente, caso contrário escutam o evento de idioma confirmado. Os eventos `ui:themechange` e `ui:languagechange` são emitidos após aplicação, e os componentes não os emitem por conta própria.

A configuração JSON de build é lida por [validation.py](validation.pt-BR.md), que também declara os identificadores de idioma suportados no build. Responsabilidade pelas chaves de mensagens, paridade de argumentos, serialização inerte e vinculações Jinja permanecem com presentation.

<p align="right"><sub><a href="#readme-top">↑ Voltar ao topo</a></sub></p>

---

<a id="translation-references"></a>

### Referências de tradução

`validate_dictionary(source, prefix)` valida um dicionário organizado por idioma sem combiná-lo; `dictionaries()` valida ambas as fontes antes de compor um novo dicionário de página. Textos bilíngues gerados usam `register_message()` para verificar os dois destinos e os argumentos das mensagens antes de inserir qualquer valor. A combinação em lote dos dicionários de projetos mantém suas verificações próprias de colisão.

`environment(local)` valida chaves, paridade de idiomas e argumentos de mensagens, depois disponibiliza `message(key)` ao Jinja. Chaves compartilhadas usam `shared.*`; chaves locais usam `content.*` e não podem sobrescrever textos compartilhados. Forneça traduções locais na mesma estrutura JSON organizada primeiro por idioma de `config/translations.json`. O builder fornece dicionários específicos da página na geração e chama `validate_bindings(html, local)` antes de gravar cada documento renderizado. Chaves de vinculação estáticas devem existir e não exigir argumentos de runtime. O runtime resolve todas as vinculações no idioma candidato antes de confirmar qualquer texto, preferência ou evento; mudanças inválidas deixam o estado anterior intacto. Metadados de busca do catálogo usam o mesmo dicionário bilíngue no momento da renderização. Textos literais fornecidos às macros são dados invariantes (por exemplo, Python, nome de projeto inalterado entre idiomas); use `message(key)` para qualquer conteúdo traduzido. Exemplo:

```jinja
{% import 'components/web/navigation.html' as n %}
{{ n.diagonal(message('shared.project.view'), project.href) }}
```

Uma macro grava a alternativa em inglês e `data-i18n-text`, `data-i18n-aria-label`, `data-i18n-placeholder`, `data-i18n-alt` ou `data-i18n-title` usando o auxiliar comum de vinculação. Vincule texto somente em nós folha, não em wrappers contendo ícones ou controles. Não são utilizados textos HTML traduzidos nem `innerHTML`. `UI.i18n.bind(node,target,key,args)` em runtime atualiza vinculações dinâmicas; `bindFrom` transfere uma vinculação existente de mensagem ou literal invariante; `clear` a remove. Contagens do catálogo usam uma mensagem plural completa com argumentos numéricos; zero é plural. Estado de envio vincula a mensagem correspondente, não um segundo dicionário. Mudanças mantêm identificadores atuais de filtros, consulta, slide, intenção de reprodução e estado de envio. Clones da marquee são cópias decorativas sem vinculações de tradução. Tokens nativos de Plotly `%{...}` são preservados pelo formatador de mensagens; [o adaptador opcional de gráficos](plotly.pt-BR.md) consome o mesmo dicionário. Os relatórios de projetos publicados utilizam o contrato atual de gráficos. A integração é validada por consumidor; disponibilização pública e transporte real de contato permanecem separados.

<p align="right"><sub><a href="#readme-top">↑ Voltar ao topo</a></sub></p>

---

<a id="shared-assets-and-lottie"></a>

### Recursos compartilhados e Lottie

`UI.assets.url(relativePath)` resolve recursos canônicos a partir da base configurada, rejeitando travessia de diretórios e caminhos absolutos. Um consumidor deve fornecer URLs de figuras específicas do projeto, não adicioná-las ao registro da marca. O carregador consome um único registro em `config/ui.json`, baixa cada JSON uma vez por página, clona dados de origem antes de qualquer recoloração e carrega sob demanda um único runtime local fixado. `UI.assets.mount(host,{id,variant:'theme',colorToken,onReady})` monta uma animação; o chamador é responsável pela interação e semântica dos frames. `get(host)` retorna o player pronto, `isPending(host)` identifica uma montagem em andamento até ficar pronta ou falhar, e `unmount(host)` o descarta. Links animados não remontam durante carregamento pendente; após uma falha real podem tentar novamente em nova interação. A reprodução e a restauração do estado em mudanças de visibilidade da página continuam sob responsabilidade do consumidor de links animados. Mudanças de tema remontam recursos temáticos ou recoloridos, carregamentos assíncronos obsoletos não podem substituir montagem mais recente, e hosts desconectados são descartados. Os Lotties temáticos reutilizam um JSON grafite; o carregador aplica branco ou cobre às formas grafite preservando as demais cores. O colorToken explícito mantém seu comportamento. A semântica dos frames do checkbox permanece em Navigation (selecionado 44–85, seleção 0–44, desseleção 85–119). A alternativa estática é preservada se o player ou dados estiverem indisponíveis. O player SVG define explicitamente `rendererSettings.runExpressions=false` para cada montagem. Trata-se de defesa em profundidade, não garantia de segurança para dados de animação arbitrários. Não carregue JSON de animação não confiável.

Runtime: Lottie-web 5.12.2, commit upstream `airbnb/lottie-web` `846dbf2a5c40df245db4307490cecae02b9dcca4`; o `build/player/lottie.min.js` fixado é armazenado literalmente em `assets/vendor/lottie/`. Os hashes de blobs Git originais do player e licença são registrados como proveniência upstream no manifesto; o aviso MIT deve acompanhar o runtime. Autoria individual de animações e evidências de origem são documentadas em [animations.pt-BR.md](animations.pt-BR.md); a licença do player não é a licença da animação. Os [avisos globais de terceiros](../LICENSE.pt-BR.md#third-party-notices) acompanham os recursos distribuídos. Os testes de contrato canônicos verificam o player fixado e o aviso MIT consolidado em relação à proveniência upstream. Sem consulta a CDN em runtime ou cópia adicional por componente. O builder estrutural copia os recursos canônicos de runtime declarados e os arquivos consolidados `LICENSE.md` e `LICENSE.pt-BR.md` da mesma versão. A publicação real do consumidor deve preservar esse contrato de versão imutável. Outros recursos visuais e licenças originais permanecem inalterados.

As imagens estáticas mantêm sua origem e o texto alternativo localizado. Use SVG intrinsecamente adaptável ao tema quando necessário. A macro `badges(items)` aceita pares resolvidos do catálogo canônico. Os relatórios e as variantes não editoriais de cards utilizam o renderizador compartilhado de badges; os cards editoriais da Landing omitem as imagens, preservando os rótulos pesquisáveis das tecnologias. Verifique a composição dos consumidores separadamente da disponibilização pública. `UI.assets.json(path)` disponibiliza o mesmo carregador de origem JSON com cache para arquivos canônicos de recursos, incluindo o idioma opcional de Plotly; consumidores não devem modificar objetos de origem em cache. Requisições de runtime/origem com falha são removidas do cache; uma montagem posterior ou atualização pertinente de tema pode tentar novamente. Alternativas estáticas permanecem acessíveis e falhas são informadas no console do navegador.

<p align="right"><sub><a href="#readme-top">↑ Voltar ao topo</a></sub></p>

---

<a id="validation"></a>

### Validação

Execute `python -B tests/support.py` em ambiente isolado instalado a partir de `requirements_test.txt`, com navegador compatível com Chromium, fontes canônicas e runtime fixado. O executor completo valida ambos os manifestos de dependências antes da regressão. Os testes usam o mesmo manifesto/auxiliar de head e um cenário de mesma origem interceptado que serve arquivos locais reais; nenhuma rede externa é necessária após instalação. O teste do checkbox exige o player real, não um mock; testes validam paridade de tradução, proteção da primeira renderização, mudanças de idioma, estados dinâmicos, persistência após recarregamento, preferência de tema e alternativa. As escalas ópticas de Header/Footer são cobertas pela suíte local da estrutura; consulte [Cabeçalho e Rodapé](shell.pt-BR.md). Verifique separadamente as páginas integradas dos consumidores, incluindo conteúdo Plotly, e a disponibilização pública. O transporte de contato está desabilitado na configuração vigente; a validação do provedor é necessária antes de habilitá-lo.

Para composição e configuração de Header e Footer, consulte [Cabeçalho e Rodapé](shell.pt-BR.md).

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
