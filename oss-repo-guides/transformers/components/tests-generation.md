# Tests / Generation

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 10

## Component responsibility

This test component defines executable behavioral contracts. Read fixtures and shared testers before assertions; connect each test to the production owner, and distinguish fast tiny-config coverage from slow/checkpoint/hardware integration coverage.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`tests/generation/__init__.py`](../../../../OSS/transformers/tests/generation/__init__.py) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/generation/test_candidate_generator.py`#L24](../../../../OSS/transformers/tests/generation/test_candidate_generator.py#L24) | Test/support module; exercises TestAssistantToTargetTranslator, TestAssistantVocabTranslatorCache, TestUniversalSpeculativeDecoding **Declarations:** `TestAssistantToTargetTranslator` (L24), `MockTokenizer` (L103), `TestAssistantVocabTranslatorCache` (L120), `TestUniversalSpeculativeDecoding` (L235). |
| [`tests/generation/test_configuration_utils.py`#L76](../../../../OSS/transformers/tests/generation/test_configuration_utils.py#L76) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `GenerationConfigTest` (L76), `GenerationConfigSerializationTest` (L445), `ConfigPushToHubTester` (L849). |
| [`tests/generation/test_continuous_batching.py`#L107](../../../../OSS/transformers/tests/generation/test_continuous_batching.py#L107) | Test/support module; exercises TestMemoryHandlerPrediction **Declarations:** `flush_memory` (L107), `get_tokenizer_and_model` (L137), `with_flush_memory` (L162), `flexible_flash_skip` (L189), `get_generation_inputs` (L200), `regular_generate` (L221), `_setup_cache_pool` (L260), `_make_allocator` (L272), `ContinuousBatchingNoAcceleratorTest` (L297), `ContinuousBatchingPauseTest` (L1035), `ContinuousBatchingWithAcceleratorTest` (L1264), `ContinuousBatchingMemoryTests` (L2462) … 5 more top-level declarations. |
| [`tests/generation/test_flash_attention_parity.py`#L28](../../../../OSS/transformers/tests/generation/test_flash_attention_parity.py#L28) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `FlashAttentionParityTest` (L28). |
| [`tests/generation/test_logits_process.py`#L70](../../../../OSS/transformers/tests/generation/test_logits_process.py#L70) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `LogitsProcessorTest` (L70). |
| [`tests/generation/test_stopping_criteria.py`#L41](../../../../OSS/transformers/tests/generation/test_stopping_criteria.py#L41) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `StoppingCriteriaTestCase` (L41). |
| [`tests/generation/test_streamers.py`#L54](../../../../OSS/transformers/tests/generation/test_streamers.py#L54) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `StreamerTester` (L54), `AsyncStreamerTester` (L199). |
| [`tests/generation/test_utils.py`#L128](../../../../OSS/transformers/tests/generation/test_utils.py#L128) | Test/support module; exercises TestAssistedCandidateGeneratorDifferentTokenizers, TestAssistedCandidateGeneratorUpdateStrategy **Declarations:** `is_moe_model` (L128), `GenerationTesterMixin` (L132), `UtilsFunctionsTest` (L3145), `ids_tensor` (L3456), `floats_tensor` (L3473), `GenerationIntegrationTests` (L3491), `TokenHealingTestCase` (L5953), `TestAssistedCandidateGeneratorDifferentTokenizers` (L6004), `TestAssistedCandidateGeneratorUpdateStrategy` (L6042), `_get_generate_outputs_mismatch_message` (L6149), `has_similar_generate_outputs` (L6185), `assert_similar_generate_outputs` (L6195) … 2 more top-level declarations. |
| [`tests/generation/test_watermarking.py`#L33](../../../../OSS/transformers/tests/generation/test_watermarking.py#L33) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `WatermarkDetectorTest` (L33). |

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

**Coverage note:** these 10 paths are assigned to this component at `e5bbd1d6fe33295fa200d34dabfbc20579d249cf`. The ledger confirms repository-path coverage, not that every line of every file has been manually read; generated copies, model fixtures, media, vendored files and translations require the provenance/consumer method described above.
