# Neomme model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 11

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/neomme.md`#L19](../../../../OSS/transformers/docs/source/en/model_doc/neomme.md#L19) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `NeoMME` (L19), `Example usage` (L30), `Equivalent: "<doc>The capital of <mask> is London."` (L82), `Document images (our corpus)` (L129), `Queries` (L136), `Expected: late_scores[0, 0] > late_scores[0, 1] and late_scores[1, 1] > late_scores[1, 0].` (L162). |
| [`src/transformers/models/neomme/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/neomme/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/neomme/configuration_neomme.py`#L33](../../../../OSS/transformers/src/transformers/models/neomme/configuration_neomme.py#L33) | NeoMME model configuration.; key declarations: NeoMMEConfig **Declarations:** `NeoMMEConfig` (L33). |
| [`src/transformers/models/neomme/image_processing_neomme.py`#L37](../../../../OSS/transformers/src/transformers/models/neomme/image_processing_neomme.py#L37) | patch_size (`int`, *optional*, defaults to `self.patch_size`):
    Side, in pixels, of one patch token. The image is padded to a whole multiple of it.
max_side (`int`, *optional*):
    Longest-side cap in pixels. Unset m; key declarations: NeoMMEImageProcessorKwargs, convert_image_to_patches, get_resize_output_size, NeoMMEImageProcessor **Declarations:** `NeoMMEImageProcessorKwargs` (L37), `convert_image_to_patches` (L49), `get_resize_output_size` (L65), `NeoMMEImageProcessor` (L107). |
| [`src/transformers/models/neomme/modeling_neomme.py`#L43](../../../../OSS/transformers/src/transformers/models/neomme/modeling_neomme.py#L43) | Factorized (ALBERT-style) token embeddings: `vocab_size -> embedding_rank -> hidden_size`.; key declarations: NeoMMERMSNorm, NeoMMEEmbeddings, NeoMMEPatchEmbeddings, NeoMMERotaryEmbedding, repeat_kv, NeoMMEExclusiveSelfAttention, NeoMMESigmoidGatedProjection, rotate_half **Declarations:** `NeoMMERMSNorm` (L43), `NeoMMEEmbeddings` (L64), `NeoMMEPatchEmbeddings` (L76), `NeoMMERotaryEmbedding` (L91), `repeat_kv` (L172), `NeoMMEExclusiveSelfAttention` (L184), `NeoMMESigmoidGatedProjection` (L198), `rotate_half` (L209), `apply_rotary_pos_emb` (L216), `eager_attention_forward` (L252), `NeoMMEAttention` (L277), `NeoMMEMLP` (L366) … 8 more top-level declarations. |
| [`src/transformers/models/neomme/modular_neomme.py`#L57](../../../../OSS/transformers/src/transformers/models/neomme/modular_neomme.py#L57) | Modular model source; the repository converter derives one or more standalone modeling/configuration files from this source. Edit and reason from this file, then inspect every generated output the converter updates. **Declarations:** `get_resize_output_size` (L57), `NeoMMEImageProcessorKwargs` (L98), `NeoMMEImageProcessor` (L111), `NeoMMERMSNorm` (L252), `NeoMMEEmbeddings` (L256), `NeoMMEPatchEmbeddings` (L268), `NeoMMERotaryEmbedding` (L283), `NeoMMEExclusiveSelfAttention` (L314), `NeoMMESigmoidGatedProjection` (L328), `NeoMMEAttention` (L340), `NeoMMEMLP` (L413), `NeoMMEEncoderLayer` (L417) … 7 more top-level declarations. |
| [`src/transformers/models/neomme/processing_neomme.py`#L32](../../../../OSS/transformers/src/transformers/models/neomme/processing_neomme.py#L32) | Processor class for NeoMME.; key declarations: NeoMMEProcessor **Declarations:** `NeoMMEProcessor` (L32). |
| [`tests/models/neomme/__init__.py`](../../../../OSS/transformers/tests/models/neomme/__init__.py) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/neomme/test_image_processing_neomme.py`#L30](../../../../OSS/transformers/tests/models/neomme/test_image_processing_neomme.py#L30) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `NeoMMEImageProcessingTester` (L30), `NeoMMEImageProcessingTest` (L85). |
| [`tests/models/neomme/test_modeling_neomme.py`#L52](../../../../OSS/transformers/tests/models/neomme/test_modeling_neomme.py#L52) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `_patch_residual_init` (L52), `_layer_types` (L80), `_per_layer_window_config` (L89), `NeoMMEModelTester` (L102), `NeoMMEModelTest` (L214), `NeoMMEForRetrievalModelTester` (L640), `NeoMMEForRetrievalModelTest` (L648). |
| [`tests/models/neomme/test_processing_neomme.py`#L44](../../../../OSS/transformers/tests/models/neomme/test_processing_neomme.py#L44) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `NeoMMEProcessorTest` (L44). |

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

**Coverage note:** these 11 paths are assigned to this component at `e5bbd1d6fe33295fa200d34dabfbc20579d249cf`. The ledger confirms repository-path coverage, not that every line of every file has been manually read; generated copies, model fixtures, media, vendored files and translations require the provenance/consumer method described above.
