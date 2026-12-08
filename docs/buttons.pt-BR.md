<a id="readme-top"></a>

<p align="center"><a href="../README.pt-BR.md#technical-documentation">← Documentação Técnica</a> | <a href="./buttons.md">Read in English</a></p>

<div align="center">

# Botões e Ações

*Controles de ação compartilhados, contratos de interação e avisos localizados.*

</div>

<div align="center">

[Visão Geral](#overview) · [Contratos](#contracts) · [Contato](#contact)

</div>

---

<a id="overview"></a>

### Visão Geral

Carregue os estilos e scripts compartilhados na ordem declarada em `config/ui.json`. Use as macros canônicas do Jinja com escape automático de HTML habilitado. Nenhum construtor de páginas separado é definido aqui.

<p align="right"><sub><a href="#readme-top">↑ Voltar ao topo</a></sub></p>

---

<a id="contracts"></a>

### Contratos

- `radial_link(label, href)` fornece Learn More e ações equivalentes. A macro da seta e as classes de deslocamento diagonal são importadas de Links e Navegação. A superfície radial utiliza o preenchimento comum de 550ms outCirc; inverte preto e branco, sem duplicar regras de seta ou sublinhado.
- `carousel_arrow(label, direction='next', disabled=false)` fornece Previous/Next com setas SVG horizontais, borda circular e a mesma superfície radial, sem magnetismo. O controlador efetivo do carrossel é responsável pela seleção do slide e pelo estado desabilitado; consulte `data-ui-carousel-action` para identificar a ação. As dimensões padrão são 45px no desktop, 40px até 720px e 36px até 420px, com `--ui-carousel-size` disponível para ajustes contextuais. Preserve a geometria aprovada da seção ao compor a página.
- `orbit_link(id, label, ring_label, href, variant='hero')` fornece Explore My Work e Start a Conversation a partir de um único componente. Forneça IDs únicos e seguros, destino e rótulos acessíveis/visíveis localizados; use a variante `cta` para Start a Conversation. Hero e CTA utilizam uma dimensão orbital comum (`clamp(156px, 16vw, 200px)`, `clamp(148px, 46vw, 180px)` até 720px), sem borda ou preenchimento em repouso. Ambas as variantes usam o mesmo preenchimento circular compartilhado em hover/foco. O anel utiliza Inter, rotação de 20s e ciclo da seta de 3.37s. O deslocamento pelo ponteiro corresponde a 30% do desvio, limitado a 12px por eixo; é desabilitado em dispositivos com ponteiros de baixa precisão ou movimento reduzido. Quando há JS, o movimento contínuo pausa fora da tela ou quando o documento está oculto. O foco por teclado preserva o contorno e o efeito da seta; os links nativos permanecem navegáveis sem JS. Forneça referências `message(key)` para os rótulos acessíveis e completos do anel; a vinculação global `UI.i18n` atualiza ambos. A composição da página é responsável pelo conteúdo ao redor do Hero/CTA e pela revelação do vídeo.
- `send_action()` renderiza um botão nativo de envio, geometria reservada para rótulo/estado e feedback acessível. `UI.actions.setSendState(wrapper, 'pending')` impede envios repetidos; `'error'` permite tentar novamente; `'idle'` redefine o estado. Somente após a confirmação de recebimento pelo transporte real o controlador do formulário pode chamar `UI.actions.setSendState(wrapper, 'success', {confirmed: true})`. Essa sinalização explícita é um contrato de integração, não um mecanismo de verificação de rede; esta biblioteca não realiza requisições de rede, não intercepta o envio nativo nem simula sucesso ao clicar. O estado de sucesso usa a cor semântica de sucesso existente, apresenta um sinal de confirmação no lugar da seta e revela o texto fornecido para a região dinâmica acessível. As chaves canônicas de mensagens em `config/translations.json` e `UI.i18n` atualizam o rótulo e o feedback da região dinâmica sem redefinir o estado. O provedor de transporte e a validação do formulário permanecem sob responsabilidade do Contact Form. As mensagens compartilhadas da interface são mantidas no dicionário central. Texto de sucesso: “Message sent” / “Mensagem enviada”; feedback: “We'll be in touch soon.” / “Entraremos em contato em breve.”

As propriedades contextuais incluem `--ui-action-padding`, `--ui-action-gap`, `--ui-carousel-size`, `--ui-orbit-size`, `--ui-color-ink` e `--ui-color-on-ink`. Os valores preto/branco da superfície radial aplicam-se às variantes monocromáticas de ação aprovadas; sem alterações em Foundations. O componente compartilhado Follow & Connect usa essa superfície radial nos ícones sociais com as artes Lottie canônicas; o rodapé compartilhado é responsável pelo posicionamento; o formulário de contato não renderiza o componente social. As dimensões dos botões em formato de cápsula seguem os tokens compartilhados; o posicionamento pelo consumidor e a geometria contextual não são responsabilidades da primitiva de botão.

Execute `python3 tests/test_buttons.py` com Jinja2, Playwright e Chromium (ou defina `UI_TEST_BROWSER`). Os testes exercitam os templates compartilhados reais e o CSS compartilhado de movimento e links em um documento isolado no navegador. Os cenários não enviam mensagens reais. Verifique separadamente o conteúdo do carrossel, as respostas do provedor quando habilitado, o layout integrado e a disponibilização pública.

`radial_button(label, with_arrow=false, icon=none, disabled=false, notice=none)` fornece uma ação nativa type=button com o mesmo corpo radial de `radial_link`. Os consumidores são responsáveis pelo comportamento da ação e pelo estado acessível; o span do rótulo é compatível com o serviço global de tradução.

O ícone opcional `download` usa o SVG canônico de navegação e o movimento para baixo compartilhado pela camada de links em hover/foco (estático com movimento reduzido); o chamador é responsável pela ação e a habilita somente quando houver um manipulador real disponível.

Ações pendentes usam `data-ui-notice` e o controlador compartilhado de ações para resolver uma chave i18n existente na ativação. Quando o download do CV está indisponível, Hero e rodapé usam `shared.action.cv_pending`. Quando o Blog está indisponível, use `shared.action.blog_pending`, sem destino fictício. Os downloads disponíveis usam os links localizados. Os controles permanecem desabilitados até receberem o aprimoramento interativo.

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
