# Seamless M4T V2 model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 7

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/seamless_m4t_v2.md`#L20](../../../../OSS/transformers/docs/source/en/model_doc/seamless_m4t_v2.md#L20) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `SeamlessM4T-v2` (L20), `Overview` (L23), `Usage` (L43), `let's load an audio sample from an Arabic speech corpus` (L62), `now, process it` (L69), `now, process some English text as well` (L72). |
| [`src/transformers/models/seamless_m4t_v2/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/seamless_m4t_v2/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/seamless_m4t_v2/configuration_seamless_m4t_v2.py`#L24](../../../../OSS/transformers/src/transformers/models/seamless_m4t_v2/configuration_seamless_m4t_v2.py#L24) | SeamlessM4Tv2 model configuration; key declarations: SeamlessM4Tv2Config **Declarations:** `SeamlessM4Tv2Config` (L24). |
| [`src/transformers/models/seamless_m4t_v2/convert_fairseq2_to_hf.py`#L47](../../../../OSS/transformers/src/transformers/models/seamless_m4t_v2/convert_fairseq2_to_hf.py#L47) | Converting Meta SeamlessM4Tv2 checkpoints from seamless_communication to HF.; key declarations: assert_param_count, param_count, _grab_best_device, _load_hf_config, _convert_model, load_model **Declarations:** `assert_param_count` (L47), `param_count` (L53), `_grab_best_device` (L57), `_load_hf_config` (L152), `_convert_model` (L156), `load_model` (L218). |
| [`src/transformers/models/seamless_m4t_v2/modeling_seamless_m4t_v2.py`#L53](../../../../OSS/transformers/src/transformers/models/seamless_m4t_v2/modeling_seamless_m4t_v2.py#L53) | Generated/copy-linked implementation from `transformers.models.seamless_m4t.modeling_seamless_m4t.eager_attention_forward`; the repository checker resynchronizes copied blocks, so make the change in the source or deliberately change the copy relationship. Copied-from marker points to `transformers.models.seamless_m4t.modeling_seamless_m4t.eager_attention_forward`. **Declarations:** `eager_attention_forward` (L53), `SeamlessM4Tv2GenerationOutput` (L123), `SeamlessM4Tv2TextToUnitDecoderOutput` (L151), `SeamlessM4Tv2TextToUnitOutput` (L171), `shift_tokens_right` (L199), `_compute_new_attention_mask` (L215), `format_speech_generation_kwargs` (L243), `SeamlessM4Tv2ConformerFeatureProjection` (L285), `SeamlessM4Tv2ConformerFeedForward` (L302), `SeamlessM4Tv2ConformerConvolutionModule` (L325), `SeamlessM4Tv2ConformerSelfAttention` (L396), `SeamlessM4Tv2ConformerEncoderLayer` (L485) … 12 more top-level declarations. |
| [`tests/models/seamless_m4t_v2/__init__.py`](../../../../OSS/transformers/tests/models/seamless_m4t_v2/__init__.py) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/seamless_m4t_v2/test_modeling_seamless_m4t_v2.py`#L56](../../../../OSS/transformers/tests/models/seamless_m4t_v2/test_modeling_seamless_m4t_v2.py#L56) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `SeamlessM4Tv2ModelTester` (L56), `SeamlessM4Tv2ModelWithSpeechInputTest` (L326), `SeamlessM4Tv2ModelWithTextInputTest` (L534), `SeamlessM4Tv2GenerationTest` (L603), `SeamlessM4Tv2ModelIntegrationTest` (L870). |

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

**Coverage note:** these 7 paths are assigned to this component at `e5bbd1d6fe33295fa200d34dabfbc20579d249cf`. The ledger confirms repository-path coverage, not that every line of every file has been manually read; generated copies, model fixtures, media, vendored files and translations require the provenance/consumer method described above.
