<a id="readme-top"></a>

<p align="center"><a href="../README.pt-BR.md#technical-documentation">← Documentação Técnica</a> | <a href="./disclosure.md">Read in English</a></p>

<div align="center">

# Expansíveis e busca compartilhados

*Linhas expansíveis reutilizáveis, controles de busca e estados contextuais de interação.*

</div>

<div align="center">

[Visão Geral](#overview) · [Contratos](#contracts) · [Contato](#contact)

</div>

---

<a id="overview"></a>

### Visão Geral

`components/web/disclosure.html`, `styles/disclosure.css` e `scripts/disclosure.js` são responsáveis pelas linhas expansíveis nativas indexadas, pela arte Search-to-X e pelo controle reutilizável de busca. Não são responsáveis pela seleção do consumidor, pelos dados da busca, pela renderização dos resultados ou pelas preferências de idioma/tema.

<p align="right"><sub><a href="#readme-top">↑ Voltar ao topo</a></sub></p>

---

<a id="contracts"></a>

### Contratos

`indexed_item(number,label,opened=false,group=none,comment=none,color_token=none,inactive_color_token=none)` aceita conteúdo confiável do chamador Jinja. Um `comment` localizado opcional seleciona a variante editorial: o comentário permanece no summary nativo, o índice usa a cor de legenda quando fechado, e o índice, o rótulo e a arte compartilham a cor de destaque na ativação. O corpo expandido é separado por uma borda canônica. Os elementos details nativos permanecem expansíveis de forma independente quando não possuem nome; o argumento opcional `group` usa seleção exclusiva nativa. Para um grupo exclusivo aprimorado que deve manter sua seleção, coloque as linhas com o mesmo nome (uma inicialmente aberta) diretamente em um contêiner marcado com `data-ui-disclosure-required`. O controlador compartilhado impede o fechamento da linha ativa em uma nova ativação; selecionar outra linha ainda utiliza a semântica de grupo nativa. Sem JavaScript, os expansíveis nativos continuam disponíveis e todas as linhas podem ser fechadas. `search_control(id,label,close_label,placeholder,color_token='--ui-color-accent',editorial=false,persistent=none,clear_label=none)` recebe referências estáticas de mensagens bilíngues e um token de cor canônico. Emite `ui:searchchange` com propagação e `{query}` na entrada de texto e quando explicitamente fechado (Escape ou alternância). O controle é responsável pela expansão, foco, limpeza e rótulos acessíveis; os consumidores filtram seus próprios dados sem reinicialização na mudança de idioma. Com `persistent` definido como uma media query, a busca permanece aberta enquanto a condição for atendida; Escape limpa a consulta em vez de fechar o campo. A variante editorial oculta a arte de alternância e usa o controle nativo de limpeza da busca nesse estado; a variante básica mantém seu botão de limpeza. `clear_label` fornece o rótulo localizado da ação de limpeza (com `close_label` como alternativa). A busca fica indisponível sem JavaScript, enquanto os expansíveis nativos e o conteúdo permanecem acessíveis.

`toggle_art()` e `UI.disclosure.toggleArt(art,active,animate=true,colorToken='--ui-color-accent')` disponibilizam a arte compartilhada independentemente do campo de busca. `UI.disclosure.matches(text,query)` realiza a correspondência de todas as palavras sem distinção de acentos ou maiúsculas/minúsculas; `search_text` em presentation prepara os metadados bilíngues. O serviço de recursos é responsável pelo carregamento e cache. About utiliza o grupo de seleção obrigatória opcional; Conclusion usa seleção exclusiva nativa sem exigir uma linha aberta. Grupos não marcados permanecem expansíveis independentemente.

Consulte [seções de relatório](report_sections.pt-BR.md) para o comportamento específico dos artefatos e `tests/test_report_sections.py` para a cobertura de regressão compartilhada e dos consumidores.

Consumidores indexados podem definir `--ui-disclosure-duration` em seu contêiner para sincronizar a reprodução de Search-to-X com a transição do layout; o padrão permanece `--ui-duration-link`. A seleção obrigatória e a seleção exclusiva nativa opcional usam o mesmo controlador compartilhado.

`search_control(..., editorial=true)` utiliza a primitiva canônica `.ui-field` / `.ui-field__control` em `styles/fields.css`, com o sublinhado compartilhado exclusivo de foco e seleção nativa de texto de alto contraste. Contact utiliza a mesma primitiva com variáveis contextuais de cor e espaçamento; nem a busca, nem a validação ou o envio específicos de Contact pertencem a essa folha de estilos. A apresentação padrão da busca de artefatos permanece inalterada.

`indexed_item(..., color_token=...)` vincula opcionalmente a arte Search-to-X existente a um token de cor semântica selecionado pelo consumidor; `inactive_color_token` seleciona opcionalmente uma cor distinta para a arte inativa. Aplicam-se os tokens padrão e o comportamento nativo dos expansíveis. A arte usa o player e o estado de preferências compartilhados.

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
