<a id="readme-top"></a>

<div align="center">

| [English](./landing.md) · [Português](./landing.pt-BR.md) |

# Landing integration

*Institutional page composition, configuration and shared interaction contracts.*

</div>

<div align="center">

[Institutional configuration and media contracts](#institutional-configuration-and-media-contracts) · [Section composition](#section-composition) · [Motion and localization](#motion-and-localization)  
[Contact](#contact)

</div>

---

The derived registry plan selects the canonical institutional landing with `landing_content: true`. Without that field, technical fixtures retain their original contract. `config/institutional.json` owns the bilingual page title, editorial copy, About panels, media references, CTA geometry and current legal page content; `config/brand.json` and `config/navigation.json` remain authoritative for identity and navigation. `tools/institutional.py` loads the content and validates institutional media; `tools/landing.py` maps authorized catalog records and project evidence into canonical component inputs. `templates/landing_content.html` composes the approved sections through `templates/landing.html`. `styles/landing.css` and `scripts/landing.js` own landing-specific layout and behavior, not global preference or motion state.

<p align="right"><sub><a href="#readme-top">↑ Back to top</a></sub></p>

---

<a id="institutional-configuration-and-media-contracts"></a>

## Institutional configuration and media contracts

- **Responsibility — `config/institutional.json`:** schema v1 with `copy`, `about`, `media`, `outlines`, `page_title`, `cv` and `legal` (privacy and terms, each title, subtitle, revision date, sections and references). Preserve bilingual values, navigation-owned IDs, and inert CTA paths. **Boundaries:** no project metrics, evidence, registry, deployment routes or runtime preferences.
- **Responsibility — `assets/media_provenance.json`:** schema v1, `assets` keyed by EP-root-relative resource paths with current SHA-256 and source/rights metadata. **Boundaries:** no claim of permission, no analytical evidence and no runtime data. The original hashes of optimized assets are retained in `derived_from_sha256`; the three academic crests remain byte-preserved. Landing images are WebP: About Approach and Knowledge 1024 × 1024, Journey 1600 × 899, portrait 1089 × 1445, Contact pair 1600 × 800, CTA poster 1440 × 1080. The CTA video remains H.264/MP4 at 1440 × 1080, 60 fps, 180 frames, 3 seconds (CRF 21, faststart). Source originals are preserved in the local backup; `assets/images/` owns portrait, backgrounds, poster and textures; `assets/logos/academic/` owns academic crests; `assets/videos/` owns video. Existing `assets/logos/` also owns the favicon and webclip; `icons/` is independent.
- The resource service publishes explicitly selected institutional media once under `shared/`, and the landing context resolves the same shared paths. Provenance is build documentation, not runtime content. The Portfolio registry owns routes and build inclusion; it does not own institutional copy. The approved editorial base of privacy/terms is rendered through `templates/legal.html` and `styles/legal.css` on the existing legal routes, using the canonical header, footer and localization. Legal references are resolved by `tools/institutional.py`; license links follow the active locale. The preview revision date is not an effective publication date. Final legal review must reflect the actual contact provider and data-processing practices before publication.
- Featured projects are selected by the registry's unique positive `featured_order`, within the selected collection, independently of catalog order; null means not featured. When no eligible project exists, the section retains its heading, navigation and localized Coming soon message. Their optional v3 `project.json` `showcase` declaration selects chart IDs from `report.charts`, captions from project translations and references to canonical numeric definitions in `report.metrics`. `tools/project_evidence.py` loads the same original chart inputs and translations for both consumers in one build; no study images, parallel metric values or Portfolio landing directory remain. The compact chart mount uses the existing Plotly runtime and language/theme state, static presentation and the existing slideshow controls. Original chart specifications stay private to build inputs; the per-page inert payload is a rendering representation, not a second source. Collection and filter labels are derived from the single `collections` registry.

`components/web/assets.html` and `scripts/assets.js` support independent theme and locale image variants. The combined four-image matrix was retired with the old evidence SVGs; obsolete URL attributes are rejected by routing validation. The navigation primitive supports explicitly localized documentation links, whose destinations are validated by `tools/routing.py`; no per-page preference controller is added. The builder copies only declared institutional media, catalog-referenced technology badges and declared report artifacts for this mode.

The earlier Landing composition has local visual acceptance. The optimized WebP images and H.264 video candidate require renewed integrated visual and functional validation before release. GitHub Pages deployment and public verification remain pending. External delivery infrastructure has been configured and tested separately; contact transport remains disabled in the candidate. The legal notice, third-party rights and complete browser delivery require review before publication. Reports and analytical evidence are unchanged by this institutional migration.

<p align="right"><sub><a href="#readme-top">↑ Back to top</a></sub></p>

---

The shared CV action uses `config/institutional.json` (`cv.ready`, `cv.files`). The canonical paths are `assets/cv/eduardo_pereira_cv_en.pdf` and `assets/cv/eduardo_pereira_cv_pt_br.pdf`. While `ready` is false, the existing localized notice is preserved and neither PDF is copied into the site. Both reviewed CVs are enabled (`ready: true`) as the current approved versions; update their contents at the same canonical paths after publication of the remaining projects. The institutional validator rejects the generated placeholder marker. The builder resolves localized relative download links for the Hero and shared Footer, using the existing navigation service.

<a id="section-composition"></a>


## Section composition

### Hero

The two fixed lines and first specialty derive in lowercase from the institutional signature; four additional specialties and editorial copy come from institutional content. Independently composed line sizes occupy a clipped headline column, with a separate orbit column on wide screens and a flexible orbit row on mobile. The third line is a stable grid with a fixed copper slash and a five-second shared motion cycle. The line itself is a native persistent pause/resume action (`aria-pressed`), with static fallback and reduced-motion support; rotations are not individually announced. The CV action uses the canonical radial button and download icon. With `cv.ready: true`, it downloads the approved PDF for the active language; when disabled, it displays the shared localized pending notice.

### Selected Projects and catalog

The selected project navigation is in normal flow above the project title; the section heading is not sticky. The section uses minimum usable viewport height only in wide landscape compositions and flows naturally on constrained screens. Evidence uses the shared analytical media presentation, preserves the complete chart frame and uses the existing slideshow controls. Catalog search stays open at the existing 650px mobile breakpoint. The marquee remains the shared interactive component and a neutral scroll-navigation region.

### About

Above 760px, the shared native exclusive disclosure retains a selection: activating the open item leaves it open and activating another switches the selection. At intermediate widths the portrait sits above the lateral panels, retaining reading width. The lateral layout keeps a stable-width asymmetrical copy area, delayed reveal and the contextual shared disclosure duration. The active rail uses copper; inactive rails use theme ink. The closing caption aligns right. Only the three non-academic panels use decorative backgrounds; the academic crests are theme-aware watermarks without cards. Decorative panel artwork and academic watermarks share the contextual opacity (40% light, 25% dark). Below 761px the group starts closed, with vertical disclosure and stacked credentials. Without JavaScript the native disclosure remains available. Institutional bilingual paragraphs, identifiers, credentials and media references are validated by `tools/landing.py`.

### CTA

The CTA uses the full usable viewport video stage, scroll runway, reversible mask geometry and a contrast-protected radial action after reveal, without an extra caption strip or scroll cue. Start a Conversation is a repeated localized ring label; the orbit is centered independently of playback. Hero and CTA use the same borderless orbit sizing, transparent rest state and canonical expanding hover fill. The video surface is a native pause/resume button with a localized tooltip and visible keyboard-focus label; there is no separate persistent pause button. Source and poster belong to institutional media. Reduced motion retains the static poster unless playback is explicitly requested; short viewports retain the unmasked stage. Autoplay failure is distinct from user pause and may be retried.

### Contact and footer

Contact uses shared focus-only underlines, high-contrast text selection, contextual invalid states, local validation, illustration and scrims. The form grows naturally beyond the minimum usable viewport, with compact vertical spacing on short notebooks, one-column fields at form content widths of 430px or less, and stacked art/form layout through 760px. Illustration measurement uses the same 760px breakpoint. Only the decorative plates clip overflow. The common landing rhythm is compact on short desktop viewports, with a 5% heading reduction and no fixed content heights. The public contact endpoint is declared but disabled pending release; the institutional email remains in `config/brand.json` and the marquee, not in the form. Feedback never claims delivery without confirmed transport acceptance. The shared footer owns social links and the same localized CV download action used by the Hero. No landing-local notice copy or handler is required.

The `scripts/contact.js` controller owns validation, deferred Turnstile verification and transport; `scripts/landing.js` retains illustration behavior. Reserved error, feedback and CAPTCHA slots preserve the approved geometry. See the [contact service documentation](./contact.md) for configuration, security, tests and release.

<p align="right"><sub><a href="#readme-top">↑ Back to top</a></sub></p>

---

<a id="motion-and-localization"></a>

## Motion and localization

The landing consumes the shared editorial scroll-motion profile for headings, Selected copy/evidence/metrics/controls, catalog controls/grid, marquee, About portrait/panels, contact fields and footer content. Editorial repeat targets re-enter on scroll; Contact entry runs once. The About portrait uses the shared in-view gate; only About decorative backgrounds move within clipped panels. The Hero specialty loop remains independent of title entry. On an effective locale change, the landing invokes the existing Hero replay and the shared visible editorial replay. Contact once-only entries and form state, CTA scroll progress and playback, and other interactive state are preserved. Slide/evidence changes, disclosure transitions and CTA mask use their existing component behavior. There is no second observer, locale controller or landing-specific scroll engine.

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

Areas reuses the existing navigation with primary and secondary domains, OR multi-selection, and combination with collection and search. Search includes domains, topics, technologies and existing text. Generated project and metric value keys use stable identities; historical chart mounts are preserved.
