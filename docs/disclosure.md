<a id="readme-top"></a>

<p align="center"><a href="../README.md#technical-documentation">← Technical Documentation</a> | <a href="./disclosure.pt-BR.md">Ler em português</a></p>

<div align="center">

# Shared disclosure and search

*Reusable disclosure rows, search controls and contextual interaction states.*

</div>

<div align="center">

[Overview](#overview) · [Contracts](#contracts) · [Contact](#contact)

</div>

---

<a id="overview"></a>

### Overview

`components/web/disclosure.html`, `styles/disclosure.css` and `scripts/disclosure.js` own indexed native disclosure rows, Search-to-X artwork, and the reusable search control. They do not own consumer selection, search data, result rendering, or locale/theme preferences.

<p align="right"><sub><a href="#readme-top">↑ Back to top</a></sub></p>

---

<a id="contracts"></a>

### Contracts

`indexed_item(number,label,opened=false,group=none,comment=none,color_token=none,inactive_color_token=none,required_selection=false)` accepts trusted Jinja caller content. An optional localized `comment` selects the editorial variant: the comment remains in the native summary, the index uses the caption color when closed, and the index, label and artwork share the accent on activation. The expanded body is separated by a canonical border.

By default, items start closed and share the name `ui-content-disclosure`. The macro uses `group` and `opened` only when `required_selection=true`. To retain a selection, give the group a unique name, set `opened=true` on exactly one item and place all items directly inside a container with `data-ui-disclosure-required`. With no attribute value, JavaScript prevents users from closing the active item at any width. Without JavaScript, the browser still enforces exclusivity by name but allows all items to close.

`search_control(id,label,close_label,placeholder,color_token='--ui-color-accent',editorial=false,persistent=none,clear_label=none)` receives static bilingual message references and a canonical color token. It emits bubbling `ui:searchchange` with `{query}` on input and when explicitly closed (Escape or toggle). The control owns expansion, focus, clear and accessible labels; consumers filter their own data without reinitializing on locale change. With `persistent` set to a media query, search remains open while the query matches; Escape clears the query instead of closing the field. The editorial variant hides the toggle artwork and uses the native search clear affordance in this state; the basic variant retains its clear toggle. `clear_label` supplies the localized clear action label (falling back to `close_label`). Search is unavailable without JavaScript, while native details and content remain accessible.

`toggle_art()` and `UI.disclosure.toggleArt(art,active,animate=true,colorToken='--ui-color-accent')` expose the shared artwork independently of the search field. `UI.disclosure.matches(text,query)` performs accent/case-insensitive all-words matching; `search_text` in presentation prepares bilingual metadata. The asset service owns loading and caching. About uses the opt-in required-selection group; Conclusion uses native exclusive selection without requiring an open row. Unmarked groups remain independently expandable.

See [report sections](report_sections.md) for artifact-specific behavior and `tests/test_report_sections.py` for shared and consumer regression coverage.

Indexed consumers may set `--ui-disclosure-duration` on their container to synchronize Search-to-X playback with their layout transition; the default remains `--ui-duration-link`. Required selection and optional native exclusive selection use the same shared controller.

`search_control(..., editorial=true)` uses the canonical `.ui-field` / `.ui-field__control` primitive in `styles/links.css` with the shared focus-only underline and high-contrast native text selection. Contact uses the same primitive with contextual color and spacing variables; neither search nor Contact-specific validation or submission belongs to that stylesheet. The standard artifact-search presentation remains unchanged.

`indexed_item(..., color_token=...)` optionally binds the existing Search-to-X artwork to a consumer-selected semantic color token; `inactive_color_token` optionally selects a separate inactive artwork colour. The default tokens and native disclosure behavior apply. Artwork uses the shared player and preference state.

<p align="right"><sub><a href="#readme-top">↑ Back to top</a></sub></p>

---

<a id="contact"></a>

<!-- EP-FOOTER:START -->
### Contact

<div align="center">

<a href="https://eduardojr-pereira.github.io/data-science-portfolio/"><img src="https://raw.githubusercontent.com/eduardojr-pereira/design-system/main/assets/logos/logo_initials.png" alt="EP logo" height="90"></a>

Let's connect and exchange ideas and opportunities.

<a href="mailto:eduardojr.pereira@gmail.com"><img src="https://raw.githubusercontent.com/eduardojr-pereira/design-system/main/assets/icons/gmail_icon.svg" alt="Email" height="27"></a>&nbsp;&nbsp;
<a href="https://www.linkedin.com/in/eduardo-jr-pereira/"><img src="https://raw.githubusercontent.com/eduardojr-pereira/design-system/main/assets/icons/linkedin_icon.svg" alt="LinkedIn" height="27"></a>&nbsp;&nbsp;
<a href="https://github.com/eduardojr-pereira"><img src="https://raw.githubusercontent.com/eduardojr-pereira/design-system/main/assets/icons/github_icon.svg" alt="GitHub" height="27"></a>&nbsp;&nbsp;
<a href="https://discord.com/users/533043855122235393"><img src="https://raw.githubusercontent.com/eduardojr-pereira/design-system/main/assets/icons/discord_icon.svg" alt="Discord" height="27"></a>

</div>

<!-- EP-FOOTER:END -->
