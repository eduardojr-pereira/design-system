<a id="readme-top"></a>

<p align="center"><a href="../README.pt-BR.md#technical-documentation">← Documentação Técnica</a> | <a href="./shell.md">Read in English</a></p>

<div align="center">

# Cabeçalho e Rodapé

*Composição compartilhada do cabeçalho e rodapé, responsabilidades e validação.*

</div>

<div align="center">

[Responsabilidades](#ownership) · [Uso](#usage) · [Validação](#validation)  
[Contato](#contact)

</div>

---

<a id="ownership"></a>

### Responsabilidades

- `components/web/header.html` e `components/web/footer.html`: composição contextual; consomem os componentes canônicos de navegação, botões, localização e redes sociais. `config/brand.json` é responsável pelas URLs institucionais; `config/navigation.json` é responsável pelos IDs das seções da Landing, papéis semânticos, ordem, destinos sociais e rótulos. As traduções estão em `config/translations.json`.
- `styles/header.css` e `styles/footer.css`: layout da estrutura, posicionamento responsivo e geometria óptica editorial dos ícones; consomem as fundações compartilhadas, [movimento](motion.pt-BR.md), [navegação](navigation.pt-BR.md) e [botões](buttons.pt-BR.md).
- `scripts/navigation.js`: mede a altura fixa, encaminha comandos de preferências e sincroniza uma animação opcional aprovada com o estado do expansível nativo. As preferências globais seguem [presentation.pt-BR.md](presentation.pt-BR.md).
- `components/web/animated_icons.html`, `styles/animated_icons.css`, `scripts/animated_icons.js`: arte compartilhada de links, alternativa estática, intenção de reprodução em hover/foco e movimento reduzido no frame final. O carregamento de recursos e variantes pertence a UI.assets (consulte [presentation.pt-BR.md](presentation.pt-BR.md)).
- `components/web/footer.html` e `styles/animated_icons.css`: conteúdo Follow & Connect, ações somente com ícones e geometria. O elemento pai controla o posicionamento; não há player ou estado de preferências separado.

Os títulos do rodapé usam as [primitivas editoriais](editorial.pt-BR.md) compartilhadas; posicionamento e espaçamento permanecem responsabilidades da estrutura.

<p align="right"><sub><a href="#readme-top">↑ Voltar ao topo</a></sub></p>

---

<a id="usage"></a>

### Uso

Carregue brand e navigation da mesma versão imutável do Design System. A chave existente `brand_assets` em `config/brand.json` aponta para o repositório Design System; seu nome permanece por compatibilidade com os consumidores atuais. O destino canônico da Landing é `brand.website`. Os papéis de seção home/about/portfolio resolvem IDs em `navigation.sections` por meio de `navigation.landing_href`. Não codifique fragmentos diretamente nem repita URLs. O builder deve verificar as seções de destino reais antes da publicação.

```jinja
{% import 'components/web/header.html' as h %}
{% import 'components/web/footer.html' as f %}
{{ h.landing_header(brand,navigation,logo_src) }}
{{ f.footer(brand,navigation,'',logo_src,privacy_href,terms_href,year=build_year) }}
```

Composição do relatório:

```jinja
{{ h.report_header(brand,navigation,sections,landing_url,logo_src) }}
{{ f.footer(brand,navigation,none,logo_src,privacy_href,terms_href,year=build_year,report=true) }}
```

`build_year` é fornecido pelo Builder, a partir da data de referência; fixtures diretas devem fornecer um ano explícito.

`sections` contém chaves de tradução locais do projeto e hrefs de fragmentos locais, correspondentes aos IDs `data-ui-section`. Para cenários de teste locais, uma URL resolvida da Landing sem fragmento pode ser fornecida a ambas as macros de relatório; `none` seleciona `brand.website`. O logo do rodapé e EP. do Header resolvem o mesmo papel home de Navigation/Home. Back to Portfolio está presente uma vez em cada Header de relatório e aponta para o papel portfolio. Back to Top aponta para o `#top` atual, após Terms of Use, somente nos rodapés dos relatórios (inclusive a área interna de leitura nas páginas legais). Os rodapés da Landing e do relatório renderizam o mesmo componente social apenas com ícones exatamente uma vez, na última coluna; o formulário de contato não o renderiza. A ordem das redes é LinkedIn, GitHub, Gmail, Discord. Os rótulos permanecem acessíveis, com tooltips localizados; a arte usa a cor do tema em repouso e cobre em hover/foco, repete nas redes sociais e reproduz uma vez na navegação. No mobile, os links sociais formam uma linha horizontal. Movimento reduzido e abas inativas param no frame final.

Landing, relatórios e páginas legais compartilham um expansível nativo de navegação em todas as larguras. A linha única contém o logo, seletores de idioma e tema e o menu à direita. O painel reúne links contextuais de seções, retorno nos relatórios e páginas legais e os três destinos GitHub, sem submenu. A seção ativa permanece marcada. O expansível e a arte estática Hamburger/X funcionam sem JavaScript ou Lottie; variantes temáticas opcionais aprovadas usam UI.assets e nunca bloqueiam abertura ou fechamento. Movimento reduzido mantém a arte estática. O cabeçalho mede `--ui-sticky-offset` e permanece visível durante a rolagem e preserva a repetição da entrada por idioma visível. O rodapé usa uma coluna de identidade e três colunas de mesma largura para navegação, recursos e redes sociais, com espaçamentos iguais; tablet mantém as três últimas iguais e mobile centraliza a ação do CV. A identidade consiste em logo/nome, dois parágrafos compartilhados de biografia e a ação canônica do CV; sem tagline, título About ou marca d'água. Navigation usa links compactos com arte, sem descrições ou setas. Resources contém Portfolio, Knowledge Base e Blog; este último usa o aviso compartilhado de desenvolvimento em vez de um destino fictício. Os links legais permanecem ao lado do copyright, com Back to Top somente nos relatórios. Tablet e mobile reorganizam o layout sem alterar a ordem. Escalas ópticas editoriais: Home 136%, Award 100%, All Projects 95%, About Me 180%, Contact 80%. Os ícones editoriais usam a cor do tema em repouso e cobre em hover. `logo_src` resolve o logo canônico; URLs legais devem ser destinos reais fornecidos pelo builder, não placeholders. Nenhuma migração de documentos ou conteúdo legal é gerada aqui.

<p align="right"><sub><a href="#readme-top">↑ Voltar ao topo</a></sub></p>

---

<a id="validation"></a>

### Validação

Execute `python3 tests/support.py` com os recursos canônicos e o navegador suportado. Os cenários de teste da estrutura cobrem destinos contextuais, posicionamento/ordem das redes sociais, navegação universal, temas/idiomas, alternativa nativa e reprodução real do Lottie compartilhado. Os testes locais são somente verificações técnicas. Verifique separadamente a composição integrada da estrutura e a disponibilização pelo GitHub Pages.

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
