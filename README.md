# apimend-demo-shop

A demo repository for [apimend](https://github.com/manohosnyy/apimend): "Dependabot for APIs".

This is a tiny storefront that takes payments through **AcmePay**, a fictional provider (nothing here calls a real payment API). It is pinned on purpose to the AcmePay `2026-05-01` API shape. The [apimend workflow](.github/workflows/apimend.yml) migrates it to `2026-11-01`: it rewrites the affected call sites and runs the tests here while checking every outgoing request against the new OpenAPI spec. It then opens a **draft pull request** with the evidence. It never merges, and a second run opens nothing new.

It also opens support tickets as GitHub issues, and sends no `X-GitHub-Api-Version` header when it does. The [apimend-auto workflow](.github/workflows/apimend-auto.yml) has no manifest to configure: it finds that call, uses GitHub's default version (`2022-11-28`), and picks the next release because it removes the `assignee` field sent here. No model is configured in this repository, so apimend reports the change in an issue instead of fixing it.

| Module | HTTP client | Operations |
|---|---|---|
| `acme_shop/billing.py` | `requests` (module API and `Session`) | `POST /v1/charges`, `GET /v1/charges/{charge_id}`, `GET /v1/charges` |
| `acme_shop/checkout.py` | `httpx.Client`, `httpx.AsyncClient` | `POST /v1/charges` |
| `acme_shop/refunds.py` | `httpx` module API | `POST /v1/refunds` |
| `acme_shop/support.py` | `requests` | GitHub's `POST /repos/{owner}/{repo}/issues` |

| Path | What it is |
|---|---|
| `apimend/acmepay-2026-11-01.yaml` | The migration manifest for the release ([format](https://github.com/manohosnyy/apimend/blob/main/docs/manifest-spec.md)) |
| `apimend/openapi-2026-05-01.json`, `apimend/openapi-2026-11-01.json` | AcmePay's OpenAPI spec before and after |
| `.apimend.yml` | apimend's settings for this repo |

The tests mock AcmePay and GitHub at the HTTP layer (`responses`, `respx`). Like many real test suites, they check what the app does with responses, not whether requests match the provider's contract. That gap is what apimend's contract check closes.

```bash
uv sync && uv run pytest
```

Licensed under the [Apache License 2.0](LICENSE).
