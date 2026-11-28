# Registered tests: unit/dllm

**Scope:** test/registered/unit/dllm · **Tracked files:** 4 · **Revision:** 0d311f2508d8

CI-registered behavior with hardware, model, stage and runtime-cost metadata. Read registration constants, fixtures, suite inclusion and source contract together.

## How the files collaborate

Tests define the observable boundary for their named subsystem. Start with registration metadata/fixtures and the assertion, then find the implementation under test; note skips, required accelerator, model assets, marks and cleanup. A passing test only covers the shapes, modes and platform it actually executes.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 4 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [test/registered/unit/dllm/test_gemma4_cuda_graph.py :L24-L48](../../../../OSS/sglang/test/registered/unit/dllm/test_gemma4_cuda_graph.py#L24-L48) | .py | doc: Regression coverage for DiffusionGemma graph metadata and vocabulary shards. defines: _ReadStream, TestGemma4GraphMetadata, TestGemma4GraphInputEmbeddings, TestGemma4VocabularyShards |
| [test/registered/unit/dllm/test_gemma4_diffusion.py :L30-L54](../../../../OSS/sglang/test/registered/unit/dllm/test_gemma4_diffusion.py#L30-L54) | .py | defines: _FakeTritonBackend, _LanguageModelStub, _LogitsProcessorStub, _diffusion_model_stub, _dispatch_batch, TestGemma4DiffusionImageMasks, _image_item, _fa_batch … |
| [test/registered/unit/dllm/test_gemma4_renoise.py :L23-L47](../../../../OSS/sglang/test/registered/unit/dllm/test_gemma4_renoise.py#L23-L47) | .py | defines: _config, _batch, _ScaledEmbedding, _FakeRunner, TestGemma4Renoise |
| [test/registered/unit/dllm/test_gemma4_uniform_lifecycle.py :L28-L52](../../../../OSS/sglang/test/registered/unit/dllm/test_gemma4_uniform_lifecycle.py#L28-L52) | .py | doc: Lifecycle tests for dLLMs with an explicit context-encoding phase. defines: _Req, _Batch, _Scheduler, _result, TestGemma4ContextLifecycle, TestGemma4RequestValidation |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
