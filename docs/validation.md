<a id="readme-top"></a>

<p align="center"><a href="../README.md#technical-documentation">← Technical Documentation</a> | <a href="./validation.pt-BR.md">Ler em português</a></p>

<div align="center">

# Shared build-time validation

*Shared structural checks, schema validation and build-time contracts.*

</div>

<div align="center">

[Overview](#overview) · [Integrated validation and release gates](#integrated-validation-and-release-gates) · [Contact](#contact)

</div>

---

<a id="overview"></a>

### Overview

`tools/validation.py` provides the shared build-time validation contract. It uses only the Python standard library and has no dependency on the catalog, presentation, resources or builder modules.

| API | Contract |
|---|---|
| `require(condition, message)` | Raise `ValueError` if a condition fails. |
| `read_json(path)` | Read UTF-8 JSON; reject duplicate object keys at any depth and the nonstandard constants `NaN`, `Infinity` and `-Infinity`. |
| `fields(value, expected, label, *, optional=())` | Require a dictionary with every expected key and no keys outside the expected and optional sets. Without `optional`, require exactly the expected keys. Does not insert defaults or validate values. |
| `LOCALES`, `localized(value, label)` | Declare supported build-time locales (`en`, `pt-BR`); validate nonempty bilingual strings with exactly these keys. |
| `local_file(root, value)` | Resolve an existing regular file inside a caller-supplied trusted root; reject unsafe relative paths and symlink components below that root. |

Domain-specific schemas, technology identities, message arguments, route syntax, output paths and artifact authorization remain with their respective owners. This helper is not a complete filesystem sandbox and does not authorize publication or implement URL validation. It does not select a repository root or manage runtime preferences.

The catalog, builder, resources, presentation, badge catalog, badge renderer and Plotly presentation services import the common functions directly. Production configuration readers use `read_json`; presentation owns inert JSON serialization. Resource selection does not directly import the project catalog or presentation engine. Repository-relative roots are resolved by the respective service rather than obtained from an unrelated domain module. Do not add compatibility wrappers or unrelated general-purpose helpers.

Run `python -B tests/test_validation.py` and `python -B tests/support.py` in the existing test environment. The full regression covers domain contracts and existing components. Valid canonical input must produce unchanged build artifacts; schema errors must fail explicitly.

Formal Draft 2020-12 schemas in `schemas/` describe registry, project metadata, site plan, project-owned translations and chart specifications. Domain validators are authoritative for cross-file semantics (namespace uniqueness, bilingual parity, artifact authorization, path safety, chart binding cardinality, links and licensing). `python -B tools/check_schemas.py --source <portfolio-root>` validates the formal schemas, registered documents and malformed controls using the existing `jsonschema` package in an audit environment. It is not a dependency of the production builder. Integrated CI installs the institutional validation manifest; local validation requires `jsonschema` to be available, without implicit installation by the validator. The schemas are structural contracts, not a replacement for those domain validators.

<p align="right"><sub><a href="#readme-top">↑ Back to top</a></sub></p>

---

<a id="integrated-validation-and-release-gates"></a>

### Integrated validation and release gates

The existing `.github/workflows/ci.yml` is the canonical orchestration contract. EP owns the shared builder, structural and cross-file contracts, component tests and real-site browser tests; each project owns its analytical evidence, dependency profiles and scientific validation. The registry owns project identity, source path and public route. Do not duplicate those paths or analytical logic in the shared builder.

Use an isolated complete build outside the source repositories. The reference test environment is Python 3.14.4 with the exact declarations in `.github/validation/requirements.txt`; run `pip check`. Node.js v24.23.0 must be available on PATH for the Contact mocks. A portable runtime is sufficient; the runner does not install it. The browser executable is selected through `UI_TEST_BROWSER` when needed. The audited local environment and the hosted runner can use different browser builds.

#### Local setup and tests

From the Design System root, create and activate a virtual environment outside the source repositories:

```bash
python3 -m venv "$HOME/Downloads/design-system-test-env"
source "$HOME/Downloads/design-system-test-env/bin/activate"
python -m pip install -r .github/validation/requirements.txt
python -m pip check
```

Use Python 3.14.4, Node.js v24.23.0 for Contact mocks, and a separately available Chromium browser. Set `UI_TEST_BROWSER` when needed and record the actual browser version. The runner verifies versions declared in both manifests. Running `tests/support.py` without the integrated site may report skips; this does not establish full acceptance.

```bash
python -B tests/support.py
python -B tests/test_validation.py
```

To prepare an isolated output, set `PORTFOLIO_ROOT` to the previously verified Portfolio revision:

```bash
export PORTFOLIO_ROOT="../data-science-portfolio"
WORK=$(mktemp -d "$HOME/Downloads/ep-portfolio-XXXXXX") &&
python -B tools/builder.py --source "$PORTFOLIO_ROOT" \
  --output "$WORK/site" --complete-site
```

To include the integrated Contact layout, run `python -B tests/support.py --contact-site "$WORK/site"`. Tests use the actual fonts, canonical components, pinned Lottie runtime and presentation services; see the [Contact guide](./contact.md) for mocks and their scope. The service remains disabled. Activation requires backend validation and publication acceptance. Technical checks do not replace visual and functional acceptance on GitHub Pages.

The integrated gate runs the following existing entry points, in accordance with the CI workflow:

1. `tools/builder.py --source PORTFOLIO_ROOT --output SITE --complete-site` (no deployment).
2. `tests/support.py --contact-site SITE` (all component suites, integrated Contact layout and both Node mocks; any `SKIP:` is a failure of full acceptance).
3. `tools/check_schemas.py --source PORTFOLIO_ROOT` (structural contracts and negative controls).
4. Bike Sharing `tests/test_chart_specs.py --project .` (23 tests against datasets, native figures and saved evidence), and Credit Risk `tests/test_saved_evidence.py` (dataset and notebook integrity, 14 native figures reconstructed from aggregate tables, and 20 tables reconciled with saved HTML). These are explicitly authorized project-specific entry points; registry membership alone does not authorize script execution.
5. `tests/test_report_content_browser.py --site SITE --source PORTFOLIO_ROOT` (all published reports across supported viewports, languages and themes; shared Landing and legal pages checked once). Derive report routes, chart counts and the selected project count from validated project records, not a second authored list. Scientific evidence verification remains separate from shared browser coverage.
6. Source preservation checks, including untracked files, and comparison of generated files against the accepted build when an exact baseline is available.

Use Python with `-B` for the Python entry points. The gate validates stored analytical evidence without executing notebooks or fitting estimators. A separate, authorized analytical run is required to generate new evidence. Local dry-runs against already installed packages do not establish clean installation or hosted CI success. Local CI-equivalent checks are not a GitHub Actions run.

Record the actual compatible Design System and Portfolio commit SHAs before integration; configure the approved Portfolio SHA in `PORTFOLIO_COMMIT` before dispatching or merging the CI workflow. Never use an invented SHA or a mutable branch as a substitute for a validated integration reference. A successful CI run is not permission to deploy. Record the reviewed Design System SHA in the Portfolio's `.github/design-system.sha` file before integration; CI and Pages read that pin and derive `DESIGN_COMMIT` at runtime. Pages accepts only the `publish` input, not a source revision supplied at dispatch. The Portfolio Pages workflow is dispatched with `publish=false` for release verification; publication requires separate authorization. Before uploading a publish-enabled Pages artifact, the workflow checks the built report source-link attributes and verifies HTTP 200 for the deduplicated Notebook and bilingual Documentation destinations derived from the validated project records. This network check is separate from the builder, offline tests and dry-run releases; it does not verify the deployed page or simulate browser clicks.

Keep changes proportional: extend existing owners and tests before introducing new modules. Use English code and comments, idiomatic conventions (`snake_case` for Python, filenames and internal semantic IDs; `PascalCase` for classes; `camelCase` in JavaScript; CSS kebab-case/BEM), and preserve established public routes and fragments. Existing public contracts take precedence over cosmetic renaming. Responsibility and Boundaries headers describe ownership and exclusions, not implementation details duplicated from code.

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
