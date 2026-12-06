<a id="readme-top"></a>

<div align="center">

| [English](./validation.md) · [Português](./validation.pt-BR.md) |

# Shared build-time validation

*Shared structural checks, schema validation and build-time contracts.*

</div>

---

`tools/validation.py` provides the shared build-time validation contract. It uses only the Python standard library and has no dependency on the catalog, presentation, resources or builder modules.

| API | Contract |
|---|---|
| `require(condition, message)` | Raise `ValueError` if a condition fails. |
| `read_json(path)` | Read UTF-8 JSON; reject duplicate object keys at any depth and the nonstandard constants `NaN`, `Infinity` and `-Infinity`. |
| `fields(value, expected, label)` | Require a dictionary with exactly the expected keys. |
| `LOCALES`, `localized(value, label)` | Declare supported build-time locales (`en`, `pt-BR`); validate nonempty bilingual strings with exactly these keys. |
| `local_file(root, value)` | Resolve an existing regular file inside a caller-supplied trusted root; reject unsafe relative paths and symlink components below that root. |

The original catalog validation rules are preserved. Domain-specific schemas, technology identities, message arguments, route syntax, output paths and artifact authorization remain with their respective owners. This helper is not a complete filesystem sandbox and does not authorize publication or implement URL validation. It does not select a repository root or manage runtime preferences.

The catalog, builder, resources, presentation, badge catalog, badge renderer and Plotly presentation services import the common functions directly. Production configuration readers use `read_json`; presentation still owns inert JSON serialization. Resource selection no longer imports the project catalog or the presentation engine. Repository-relative roots are resolved by the respective service rather than obtained from an unrelated domain module. Do not add compatibility wrappers or unrelated general-purpose helpers.

Run `python -B tests/test_validation.py` and `python -B tests/support.py` in the existing test environment. The full regression covers domain contracts and existing components. Valid canonical input must produce unchanged build artifacts; schema errors must fail explicitly.

Formal Draft 2020-12 schemas in `schemas/` describe registry, project metadata, site plan, project-owned translations and chart specifications. The existing domain validators remain authoritative for cross-file semantics (namespace uniqueness, bilingual parity, artifact authorization, path safety, chart binding cardinality, links and licensing). `python -B tools/check_schemas.py --source <portfolio-root>` validates the formal schemas, registered documents and malformed controls using the existing `jsonschema` package in an audit environment. It is not a dependency of the production builder. Integrated CI installs the reference project validation profile; local validation requires `jsonschema` to be available, without implicit installation by the validator. The schemas are structural contracts, not a replacement for those domain validators.

<a id="integrated-validation-and-release-gates"></a>

### Integrated validation and release gates

The existing `.github/workflows/ci.yml` is the canonical orchestration contract. EP owns the shared builder, structural and cross-file contracts, component tests and real-site browser tests; each project owns its analytical evidence, dependency profiles and scientific validation. The registry owns project identity, source path and public route. Do not duplicate those paths or analytical logic in the shared builder.

Use an isolated complete build outside the source repositories. The reference test environment is Python 3.14.4 with the exact declarations from EP `requirements_test.txt` and the registered Bike Sharing project's `requirements_validation.txt`; validate their combined resolution and run `pip check`. Node.js v24.23.0 must be available on PATH for the Contact mocks. A portable runtime is sufficient; the runner does not install it. The browser executable is selected through `UI_TEST_BROWSER` when needed. The audited local environment and the hosted runner can use different browser builds.

The integrated gate runs the following existing entry points, in accordance with the CI workflow:

1. `tools/builder.py --source PORTFOLIO_ROOT --output SITE --complete-site` (no deployment).
2. `tests/support.py --contact-site SITE` (all component suites, integrated Contact layout and both Node mocks; any `SKIP:` is a failure of full acceptance).
3. `tools/check_schemas.py --source PORTFOLIO_ROOT` (structural contracts and negative controls).
4. The registered project's `prepare_charts.py` and `tests/test_chart_specs.py` (external preparation and comparison with versioned evidence; 25 tests for the current Bike Sharing reference).
5. `tests/test_report_content_browser.py --site SITE --report-route REPORT_ROUTE` (real report and Landing across supported viewports, languages and themes). Resolve `REPORT_ROUTE` from the registry, not from a second authored route list.
6. Source preservation checks, including untracked files, and comparison of generated files against the accepted build when an exact baseline is available.

Use Python with `-B` for the Python entry points. The gate validates stored analytical evidence without executing notebooks or fitting estimators. A separate, authorized analytical run is required to generate new evidence. Local dry-runs against already installed packages do not establish clean installation or hosted CI success. Local CI-equivalent checks are not a GitHub Actions run.

Record the actual compatible EP and Portfolio commit SHAs before integration; replace the historical reference pin with the approved Portfolio SHA before dispatching or merging the updated CI workflow. Never use an invented SHA or a mutable branch as a substitute for a validated integration reference. A successful CI run is not permission to deploy. The Portfolio Pages workflow is dispatched with `publish=false` for release verification; publication requires separate authorization.

Keep changes proportional: extend existing owners and tests before introducing new modules. Use English code and comments, idiomatic conventions (`snake_case` for Python, filenames and internal semantic IDs; `PascalCase` for classes; `camelCase` in JavaScript; CSS kebab-case/BEM), and preserve established public routes and fragments. Existing public contracts take precedence over cosmetic renaming. Responsibility and Boundaries headers describe ownership and exclusions, not implementation details duplicated from code.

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
