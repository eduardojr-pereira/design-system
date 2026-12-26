<a id="readme-top"></a>

<p align="center"><a href="../README.md#technical-documentation">← Technical Documentation</a> | <a href="./presentation.pt-BR.md">Ler em português</a></p>

<div align="center">

# Themes, internationalization and shared assets

*Canonical theme, locale and shared resource services.*

</div>

<div align="center">

[Ownership and loading contract](#ownership-and-loading-contract) · [Translation references](#translation-references) · [Shared assets and Lottie](#shared-assets-and-lottie)  
[Validation](#validation) · [Contact](#contact)

</div>

---

<a id="ownership-and-loading-contract"></a>

### Ownership and loading contract

<details>
<summary><strong>Component ownership and responsibilities</strong></summary>

| Owner | Responsibility |
|---|---|
| `styles/foundations.css` | Semantic palette and typography, no preference state. |
| `scripts/theme.js` | One theme preference, early application, persistence, event. |
| `scripts/i18n.js` | One locale preference, message lookup, plural/number formatting, text and attribute bindings, event. |
| `config/translations.json` | Shared EN/PT-BR messages. |
| `components/web/localization.html` | Declarative Jinja binding primitives, no local dictionaries. |
| `scripts/assets.js` | Canonical URL resolution, source/player cache, Lottie lifecycle. |
| `tools/presentation.py` | Validated message references, page configuration and head resource tags for the builder/tests. |
| `config/ui.json` | Dependency order and pinned animation runtime/asset registry. |

</details>

`head_resources(resource_base, local)` emits configuration and synchronous theme/i18n/motion scripts before the styles, then the deferred component scripts. The resource base must refer to a single version of the canonical library (e.g. `./` or `../`). It is supplied by the [builder](builder.md); do not hardcode a mutable `main` URL. `brand.json` owns the relative `asset_root`. The helper does not build a page or copy assets. `static_message` validates argument-free message references in both languages; `inert_json` safely serializes script data for the page configuration and chart specifications. Publication remains a separate consumer responsibility. The institutional landing and legal pages omit report-section CSS; legal pages and a landing without chart frames also omit the Plotly adapter. The full site still distributes these shared resources for reports.

The locale precedence is an explicit stored choice (`ui.locale`), first supported browser locale (en or pt mapped to en/PT-BR), then English. The theme precedence is an explicit stored choice (`ui.theme`), then system preference. On unavailable storage both controllers remain usable in memory. The browser's initial language is set before the body; a non-English initial page conceals the untranslated fallback until synchronous translation at DOMContentLoaded, without an arbitrary timeout. Without JavaScript the English HTML and its default theme remain visible. Theme and language storage are shared by pages on the same origin. Other origins do not share storage. `UI.theme.set('light'|'dark')` and `UI.i18n.set('en'|'pt-BR')` are the only setters; `current()` reads each state. `UI.i18n.isReady()` indicates that the initial DOM bindings have committed (including the English fallback on startup failure); late consumers may initialize immediately, otherwise they subscribe to the committed language event. The events `ui:themechange` and `ui:languagechange` are emitted after application, and components do not dispatch them themselves.

Build-time JSON configuration is read through [validation.py](validation.md), which also declares the supported build-time locale identifiers. Message-key ownership, argument parity, inert serialization and Jinja bindings remain presentation responsibilities.

<p align="right"><sub><a href="#readme-top">↑ Back to top</a></sub></p>

---

<a id="translation-references"></a>

### Translation references

`validate_dictionary(source, prefix)` checks one locale-first dictionary without merging it; `dictionaries()` validates both sources before composing a fresh page dictionary. Generated bilingual strings use `register_message()` to check both locale destinations and message arguments before inserting either value. Bulk project dictionary merges retain their separate collision checks.

`environment(local)` validates keys, locale parity and message arguments, then exposes `message(key)` to Jinja. Shared keys use `shared.*`; local keys use `content.*` and cannot override shared strings. Supply local translations in the same locale-first JSON structure as `config/translations.json`. The builder supplies page-specific dictionaries at generation and calls `validate_bindings(html, local)` before writing each rendered document. Static binding keys must exist and require no runtime arguments. The runtime resolves all bindings against the candidate locale before committing any text, preference or event; invalid changes leave the previous state intact. Catalogue search metadata uses the same bilingual dictionary at render time. Literal strings passed to macros are invariant data (e.g. Python, a project name unchanged across locales); use `message(key)` for any translated content. Example:

```jinja
{% import 'components/web/navigation.html' as n %}
{{ n.diagonal(message('shared.project.view'), project.href) }}
```

A macro writes the English fallback and `data-i18n-text`, `data-i18n-aria-label`, `data-i18n-placeholder`, `data-i18n-alt` or `data-i18n-title` using the common binding helper. Bind text only on leaf nodes, not wrappers containing icons or controls. No translated HTML strings or `innerHTML` are used. Runtime `UI.i18n.bind(node,target,key,args)` updates dynamic bindings; `bindFrom` transfers an existing message binding or invariant literal; `clear` removes it. Catalog counts use one complete plural message with numeric arguments; zero is plural. Send state binds the corresponding message, not a second dictionary. Changes keep current filter identifiers, query, slide, playback intent, and submission state. Marquee clones are decorative copies without translation bindings. Native Plotly `%{...}` tokens are preserved by the message formatter; [the optional chart adapter](plotly.md) consumes the same dictionary. Published project reports use the current chart contract. Chart integration is validated per consumer; public delivery and actual contact transport remain separate.

<p align="right"><sub><a href="#readme-top">↑ Back to top</a></sub></p>

---

<a id="shared-assets-and-lottie"></a>

### Shared assets and Lottie

`UI.assets.url(relativePath)` resolves canonical assets from the configured base, rejecting traversal and absolute paths. A consumer must supply project-specific figure URLs, not add them to the brand registry. The loader consumes one registry in `config/ui.json`, downloads each JSON once per page, clones source data before any recolor, and lazily loads one local, pinned runtime. `UI.assets.mount(host,{id,variant:'theme',colorToken,onReady})` mounts an animation; the caller owns interaction and frame semantics. `get(host)` returns the ready player, `isPending(host)` identifies an in-flight mount until readiness or failure, and `unmount(host)` disposes it. Animated links do not remount while a load is pending; after a genuine failure they may retry on a new interaction. Playback and page-visibility resets remain the responsibility of the animated-link consumer. Theme changes remount themed or recolored assets, stale asynchronous loads cannot replace a newer mount, and disconnected hosts are disposed. Themed Lotties reuse one graphite JSON; the loader applies white or copper to graphite shapes while preserving other colours. Explicit colorToken retains its existing behaviour. Checkbox frame semantics remain in Navigation (selected hold 44–85, select 0–44, deselect 85–119). Static fallback is preserved if the player or data is unavailable. The SVG player explicitly sets `rendererSettings.runExpressions=false` for every mount. This is defense in depth, not a guarantee of safety for arbitrary animation data. Do not load untrusted animation JSON.

Runtime: Lottie-web 5.12.2, upstream `airbnb/lottie-web` commit `846dbf2a5c40df245db4307490cecae02b9dcca4`; The pinned `build/player/lottie.min.js` is stored verbatim in `assets/vendor/lottie/`. The original player and license Git blob hashes are recorded as upstream provenance in the manifest; the MIT notice must accompany the runtime. Individual animation authorship and source evidence are documented in [animations.md](animations.md); the player license is not the animation license. The [global third-party notices](../LICENSE.md#third-party-notices) accompany distributed resources. The canonical contract tests verify the pinned player and consolidated MIT notice against upstream provenance. No runtime CDN fetch or additional copy per component. The structural builder copies the declared canonical runtime resources and the consolidated `LICENSE.md` and `LICENSE.pt-BR.md` from the same version. Real consumer publication must preserve that immutable-version contract. Other original visual assets and licenses are unchanged.

Static images retain a fixed source and localized alternative text. Use intrinsically theme-aware SVGs when needed. The `badges(items)` macro accepts resolved pairs from the canonical catalog. Reports render graphical license badges. Technology labels are text in reports and non-editorial cards; editorial Landing cards omit graphical badges while retaining searchable technology labels. Verify consumer composition separately from public delivery. `UI.assets.json(path)` exposes the same cached JSON source loader for canonical asset files, including the optional Plotly locale; consumers must not mutate cached source objects. Failed runtime/source requests are evicted; a subsequent mount or relevant theme refresh can retry. Static fallbacks remain accessible and failures are reported to the browser console.

<p align="right"><sub><a href="#readme-top">↑ Back to top</a></sub></p>

---

<a id="validation"></a>

### Validation

Run `python -B tests/support.py` in an isolated environment installed from `.github/validation/requirements.txt`, with a Chromium-compatible browser, canonical fonts and the pinned runtime. The full runner validates both dependency manifests before regression. Tests use the same manifest/head helper and an intercepted same-origin fixture serving actual local files; no external network is needed after installation. The checkbox test requires the real player, not a mock; tests validate translation parity, first-render guard, language changes, dynamic states, reload persistence, theme preference and fallback. Header/Footer optical scales are covered by the local shell suite; see [Header and Footer](shell.md). Verify integrated consumer pages, including Plotly content, and public delivery separately. Contact transport is disabled in the current site configuration; provider validation is required before enabling it.

For Header and Footer composition and configuration, see [Header and Footer](shell.md).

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
