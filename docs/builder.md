<a id="readme-top"></a>

<p align="center"><a href="../README.md#technical-documentation">← Technical Documentation</a> | <a href="./builder.pt-BR.md">Ler em português</a></p>

<div align="center">

# Static builder contract

*Static page composition, resource distribution and structural validation.*

</div>

<div align="center">

[Ownership](#ownership) · [Input and output](#input-and-output) · [Complete-site structural gate](#complete-site-structural-gate)  
[Immutable consumption](#immutable-consumption) · [Validation](#validation) · [Contact](#contact)

</div>

---

<a id="ownership"></a>

### Ownership

`tools/builder.py` is the single orchestrator: it consumes the validated registry from [catalog.py](../tools/catalog.py), a derived in-memory page plan, and the canonical [presentation services](presentation.md). `tools/routing.py` resolves relative routes and validates generated document IDs and local destinations. `tools/resources.py` owns the runtime allowlist, CSS asset dependencies and the single copy of canonical resources. Templates under `templates/` extend `base.html`; `landing.html` and `report.html` consume existing shell macros. The base template supports plain documents and a minimal bilingual section composition. The [generic report contract](report_content.md) adds the trusted project content slot, declared charts and explicit resources; it does not approve individual consumer layouts.

The builder and resource service consume [validation.py](validation.md) directly for shared validation; the resource service does not depend on the project catalog or presentation engine. Domain schema and URL policies remain with their owners.

<p align="right"><sub><a href="#readme-top">↑ Back to top</a></sub></p>

---

<a id="input-and-output"></a>

### Input and output

The `--source` directory contains `config/registry.json`, the single authorial publication configuration. The builder derives the plan in memory. The Python API accepts explicit synthetic plans for tests; the CLI does not accept a second configuration file. Internal plan v1 contract:

- Root: `schema_version: 1`, `legal` with `privacy` and `terms` (distinct declared plain-page routes), and ordered `pages`; optional `landing_content: true` selects canonical institutional content.
- Each page has exactly `route`, `kind`, `project`, `title`, `sections`. Routes are relative `.html` paths without traversal, reserved `shared/`, queries or absolute URLs. One landing at `index.html` is required. Kinds: `landing`, `report`, `plain`. A report identifies one registered project via `project` and sets `title` to null (title comes from its metadata); other pages set `project` to null. When institutional content is selected, landing and legal pages set `title: null` and `sections: []`; the builder resolves titles and legal sections from Design System and landing section IDs from navigation. Technical landing and plain pages provide bilingual titles and explicit sections.
- Each section has exactly `id`, `title`, `paragraphs`. IDs are unique per page, with `top` reserved for the report shell. Landing sections follow the canonical navigation IDs and order, and their titles are null (labels come from navigation). Other sections supply bilingual titles. Paragraphs are a list of objects with exactly `en` and `pt-BR` nonempty strings. Text is escaped, not arbitrary executable HTML. Content bindings use the presentation service.
- No default legal text is fabricated. Report routes are resolved by the catalog from the registry, including its conventional default. The institutional legal drafts are explicitly selected from Design System, while the plan owns their destinations. The tests use synthetic plain documents solely to exercise the routing contract. Every report uses project metadata schema v4 and `sections: []` in the plan. Its section order, body, translations and explicitly declared assets come from the [report consumer contract](report_content.md). A registry entry is not permission to publish notebooks, source, datasets, or outputs. Only reviewed files explicitly declared by a real report are eligible for copying; test content and production legal content are distinct.

The builder rejects page file/directory collisions before rendering and validates routes, section IDs, all static bindings, local `href`/`src`/image-variant references, fragments and duplicate document IDs. External HTTPS/mailto anchor destinations are allowed, not fetched. The static routing contract also validates local `poster` and `cite` references and same-document `xlink:href` SVG fragments. Duplicate attributes, base elements, active embedded documents, meta refresh and unsupported destination mechanisms (including `srcset`, `ping` and explicit form actions) are rejected; new mechanisms require an explicit consumer contract. This check is not an HTML sanitizer or MIME/content audit; trusted templates, escaped content and authorized assets remain required. CSS dependencies remain the resource service's responsibility. Canonical runtime assets are staged in one `shared/` tree: manifest CSS/JS, pinned Lottie resources, Plotly locale, CSS font dependencies, favicon/webclip/logo (paths owned by `resources.shell_images`) and applicable licenses. The resource selector distributes the consolidated `LICENSE.md` and `LICENSE.pt-BR.md` under `shared/`, retaining the applicable third-party copyright and permission notices. The builder validates both license destinations. These notices accompany the technical artifact; their presence does not clear outstanding third-party artwork or trademark rights for publication. Resource copying preflights all destinations and rejects symbolic links in the output path, destination parents or destination files before any copy. Source artwork and inactive or unrequested badges, Python code and configs are not copied. Institutional media is copied once from the canonical assets tree when selected; consumer resources are copied only from explicit report declarations; source templates and chart input specifications are build-only. No external runtime fetch is introduced.

Output must be a new isolated directory outside both source repositories; the parent must already exist. A temporary sibling is used and moved only after validation. Existing outputs are never overwritten. The builder creates `.nojekyll` but does not create a workflow or publish. Same version, inputs and reference year produce identical file contents; timestamps are not a reproducibility guarantee. The Builder resolves the current UTC date once by default. Set `--build-date YYYY-MM-DD` (or `build_date=date(...)` in the Python API) to reproduce a chosen reference date; only the copyright year is passed to the footer.

<p align="right"><sub><a href="#readme-top">↑ Back to top</a></sub></p>

---

<a id="complete-site-structural-gate"></a>

### Complete-site structural gate

Use `--complete-site` for an integrated candidate. The derived plan selects institutional content with `landing_content: true`. The builder requires canonical institutional landing content, one report for every included project at its canonical resolved registry route, and the two canonical legal routes. Each report uses the v4 content-slot contract. Declared report links in landing cards are resolved from the plan and validated as local destinations. Absolute HTTPS anchors inside the institutional website prefix are checked against the same generated artifact, including fragments. Partial technical previews remain supported, but are not deployable release candidates. This gate establishes structural coverage only: real analytical content, legal approval, form transport, artwork rights, public-route compatibility, browser acceptance, and Git authorization remain separate release requirements. Do not treat test fixtures as publishable pages.

<p align="right"><sub><a href="#readme-top">↑ Back to top</a></sub></p>

---

<a id="immutable-consumption"></a>

### Immutable consumption

Local checkouts, plans and generated artifacts used for temporary work belong under `~/Downloads`. The caller pins the full Design System Git SHA and verifies the checkout before invoking the builder. The builder does not clone, checkout, install dependencies or perform Git operations. For example, with `EP_REF` set to an approved full 40-character commit and `SOURCE`, `OUTPUT` set explicitly:

<details>
<summary><strong>Build and reproduction commands</strong></summary>

```bash
checkout="$HOME/Downloads/design-system-build-$EP_REF"
git clone --no-checkout https://github.com/eduardojr-pereira/design-system.git "$checkout"
git -C "$checkout" checkout --detach "$EP_REF"
test "$(git -C "$checkout" rev-parse HEAD)" = "$EP_REF"
test -z "$(git -C "$checkout" status --porcelain)"
python3 -m venv "$HOME/Downloads/design-system-build-env"
"$HOME/Downloads/design-system-build-env/bin/python" -m pip install -r "$checkout/requirements.txt"
"$HOME/Downloads/design-system-build-env/bin/python" -m pip check
"$HOME/Downloads/design-system-build-env/bin/python" -B "$checkout/tools/builder.py" --source "$SOURCE" --output "$OUTPUT"
```

</details>

Do not consume mutable branches at build time. Do not create a permanent library copy inside the consumer. The Portfolio has a manual publication workflow; the approved immutable EP SHA and explicit deployment authorization are required in the publication stage. Local technical test output is not publication or visual acceptance.

<p align="right"><sub><a href="#readme-top">↑ Back to top</a></sub></p>

---

<a id="validation"></a>

### Validation

From Design System, run `python -B tests/test_routing.py`, `python -B tests/test_resources.py` and `python -B tests/test_builder.py`. Tests use temporary fixtures under Downloads and actual canonical resources when run in the repository. The existing architecture checks enforce `Responsibility:` and `Boundaries:`. Full browser regression uses the separate `.github/validation/requirements.txt` environment; integrated build review and release approval are distinct steps. The Python package pins do not fix the OS, browser binary or wheel hashes.

The orchestrator shares one validated registry and badge catalog with Landing and reports; a build-local project evidence cache reads declared translations and chart inputs once. The Landing selects compact chart mounts from the project metadata rather than copying consumer evidence images. Declared report artifacts are copied once at their declared paths.

#### Build-scoped configuration reuse

The builder shares the validated translation dictionary, brand identity, institutional content, badge catalog and UI dependency manifest with consumers during a render/build. Per-page and per-project translation bindings remain isolated. Resource selection is revalidated before copying; no global mutable cache or project-specific policy is introduced. Standalone helpers retain their validation and default loading behavior.

Landing-only CSS and deferred scripts are declared in `config/ui.json` under `conditional.landing`; the builder resolves them for the institutional landing and the resource copier validates the same contract. Technology and licence metadata are shared within the build context, not cached globally.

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
