# X Clip model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 9

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/xclip.md`#L18](../../../../OSS/transformers/docs/source/en/model_doc/xclip.md#L18) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `X-CLIP` (L18), `Overview` (L21), `Resources` (L42), `XCLIPProcessor` (L50), `XCLIPConfig` (L55), `XCLIPTextConfig` (L59). |
| [`src/transformers/models/x_clip/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/x_clip/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/x_clip/configuration_x_clip.py`#L27](../../../../OSS/transformers/src/transformers/models/x_clip/configuration_x_clip.py#L27) | X-CLIP model configuration; key declarations: XCLIPTextConfig, XCLIPVisionConfig, XCLIPConfig **Declarations:** `XCLIPTextConfig` (L27), `XCLIPVisionConfig` (L65), `XCLIPConfig` (L119). |
| [`src/transformers/models/x_clip/convert_x_clip_original_pytorch_to_hf.py`#L34](../../../../OSS/transformers/src/transformers/models/x_clip/convert_x_clip_original_pytorch_to_hf.py#L34) | Python implementation/support module; key declarations: get_xclip_config, rename_key, convert_state_dict, prepare_video, convert_xclip_checkpoint **Declarations:** `get_xclip_config` (L34), `rename_key` (L65), `convert_state_dict` (L119), `prepare_video` (L201), `convert_xclip_checkpoint` (L217). |
| [`src/transformers/models/x_clip/modeling_x_clip.py`#L44](../../../../OSS/transformers/src/transformers/models/x_clip/modeling_x_clip.py#L44) | loss (`torch.Tensor` of shape `(1,)`, *optional*, returned when `return_loss` is `True`):
    Contrastive loss for video-text similarity.
logits_per_text (`torch.Tensor` of shape `(text_batch_size, video_batch_size)`):
 ; key declarations: XCLIPOutput, XCLIPVisionEmbeddings, XCLIPTextEmbeddings, eager_attention_forward, XCLIPAttention, XCLIPMLP, XCLIPEncoderLayer, XCLIPDropPath **Declarations:** `XCLIPOutput` (L44), `XCLIPVisionEmbeddings` (L86), `XCLIPTextEmbeddings` (L169), `eager_attention_forward` (L207), `XCLIPAttention` (L228), `XCLIPMLP` (L286), `XCLIPEncoderLayer` (L301), `XCLIPDropPath` (L334), `XCLIPVisionEncoderLayer` (L358), `XCLIPPreTrainedModel` (L414), `XCLIPEncoder` (L475), `XCLIPVisionEncoder` (L509) … 9 more top-level declarations. |
| [`src/transformers/models/x_clip/modular_x_clip.py`#L51](../../../../OSS/transformers/src/transformers/models/x_clip/modular_x_clip.py#L51) | Modular model source; the repository converter derives one or more standalone modeling/configuration files from this source. Edit and reason from this file, then inspect every generated output the converter updates. **Declarations:** `XCLIPOutput` (L51), `XCLIPVisionEmbeddings` (L89), `XCLIPTextEmbeddings` (L94), `XCLIPAttention` (L99), `XCLIPMLP` (L104), `XCLIPEncoderLayer` (L109), `XCLIPDropPath` (L116), `XCLIPVisionEncoderLayer` (L120), `XCLIPPreTrainedModel` (L173), `XCLIPEncoder` (L227), `XCLIPVisionEncoder` (L233), `XCLIPTextModel` (L239) … 6 more top-level declarations. |
| [`src/transformers/models/x_clip/processing_x_clip.py`#L23](../../../../OSS/transformers/src/transformers/models/x_clip/processing_x_clip.py#L23) | Image/Text processor class for XCLIP; key declarations: XCLIPProcessor **Declarations:** `XCLIPProcessor` (L23). |
| [`tests/models/x_clip/__init__.py`](../../../../OSS/transformers/tests/models/x_clip/__init__.py) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/x_clip/test_modeling_x_clip.py`#L56](../../../../OSS/transformers/tests/models/x_clip/test_modeling_x_clip.py#L56) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `XCLIPVisionModelTester` (L56), `XCLIPVisionModelTest` (L144), `XCLIPTextModelTester` (L314), `XCLIPTextModelTest` (L400), `XCLIPModelTester` (L442), `XCLIPModelTest` (L518), `prepare_video` (L603), `XCLIPModelIntegrationTest` (L613). |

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
