# Glmasr model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 10

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/glmasr.md`#L20](../../../../OSS/transformers/docs/source/en/model_doc/glmasr.md#L20) | Licensed under the Apache License, Version 2.0 (the "License"); **Headings:** `GlmAsr` (L20), `Overview` (L22), `Usage` (L45), `Basic usage` (L47), `pytest-decorator: transformers.testing_utils.slow, transformers.testing_utils.require_torch` (L53), `Advanced usage` (L73). |
| [`src/transformers/models/glmasr/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/glmasr/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/glmasr/configuration_glmasr.py`#L25](../../../../OSS/transformers/src/transformers/models/glmasr/configuration_glmasr.py#L25) | Example:

```python
>>> from transformers import GlmAsrEncoderConfig, GlmAsrEncoder

>>> # Initializing a GlmAsrEncoderConfig
>>> configuration = GlmAsrEncoderConfig()

>>> # Initializing a GlmAsrEncoder (with random wei; key declarations: GlmAsrEncoderConfig, GlmAsrConfig **Declarations:** `GlmAsrEncoderConfig` (L25), `GlmAsrConfig` (L66). |
| [`src/transformers/models/glmasr/convert_glmasr_weights_to_hf.py`#L68](../../../../OSS/transformers/src/transformers/models/glmasr/convert_glmasr_weights_to_hf.py#L68) | Python implementation/support module; key declarations: permute_rope, convert_key, main **Declarations:** `permute_rope` (L68), `convert_key` (L105), `main` (L111). |
| [`src/transformers/models/glmasr/modeling_glmasr.py`#L50](../../../../OSS/transformers/src/transformers/models/glmasr/modeling_glmasr.py#L50) | Rotates half the hidden dims of the input.; key declarations: GlmAsrRotaryEmbedding, rotate_half, repeat_kv, eager_attention_forward, apply_rotary_pos_emb, GlmAsrAttention, GlmAsrMLP, GlmAsrEncoderLayer **Declarations:** `GlmAsrRotaryEmbedding` (L50), `rotate_half` (L98), `repeat_kv` (L105), `eager_attention_forward` (L117), `apply_rotary_pos_emb` (L142), `GlmAsrAttention` (L160), `GlmAsrMLP` (L214), `GlmAsrEncoderLayer` (L228), `GlmAsrPreTrainedModel` (L264), `GlmAsrEncoder` (L276), `GlmAsrMultiModalProjector` (L319), `GlmAsrModelOutputWithPast` (L339) … 3 more top-level declarations. |
| [`src/transformers/models/glmasr/modular_glmasr.py`#L54](../../../../OSS/transformers/src/transformers/models/glmasr/modular_glmasr.py#L54) | Modular model source; the repository converter derives one or more standalone modeling/configuration files from this source. Edit and reason from this file, then inspect every generated output the converter updates. **Declarations:** `GlmAsrProcessor` (L54), `GlmAsrRotaryEmbedding` (L171), `apply_rotary_pos_emb` (L174), `GlmAsrAttention` (L193), `GlmAsrMLP` (L240), `GlmAsrEncoderLayer` (L254), `GlmAsrPreTrainedModel` (L289), `GlmAsrEncoder` (L293), `GlmAsrMultiModalProjector` (L336), `GlmAsrModel` (L348), `GlmAsrForConditionalGeneration` (L383). |
| [`src/transformers/models/glmasr/processing_glmasr.py`#L42](../../../../OSS/transformers/src/transformers/models/glmasr/processing_glmasr.py#L42) | Python implementation/support module; key declarations: GlmAsrProcessor **Declarations:** `GlmAsrProcessor` (L42). |
| [`tests/models/glmasr/__init__.py`](../../../../OSS/transformers/tests/models/glmasr/__init__.py) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/glmasr/test_modeling_glmasr.py`#L40](../../../../OSS/transformers/tests/models/glmasr/test_modeling_glmasr.py#L40) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `GlmAsrModelTester` (L40), `GlmAsrForConditionalGenerationModelTest` (L70), `GlmAsrForConditionalGenerationIntegrationTest` (L86). |
| [`tests/models/glmasr/test_processing_glmasr.py`#L31](../../../../OSS/transformers/tests/models/glmasr/test_processing_glmasr.py#L31) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `GlmAsrProcessorTest` (L31). |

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

**Coverage note:** these 10 paths are assigned to this component at `e5bbd1d6fe33295fa200d34dabfbc20579d249cf`. The ledger confirms repository-path coverage, not that every line of every file has been manually read; generated copies, model fixtures, media, vendored files and translations require the provenance/consumer method described above.
