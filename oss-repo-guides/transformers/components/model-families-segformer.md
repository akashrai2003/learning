# Segformer model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 11

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/segformer.md`#L18](../../../../OSS/transformers/docs/source/en/model_doc/segformer.md#L18) | Licensed under the Apache License, Version 2.0 (the "License"); **Headings:** `SegFormer` (L18), `Notes` (L71), `Resources` (L86), `SegformerConfig` (L93), `SegformerImageProcessor` (L97), `SegformerImageProcessorPil` (L103). |
| [`src/transformers/models/segformer/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/segformer/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/segformer/configuration_segformer.py`#L24](../../../../OSS/transformers/src/transformers/models/segformer/configuration_segformer.py#L24) | SegFormer model configuration; key declarations: SegformerConfig **Declarations:** `SegformerConfig` (L24). |
| [`src/transformers/models/segformer/convert_segformer_original_to_pytorch.py`#L40](../../../../OSS/transformers/src/transformers/models/segformer/convert_segformer_original_to_pytorch.py#L40) | Convert SegFormer checkpoints.; key declarations: rename_keys, read_in_k_v, prepare_img, convert_segformer_checkpoint **Declarations:** `rename_keys` (L40), `read_in_k_v` (L91), `prepare_img` (L112), `convert_segformer_checkpoint` (L120). |
| [`src/transformers/models/segformer/image_processing_pil_segformer.py`#L44](../../../../OSS/transformers/src/transformers/models/segformer/image_processing_pil_segformer.py#L44) | do_reduce_labels (`bool`, *optional*, defaults to `self.do_reduce_labels`):
    Whether or not to reduce all label values of segmentation maps by 1. Usually used for datasets where 0
    is used for background, and backg; key declarations: SegformerImageProcessorKwargs, SegformerImageProcessorPil **Declarations:** `SegformerImageProcessorKwargs` (L44), `SegformerImageProcessorPil` (L56). |
| [`src/transformers/models/segformer/image_processing_segformer.py`#L43](../../../../OSS/transformers/src/transformers/models/segformer/image_processing_segformer.py#L43) | do_reduce_labels (`bool`, *optional*, defaults to `self.do_reduce_labels`):
    Whether or not to reduce all label values of segmentation maps by 1. Usually used for datasets where 0
    is used for background, and backg; key declarations: SegformerImageProcessorKwargs, SegformerImageProcessor **Declarations:** `SegformerImageProcessorKwargs` (L43), `SegformerImageProcessor` (L55). |
| [`src/transformers/models/segformer/modeling_segformer.py`#L41](../../../../OSS/transformers/src/transformers/models/segformer/modeling_segformer.py#L41) | loss (`torch.Tensor` of shape `(1,)`, *optional*, returned when `labels` is provided):
    Classification (or regression if config.num_labels==1) loss.
logits (`torch.Tensor` of shape `(batch_size, config.num_labels)`):
; key declarations: SegFormerImageClassifierOutput, SegformerOverlapPatchEmbeddings, SegformerSequenceReduction, eager_attention_forward, SegformerAttention, SegformerDepthWiseConv, SegformerMixMLP, SegformerDropPath **Declarations:** `SegFormerImageClassifierOutput` (L41), `SegformerOverlapPatchEmbeddings` (L65), `SegformerSequenceReduction` (L87), `eager_attention_forward` (L111), `SegformerAttention` (L139), `SegformerDepthWiseConv` (L206), `SegformerMixMLP` (L221), `SegformerDropPath` (L247), `SegformerLayer` (L271), `SegformerStage` (L309), `SegformerPreTrainedModel` (L355), `SegformerModel` (L376) … 4 more top-level declarations. |
| [`src/transformers/models/segformer/modular_segformer.py`#L52](../../../../OSS/transformers/src/transformers/models/segformer/modular_segformer.py#L52) | Modular model source; the repository converter derives one or more standalone modeling/configuration files from this source. Edit and reason from this file, then inspect every generated output the converter updates. **Declarations:** `SegformerImageProcessor` (L52), `SegformerImageProcessorPil` (L159), `SegFormerImageClassifierOutput` (L252), `SegformerOverlapPatchEmbeddings` (L276), `SegformerSequenceReduction` (L298), `SegformerAttention` (L322), `SegformerDepthWiseConv` (L385), `SegformerMixMLP` (L400), `SegformerDropPath` (L426), `SegformerLayer` (L430), `SegformerStage` (L468), `SegformerPreTrainedModel` (L514) … 5 more top-level declarations. |
| [`tests/models/segformer/__init__.py`](../../../../OSS/transformers/tests/models/segformer/__init__.py) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/segformer/test_image_processing_segformer.py`#L32](../../../../OSS/transformers/tests/models/segformer/test_image_processing_segformer.py#L32) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `SegformerImageProcessingTester` (L32), `SegformerImageProcessingTest` (L45). |
| [`tests/models/segformer/test_modeling_segformer.py`#L44](../../../../OSS/transformers/tests/models/segformer/test_modeling_segformer.py#L44) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `SegformerConfigTester` (L44), `SegformerModelTester` (L52), `SegformerModelTest` (L147), `prepare_img` (L339), `SegformerModelIntegrationTest` (L345). |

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
