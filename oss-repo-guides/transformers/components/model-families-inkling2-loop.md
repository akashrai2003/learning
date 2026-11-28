# Inkling2 Loop model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 7

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/inkling2_loop.md`#L21](../../../../OSS/transformers/docs/source/en/model_doc/inkling2_loop.md#L21) | Licensed under the Apache License, Version 2.0 (the "License"); **Headings:** `Inkling 2 Mini` (L21), `Resources` (L34), `<\|message_model\|><\|content_thinking\|>The user is asking about an animal in an image. Let me` (L66), `analyze what I see: a small wild feline with thick, fluffy fur dusted with snow, short legs, a` (L67), `broad face, and black stripes/spots.` (L68), `...` (L69). |
| [`src/transformers/models/inkling2_loop/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/inkling2_loop/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/inkling2_loop/configuration_inkling2_loop.py`#L30](../../../../OSS/transformers/src/transformers/models/inkling2_loop/configuration_inkling2_loop.py#L30) | unpadded_vocab_size (`int`, *optional*, defaults to 200058):
    Output size of the language modeling head. The checkpoint unembedding is padded to `vocab_size`, the padded
    rows are dropped on load and restored as ze; key declarations: Inkling2LoopTextConfig, Inkling2LoopConfig **Declarations:** `Inkling2LoopTextConfig` (L30), `Inkling2LoopConfig` (L176). |
| [`src/transformers/models/inkling2_loop/modeling_inkling2_loop.py`#L67](../../../../OSS/transformers/src/transformers/models/inkling2_loop/modeling_inkling2_loop.py#L67) | Mixes hidden states and message as  `(1 - forget_gate) * hidden_states + message_gate * message`; key declarations: Inkling2LoopUnweightedRMSNorm, Inkling2LoopMessageGate, repeat_kv, eager_attention_forward, Inkling2LoopMessageAttentionResidual, Inkling2LoopL2Clip, Inkling2LoopScaledL2Clip, Inkling2LoopLogScale **Declarations:** `Inkling2LoopUnweightedRMSNorm` (L67), `Inkling2LoopMessageGate` (L81), `repeat_kv` (L101), `eager_attention_forward` (L113), `Inkling2LoopMessageAttentionResidual` (L147), `Inkling2LoopL2Clip` (L178), `Inkling2LoopScaledL2Clip` (L192), `Inkling2LoopLogScale` (L207), `Inkling2LoopLogScaledL2Clip` (L225), `Inkling2LoopRelativePositionBias` (L241), `apply_mask_to_padding_states` (L275), `causal_conv1d_update` (L288) … 12 more top-level declarations. |
| [`src/transformers/models/inkling2_loop/modular_inkling2_loop.py`#L55](../../../../OSS/transformers/src/transformers/models/inkling2_loop/modular_inkling2_loop.py#L55) | Modular model source; the repository converter derives one or more standalone modeling/configuration files from this source. Edit and reason from this file, then inspect every generated output the converter updates. **Declarations:** `Inkling2LoopTextConfig` (L55), `Inkling2LoopConfig` (L149), `Inkling2LoopUnweightedRMSNorm` (L168), `Inkling2LoopMessageGate` (L172), `Inkling2LoopMessageAttentionResidual` (L192), `Inkling2LoopSlidingAttention` (L219), `Inkling2LoopFullAttention` (L223), `Inkling2LoopSlidingDecoderLayer` (L227), `Inkling2LoopSlidingLoopDecoderLayer` (L231), `Inkling2LoopFullDecoderLayer` (L303), `Inkling2LoopFullLoopDecoderLayer` (L307), `Inkling2LoopTopKRouter` (L377) … 5 more top-level declarations. |
| [`tests/models/inkling2_loop/__init__.py`](../../../../OSS/transformers/tests/models/inkling2_loop/__init__.py) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/inkling2_loop/test_modeling_inkling2_loop.py`#L61](../../../../OSS/transformers/tests/models/inkling2_loop/test_modeling_inkling2_loop.py#L61) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `check_loop_cache` (L61), `Inkling2LoopTextModelTester` (L81), `Inkling2LoopTextModelTest` (L112), `Inkling2LoopVisionText2TextModelTester` (L143), `Inkling2LoopVisionText2TextModelTest` (L190), `Inkling2LoopSmallModelIntegrationTest` (L236), `Inkling2LoopIntegrationTest` (L352). |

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
