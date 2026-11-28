# Minicpmv4 7 model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 9

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/minicpmv4_7.md`#L25](../../../../OSS/transformers/docs/source/en/model_doc/minicpmv4_7.md#L25) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `MiniCPM-V 4.7` (L25), `Usage example` (L37), `Inference with Pipeline` (L39), `Inference on a single image` (L62), `Downsampling mode` (L91), `Thinking mode` (L110). |
| [`src/transformers/models/minicpmv4_7/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/minicpmv4_7/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/minicpmv4_7/configuration_minicpmv4_7.py`#L31](../../../../OSS/transformers/src/transformers/models/minicpmv4_7/configuration_minicpmv4_7.py#L31) | insert_layer_id (`int`, *optional*, defaults to 6):
    Vision encoder layer index after which the window-attention merger is applied.
window_kernel_size (`tuple[int, int]`, *optional*, defaults to `(2, 2)`):
    Window ; key declarations: MiniCPMV4_7VisionConfig, MiniCPMV4_7Config **Declarations:** `MiniCPMV4_7VisionConfig` (L31), `MiniCPMV4_7Config` (L66). |
| [`src/transformers/models/minicpmv4_7/modeling_minicpmv4_7.py`#L56](../../../../OSS/transformers/src/transformers/models/minicpmv4_7/modeling_minicpmv4_7.py#L56) | This is a modified version of `siglip.modelign_siglip.SiglipVisionEmbeddings` to enable images of variable
resolution.

The modifications are adapted from [Patch n' Pack: NaViT, a Vision Transformer for any Aspect Ratio ; key declarations: MiniCPMV4_7VisionEmbeddings, MiniCPMV4_7VisionMLP, repeat_kv, eager_attention_forward, MiniCPMV4_7VisionAttention, MiniCPMV4_7VisionEncoderLayer, MiniCPMV4_7VisionEncoder, MiniCPMV4_7ViTWindowAttentionMerger **Declarations:** `MiniCPMV4_7VisionEmbeddings` (L56), `MiniCPMV4_7VisionMLP` (L102), `repeat_kv` (L117), `eager_attention_forward` (L129), `MiniCPMV4_7VisionAttention` (L154), `MiniCPMV4_7VisionEncoderLayer` (L243), `MiniCPMV4_7VisionEncoder` (L277), `MiniCPMV4_7ViTWindowAttentionMerger` (L305), `MiniCPMV4_7VisionPreTrainedModel` (L402), `MiniCPMV4_7VisionModel` (L416), `MiniCPMV4_7DownsampleMLP` (L500), `MiniCPMV4_7Merger` (L519) … 3 more top-level declarations. |
| [`src/transformers/models/minicpmv4_7/modular_minicpmv4_7.py`#L46](../../../../OSS/transformers/src/transformers/models/minicpmv4_7/modular_minicpmv4_7.py#L46) | Modular model source; the repository converter derives one or more standalone modeling/configuration files from this source. Edit and reason from this file, then inspect every generated output the converter updates. **Declarations:** `MiniCPMV4_7VisionConfig` (L46), `MiniCPMV4_7Config` (L52), `MiniCPMV4_7Model` (L92), `MiniCPMV4_7ForConditionalGeneration` (L609), `MiniCPMV4_7ProcessorKwargs` (L720), `MiniCPMV4_7Processor` (L724). |
| [`src/transformers/models/minicpmv4_7/processing_minicpmv4_7.py`#L34](../../../../OSS/transformers/src/transformers/models/minicpmv4_7/processing_minicpmv4_7.py#L34) | use_image_id (`bool`, *optional*):
    Whether to prepend an image-id tag (``<image_id>N</image_id>``) before
    each image placeholder. If unset, defaults to the image processor's `use_image_id`.; key declarations: MiniCPMV4_7ProcessorKwargs, MiniCPMV4_7Processor **Declarations:** `MiniCPMV4_7ProcessorKwargs` (L34), `MiniCPMV4_7Processor` (L45). |
| [`tests/models/minicpmv4_7/__init__.py`](../../../../OSS/transformers/tests/models/minicpmv4_7/__init__.py) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/minicpmv4_7/test_modeling_minicpmv4_7.py`#L112](../../../../OSS/transformers/tests/models/minicpmv4_7/test_modeling_minicpmv4_7.py#L112) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `MiniCPMV4_7VisionText2TextModelTester` (L112), `MiniCPMV4_7ModelTest` (L242), `MiniCPMV4_7IntegrationTest` (L493). |
| [`tests/models/minicpmv4_7/test_processing_minicpmv4_7.py`#L38](../../../../OSS/transformers/tests/models/minicpmv4_7/test_processing_minicpmv4_7.py#L38) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `MiniCPMV4_7ProcessorTest` (L38). |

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

**Coverage note:** these 9 paths are assigned to this component at `e5bbd1d6fe33295fa200d34dabfbc20579d249cf`. The ledger confirms repository-path coverage, not that every line of every file has been manually read; generated copies, model fixtures, media, vendored files and translations require the provenance/consumer method described above.
