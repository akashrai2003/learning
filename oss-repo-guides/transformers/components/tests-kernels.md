# Tests / Kernels

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 5

## Component responsibility

This test component defines executable behavioral contracts. Read fixtures and shared testers before assertions; connect each test to the production owner, and distinguish fast tiny-config coverage from slow/checkpoint/hardware integration coverage.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`tests/kernels/test_deepgemm.py`#L64](../../../../OSS/transformers/tests/kernels/test_deepgemm.py#L64) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `_add_one` (L64), `_FakeDeepGemmKernel` (L71), `_DeepGemmKernelMissingSymbol` (L88), `DeepGemmLoaderTest` (L93), `_make_bundle` (L258), `DeepGemmForwardTest` (L354). |
| [`tests/kernels/test_finegrained_fp8.py`#L47](../../../../OSS/transformers/tests/kernels/test_finegrained_fp8.py#L47) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `_add_one` (L47), `_FakeFinegrainedKernel` (L54), `_FinegrainedKernelMissingSymbol` (L60), `FinegrainedFp8LoaderTest` (L65), `FinegrainedFp8ForwardTest` (L124). |
| [`tests/kernels/test_kernels.py`#L66](../../../../OSS/transformers/tests/kernels/test_kernels.py#L66) | Test/support module; exercises TestHubKernels, TestKernelsEnv, TestKernelUtilities, TestAttentionKernelRegistration, TestUseKernelsLifecycle, TestKernelMappingDeviceFiltering **Declarations:** `TestHubKernels` (L66), `TestKernelsEnv` (L448), `TestKernelUtilities` (L477), `TestAttentionKernelRegistration` (L789), `TestUseKernelsLifecycle` (L945), `TestKernelMappingDeviceFiltering` (L984). |
| [`tests/kernels/test_sonicmoe.py`#L42](../../../../OSS/transformers/tests/kernels/test_sonicmoe.py#L42) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `_FakeActivationType` (L42), `_FakeSonicMoeEnums` (L48), `_FakeSonicMoeKernel` (L52), `_SonicMoeKernelMissingSymbol` (L60), `SonicMoeLoaderTest` (L65), `SonicMoeForwardTest` (L205). |
| [`tests/kernels/test_utils.py`#L34](../../../../OSS/transformers/tests/kernels/test_utils.py#L34) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `_build_experts` (L34), `make_experts` (L87), `make_fp8_experts` (L120). |

## Read this component as a system

1. Start from the file that defines the public entry point or main responsibility. Follow imports and callers into the neighboring package instead of reading the list alphabetically.
2. Record the input contract, key state, return/output contract, failure path and external dependencies. For tests, state what regression the assertions would catch.
3. Identify the closest production caller, documentation promise, or CI/test selector. Search adjacent package paths when a file is only a registration, generated artifact, fixture or script.
4. For documentation/assets/configuration, identify the page builder/runtime/test that consumes each file. For generated/vendor/lockfile/binary content, follow its source/provenance rather than treating it as handwritten implementation.

## Questions for the study notebook

- Which layer owns this component’s rule, and which layer consumes its output?
- Which user-visible behavior or test changes if a declaration, config value, or generated file changes?
- What are the important type, shape, serialization, optional-dependency, error and compatibility boundaries?
- Which other component must be read before a safe contribution can be proposed?

**Coverage note:** these 5 paths are assigned to this component at `e5bbd1d6fe33295fa200d34dabfbc20579d249cf`. The ledger confirms repository-path coverage, not that every line of every file has been manually read; generated copies, model fixtures, media, vendored files and translations require the provenance/consumer method described above.
