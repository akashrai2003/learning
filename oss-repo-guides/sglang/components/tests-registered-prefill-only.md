# Registered tests: prefill only

**Scope:** test/registered/prefill_only · **Tracked files:** 10 · **Revision:** 0d311f2508d8

CI-registered behavior with hardware, model, stage and runtime-cost metadata. Read registration constants, fixtures, suite inclusion and source contract together.

## How the files collaborate

Tests define the observable boundary for their named subsystem. Start with registration metadata/fixtures and the assertion, then find the implementation under test; note skips, required accelerator, model assets, marks and cleanup. A passing test only covers the shapes, modes and platform it actually executes.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 10 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [test/registered/prefill_only/test_embedding_models.py :L59-L83](../../../../OSS/sglang/test/registered/prefill_only/test_embedding_models.py#L59-L83) | .py | defines: TestEmbeddingModels |
| [test/registered/prefill_only/test_multi_item_scoring.py :L41-L65](../../../../OSS/sglang/test/registered/prefill_only/test_multi_item_scoring.py#L41-L65) | .py | doc: Tests for the Multi-Item Scoring (MIS) optimization. defines: _collect_scores, TestMISServerArgsValidation, TestMultiItemScoringOptimization, TestMultiItemScoringClassification, TestMu… |
| [test/registered/prefill_only/test_multi_item_scoring_metadata.py :L22-L46](../../../../OSS/sglang/test/registered/prefill_only/test_multi_item_scoring_metadata.py#L22-L46) | .py | doc: Tests for FlashInfer multi-item scoring metadata and position updates. defines: _build, _run, TestMISMetadataBuild |
| [test/registered/prefill_only/test_nemotron3_embedding.py :L29-L53](../../../../OSS/sglang/test/registered/prefill_only/test_nemotron3_embedding.py#L29-L53) | .py | doc: End-to-end check of Nemotron-3-Embed support against a Hugging Face reference. defines: TestNemotron3Embedding |
| [test/registered/prefill_only/test_openai_embedding.py :L25-L49](../../../../OSS/sglang/test/registered/prefill_only/test_openai_embedding.py#L25-L49) | .py | defines: TestOpenAIEmbedding, TestMatryoshkaEmbeddingModel |
| [test/registered/prefill_only/test_pooled_hidden_states.py :L57-L81](../../../../OSS/sglang/test/registered/prefill_only/test_pooled_hidden_states.py#L57-L81) | .py | doc: Tests for the return_pooled_hidden_states feature on the scoring API. defines: TestPooledHiddenStatesEngine, TestPooledHiddenStatesMISEngine, TestPooledHiddenStatesCausalLMRejection, T… |
| [test/registered/prefill_only/test_reward_models.py :L54-L78](../../../../OSS/sglang/test/registered/prefill_only/test_reward_models.py#L54-L78) | .py | defines: TestRewardModels |
| [test/registered/prefill_only/test_score_api.py :L41-L65](../../../../OSS/sglang/test/registered/prefill_only/test_score_api.py#L41-L65) | .py | doc: HTTP layer tests for the /v1/score endpoint. defines: TestCausalLMScoringHTTP, TestCausalLMMISScoringHTTP |
| [test/registered/prefill_only/test_score_engine.py :L41-L65](../../../../OSS/sglang/test/registered/prefill_only/test_score_engine.py#L41-L65) | .py | doc: Engine API tests for the /v1/score scoring pipeline. defines: TestCausalLMScoring, TestSeqClsScoring, TestSeqClsMISScoring, TestSeqClsMISAdvancedScoring |
| [test/registered/prefill_only/test_serving_rerank.py :L29-L53](../../../../OSS/sglang/test/registered/prefill_only/test_serving_rerank.py#L29-L53) | .py | defines: _DummyModelConfig, _DummyTokenizer, _DummyTokenizerManager, TestOpenAIServingRerankUnit |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
