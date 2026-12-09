<a id="readme-top"></a>

<p align="center"><a href="../README.md#technical-documentation">← Technical Documentation</a> | <a href="./motion.pt-BR.md">Ler em português</a></p>

<div align="center">

# Motion Library

*Shared entry animations, transitions and motion preferences.*

</div>

<div align="center">

[Overview](#overview) · [Entry contract](#entry-contract) · [Component motion](#component-motion) · [Interaction timing](#interaction-timing) · [Visibility and validation](#validation) · [Contact](#contact)

</div>

---

<a id="overview"></a>

### Overview

Load the shared styles and scripts in the order declared in `config/ui.json`. The entry controller runs synchronously in the head; without JavaScript or IntersectionObserver, content remains visible. The shared Builder supplies these assets.

<p align="right"><sub><a href="#readme-top">↑ Back to top</a></sub></p>

---

<a id="entry-contract"></a>

### Entry contract

Use `data-motion="fade|reveal-up|reveal-left|reveal-right|scale-in|mask-line"` on dedicated wrappers and `data-scroll-trigger="load|once|repeat"`. `components/web/motion.html` declares origin, trigger and bounded order (0–4). Shared editorial entry uses 1400ms, 75px, 160ms stagger and `cubic-bezier(.16,1,.3,1)`. `load` enters on DOMContentLoaded, `once` enters once, and `repeat` rearms only after a full viewport exit associated with scrolling. Vertical reveals follow scroll direction; horizontal origins follow composition. The observer targets 25% of reachable area; very large elements and rapid scroll use a visible fallback. Keyboard/programmatic focus and anchors reveal immediately. A native pointer press pauses entry along its target path until activation or release, preventing a focus-triggered geometry jump from losing the click; cancellation, keyboard input, page hide and window blur release the hold. Locale commits replay only visible editorial targets, except focused or targeted content; theme updates do not replay entry. Avoid nested wrappers or motion on a component-owned transform.

<p align="right"><sub><a href="#readme-top">↑ Back to top</a></sub></p>

---

<a id="component-motion"></a>

### Component motion

The Landing Hero uses line masks with 0/160/320ms offsets; the orbit and bottom details follow at 480/640ms. The independent specialty cycle retains its state and visibility subscription. Legal section headings use masks with no external displacement; the contents index stays static. Report headings and editorial groups share the same controller; editorial Plotly wrappers use directional repeat entry without animating their graph mounts or changing their data; compact evidence follows its owning component. The Header hides after 28px of continuous downward travel and returns after 12px of upward travel; top, focus, open menus, anchor navigation and reduced motion take precedence. Its transform takes 400ms except on legal pages, where immediate layout adjustment avoids continuous reading-viewport reflow. The document, Header and Footer share the existing 200ms color duration for background, text and border transitions; chart and asset theme updates retain their own existing contracts. About retains native disclosure semantics, natural geometry and exclusive selection, with 1100ms coordinated panel and image transitions and a 160ms copy offset within that duration. Reduced motion disables these effects without hiding content.

<p align="right"><sub><a href="#readme-top">↑ Back to top</a></sub></p>

---

<a id="interaction-timing"></a>

### Interaction timing

Global smooth scroll is an opt-in native primitive via `data-ui-smooth-scroll`. Shared protected timings: 450ms diagonal link, 550ms underline and radial fill, 420ms navigation transition, 250ms feedback, 20s orbital label and 3370ms arrow cycle. Slide timings, marquee speeds, video CTA and Lottie interactions are owned by their respective components. No scroll interception or continuously scroll-linked editorial effects.

<p align="right"><sub><a href="#readme-top">↑ Back to top</a></sub></p>

---

<a id="validation"></a>

### Visibility and validation

`UI.motion.observeVisibility(element, listener)` retains its independent observer and returns an unsubscribe function; without IntersectionObserver it reports visible. `UI.motion.subscribeScroll(listener)` shares directional scroll observations with the Header, including the legal internal root. Returning from reduced motion preserves already visible content and restores genuine scroll repeat. Test with `python3 tests/test_motion.py` and the integrated report and shell suites using the installed Chromium-compatible browser (`UI_TEST_BROWSER`); final visual appearance and performance are verified on actual built pages.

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
