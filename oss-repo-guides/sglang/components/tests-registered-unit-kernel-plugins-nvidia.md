# Registered tests: unit/kernel plugins/nvidia

**Scope:** test/registered/unit/kernel_plugins/nvidia · **Tracked files:** 7 · **Revision:** 0d311f2508d8

CI-registered behavior with hardware, model, stage and runtime-cost metadata. Read registration constants, fixtures, suite inclusion and source contract together.

## How the files collaborate

Tests define the observable boundary for their named subsystem. Start with registration metadata/fixtures and the assertion, then find the implementation under test; note skips, required accelerator, model assets, marks and cleanup. A passing test only covers the shapes, modes and platform it actually executes.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 7 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [test/registered/unit/kernel_plugins/nvidia/_fakes.py :L28-L52](../../../../OSS/sglang/test/registered/unit/kernel_plugins/nvidia/_fakes.py#L28-L52) | .py | doc: Shared fakes for the megakernel unit tests: one spec, one model, server arguments. defines: FakeBuilt, _build, Lm, batch, server_args, FakeDFlashRuntime |
| [test/registered/unit/kernel_plugins/nvidia/test_eagle_binding.py :L51-L75](../../../../OSS/sglang/test/registered/unit/kernel_plugins/nvidia/test_eagle_binding.py#L51-L75) | .py | doc: CPU contracts of the EAGLE binding and of SGLang's side of the EAGLE entries: a defines: _backend, KvPool, QsaPool, _qsa, _state_pool, _trtllm, _hybrid, _view … |
| [test/registered/unit/kernel_plugins/nvidia/test_megakernel_binding.py :L17-L41](../../../../OSS/sglang/test/registered/unit/kernel_plugins/nvidia/test_megakernel_binding.py#L17-L41) | .py | doc: CPU checks of the megakernel binding: the view is the running forward's attention defines: Pool, backend, TestMegakernelBinding, DsaPool, dsa_backend, TestMegakernelBindingDsa, hybrid_… |
| [test/registered/unit/kernel_plugins/nvidia/test_megakernel_capture_preparation.py :L17-L41](../../../../OSS/sglang/test/registered/unit/kernel_plugins/nvidia/test_megakernel_capture_preparation.py#L17-L41) | .py | doc: CPU contracts for concurrency-bounded preparation, not GPU qualification. defines: TestNativeCapturePreparation |
| [test/registered/unit/kernel_plugins/nvidia/test_megakernel_draft_capture.py :L38-L62](../../../../OSS/sglang/test/registered/unit/kernel_plugins/nvidia/test_megakernel_draft_capture.py#L38-L62) | .py | doc: CPU checks of the capture check of a draft spec, fired by the EAGLE draft graph defines: DraftBuilt, draft_spec, draft_decode_runner, capture_draft_graphs, TestMegakernelDraftCapture, … |
| [test/registered/unit/kernel_plugins/nvidia/test_megakernel_guards.py :L25-L49](../../../../OSS/sglang/test/registered/unit/kernel_plugins/nvidia/test_megakernel_guards.py#L25-L49) | .py | doc: CPU checks of --enable-nvidia-megakernel's startup resolution. defines: TestMegakernelGuards, TestFlagSetsEnv |
| [test/registered/unit/kernel_plugins/nvidia/test_megakernel_runtime.py :L37-L61](../../../../OSS/sglang/test/registered/unit/kernel_plugins/nvidia/test_megakernel_runtime.py#L37-L61) | .py | doc: CPU checks of the megakernel install, dispatch and capture check. defines: OtherBinding, install, TestMegakernelRuntime, _DFlashWorker, TestDFlashBinding |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
