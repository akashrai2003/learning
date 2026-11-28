# Lasr model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 10

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/lasr.md`#L22](../../../../OSS/transformers/docs/source/en/model_doc/lasr.md#L22) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `LASR` (L22), `Overview` (L24), `Usage` (L28), `Basic usage` (L30), `Training` (L69), `Load processor and model` (L79). |
| [`src/transformers/models/lasr/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/lasr/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/lasr/configuration_lasr.py`#L29](../../../../OSS/transformers/src/transformers/models/lasr/configuration_lasr.py#L29) | convolution_bias (`bool`, *optional*, defaults to `False`):
    Whether to use bias in convolutions of the conformer's convolution module.
conv_kernel_size (`int`, *optional*, defaults to 32):
    The kernel size of the ; key declarations: LasrEncoderConfig, LasrCTCConfig **Declarations:** `LasrEncoderConfig` (L29), `LasrCTCConfig` (L102). |
| [`src/transformers/models/lasr/feature_extraction_lasr.py`#L32](../../../../OSS/transformers/src/transformers/models/lasr/feature_extraction_lasr.py#L32) | NumPy-port of the JAX mel weight matrix logic.; key declarations: linear_to_mel_weight_matrix, LasrFeatureExtractor **Declarations:** `linear_to_mel_weight_matrix` (L32), `LasrFeatureExtractor` (L70). |
| [`src/transformers/models/lasr/modeling_lasr.py`#L44](../../../../OSS/transformers/src/transformers/models/lasr/modeling_lasr.py#L44) | Rotates half the hidden dims of the input.; key declarations: LasrEncoderSubsampling, LasrEncoderRotaryEmbedding, rotate_half, apply_rotary_pos_emb, repeat_kv, eager_attention_forward, LasrEncoderAttention, LasrEncoderConvolutionModule **Declarations:** `LasrEncoderSubsampling` (L44), `LasrEncoderRotaryEmbedding` (L72), `rotate_half` (L118), `apply_rotary_pos_emb` (L126), `repeat_kv` (L151), `eager_attention_forward` (L163), `LasrEncoderAttention` (L189), `LasrEncoderConvolutionModule` (L253), `LasrEncoderFeedForward` (L325), `LasrEncoderBlock` (L340), `LasrPreTrainedModel` (L396), `LasrEncoderModelOutput` (L448) … 4 more top-level declarations. |
| [`src/transformers/models/lasr/modular_lasr.py`#L49](../../../../OSS/transformers/src/transformers/models/lasr/modular_lasr.py#L49) | Modular model source; the repository converter derives one or more standalone modeling/configuration files from this source. Edit and reason from this file, then inspect every generated output the converter updates. **Declarations:** `LasrTokenizer` (L49), `LasrProcessor` (L153), `LasrEncoderConfig` (L213), `LasrCTCConfig` (L273), `LasrEncoderSubsampling` (L305), `LasrEncoderRotaryEmbedding` (L333), `LasrEncoderAttention` (L336), `LasrEncoderConvolutionModule` (L378), `LasrEncoderBlock` (L385), `LasrPreTrainedModel` (L434), `LasrEncoderModelOutput` (L453), `LasrEncoder` (L462) … 1 more top-level declarations. |
| [`src/transformers/models/lasr/processing_lasr.py`#L33](../../../../OSS/transformers/src/transformers/models/lasr/processing_lasr.py#L33) | Python implementation/support module; key declarations: LasrProcessor **Declarations:** `LasrProcessor` (L33). |
| [`src/transformers/models/lasr/tokenization_lasr.py`#L33](../../../../OSS/transformers/src/transformers/models/lasr/tokenization_lasr.py#L33) | Construct a LASR tokenizer (backed by HuggingFace's *tokenizers* library). Based on
[Unigram](https://huggingface.co/docs/tokenizers/python/latest/components.html?highlight=unigram#models).

This tokenizer inherits from ; key declarations: LasrTokenizer **Declarations:** `LasrTokenizer` (L33). |
| [`tests/models/lasr/__init__.py`](../../../../OSS/transformers/tests/models/lasr/__init__.py) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/lasr/test_modeling_lasr.py`#L47](../../../../OSS/transformers/tests/models/lasr/test_modeling_lasr.py#L47) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `LasrEncoderModelTester` (L47), `LasrEncoderModelTest` (L174), `LasrForCTCModelTester` (L196), `LasrForCTCModelTest` (L249), `LasrForCTCIntegrationTest` (L311). |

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
