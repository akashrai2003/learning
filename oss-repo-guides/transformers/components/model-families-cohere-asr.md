# Cohere Asr model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 9

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/cohere_asr.md`#L20](../../../../OSS/transformers/docs/source/en/model_doc/cohere_asr.md#L20) | Licensed under the Apache License, Version 2.0 (the "License"); **Headings:** `CohereAsr` (L20), `Overview` (L22), `Usage` (L28), `Short-form transcription` (L30), `Punctuation control` (L54), `Long-form transcription` (L63). |
| [`src/transformers/models/cohere_asr/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/cohere_asr/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/cohere_asr/configuration_cohere_asr.py`#L24](../../../../OSS/transformers/src/transformers/models/cohere_asr/configuration_cohere_asr.py#L24) | Example:

```python
>>> from transformers import CohereAsrForConditionalGeneration, CohereAsrConfig

>>> configuration = CohereAsrConfig()
>>> model = CohereAsrForConditionalGeneration(configuration)
>>> configuration = ; key declarations: CohereAsrConfig **Declarations:** `CohereAsrConfig` (L24). |
| [`src/transformers/models/cohere_asr/feature_extraction_cohere_asr.py`#L36](../../../../OSS/transformers/src/transformers/models/cohere_asr/feature_extraction_cohere_asr.py#L36) | Constructs a CohereAsr feature extractor.

This feature extractor inherits from [`~feature_extraction_sequence_utils.SequenceFeatureExtractor`] which contains
most of the main methods. Users should refer to this supercla; key declarations: CohereAsrFeatureExtractor **Declarations:** `CohereAsrFeatureExtractor` (L36). |
| [`src/transformers/models/cohere_asr/modeling_cohere_asr.py`#L47](../../../../OSS/transformers/src/transformers/models/cohere_asr/modeling_cohere_asr.py#L47) | This is the equivalent of torch.repeat_interleave(x, dim=1, repeats=n_rep). The hidden states go from (batch,
num_key_value_heads, seqlen, head_dim) to (batch, num_attention_heads, seqlen, head_dim); key declarations: CohereAsrDecoderMLP, repeat_kv, eager_attention_forward, CohereAsrSelfAttention, CohereAsrCrossAttention, CohereAsrDecoderLayer, CohereAsrPreTrainedModel, CohereAsrDecoder **Declarations:** `CohereAsrDecoderMLP` (L47), `repeat_kv` (L62), `eager_attention_forward` (L74), `CohereAsrSelfAttention` (L100), `CohereAsrCrossAttention` (L168), `CohereAsrDecoderLayer` (L245), `CohereAsrPreTrainedModel` (L299), `CohereAsrDecoder` (L326), `CohereAsrModel` (L430), `shift_tokens_right` (L518), `CohereAsrForConditionalGeneration` (L539). |
| [`src/transformers/models/cohere_asr/modular_cohere_asr.py`#L49](../../../../OSS/transformers/src/transformers/models/cohere_asr/modular_cohere_asr.py#L49) | Modular model source; the repository converter derives one or more standalone modeling/configuration files from this source. Edit and reason from this file, then inspect every generated output the converter updates. **Declarations:** `CohereAsrDecoderMLP` (L49), `CohereAsrSelfAttention` (L54), `CohereAsrCrossAttention` (L122), `CohereAsrDecoderLayer` (L199), `CohereAsrPreTrainedModel` (L252), `CohereAsrDecoder` (L259), `CohereAsrModel` (L352), `CohereAsrForConditionalGeneration` (L431). |
| [`src/transformers/models/cohere_asr/processing_cohere_asr.py`#L36](../../../../OSS/transformers/src/transformers/models/cohere_asr/processing_cohere_asr.py#L36) | Python implementation/support module; key declarations: CohereAsrProcessor **Declarations:** `CohereAsrProcessor` (L36). |
| [`tests/models/cohere_asr/__init__.py`](../../../../OSS/transformers/tests/models/cohere_asr/__init__.py) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/cohere_asr/test_modeling_cohere_asr.py`#L42](../../../../OSS/transformers/tests/models/cohere_asr/test_modeling_cohere_asr.py#L42) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `CohereAsrModelTester` (L42), `CohereAsrModelTest` (L158), `CohereAsrIntegrationTest` (L331). |

## Trace the architecture and its checkpoint contract

1. Begin with the family configuration class. Record `model_type`, defaults, derived fields, accepted config keys, and backward-compatibility behavior; compare with a real checkpoint `config.json` or processor/tokenizer metadata.
2. Follow the public Auto mapping from model type/architecture to class. Then follow the model class constructor, nested layer structure, `forward`, output dataclass, and cache/attention path. The common Auto selection path is in [`configuration_auto.py`](../../../../OSS/transformers/src/transformers/models/auto/configuration_auto.py#L288-L334) and [`auto_factory.py`](../../../../OSS/transformers/src/transformers/models/auto/auto_factory.py#L250-L330).
3. Trace checkpoint loading into parameter names and tensor transforms. Write down tied weights, shape/layout conversions, missing/unexpected keys, dtype/device placement, and whether the family uses a tokenizer, processor, image/audio/video processor, or multiple modalities.
4. Compare one test from this family with the model test harness. Identify its tiny config, fake inputs, expected output shapes, and which shared mixins add coverage. Model docs in this component describe the supported tasks, checkpoint examples and limitations.
5. If `modular_*.py` is assigned here, treat it as a generator source. The repository `AGENTS.md` says generated standalone model files may be rewritten by `make fix-repo`; inspect every generated file changed by the converter. `# Copied from` blocks similarly point to a source of truth.

### Contribution drills

- Draw the input/output tensor shapes for embedding, one transformer block, normalization and task head. State which dimensions are config-derived and which are checkpoint-derived.
- Map one checkpoint key to the destination module parameter, including any transpose/concatenation/sharding conversion. Find the test that protects this mapping.
- Change one config default on paper and list affected Auto mappings, docs, serialization, tests, generation/cache semantics and model variants before editing.
- For a modular model, modify a tiny behavior in the modular source on a scratch branch and predict every generated file that should change; never edit the clone for this learning guide.

**Coverage note:** these 9 paths are assigned to this component at `e5bbd1d6fe33295fa200d34dabfbc20579d249cf`. The ledger confirms repository-path coverage, not that every line of every file has been manually read; generated copies, model fixtures, media, vendored files and translations require the provenance/consumer method described above.
