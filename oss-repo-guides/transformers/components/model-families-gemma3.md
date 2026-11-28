# Gemma3 model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 13

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/gemma3.md`#L25](../../../../OSS/transformers/docs/source/en/model_doc/gemma3.md#L25) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `Gemma 3` (L25), `pip install torchao` (L109), `Notes` (L164), `Gemma3ImageProcessor` (L226), `Gemma3ImageProcessorPil` (L231), `Gemma3Processor` (L236). |
| [`src/transformers/models/gemma3/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/gemma3/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/gemma3/configuration_gemma3.py`#L32](../../../../OSS/transformers/src/transformers/models/gemma3/configuration_gemma3.py#L32) | query_pre_attn_scalar (`float`, *optional*, defaults to 256):
    scaling factor used on the attention scores
final_logit_softcapping (`float`, *optional*):
    Scaling factor when applying tanh softcapping on the logits; key declarations: Gemma3TextConfig, Gemma3Config **Declarations:** `Gemma3TextConfig` (L32), `Gemma3Config` (L164). |
| [`src/transformers/models/gemma3/convert_gemma3_weights.py`#L326](../../../../OSS/transformers/src/transformers/models/gemma3/convert_gemma3_weights.py#L326) | Utility to convert Gemma models from Orbax to HF Transformers checkpoint.

python src/transformers/models/gemma3/convert_gemma3_weights.py \
    --variant='gemma3_4b' \
    --tokenizer_path="$HOME/gemma3/tokenizer/gemma3; key declarations: get_chat_template, convert_siglip_weight, convert_transformer_weights, convert, main **Declarations:** `get_chat_template` (L326), `convert_siglip_weight` (L337), `convert_transformer_weights` (L424), `convert` (L540), `main` (L594). |
| [`src/transformers/models/gemma3/image_processing_gemma3.py`#L39](../../../../OSS/transformers/src/transformers/models/gemma3/image_processing_gemma3.py#L39) | Image processor class for Gemma3.; key declarations: Gemma3ImageProcessorKwargs, Gemma3ImageProcessor **Declarations:** `Gemma3ImageProcessorKwargs` (L39), `Gemma3ImageProcessor` (L58). |
| [`src/transformers/models/gemma3/image_processing_pil_gemma3.py`#L39](../../../../OSS/transformers/src/transformers/models/gemma3/image_processing_pil_gemma3.py#L39) | Image processor class for Gemma3.; key declarations: Gemma3ImageProcessorKwargs, Gemma3ImageProcessorPil **Declarations:** `Gemma3ImageProcessorKwargs` (L39), `Gemma3ImageProcessorPil` (L58). |
| [`src/transformers/models/gemma3/modeling_gemma3.py`#L67](../../../../OSS/transformers/src/transformers/models/gemma3/modeling_gemma3.py#L67) | This module overrides nn.Embeddings' forward by multiplying with embeddings scale.; key declarations: Gemma3ModelOutputWithPast, Gemma3CausalLMOutputWithPast, Gemma3TextScaledWordEmbedding, Gemma3MLP, Gemma3RMSNorm, Gemma3RotaryEmbedding, rotate_half, apply_rotary_pos_emb **Declarations:** `Gemma3ModelOutputWithPast` (L67), `Gemma3CausalLMOutputWithPast` (L79), `Gemma3TextScaledWordEmbedding` (L89), `Gemma3MLP` (L103), `Gemma3RMSNorm` (L119), `Gemma3RotaryEmbedding` (L139), `rotate_half` (L200), `apply_rotary_pos_emb` (L208), `repeat_kv` (L233), `eager_attention_forward` (L245), `Gemma3Attention` (L280), `Gemma3DecoderLayer` (L359) … 11 more top-level declarations. |
| [`src/transformers/models/gemma3/modular_gemma3.py`#L70](../../../../OSS/transformers/src/transformers/models/gemma3/modular_gemma3.py#L70) | Modular model source; the repository converter derives one or more standalone modeling/configuration files from this source. Edit and reason from this file, then inspect every generated output the converter updates. **Declarations:** `Gemma3TextConfig` (L70), `Gemma3Config` (L171), `Gemma3ModelOutputWithPast` (L222), `Gemma3CausalLMOutputWithPast` (L226), `Gemma3TextScaledWordEmbedding` (L230), `Gemma3MLP` (L244), `Gemma3RMSNorm` (L249), `Gemma3RotaryEmbedding` (L253), `Gemma3Attention` (L314), `Gemma3DecoderLayer` (L370), `Gemma3PreTrainedModel` (L420), `_bidirectional_window_overlay` (L444) … 9 more top-level declarations. |
| [`src/transformers/models/gemma3/processing_gemma3.py`#L25](../../../../OSS/transformers/src/transformers/models/gemma3/processing_gemma3.py#L25) | Python implementation/support module; key declarations: Gemma3Processor **Declarations:** `Gemma3Processor` (L25). |
| [`tests/models/gemma3/__init__.py`](../../../../OSS/transformers/tests/models/gemma3/__init__.py) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/gemma3/test_image_processing_gemma3.py`#L32](../../../../OSS/transformers/tests/models/gemma3/test_image_processing_gemma3.py#L32) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `Gemma3ImageProcessingTester` (L32), `Gemma3ImageProcessingTest` (L46). |
| [`tests/models/gemma3/test_modeling_gemma3.py`#L64](../../../../OSS/transformers/tests/models/gemma3/test_modeling_gemma3.py#L64) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `Gemma3TextModelTester` (L64), `Gemma3TextModelTest` (L81), `Gemma3Vision2TextModelTester` (L166), `Gemma3Vision2TextModelTest` (L198), `Gemma3IntegrationTest` (L437). |
| [`tests/models/gemma3/test_processing_gemma3.py`#L29](../../../../OSS/transformers/tests/models/gemma3/test_processing_gemma3.py#L29) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `Gemma3ProcessorTest` (L29). |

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

**Coverage note:** these 13 paths are assigned to this component at `e5bbd1d6fe33295fa200d34dabfbc20579d249cf`. The ledger confirms repository-path coverage, not that every line of every file has been manually read; generated copies, model fixtures, media, vendored files and translations require the provenance/consumer method described above.
