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

Formal Draft 2020-12 schemas in `schemas/` describe registry, project metadata, site plan, project-owned translations and chart specifications. The existing domain validators remain authoritative for cross-file semantics (namespace uniqueness, bilingual parity, artifact authorization, path safety, chart binding cardinality, links and licensing). `python -B tools/check_schemas.py --source <portfolio-root>` validates the formal schemas, registered documents and malformed controls using the existing `jsonschema` package in an audit environment. It is not a dependency of the production builder or the pinned build environment; if it is unavailable, formal validation is blocked rather than installing anything. The schemas are structural contracts, not a replacement for those domain validators.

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
