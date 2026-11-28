# Diffusion Gemma model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 10

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/diffusion_gemma.md`#L22](../../../../OSS/transformers/docs/source/en/model_doc/diffusion_gemma.md#L22) | Licensed under the Apache License, Version 2.0 (the "License"); **Headings:** `DiffusionGemma` (L22), `Overview` (L24), `Usage examples` (L34), `Common caveats` (L41), `Basic example` (L46), `Set `cache_implementation="static"` in `generate` to trigger `torch.compile`.` (L76). |
| [`src/transformers/models/diffusion_gemma/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/diffusion_gemma/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/diffusion_gemma/configuration_diffusion_gemma.py`#L35](../../../../OSS/transformers/src/transformers/models/diffusion_gemma/configuration_diffusion_gemma.py#L35) | use_bidirectional_attention (`str`, *optional*):
    Controls bidirectional attention behavior. When set to `"vision"`, vision tokens
    attend bidirectionally while text tokens use causal attention. When set to `"all"`; key declarations: DiffusionGemmaTextConfig, DiffusionGemmaConfig **Declarations:** `DiffusionGemmaTextConfig` (L35), `DiffusionGemmaConfig` (L158). |
| [`src/transformers/models/diffusion_gemma/convert_diffusion_gemma_weights.py`#L159](../../../../OSS/transformers/src/transformers/models/diffusion_gemma/convert_diffusion_gemma_weights.py#L159) | Utility to convert DiffusionGemma models from Orbax to HF Transformers checkpoint.

python src/transformers/models/diffusion_gemma/convert_diffusion_gemma_weights.py \
    --include_chat_template \
    --checkpoint_path=; key declarations: convert_vision_encoder_weights, convert_self_conditioner_weights, convert_transformer_weights, _restore_checkpoint, convert, main **Declarations:** `convert_vision_encoder_weights` (L159), `convert_self_conditioner_weights` (L344), `convert_transformer_weights` (L379), `_restore_checkpoint` (L546), `convert` (L579), `main` (L648). |
| [`src/transformers/models/diffusion_gemma/generation_diffusion_gemma.py`#L56](../../../../OSS/transformers/src/transformers/models/diffusion_gemma/generation_diffusion_gemma.py#L56) | A GenerationConfig class with parameterization customized for [`DiffusionGemmaGenerationMixin.generate`].

Args:
    > Parameters that control the length of the output

    max_new_tokens (`int`, *optional*):
        The; key declarations: DiffusionGemmaGenerationConfig, DiffusionGemmaGenerationOutput, LinearTemperatureScheduleLogitsProcessor, EntropyBoundSamplerConfig, EntropyBoundSampler, DiffusionGemmaAdaptiveStopping, StableAndConfidentStoppingCriteria, DiffusionGemmaGenerationMixin **Declarations:** `DiffusionGemmaGenerationConfig` (L56), `DiffusionGemmaGenerationOutput` (L248), `LinearTemperatureScheduleLogitsProcessor` (L277), `EntropyBoundSamplerConfig` (L321), `EntropyBoundSampler` (L344), `DiffusionGemmaAdaptiveStopping` (L473), `StableAndConfidentStoppingCriteria` (L485), `DiffusionGemmaGenerationMixin` (L544). |
| [`src/transformers/models/diffusion_gemma/modeling_diffusion_gemma.py`#L64](../../../../OSS/transformers/src/transformers/models/diffusion_gemma/modeling_diffusion_gemma.py#L64) | Rotates half the hidden dims of the input.; key declarations: DiffusionGemmaTextRotaryEmbedding, DiffusionGemmaRMSNorm, DiffusionGemmaClippableLinear, rotate_half, apply_rotary_pos_emb, repeat_kv, eager_attention_forward, DiffusionGemmaEncoderTextAttention **Declarations:** `DiffusionGemmaTextRotaryEmbedding` (L64), `DiffusionGemmaRMSNorm` (L137), `DiffusionGemmaClippableLinear` (L158), `rotate_half` (L187), `apply_rotary_pos_emb` (L194), `repeat_kv` (L216), `eager_attention_forward` (L228), `DiffusionGemmaEncoderTextAttention` (L262), `DiffusionGemmaDecoderTextAttention` (L360), `DiffusionGemmaText4MLP` (L492), `DiffusionGemmaTextRouter` (L508), `DiffusionGemmaTextExperts` (L546) … 12 more top-level declarations. |
| [`src/transformers/models/diffusion_gemma/modular_diffusion_gemma.py`#L81](../../../../OSS/transformers/src/transformers/models/diffusion_gemma/modular_diffusion_gemma.py#L81) | Modular model source; the repository converter derives one or more standalone modeling/configuration files from this source. Edit and reason from this file, then inspect every generated output the converter updates. **Declarations:** `DiffusionGemmaTextConfig` (L81), `DiffusionGemmaConfig` (L115), `DiffusionGemmaTextRotaryEmbedding` (L175), `DiffusionGemmaRMSNorm` (L205), `DiffusionGemmaClippableLinear` (L209), `DiffusionGemmaEncoderTextAttention` (L219), `DiffusionGemmaDecoderTextAttention` (L317), `DiffusionGemmaText4MLP` (L449), `DiffusionGemmaTextRouter` (L461), `DiffusionGemmaTextExperts` (L465), `DiffusionGemmaEncoderTextLayer` (L469), `DiffusionGemmaDecoderTextLayer` (L546) … 11 more top-level declarations. |
| [`tests/models/diffusion_gemma/__init__.py`](../../../../OSS/transformers/tests/models/diffusion_gemma/__init__.py) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/diffusion_gemma/test_generation_diffusion_gemma.py`#L37](../../../../OSS/transformers/tests/models/diffusion_gemma/test_generation_diffusion_gemma.py#L37) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `DiffusionGemmaGenerationClassesTester` (L37), `_get_eb_sampler` (L309). |
| [`tests/models/diffusion_gemma/test_modeling_diffusion_gemma.py`#L62](../../../../OSS/transformers/tests/models/diffusion_gemma/test_modeling_diffusion_gemma.py#L62) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `DiffusionGemmaVisionText2TextModelTester` (L62), `DiffusionGemmaVisionText2TextModelTest` (L190), `DiffusionGemmaIntegrationTest` (L939). |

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
