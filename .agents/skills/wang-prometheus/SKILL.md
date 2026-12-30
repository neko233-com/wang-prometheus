---
name: wang-prometheus
description: "Maintain bounded indexed single-owner metric families/series and exact Prometheus exposition."
---

<!-- wang-library-agent-skill:v1 -->
# wang-prometheus

Use the exact package API, not a guessed standard-library equivalent.

- Package: `wang-prometheus`, manifest version `0.1.0`, entry `src/Lib.wang`.
- Source revision: `5d738fce5e5b1c813ad726976bded2d725ceac54` (reviewed source, not a release tag).
- Catalog source evidence: `d1c8231de3a7b60f9d5f6751db11f16bc7211369` (historical proof may differ from the source revision).
- Declared dependency aliases: none. Preserve a checked lock and the configured shared cache.
- Read `wang.toml`, `src/Lib.wang`, and `README.md` before implementing a consumer; exact signatures and limitations live there. Relative imports are case-sensitive.
- For a new consumer, the named-ref descriptor is `Prometheus = { git = "https://github.com/neko233-com/wang-prometheus", branch = "main" }` under `[dependencies]`. Verify the resolved commit against the source you reviewed and retain its exact lock. Import with `import Prometheus;`. Do not silently update an existing lock.

## Choose the API

`NewRegistry`, `NewBoundedRegistry`, `CounterAdd`, `CounterInc`, `GaugeSet`, `HistogramObserve`, `FamilyCount`, `SeriesCount`, `MetadataBytes`, `RenderBounded`, `Render`, `HandleScrape`

- Choose stable family names/help/labels, consistent finite histogram boundaries; check mutation bool. NewRegistry defaults256 families/4096 series/4MiB logical metadata/8MiB output. NewBoundedRegistry explicit positive capped config; check Ok. Never use unbounded user IDs as labels.
- Use opaque Registry operations; no internal Items/direct class construction; existing series update at cap. FamilyCount/SeriesCount/MetadataBytes are logical admission state, not heap/RSS.
- Prefer RenderBounded result; Render empty on refusal is not success. HandleScrape returns503 no partial output. WANG_GATE_COMPILER=wang python3 -B integration/CheckOpaqueRegistry.py verifies normal checked external boundary.

## Boundaries

- No real Prometheus service, remote write/TLS/distributed storage or thread/performance/platform guarantee; one owner before/through scrape. Pure response helper only validates bounded request line, not full HTTP. Interface is not reflection/unsafe sandbox.

## Local validation

- Start with `wang check .`; run only the affected existing test group(s): `tests/Prometheus.test.wang`.
- Example from repo root: `wang test tests/Prometheus.test.wang --strict -j 1` and `wang test tests/Prometheus.test.wang --strict --native -j 1`. These are commands, not new verification receipts. Use only the changed test group during development; use explicit synthetic/local service fixtures and remove only owned scratch processes/files.
- If the checked compiler or dependency rejects older syntax, migrate intentionally with tests; never disable ownership to hide a diagnostic. Do not claim TLS, live service, platform or production acceptance beyond actual evidence.

- Current exact canonical source strict19f CWANG=0 ownership clean and VM 15/15 actual synthetic on Mac. Historical prior platform receipts remain separate.
