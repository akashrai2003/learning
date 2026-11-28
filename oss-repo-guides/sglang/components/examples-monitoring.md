# examples: monitoring

**Scope:** examples/monitoring · **Tracked files:** 8 · **Revision:** 0d311f2508d8

Runnable examples show API and integration patterns; compare each with server/API tests and lifecycle/error handling.

## How the files collaborate

Read as an executable integration contract: setup/configuration, client call, streamed/non-streamed output, failure behavior and teardown. Compare with the API handler and tests so examples do not teach stale flags or omit resource cleanup.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 8 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [examples/monitoring/README.md :L1-L25](../../../../OSS/sglang/examples/monitoring/README.md#L1-L25) | .md | Headings: SGLang Monitoring Setup; Prerequisites; Usage; Troubleshooting; Port Conflicts |
| [examples/monitoring/docker-compose.yaml :L1-L25](../../../../OSS/sglang/examples/monitoring/docker-compose.yaml#L1-L25) | .yaml | Config sections/keys: version, services |
| [examples/monitoring/grafana/dashboards/config/dashboard.yaml :L1-L11](../../../../OSS/sglang/examples/monitoring/grafana/dashboards/config/dashboard.yaml#L1-L11) | .yaml | Config sections/keys: apiVersion, providers |
| [examples/monitoring/grafana/dashboards/json/sglang-dashboard.json :L1-L25](../../../../OSS/sglang/examples/monitoring/grafana/dashboards/json/sglang-dashboard.json#L1-L25) | .json | JSON keys: annotations, editable, fiscalYearStartMonth, graphTooltip, id, links, panels, preload, refresh, schemaVersion, tags, templating |
| [examples/monitoring/grafana/datasources/datasource.yaml :L1-L8](../../../../OSS/sglang/examples/monitoring/grafana/datasources/datasource.yaml#L1-L8) | .yaml | Config sections/keys: apiVersion, datasources |
| [examples/monitoring/opentelemetry.yaml :L1-L25](../../../../OSS/sglang/examples/monitoring/opentelemetry.yaml#L1-L25) | .yaml | Config sections/keys: receivers, processors, exporters, extensions, service |
| [examples/monitoring/prometheus.yaml :L1-L10](../../../../OSS/sglang/examples/monitoring/prometheus.yaml#L1-L10) | .yaml | Config sections/keys: global, scrape_configs |
| [examples/monitoring/tracing_compose.yaml :L1-L22](../../../../OSS/sglang/examples/monitoring/tracing_compose.yaml#L1-L22) | .yaml | Config sections/keys: services |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
