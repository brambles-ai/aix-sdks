# Changelog

## 0.2.0 · December 17, 2026

- Add explicit sender permission for agent arrivals and a private server-to-server arrival token. Add `agentArrival` for JavaScript and `agent_arrival` and `aagent_arrival` for Python.
- Require a boolean Global Privacy Control signal. Keep arrival tokens out of model tools. An opt-out takes precedence over the adapter’s sharing setting.
- Restrict receipt verification against the default public key directory to AIX receipt signing keys. Custom trust sources remain available.
- Keep existing browser, checkout and acknowledgment methods. Clarify paired sandbox tests, verification, reports of use and retry behavior.

## 0.1.1 · November 16, 2026

[GitHub release](https://github.com/brambles-ai/aix-sdks/releases/tag/v0.1.1) · [npm](https://www.npmjs.com/package/@brambles-ai/aix/v/0.1.1) · [PyPI](https://pypi.org/project/brambles-aix/0.1.1/)

- Fix Python 3.10 `TypedDict` runtime metadata so `NotRequired` wire fields stay
  optional, using the already declared `typing_extensions` dependency.
- Add package CI, exact-version/tag artifact verification, installed-package smoke
  checks and an opt-in read-only API/MCP connection probe.
- Upgrade only development tooling to Vitest 4.1.12 with its existing Vite 7 peer,
  resolving the observed audit findings; pin CI actions to verified immutable SHAs.
- Document separate sandbox, real-client OAuth, merchant and capped paid evidence.
