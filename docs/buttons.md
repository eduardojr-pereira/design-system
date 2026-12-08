<a id="readme-top"></a>

<p align="center"><a href="../README.md#technical-documentation">← Technical Documentation</a> | <a href="./buttons.pt-BR.md">Ler em português</a></p>

<div align="center">

# Buttons & Actions

*Shared action controls, interaction contracts and localized notices.*

</div>

<div align="center">

[Overview](#overview) · [Contracts](#contracts) · [Contact](#contact)

</div>

---

<a id="overview"></a>

### Overview

Load the shared styles and scripts in the order declared in `config/ui.json`. Use the canonical Jinja macros with HTML autoescaping enabled. No separate page builder is defined here.

<p align="right"><sub><a href="#readme-top">↑ Back to top</a></sub></p>

---

<a id="contracts"></a>

### Contracts

- `radial_link(label, href)` supplies Learn More and equivalent actions. The arrow macro and diagonal movement classes are imported from Links & Navigation. The radial surface uses the common 550ms outCirc fill; it inverts black/white, with no duplicate arrow or underline rules.
- `carousel_arrow(label, direction='next', disabled=false)` supplies Previous/Next with horizontal SVG arrows, a circular border and the same radial surface, without magnetism. The actual carousel controller owns slide selection and disabled state; read `data-ui-carousel-action` for the action. Default dimensions are 45px desktop, 40px at <=720px and 36px at <=420px, with contextual `--ui-carousel-size` available. Preserve the approved section geometry when composing the page.
- `orbit_link(id, label, ring_label, href, variant='hero')` supplies Explore My Work and Start a Conversation from one component. Pass unique safe IDs, destination and localized accessible/visible labels; use the `cta` variant for Start a Conversation. Hero and CTA use one orbit dimension (`clamp(156px, 16vw, 200px)`, `clamp(148px, 46vw, 180px)` through 720px), with no border or fill at rest. Both variants use the same shared circular fill on hover/focus. Ring uses Inter, 20s rotation and the 3.37s arrow cycle. Pointer displacement is 30% of the offset, capped at 12px per axis; disabled on coarse pointers or reduced motion. Continuous motion pauses when offscreen or the document is hidden when JS is available. Keyboard focus retains the outline and arrow effect; native links remain navigable without JS. Pass `message(key)` references for accessible and full ring labels; the global `UI.i18n` binding updates both. Page composition owns the surrounding hero/CTA content and video reveal.
- `send_action()` renders a native submit button, reserved label/status geometry and accessible feedback. `UI.actions.setSendState(wrapper, 'pending')` disables repeat submission; `'error'` permits retry; `'idle'` resets. Only after the real transport confirms acceptance may the form controller call `UI.actions.setSendState(wrapper, 'success', {confirmed: true})`. This explicit flag is an integration contract, not a network verification mechanism; this library performs no network request, intercepts no native submit and does not simulate success on click. The success state uses the existing semantic success color, shows a check instead of the arrow and reveals the supplied live-region copy. The canonical message keys in `config/translations.json` and `UI.i18n` update the label and live-region feedback without resetting the state. The transport provider and form validation remain the Contact Form's responsibility. Shared interface messages are maintained in the central dictionary. Success text: “Message sent” / “Mensagem enviada”; feedback: “We'll be in touch soon.” / “Entraremos em contato em breve.”

Contextual properties include `--ui-action-padding`, `--ui-action-gap`, `--ui-carousel-size`, `--ui-orbit-size`, `--ui-color-ink` and `--ui-color-on-ink`. Black/white radial ink values apply to the approved monochrome action variants; no changes to Foundations. The shared Follow & Connect component uses this radial surface for social icons with canonical Lottie artwork; the shared footer owns its placement; the Contact form does not render the social component. Pill sizing follows the shared tokens; consumer placement and contextual geometry are not owned by the button primitive.

Run `python3 tests/test_buttons.py` with Jinja2, Playwright and Chromium (or set `UI_TEST_BROWSER`). The tests exercise the real shared templates and shared motion/link CSS in an isolated browser document. The fixtures do not send real messages. Verify consumer carousel content, provider responses when enabled, integrated layout and public delivery separately.

`radial_button(label, with_arrow=false, icon=none, disabled=false, notice=none)` provides a native type=button action with the same radial body as `radial_link`. Consumers own action behavior and accessible state; the label span supports the global translation service.

The optional `download` icon uses the canonical navigation SVG and shared link-layer downward hover/focus movement (static with reduced motion); the caller owns the action and enables it only when a real handler is available.

Pending actions use `data-ui-notice` and the shared action controller to resolve an existing i18n key at activation. When a CV download is unavailable, Hero and Footer use `shared.action.cv_pending`. When the Blog is unavailable, use `shared.action.blog_pending`, without a fabricated destination. Available CV downloads use the localized download links. Controls are disabled until enhanced.

<p align="right"><sub><a href="#readme-top">↑ Back to top</a></sub></p>

---

<a id="contact"></a>

<!-- EP-FOOTER:START -->
### Contact

<div align="center">

<a href="https://eduardojr-pereira.github.io/data-science-portfolio/"><img src="https://raw.githubusercontent.com/eduardojr-pereira/ep-brand-assets/main/assets/logos/logo_initials.png" alt="EP logo" height="90"></a>

Let's connect and exchange ideas and opportunities.

<a href="mailto:eduardojr.pereira@gmail.com"><img src="https://raw.githubusercontent.com/eduardojr-pereira/ep-brand-assets/main/assets/icons/gmail_icon.svg" alt="Email" height="27"></a>&nbsp;&nbsp;
<a href="https://www.linkedin.com/in/eduardo-jr-pereira/"><img src="https://raw.githubusercontent.com/eduardojr-pereira/ep-brand-assets/main/assets/icons/linkedin_icon.svg" alt="LinkedIn" height="27"></a>&nbsp;&nbsp;
<a href="https://github.com/eduardojr-pereira"><img src="https://raw.githubusercontent.com/eduardojr-pereira/ep-brand-assets/main/assets/icons/github_icon.svg" alt="GitHub" height="27"></a>&nbsp;&nbsp;
<a href="https://discord.com/users/533043855122235393"><img src="https://raw.githubusercontent.com/eduardojr-pereira/ep-brand-assets/main/assets/icons/discord_icon.svg" alt="Discord" height="27"></a>

</div>

<!-- EP-FOOTER:END -->
