<a id="readme-top"></a>

<a id="english"></a>

<div align="center">

# Shared disclosure and search

<p align="center"><a href="../README.md#technical-documentation">← Technical Documentation</a> | <a href="#portugues">Ler em português</a></p>

*Reusable disclosure rows, search controls and contextual interaction states.*

</div>

<div align="center">

[Overview](#overview) · [Contracts](#contracts)

</div>

---

<a id="overview"></a>

### Overview

`components/web/disclosure.html`, `styles/disclosure.css` and `scripts/disclosure.js` own indexed native disclosure rows, Search-to-X artwork, and the reusable search control. They do not own consumer selection, search data, result rendering, or locale/theme preferences.

---

<a id="contracts"></a>

### Contracts

`indexed_item(number,label,opened=false,group=none,comment=none,color_token=none,inactive_color_token=none,required_selection=false)` accepts trusted Jinja caller content. An optional localized `comment` selects the editorial variant: the comment remains in the native summary, the index uses the caption color when closed, and the index, label and artwork share the accent on activation. The expanded body is separated by a canonical border.

By default, items start closed and share the name `ui-content-disclosure`. The macro uses `group` and `opened` only when `required_selection=true`. To retain a selection, give the group a unique name, set `opened=true` on exactly one item and place all items directly inside a container with `data-ui-disclosure-required`. With no attribute value, JavaScript prevents users from closing the active item at any width. Without JavaScript, the browser still enforces exclusivity by name but allows all items to close.

`search_control(id,label,close_label,placeholder,color_token='--ui-color-accent',editorial=false,persistent=none,clear_label=none)` receives static bilingual message references and a canonical color token. It emits bubbling `ui:searchchange` with `{query}` on input and when explicitly closed (Escape or toggle).

The control owns expansion, focus, clear and accessible labels; consumers filter their own data without reinitializing on locale change.

With `persistent` set to a media query, search remains open while the query matches; Escape clears the query instead of closing the field. The editorial variant hides the toggle artwork and uses the native search clear affordance in this state; the basic variant retains its clear toggle. `clear_label` supplies the localized clear action label (falling back to `close_label`). Search is unavailable without JavaScript, while native details and content remain accessible.

`toggle_art()` and `UI.disclosure.toggleArt(art,active,animate=true,colorToken='--ui-color-accent')` expose the shared artwork independently of the search field. `UI.disclosure.matches(text,query)` performs accent/case-insensitive all-words matching; `search_text` in presentation prepares bilingual metadata. The asset service owns loading and caching. About uses the opt-in required-selection group; Conclusion uses native exclusive selection without requiring an open row. Do not assume independent selection: items with the same `name` attribute share native exclusivity.

See [report sections](report_sections.md#english) for artifact-specific behavior and `tests/test_report_sections.py` for shared and consumer regression coverage.

Indexed consumers may set `--ui-disclosure-duration` on their container to synchronize Search-to-X playback with their layout transition; the default remains `--ui-duration-link`. Required selection and optional native exclusive selection use the same shared controller.

`search_control(..., editorial=true)` uses the canonical `.ui-field` / `.ui-field__control` primitive in `styles/links.css` with the shared focus-only underline and high-contrast native text selection. Contact uses the same primitive with contextual color and spacing variables; neither search nor Contact-specific validation or submission belongs to that stylesheet. The standard artifact-search presentation remains unchanged.

`indexed_item(..., color_token=...)` optionally binds the existing Search-to-X artwork to a consumer-selected semantic color token; `inactive_color_token` optionally selects a separate inactive artwork colour. The default tokens and native disclosure behavior apply. Artwork uses the shared player and preference state.

---

<a id="readme-top-pt-br"></a>

<a id="portugues"></a>

<div align="center">

# Expansíveis e busca compartilhados

<p align="center"><a href="../README.pt-BR.md#technical-documentation">← Documentação Técnica</a> | <a href="#english">Read in English</a></p>

*Linhas expansíveis reutilizáveis, controles de busca e estados contextuais de interação.*

</div>

<div align="center">

[Visão Geral](#overview-pt-br) · [Contratos](#contracts-pt-br)

</div>

---

<a id="overview-pt-br"></a>

### Visão Geral

`components/web/disclosure.html`, `styles/disclosure.css` e `scripts/disclosure.js` são responsáveis pelas linhas expansíveis nativas indexadas, pela arte Search-to-X e pelo controle reutilizável de busca. Não são responsáveis pela seleção do consumidor, pelos dados da busca, pela renderização dos resultados ou pelas preferências de idioma/tema.

---

<a id="contracts-pt-br"></a>

### Contratos

`indexed_item(number,label,opened=false,group=none,comment=none,color_token=none,inactive_color_token=none,required_selection=false)` aceita conteúdo confiável do chamador Jinja. Um `comment` localizado opcional seleciona a variante editorial: o comentário permanece no summary nativo, o índice usa a cor de legenda quando fechado, e o índice, o rótulo e a arte compartilham a cor de destaque na ativação. O corpo expandido é separado por uma borda canônica.

Por padrão, os itens começam fechados e compartilham o nome `ui-content-disclosure`. A macro usa `group` e `opened` somente quando `required_selection=true`. Nos demais casos, mantém o nome padrão e inicia o item fechado. Para manter uma seleção, dê ao grupo um nome exclusivo, marque apenas um item com `opened=true` e coloque os itens diretamente no contêiner com `data-ui-disclosure-required`. Sem valor, esse atributo impede que o usuário feche o item ativo em qualquer largura com JavaScript habilitado. O navegador mantém a exclusividade pelo nome mesmo sem JavaScript, mas permite fechar todos os itens.

`search_control(id,label,close_label,placeholder,color_token='--ui-color-accent',editorial=false,persistent=none,clear_label=none)` recebe referências estáticas de mensagens bilíngues e um token de cor canônico. Emite `ui:searchchange` com propagação e `{query}` na entrada de texto e quando explicitamente fechado (Escape ou alternância).

O controle é responsável pela expansão, foco, limpeza e rótulos acessíveis; os consumidores filtram seus próprios dados sem reinicialização na mudança de idioma.

Com `persistent` definido como uma media query, a busca permanece aberta enquanto a condição for atendida; Escape limpa a consulta em vez de fechar o campo. A variante editorial oculta a arte de alternância e usa o controle nativo de limpeza da busca nesse estado; a variante básica mantém seu botão de limpeza. `clear_label` fornece o rótulo localizado da ação de limpeza (com `close_label` como alternativa). A busca fica indisponível sem JavaScript, enquanto os expansíveis nativos e o conteúdo permanecem acessíveis.

`toggle_art()` e `UI.disclosure.toggleArt(art,active,animate=true,colorToken='--ui-color-accent')` disponibilizam a arte compartilhada independentemente do campo de busca. `UI.disclosure.matches(text,query)` realiza a correspondência de todas as palavras sem distinção de acentos ou maiúsculas/minúsculas; `search_text` em presentation prepara os metadados bilíngues. O serviço de recursos é responsável pelo carregamento e cache. About utiliza o grupo de seleção obrigatória opcional; Conclusion usa seleção exclusiva nativa sem exigir uma linha aberta. Não presuma seleção independente: itens com o mesmo atributo `name` compartilham a exclusividade nativa.

Consulte [seções de relatório](report_sections.md#portugues) para o comportamento específico dos artefatos e `tests/test_report_sections.py` para a cobertura de regressão compartilhada e dos consumidores.

Consumidores indexados podem definir `--ui-disclosure-duration` em seu contêiner para sincronizar a reprodução de Search-to-X com a transição do layout; o padrão permanece `--ui-duration-link`. A seleção obrigatória e a seleção exclusiva nativa opcional usam o mesmo controlador compartilhado.

`search_control(..., editorial=true)` utiliza a primitiva canônica `.ui-field` / `.ui-field__control` em `styles/links.css`, com o sublinhado compartilhado exclusivo de foco e seleção nativa de texto de alto contraste. Contact utiliza a mesma primitiva com variáveis contextuais de cor e espaçamento; nem a busca, nem a validação ou o envio específicos de Contact pertencem a essa folha de estilos. A apresentação padrão da busca de artefatos permanece inalterada.

`indexed_item(..., color_token=...)` vincula opcionalmente a arte Search-to-X existente a um token de cor semântica selecionado pelo consumidor; `inactive_color_token` seleciona opcionalmente uma cor distinta para a arte inativa. Aplicam-se os tokens padrão e o comportamento nativo dos expansíveis. A arte usa o player e o estado de preferências compartilhados.
