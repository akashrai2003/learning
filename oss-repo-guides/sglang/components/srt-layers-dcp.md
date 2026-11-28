# SRT layers: dcp

**Scope:** python/sglang/srt/layers/dcp · **Tracked files:** 5 · **Revision:** 0d311f2508d8

Shared neural-network layers are called by model implementations and delegate platform-sensitive work to backend/kernel APIs.

## How the files collaborate

Use the path and declaration cues below to locate this group’s entrypoint, contract, implementation, configuration/build inputs and nearest tests. Read these linked files in that order, then use repository-wide search to find call sites and consumers; preserve the state and error boundary described above.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 5 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [python/sglang/srt/layers/dcp/__init__.py :L1-L25](../../../../OSS/sglang/python/sglang/srt/layers/dcp/__init__.py#L1-L25) | .py | doc: Decode Context Parallel (DCP) — consolidated home for the primitives that |
| [python/sglang/srt/layers/dcp/comm.py :L51-L75](../../../../OSS/sglang/python/sglang/srt/layers/dcp/comm.py#L51-L75) | .py | doc: Group accessors, LSE-merge and all-gather collectives for decode CP (DCP). defines: _ag_lse, cp_lse_ag_out_rs_mha, cp_lse_ag_out_rs_mla, cp_lse_ag_out_rs_mla_npu, _all_gather_dcp_kv_ca… |
| [python/sglang/srt/layers/dcp/layout.py :L29-L53](../../../../OSS/sglang/python/sglang/srt/layers/dcp/layout.py#L29-L53) | .py | doc: Decode context parallel (DCP) layout: per-rank lengths, the owner-rule defines: set_dsa_shards_index_k, dsa_shards_index_k, is_mla_dcp_lse_base_on_e, dsa_index_k_page_tokens, get_dcp_l… |
| [python/sglang/srt/layers/dcp/metadata.py :L31-L37](../../../../OSS/sglang/python/sglang/srt/layers/dcp/metadata.py#L31-L37) | .py | doc: Per-forward metadata for decode context parallel (DCP). defines: DecodeContextParallelMetadata |
| [python/sglang/srt/layers/dcp/planner.py :L37-L61](../../../../OSS/sglang/python/sglang/srt/layers/dcp/planner.py#L37-L61) | .py | doc: Decode-CP metadata builders (PR #14194). P2 will wrap these as methods on defines: prepare_decode_context_parallel_metadata, plan_dcp_decode_metadata |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
