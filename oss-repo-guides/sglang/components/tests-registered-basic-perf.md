# Registered tests: basic perf

**Scope:** test/registered/basic_perf · **Tracked files:** 11 · **Revision:** 0d311f2508d8

CI-registered behavior with hardware, model, stage and runtime-cost metadata. Read registration constants, fixtures, suite inclusion and source contract together.

## How the files collaborate

Tests define the observable boundary for their named subsystem. Start with registration metadata/fixtures and the assertion, then find the implementation under test; note skips, required accelerator, model assets, marks and cleanup. A passing test only covers the shapes, modes and platform it actually executes.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 11 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [test/registered/basic_perf/test_eagle3_latency.py :L20-L44](../../../../OSS/sglang/test/registered/basic_perf/test_eagle3_latency.py#L20-L44) | .py | doc: The only test in the tree that bounds speculative decoding LATENCY; every defines: TestEagle3Latency |
| [test/registered/basic_perf/test_embeddings_api.py :L23-L47](../../../../OSS/sglang/test/registered/basic_perf/test_embeddings_api.py#L23-L47) | .py | doc: Latency and throughput of the /v1/embeddings endpoint. defines: TestEmbeddingsAPI |
| [test/registered/basic_perf/test_lora_latency.py :L22-L46](../../../../OSS/sglang/test/registered/basic_perf/test_lora_latency.py#L22-L46) | .py | doc: Latency of the LoRA serving path, with and without adapter churn. defines: TestLoRALatency |
| [test/registered/basic_perf/test_moe_throughput.py :L18-L42](../../../../OSS/sglang/test/registered/basic_perf/test_moe_throughput.py#L18-L42) | .py | doc: Throughput of the MoE model on two GPUs, batched and at batch size one. defines: TestMoEThroughput |
| [test/registered/basic_perf/test_pp_throughput.py :L18-L42](../../../../OSS/sglang/test/registered/basic_perf/test_pp_throughput.py#L18-L42) | .py | doc: Throughput of pipeline parallelism on two GPUs, decode and long prefill. defines: TestPPThroughput |
| [test/registered/basic_perf/test_score_api.py :L23-L47](../../../../OSS/sglang/test/registered/basic_perf/test_score_api.py#L23-L47) | .py | doc: Latency and throughput of the /v1/score endpoint. defines: TestScoreAPI |
| [test/registered/basic_perf/test_serving_latency.py :L17-L40](../../../../OSS/sglang/test/registered/basic_perf/test_serving_latency.py#L17-L40) | .py | doc: Latency of the default serving path on one large GPU. defines: TestServingLatency |
| [test/registered/basic_perf/test_serving_throughput.py :L18-L42](../../../../OSS/sglang/test/registered/basic_perf/test_serving_throughput.py#L18-L42) | .py | doc: Offline throughput of the default serving path on one large GPU. defines: TestServingThroughput |
| [test/registered/basic_perf/test_vlm_serving_aiter.py :L12-L25](../../../../OSS/sglang/test/registered/basic_perf/test_vlm_serving_aiter.py#L12-L25) | .py | doc: VLM serving perf on the aiter attention backend. defines: TestVLMServingAiter |
| [test/registered/basic_perf/test_vlm_serving_fa3.py :L12-L26](../../../../OSS/sglang/test/registered/basic_perf/test_vlm_serving_fa3.py#L12-L26) | .py | doc: VLM serving perf on the fa3 attention backend. defines: TestVLMServingFa3 |
| [test/registered/basic_perf/test_vlm_serving_flashinfer.py :L12-L25](../../../../OSS/sglang/test/registered/basic_perf/test_vlm_serving_flashinfer.py#L12-L25) | .py | doc: VLM serving perf on the flashinfer attention backend. defines: TestVLMServingFlashinfer |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
