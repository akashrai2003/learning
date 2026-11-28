# SRT connector

**Scope:** python/sglang/srt/connector · **Tracked files:** 10 · **Revision:** 0d311f2508d8

SRT subsystem; follow public entry points into state owners, shared contracts and registered tests.

## How the files collaborate

Use the path and declaration cues below to locate this group’s entrypoint, contract, implementation, configuration/build inputs and nearest tests. Read these linked files in that order, then use repository-wide search to find call sites and consumers; preserve the state and error boundary described above.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 10 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [python/sglang/srt/connector/__init__.py :L19-L43](../../../../OSS/sglang/python/sglang/srt/connector/__init__.py#L19-L43) | .py | defines: ConnectorType, _is_azure_blob_url, create_remote_connector, get_connector_type |
| [python/sglang/srt/connector/azure.py :L13-L37](../../../../OSS/sglang/python/sglang/srt/connector/azure.py#L13-L37) | .py | defines: _normalize_url, list_files, AzureBlobConnector |
| [python/sglang/srt/connector/base_connector.py :L13-L37](../../../../OSS/sglang/python/sglang/srt/connector/base_connector.py#L13-L37) | .py | defines: BaseConnector, BaseKVConnector, BaseFileConnector |
| [python/sglang/srt/connector/redis.py :L16-L40](../../../../OSS/sglang/python/sglang/srt/connector/redis.py#L16-L40) | .py | defines: RedisConnector |
| [python/sglang/srt/connector/remote_instance.py :L17-L41](../../../../OSS/sglang/python/sglang/srt/connector/remote_instance.py#L17-L41) | .py | defines: RemoteInstanceConnector |
| [python/sglang/srt/connector/s3.py :L13-L37](../../../../OSS/sglang/python/sglang/srt/connector/s3.py#L13-L37) | .py | defines: list_files, S3Connector |
| [python/sglang/srt/connector/serde/__init__.py :L12-L31](../../../../OSS/sglang/python/sglang/srt/connector/serde/__init__.py#L12-L31) | .py | defines: create_serde |
| [python/sglang/srt/connector/serde/safe_serde.py :L11-L28](../../../../OSS/sglang/python/sglang/srt/connector/serde/safe_serde.py#L11-L28) | .py | defines: SafeSerializer, SafeDeserializer |
| [python/sglang/srt/connector/serde/serde.py :L9-L33](../../../../OSS/sglang/python/sglang/srt/connector/serde/serde.py#L9-L33) | .py | defines: Serializer, Deserializer |
| [python/sglang/srt/connector/utils.py :L12-L36](../../../../OSS/sglang/python/sglang/srt/connector/utils.py#L12-L36) | .py | defines: filter_allow, filter_ignore, parse_model_name, pull_files_from_db |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
