<a id="readme-top"></a>

<div align="center">

| [English](./motion.md) · [Português](./motion.pt-BR.md) |

# Motion Library

*Shared entry animations, transitions and motion preferences.*

</div>

---

Load the shared styles and scripts in the order declared in `config/ui.json`. The motion controller is synchronous in the head; without JavaScript or IntersectionObserver, content remains visible. No separate page builder is defined here.

Apply `data-motion="fade|reveal-up|reveal-left|reveal-right|scale-in"` to a dedicated wrapper and `data-scroll-trigger="load|once|repeat"`. Left/right name the origin. `load` runs at DOMContentLoaded; `once` on viewport entry; `repeat` rearms after leaving the viewport. Do not nest motion wrappers unnecessarily or apply motion to an element whose transform is controlled by an interactive component. Use custom properties `--ui-motion-distance`, `--ui-motion-duration`, `--ui-motion-delay`, `--ui-motion-ease`, `--ui-motion-opacity`, `--ui-motion-scale` for contextual parameters. Stagger is composed through the delay property, not a second animation system.

Hero reference: the three lines enter left/right/left, from 100vw, opacity .15, duration 1650ms, delays 50/190/330ms; details fade for 1350ms after 700ms. These are contextual parameters in the integrated Landing Hero; do not apply them globally. Explicit replay is `UI.motion.replay(hero)` after the language controller changes the content; locale fade sequencing belongs to the language/Hero integration. No implicit replay on scroll for the Hero.

Global smooth scroll is an opt-in motion primitive via `data-ui-smooth-scroll`. Shared timings: 450ms diagonal link motion, 550ms directional underline, 550ms radial fill, 420ms navigation weight/color transition, 250ms feedback, 20s rotating label and 3370ms arrow cycle; orbital trail delays are derived from that cycle. Slide timings and marquee speeds are declared in the same motion tokens, preserving the approved values. Link effects, buttons, orbit behavior and marquee motion (including its contextual cursor lens) are implemented by their canonical components, not duplicated here. The real Landing Hero and contextual motion are integrated and locally accepted; public delivery remains to be verified. Continuous motion components must independently honor reduced motion and pause rules.

Default reveal duration 650ms, distance 24px, scale .96 and viewport threshold 0 are initial implementation values, subject to integrated visual verification. Reduced motion immediately reveals content. Returning to normal motion preserves all already visible content and restores explicit replay and repeat after a genuine viewport enter/exit. Keyboard focus reveals its containing motion wrappers.

Run `python3 tests/test_motion.py` in an environment with Python Playwright and an installed Chromium-compatible browser. The test uses an isolated document, not a visual reference; browser executable selection can be overridden via `UI_TEST_BROWSER`. Final appearance, timing, layout and remote delivery must still be checked in the integrated page.

The optional `components/web/motion.html` declaration enables `data-motion-profile="editorial"` on an existing wrapper. The profile uses the same observer and keyframe: 1150ms, 30–52px travel and 130ms stagger steps (orders 0–4). This is opt-in, not a new global default. Existing interactive transforms remain on their own elements. Use repeat on editorial groups, once on the contact fields; preserve reduced-motion and keyboard-focus fallback.

Use `entry='in-view'` in the motion declaration for a delayed viewport entry (25% intersection), without changing the default edge-entry timing. `UI.motion.replay(scope, {visibleEditorial: true, top: headerHeight})` explicitly replays reached and visible editorial repeat targets after a caller updates content. It excludes once/load targets, offscreen elements and focused/targeted elements; it neither changes scroll position nor manages locale preference.

The Landing and report shells opt into native smooth anchor scrolling and shared subtle (12px/450ms/60ms), editorial (24px/650ms/90ms), and emphasis (40px/850ms/120ms) entry profiles. Report headings, editorial Plotly wrappers, standalone prose/metric groups, disclosures grouped by the report consumer, validation summaries, conclusion, artifacts, references and footer use the same entry profile. Do not animate Plotly mounts or nested preview panels independently. The portrait uses the existing 25% in-view gate rather than the early edge trigger; it remains static after entrance. Catalog cards receive individual staggered entrances. Contact uses once/subtle and does not replay on locale change. Hero load targets replay on effective locale changes, deferring offscreen targets to the existing observer; the independent specialty cycle retains its index and pauses offscreen/inactive tab using the same observer. Translation remains atomic, with entry replay rather than a delayed global fade. No interception of wheel, touch, trackpad or keyboard.

Parallax is opt-in through `data-ui-parallax="hero|media|background"`. A single passive scroll/resize-driven frame in the shared motion controller writes a bounded `--ui-parallax-y` only for visible targets. Distance tokens are 28px (Hero), 24px (media), 20px (background). The Hero headline moves as a group during exit to preserve its line spacing and independent specialty loop; media reserves travel inside its window, preserving full analytical graphics; only expanded About backgrounds move, clipped to their panels. No portrait/crest parallax. Disable on coarse pointers, narrow screens, reduced motion and hidden tabs. Existing CTA progress, marquee, carousels and interactions remain owned by their current controllers. Preserve the locally accepted intensities, timing and legibility; verify performance and public delivery on the released consumer.

Visibility subscriptions use a separate observer inside `UI.motion` and remain active when entry animations are disabled by reduced motion. `observeVisibility(element, listener)` returns an unsubscribe function; without IntersectionObserver the callback receives a visible fallback. Entry timing and distances for Selected Projects are owned by motion tokens; their approved numerical values are unchanged.

<p align="right"><sub><a href="#readme-top">↑ Back to top</a></sub></p>

---

<a id="contact"></a>

<!-- EP-FOOTER:START -->
## Contact

<div align="center">

<a href="https://eduardojr-pereira.github.io/data-science-portfolio/"><img src="https://raw.githubusercontent.com/eduardojr-pereira/ep-brand-assets/main/assets/logos/logo_initials.png" alt="EP logo" height="90"></a>

Let's connect and exchange ideas and opportunities.

<a href="mailto:eduardojr.pereira@gmail.com"><img src="https://raw.githubusercontent.com/eduardojr-pereira/ep-brand-assets/main/assets/icons/gmail_icon.svg" alt="Email" height="27"></a>&nbsp;&nbsp;
<a href="https://www.linkedin.com/in/eduardo-jr-pereira/"><img src="https://raw.githubusercontent.com/eduardojr-pereira/ep-brand-assets/main/assets/icons/linkedin_icon.svg" alt="LinkedIn" height="27"></a>&nbsp;&nbsp;
<a href="https://github.com/eduardojr-pereira"><img src="https://raw.githubusercontent.com/eduardojr-pereira/ep-brand-assets/main/assets/icons/github_icon.svg" alt="GitHub" height="27"></a>&nbsp;&nbsp;
<a href="https://discord.com/users/533043855122235393"><img src="https://raw.githubusercontent.com/eduardojr-pereira/ep-brand-assets/main/assets/icons/discord_icon.svg" alt="Discord" height="27"></a>

</div>

<!-- EP-FOOTER:END -->
