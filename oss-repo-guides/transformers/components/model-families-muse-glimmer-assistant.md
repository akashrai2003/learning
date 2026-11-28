# Muse Glimmer Assistant model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 8

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/muse_glimmer_assistant.md`#L28](../../../../OSS/transformers/docs/source/en/model_doc/muse_glimmer_assistant.md#L28) | Licensed under the Apache License, Version 2.0 (the "License"); **Headings:** `MuseGlimmerAssistant` (L28), `Notes` (L74), `MuseGlimmerAssistantConfig` (L79), `MuseGlimmerAssistantPreTrainedModel` (L84), `MuseGlimmerAssistantModel` (L88). |
| [`src/transformers/models/muse_glimmer_assistant/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/muse_glimmer_assistant/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/muse_glimmer_assistant/configuration_muse_glimmer_assistant.py`#L27](../../../../OSS/transformers/src/transformers/models/muse_glimmer_assistant/configuration_muse_glimmer_assistant.py#L27) | block_size (`int`, *optional*):
    The block size of noise inputs that will be denoised.
mask_token_id (`int`, *optional*):
    Mask token ids used as noisey input to model.
target_layer_ids (`list[int]`, *optional*):
 ; key declarations: MuseGlimmerAssistantConfig **Declarations:** `MuseGlimmerAssistantConfig` (L27). |
| [`src/transformers/models/muse_glimmer_assistant/convert_muse_glimmer_assistant_weight_to_hf.py`#L30](../../../../OSS/transformers/src/transformers/models/muse_glimmer_assistant/convert_muse_glimmer_assistant_weight_to_hf.py#L30) | Convert a Muse Glimmer Assistant checkpoint to a Hugging Face transformers checkpoint.

Usage:
    python src/transformers/models/muse_glimmer_assistant/convert_muse_glimmer_assistant_weight_to_hf.py \
        --checkpoi; key declarations: build_config, permute_rope, convert_state_dict, main **Declarations:** `build_config` (L30), `permute_rope` (L68), `convert_state_dict` (L82), `main` (L125). |
| [`src/transformers/models/muse_glimmer_assistant/modeling_muse_glimmer_assistant.py`#L42](../../../../OSS/transformers/src/transformers/models/muse_glimmer_assistant/modeling_muse_glimmer_assistant.py#L42) | Rotates half the hidden dims of the input.; key declarations: MuseGlimmerAssistantRMSNorm, rotate_half, repeat_kv, eager_attention_forward, apply_rotary_pos_emb, MuseGlimmerAssistantAttention, MuseGlimmerAssistantMLP, MuseGlimmerAssistantDecoderLayer **Declarations:** `MuseGlimmerAssistantRMSNorm` (L42), `rotate_half` (L62), `repeat_kv` (L69), `eager_attention_forward` (L81), `apply_rotary_pos_emb` (L106), `MuseGlimmerAssistantAttention` (L136), `MuseGlimmerAssistantMLP` (L220), `MuseGlimmerAssistantDecoderLayer` (L236), `MuseGlimmerAssistantPreTrainedModel` (L276), `MuseGlimmerAssistantContextProjection` (L294), `MuseGlimmerAssistantRotaryEmbedding` (L313), `MuseGlimmerAssistantModel` (L360). |
| [`src/transformers/models/muse_glimmer_assistant/modular_muse_glimmer_assistant.py`#L40](../../../../OSS/transformers/src/transformers/models/muse_glimmer_assistant/modular_muse_glimmer_assistant.py#L40) | Modular model source; the repository converter derives one or more standalone modeling/configuration files from this source. Edit and reason from this file, then inspect every generated output the converter updates. **Declarations:** `MuseGlimmerAssistantRMSNorm` (L40), `apply_rotary_pos_emb` (L44), `MuseGlimmerAssistantAttention` (L74), `MuseGlimmerAssistantDecoderLayer` (L139), `MuseGlimmerAssistantPreTrainedModel` (L174), `MuseGlimmerAssistantContextProjection` (L178), `MuseGlimmerAssistantModel` (L197). |
| [`tests/models/muse_glimmer_assistant/__init__.py`](../../../../OSS/transformers/tests/models/muse_glimmer_assistant/__init__.py) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/muse_glimmer_assistant/test_modeling_muse_glimmer_assistant.py`#L46](../../../../OSS/transformers/tests/models/muse_glimmer_assistant/test_modeling_muse_glimmer_assistant.py#L46) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `MuseGlimmerAssistantModelTester` (L46), `MuseGlimmerAssistantModelTest` (L127), `MuseGlimmerAssistantIntegrationTest` (L161). |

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

**Coverage note:** these 8 paths are assigned to this component at `e5bbd1d6fe33295fa200d34dabfbc20579d249cf`. The ledger confirms repository-path coverage, not that every line of every file has been manually read; generated copies, model fixtures, media, vendored files and translations require the provenance/consumer method described above.
