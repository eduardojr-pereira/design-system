<a id="readme-top"></a>

<div align="center">

| [English](./landing.md) · [Português](./landing.pt-BR.md) |

# Integração da Landing

*Composição da página institucional, configuração e contratos compartilhados de interação.*

</div>

<div align="center">

[Configuração institucional e contratos de mídia](#institutional-configuration-and-media-contracts) · [Composição das seções](#section-composition) · [Movimento e localização](#motion-and-localization)  
[Contato](#contact)

</div>

---

O plano derivado do registro seleciona a Landing institucional canônica com `landing_content: true`. Sem esse campo, cenários técnicos de teste mantêm seu contrato original. `config/institutional.json` é responsável pelo título bilíngue da página, texto editorial, painéis About, referências de mídia, geometria do CTA e conteúdo atual das páginas legais; `config/brand.json` e `config/navigation.json` permanecem fontes de autoridade para identidade e navegação. `tools/institutional.py` carrega o conteúdo e valida a mídia institucional; `tools/landing.py` mapeia registros autorizados do catálogo e evidências de projetos para entradas dos componentes canônicos. `templates/landing_content.html` compõe as seções aprovadas por meio de `templates/landing.html`. `styles/landing.css` e `scripts/landing.js` são responsáveis pelo layout e comportamento específicos da Landing, não pelo estado global de preferências ou movimento.

<p align="right"><sub><a href="#readme-top">↑ Voltar ao topo</a></sub></p>

---

<a id="institutional-configuration-and-media-contracts"></a>

## Configuração institucional e contratos de mídia

- **Responsabilidade — `config/institutional.json`:** schema v1 com `copy`, `about`, `media`, `outlines`, `page_title`, `cv` e `legal` (privacy e terms, cada um com título, subtítulo, data de revisão, seções e referências). Preserve valores bilíngues, IDs de responsabilidade da navegação e caminhos inertes de CTA. **Limites:** sem métricas de projetos, evidências, registro, rotas de deploy ou preferências de runtime.
- **Responsabilidade — `assets/media_provenance.json`:** schema v1, `assets` indexado por caminhos de recursos relativos à raiz do EP com SHA-256 atual e metadados de origem/direitos. **Limites:** sem declaração de permissão, evidência analítica ou dados de runtime. Os hashes originais dos recursos otimizados são preservados em `derived_from_sha256`; os três brasões acadêmicos permanecem preservados byte a byte. Imagens da Landing em WebP: About Approach e Knowledge 1024 × 1024, Journey 1600 × 899, retrato 1089 × 1445, par Contact 1600 × 800, poster CTA 1440 × 1080. O vídeo CTA permanece H.264/MP4 em 1440 × 1080, 60 fps, 180 quadros, 3 segundos (CRF 21, faststart). Os originais são preservados no backup local; `assets/images/` é responsável por retrato, fundos, poster e texturas; `assets/logos/academic/` pelos brasões acadêmicos; `assets/videos/` pelo vídeo. O `assets/logos/` existente também é responsável pelo favicon e webclip; `icons/` é independente.
- O serviço de recursos publica mídia institucional explicitamente selecionada uma vez em `shared/`, e o contexto da Landing resolve os mesmos caminhos compartilhados. A proveniência é documentação de build, não conteúdo de runtime. O registro do Portfolio é responsável pelas rotas e inclusão no build; não pelo texto institucional. O conteúdo-base editorial aprovado de privacy/terms é renderizado por `templates/legal.html` e `styles/legal.css` nas rotas legais existentes, com Header, Footer e localização canônicos. As referências são resolvidas por `tools/institutional.py`; os links de licença acompanham o idioma ativo. A data de revisão da prévia não é a data de vigência pública. A revisão jurídica final deve refletir o provedor real de contato e as práticas de tratamento de dados antes da publicação.
- Destaques são selecionados pela ordem positiva e única `featured_order` do registro, dentro da coleção selected, independentemente da ordem do catálogo; null indica ausência de destaque. Quando não há projeto elegível, a seção preserva seu título, navegação e mensagem localizada Em breve. Sua declaração opcional `showcase` no `project.json` v3 seleciona IDs de gráficos de `report.charts`, legendas das traduções do projeto e referências às definições numéricas canônicas em `report.metrics`. `tools/project_evidence.py` carrega as mesmas entradas originais de gráficos e traduções para ambos os consumidores em um build; não permanecem imagens de estudos, valores paralelos de métricas ou diretório da Landing do Portfolio. A montagem compacta de gráficos usa o runtime Plotly existente e o estado de idioma/tema, apresentação estática e os controles existentes de slideshow. As especificações originais de gráficos permanecem privadas às entradas do build; o payload inerte por página é uma representação de renderização, não uma segunda fonte. Os rótulos de coleção e filtros são derivados do único registro `collections`.

`components/web/assets.html` e `scripts/assets.js` suportam variantes independentes de imagem por tema e idioma. A matriz combinada de quatro imagens foi descontinuada junto aos SVGs antigos de evidências; atributos obsoletos de URL são rejeitados pela validação de roteamento. A primitiva de navegação suporta links de documentação explicitamente localizados, cujos destinos são validados por `tools/routing.py`; não se adiciona controlador de preferências por página. O builder copia somente mídia institucional declarada, badges de tecnologia referenciados pelo catálogo e artefatos de relatório declarados para esse modo.

A composição anterior da Landing possui aceite visual local. As imagens WebP otimizadas e o vídeo H.264 candidato exigem nova validação visual e funcional integrada antes da publicação. Deploy no GitHub Pages e verificação pública permanecem pendentes. A infraestrutura externa de entrega foi configurada e testada separadamente; o transporte permanece desabilitado neste candidato. O aviso de privacidade, os direitos de terceiros e o fluxo integral no navegador exigem revisão antes da publicação. Relatórios e evidências analíticas permanecem inalterados por essa migração institucional.

<p align="right"><sub><a href="#readme-top">↑ Voltar ao topo</a></sub></p>

---

A ação compartilhada de currículo usa `config/institutional.json` (`cv.ready`, `cv.files`). Os caminhos canônicos são `assets/cv/eduardo_pereira_cv_en.pdf` e `assets/cv/eduardo_pereira_cv_pt_br.pdf`. Enquanto `ready` for falso, o aviso localizado existente é preservado e nenhum PDF é copiado para o site. Os dois currículos revisados estão habilitados (`ready: true`) como versões atuais aprovadas; atualize seu conteúdo nos mesmos caminhos canônicos após a publicação dos projetos restantes. O validador institucional rejeita o marcador provisório gerado. O builder resolve os links relativos de download por idioma para a Hero e o Footer compartilhado, usando o serviço de navegação existente.

<a id="section-composition"></a>


## Composição das seções

### Hero

As duas linhas fixas e a primeira especialidade derivam em minúsculas da assinatura institucional; quatro especialidades adicionais e o texto editorial vêm do conteúdo institucional. Dimensões de linhas compostas independentemente ocupam uma coluna de título recortada, com uma coluna orbital separada em telas largas e uma linha orbital flexível em mobile. A terceira linha é uma grade estável com uma barra diagonal cobre fixa e um ciclo compartilhado de movimento de cinco segundos. A própria linha é uma ação nativa persistente de pausa/retomada (`aria-pressed`), com alternativa estática e suporte a movimento reduzido; rotações não são anunciadas individualmente. A ação do CV usa o botão radial canônico e o ícone de download. Com `cv.ready: true`, baixa o PDF aprovado para o idioma ativo; quando desabilitada, exibe o aviso localizado compartilhado de pendência.

### Selected Projects e catálogo

A navegação dos projetos selecionados está no fluxo normal acima do título do projeto; o título da seção não é sticky. A seção utiliza altura mínima de área visível utilizável somente em composições largas horizontais e flui naturalmente em telas limitadas. Evidence usa a apresentação compartilhada de mídia analítica, preserva o frame completo do gráfico e usa os controles existentes de slideshow. A busca do catálogo permanece aberta no breakpoint mobile existente de 650px. A marquee permanece o componente interativo compartilhado e uma região neutra de navegação por rolagem.

### About

Acima de 760px, o expansível nativo exclusivo compartilhado mantém uma seleção: ativar o item aberto o mantém aberto e ativar outro altera a seleção. Em larguras intermediárias, o retrato fica acima dos painéis laterais, preservando largura de leitura. O layout lateral mantém uma área assimétrica de texto de largura estável, revelação atrasada e duração contextual compartilhada do expansível. A linha indicadora ativa usa cobre; as inativas usam a cor de texto do tema. A legenda de fechamento se alinha à direita. Somente os três painéis não acadêmicos usam fundos decorativos; os brasões acadêmicos são marcas d'água sensíveis ao tema, sem cards. Artes decorativas dos painéis e marcas d'água acadêmicas compartilham a opacidade contextual (40% claro, 25% escuro). Abaixo de 761px o grupo começa fechado, com expansão vertical e credenciais empilhadas. Sem JavaScript, a expansão nativa permanece disponível. Parágrafos institucionais bilíngues, identificadores, credenciais e referências de mídia são validados por `tools/landing.py`.

### CTA

O CTA usa o palco de vídeo com toda a área visível utilizável, percurso de rolagem, geometria de máscara reversível e ação radial com contraste protegido após a revelação, sem faixa adicional de legenda ou indicação de rolagem. Start a Conversation é um rótulo localizado repetido no anel; a órbita é centralizada independentemente da reprodução. Hero e CTA usam as mesmas dimensões orbitais sem borda, estado transparente em repouso e preenchimento expansivo canônico em hover. A superfície de vídeo é um botão nativo de pausa/retomada com tooltip localizado e rótulo visível de foco por teclado; não há botão persistente separado de pausa. Fonte e poster pertencem à mídia institucional. Movimento reduzido mantém o poster estático a menos que a reprodução seja solicitada explicitamente; áreas visíveis baixas mantêm o palco sem máscara. Falha de autoplay é distinta da pausa pelo usuário e pode ser objeto de nova tentativa.

### Contact e rodapé

Contact usa sublinhados compartilhados exclusivos de foco, seleção de texto de alto contraste, estados inválidos contextuais, validação local, ilustração e camadas de proteção de contraste. O formulário cresce naturalmente além da área visível utilizável mínima, com espaçamento vertical compacto em notebooks baixos, campos de uma coluna quando a largura do conteúdo do formulário é de 430px ou menos, e layout de arte/formulário empilhado até 760px. A medição da ilustração usa o mesmo breakpoint de 760px. Somente as placas decorativas recortam o transbordamento. O ritmo comum da Landing é compacto em áreas visíveis desktop baixas, com redução de 5% nos títulos e sem alturas fixas de conteúdo. O endpoint público está declarado, mas desabilitado até a liberação; o e-mail institucional permanece em `config/brand.json` e na marquee, não no formulário. O feedback nunca alega entrega sem confirmação de aceitação pelo transporte. O rodapé compartilhado é responsável pelos links sociais e pela mesma ação localizada de download do CV usada pelo Hero. Nenhum texto ou manipulador de aviso local à Landing é necessário.

O controlador `scripts/contact.js` possui a validação, a verificação Turnstile sob demanda e o transporte; `scripts/landing.js` mantém a ilustração. Os espaços de erro, feedback e CAPTCHA preservam a geometria aprovada. Consulte a [documentação do serviço de contato](./contact.pt-BR.md) para configuração, segurança, testes e liberação.

<p align="right"><sub><a href="#readme-top">↑ Voltar ao topo</a></sub></p>

---

<a id="motion-and-localization"></a>

## Movimento e localização

A Landing consome o perfil compartilhado de movimento editorial por rolagem para títulos, texto/evidências/métricas/controles de Selected, controles/grade do catálogo, marquee, retrato/painéis de About, campos de contato e conteúdo do rodapé. Alvos editoriais repeat retornam na rolagem; a entrada de Contact executa uma vez. O retrato de About usa o limiar compartilhado in-view; somente os fundos decorativos de About se movem dentro de painéis recortados. O loop de especialidades do Hero permanece independente da entrada do título. Em uma mudança efetiva de idioma, a Landing invoca a repetição existente do Hero e a repetição editorial visível compartilhada. Entradas de Contact somente uma vez e estado do formulário, progresso de rolagem e reprodução do CTA e outros estados interativos são preservados. Mudanças de slide/evidência, transições dos expansíveis e máscara do CTA usam o comportamento de seus componentes existentes. Não há segundo observador, controlador de idioma ou mecanismo de rolagem específico da Landing.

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

O filtro Areas reutiliza a navegação existente, com domínios principais e secundários, seleção múltipla OR e combinação com coleção e busca. A busca contém domínios, temas, tecnologias e demais textos existentes. As chaves geradas de projeto e valor de métrica usam identidade estável; os mounts históricos dos gráficos permanecem intactos.
