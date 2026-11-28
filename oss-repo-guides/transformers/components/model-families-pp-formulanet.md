# Pp Formulanet model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 10

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/pp_formulanet.md`#L18](../../../../OSS/transformers/docs/source/en/model_doc/pp_formulanet.md#L18) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `PP-FormulaNet` (L18), `Overview` (L21), `Usage` (L25), `Single input inference` (L27), `PPFormulaNetConfig` (L56), `PPFormulaNetForConditionalGeneration` (L60). |
| [`src/transformers/models/pp_formulanet/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/pp_formulanet/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/pp_formulanet/configuration_pp_formulanet.py`#L29](../../../../OSS/transformers/src/transformers/models/pp_formulanet/configuration_pp_formulanet.py#L29) | output_channels (`int`, *optional*, defaults to 256):
    Dimensionality of the output channels in the Patch Encoder.
window_size (`int`, *optional*, defaults to 14):
    Window size for relative position.
global_attn_in; key declarations: PPFormulaNetVisionConfig, PPFormulaNetTextConfig, PPFormulaNetConfig **Declarations:** `PPFormulaNetVisionConfig` (L29), `PPFormulaNetTextConfig` (L78), `PPFormulaNetConfig` (L129). |
| [`src/transformers/models/pp_formulanet/image_processing_pp_formulanet.py`#L33](../../../../OSS/transformers/src/transformers/models/pp_formulanet/image_processing_pp_formulanet.py#L33) | do_crop_margin (`bool`, *optional*, defaults to `self.do_crop_margin`):
    Whether to crop the image margins.
do_thumbnail (`bool`, *optional*, defaults to `self.do_thumbnail`):
    Whether to resize the image using thu; key declarations: PPFormulaNetImageProcessorKwargs, PPFormulaNetImageProcessor **Declarations:** `PPFormulaNetImageProcessorKwargs` (L33), `PPFormulaNetImageProcessor` (L49). |
| [`src/transformers/models/pp_formulanet/modeling_pp_formulanet.py`#L61](../../../../OSS/transformers/src/transformers/models/pp_formulanet/modeling_pp_formulanet.py#L61) | Multi-head Attention block with relative position embeddings.; key declarations: PPFormulaNetPreTrainedModel, PPFormulaNetVisionEncoderOutput, PPFormulaNetVisionAttention, PPFormulaNetMultiModalProjector, PPFormulaNetMLPBlock, PPFormulaNetVisionLayer, PPFormulaNetPatchEmbeddings, PPFormulaNetLayerNorm **Declarations:** `PPFormulaNetPreTrainedModel` (L61), `PPFormulaNetVisionEncoderOutput` (L89), `PPFormulaNetVisionAttention` (L93), `PPFormulaNetMultiModalProjector` (L226), `PPFormulaNetMLPBlock` (L252), `PPFormulaNetVisionLayer` (L266), `PPFormulaNetPatchEmbeddings` (L350), `PPFormulaNetLayerNorm` (L385), `PPFormulaNetVisionNeck` (L411), `PPFormulaNetVisionModel` (L431), `PPFormulaNetLearnedPositionalEmbedding` (L493), `PPFormulaNetScaledWordEmbedding` (L518) … 7 more top-level declarations. |
| [`src/transformers/models/pp_formulanet/modular_pp_formulanet.py`#L66](../../../../OSS/transformers/src/transformers/models/pp_formulanet/modular_pp_formulanet.py#L66) | Modular model source; the repository converter derives one or more standalone modeling/configuration files from this source. Edit and reason from this file, then inspect every generated output the converter updates. **Declarations:** `PPFormulaNetVisionConfig` (L66), `PPFormulaNetTextConfig` (L95), `PPFormulaNetConfig` (L115), `PPFormulaNetImageProcessor` (L128), `PPFormulaNetProcessor` (L135), `PPFormulaNetPreTrainedModel` (L255), `PPFormulaNetVisionEncoderOutput` (L279), `PPFormulaNetVisionAttention` (L283), `PPFormulaNetMultiModalProjector` (L287), `PPFormulaNetVisionModel` (L313), `PPFormulaNetTextModel` (L343), `PPFormulaNetModel` (L350) … 1 more top-level declarations. |
| [`src/transformers/models/pp_formulanet/processing_pp_formulanet.py`#L34](../../../../OSS/transformers/src/transformers/models/pp_formulanet/processing_pp_formulanet.py#L34) | [`PPFormulaNetProcessor`] offers all the functionalities of [`PPFormulaNetImageProcessor`] and [`NougatTokenizer`]. See the
[`~PPFormulaNetProcessor.__call__`] and [`~PPFormulaNetProcessor.decode`] for more information.; key declarations: PPFormulaNetProcessor **Declarations:** `PPFormulaNetProcessor` (L34). |
| [`tests/models/pp_formulanet/__init__.py`](../../../../OSS/transformers/tests/models/pp_formulanet/__init__.py) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/pp_formulanet/test_modeling_pp_formulanet.py`#L48](../../../../OSS/transformers/tests/models/pp_formulanet/test_modeling_pp_formulanet.py#L48) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `PPFormulaNetModelTester` (L48), `PPFormulaNetModelTest` (L120), `PPFormulaNetModelIntegrationTest` (L292). |
| [`tests/models/pp_formulanet/test_processing_pp_formulanet.py`#L26](../../../../OSS/transformers/tests/models/pp_formulanet/test_processing_pp_formulanet.py#L26) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `PPFormulaNetProcessorTest` (L26). |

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
