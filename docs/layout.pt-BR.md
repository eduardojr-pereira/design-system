<a id="readme-top"></a>

<p align="center"><a href="../README.pt-BR.md#technical-documentation">← Documentação Técnica</a> | <a href="./layout.md">Read in English</a></p>

<div align="center">

# Layout editorial canônico

*Contêineres editoriais responsivos, grids e recursos tipográficos.*

</div>

<div align="center">

[Visão Geral](#overview) · [Composição](#composition) · [Integração dos consumidores](#consumer-integration) · [Recursos tipográficos](#typography-resources)  
[Contato](#contact)

</div>

---

<a id="overview"></a>

### Visão Geral

`styles/foundations.css` é responsável pela tipografia, pelas cores semânticas e pelos tokens de espaçamento. `styles/layout.css` é responsável por todos os tokens de layout responsivo, contêineres editoriais, grid e variantes de extensão em colunas iguais. Os estilos específicos de cada página compõem essas primitivas.

<p align="right"><sub><a href="#readme-top">↑ Voltar ao topo</a></sub></p>

---

<a id="composition"></a>

### Composição

Seção → Contêiner → Grid → Componentes.

- Full bleed: largura irrestrita.
- Wide: até 120rem de conteúdo útil, com margens laterais responsivas.
- Reading: até 70ch, alinhado à composição ao redor.
- Grid editorial: 4 colunas em dispositivos móveis, 8 em tablets, 12 em notebooks e desktops. Os espaços entre colunas seguem os tokens canônicos de espaçamento.

Os consumidores selecionam extensões utilizando `--ui-span-tablet` e `--ui-span-desktop` nos filhos diretos do grid. Cada filho direto começa com extensão de largura total, para que grids aninhados não herdem extensões da composição externa. A variante aplicável ou a composição do consumidor define extensões mais estreitas.

As seções permanecem responsáveis pelo ritmo vertical, fundos e altura dependente do conteúdo. As primitivas compartilhadas de layout não impõem altura fixa da viewport.

Os limiares responsivos iniciais são 48rem, 64rem e 90rem. O limite de interpolação de 80rem ajusta apenas as margens. Verifique a composição responsiva em cada consumidor e valide separadamente a disponibilização pública.

Estilos específicos de páginas e tokens independentes de tema não pertencem a este módulo.

<p align="right"><sub><a href="#readme-top">↑ Voltar ao topo</a></sub></p>

---

<a id="consumer-integration"></a>

### Integração dos consumidores

As seções editoriais da Landing e as seções de relatórios utilizam o contêiner Wide. As composições imersivas da Landing utilizam o layout contextual do consumidor, em vez de impor a geometria da viewport às primitivas compartilhadas.

Os grids analíticos e o catálogo All Projects utilizam o mesmo mecanismo `ui-editorial-grid` e as variantes de extensão `ui-grid--two` / `ui-grid--three`. A composição das evidências analíticas permanece em `styles/analytical.css`. Os contêineres Reading limitam a largura do texto sem restringir gráficos e tabelas.

Contêineres Wide aninhados não introduzem uma segunda margem lateral de página.

<p align="right"><sub><a href="#readme-top">↑ Voltar ao topo</a></sub></p>

---

<a id="typography-resources"></a>

### Recursos tipográficos

Inter Regular e Inter Italic utilizam recursos de fontes variáveis correspondentes da versão 4.001 de Inter. A variante itálica é distribuída sob o aviso OFL existente de Inter.

Fonte: https://github.com/google/fonts/tree/e1d6480102fed30739fead0faee463101f892c8f/ofl/inter

Blob Git da variante itálica: c177578428248f08eedcc60e292acc6f414c2167

A família canônica Inter seleciona a face itálica genuína por meio de font-style: italic. Os consumidores não devem registrar famílias de fontes independentes nem duplicar recursos tipográficos.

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
