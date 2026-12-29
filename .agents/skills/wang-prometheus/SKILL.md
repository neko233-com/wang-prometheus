---
name: wang-prometheus
description: "Maintain deterministic single-owner metrics and render Prometheus scrape responses."
---

<!-- wang-library-agent-skill:v1 -->
# wang-prometheus

Use the exact package API, not a guessed standard-library equivalent.

- Package: `wang-prometheus`, manifest version `0.1.0`, entry `src/lib.wang`.
- Source revision: `27e482daa4705d0eaa61a720664349b91b4e49a2` (reviewed source, not a release tag).
- Catalog source evidence: `27e482daa4705d0eaa61a720664349b91b4e49a2` (historical proof may differ from the source revision).
- Declared dependency aliases: none. Preserve a checked lock and the configured shared cache.
- Read `wang.toml`, `src/lib.wang`, and `README.md` before implementing a consumer; exact signatures and limitations live there. Relative imports are case-sensitive.
- For a new consumer, the named-ref descriptor is `prometheus = { git = "https://github.com/neko233-com/wang-prometheus", branch = "main" }` under `[dependencies]`. Verify the resolved commit against the source you reviewed and retain its exact lock. Import with `import prometheus;`. Do not silently update an existing lock.

## Choose the API

`NewRegistry`, `CounterAdd`, `GaugeSet`, `HistogramObserve`, `Render`, `HandleScrape`

- Choose stable family names/help/labels; histogram boundaries must be consistent and ordered. Check mutation bool and render only after accepted updates.

## Boundaries

- No collector deployment or distributed storage; Render/HandleScrape are exposition, not automatic server setup.

## Local validation

- Start with `wang check .`; run only the affected existing test group(s): `tests/Prometheus.test.wang`.
- Example from repo root: `wang test tests/Prometheus.test.wang --strict -j 1` and `wang test tests/Prometheus.test.wang --strict --native -j 1`. These are commands, not new verification receipts. Use only the changed test group during development; use explicit synthetic/local service fixtures and remove only owned scratch processes/files.
- If the checked compiler or dependency rejects older syntax, migrate intentionally with tests; never disable ownership to hide a diagnostic. Do not claim TLS, live service, platform or production acceptance beyond actual evidence.

## Bounded registry stage

Use NewRegistry safe defaults or NewBoundedRegistry positive explicit family/series/logical metadata/output limits, check Ok. Read FamilyCount/SeriesCount/MetadataBytes, never raw Items. Prefer RenderBounded result; Render empty on refusal is not success; HandleScrape fixed503 never partial. Single-owner stable labels, no unbounded cardinality/user IDs. Run WANG_GATE_COMPILER=wang python3 -B integration/CheckOpaqueRegistry.py. No real scrape service or throughput claim.
