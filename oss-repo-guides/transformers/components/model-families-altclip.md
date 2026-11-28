# Altclip model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 9

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/altclip.md`#L18](../../../../OSS/transformers/docs/source/en/model_doc/altclip.md#L18) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `AltCLIP` (L18), `!pip install torchao` (L64), `Notes` (L93), `AltCLIPConfig` (L99), `AltCLIPTextConfig` (L103), `AltCLIPVisionConfig` (L107). |
| [`src/transformers/models/altclip/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/altclip/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/altclip/configuration_altclip.py`#L30](../../../../OSS/transformers/src/transformers/models/altclip/configuration_altclip.py#L30) | project_dim (`int`, *optional*, defaults to 768):
    The dimensions of the teacher model before the mapping layer.

Examples:

```python
>>> from transformers import AltCLIPTextModel, AltCLIPTextConfig

>>> # Initializi; key declarations: AltCLIPTextConfig, AltCLIPVisionConfig, AltCLIPConfig **Declarations:** `AltCLIPTextConfig` (L30), `AltCLIPVisionConfig` (L82), `AltCLIPConfig` (L127). |
| [`src/transformers/models/altclip/modeling_altclip.py`#L43](../../../../OSS/transformers/src/transformers/models/altclip/modeling_altclip.py#L43) | loss (`torch.Tensor` of shape `(1,)`, *optional*, returned when `return_loss` is `True`):
    Contrastive loss for image-text similarity.
logits_per_image (`torch.Tensor` of shape `(image_batch_size, text_batch_size)`):
; key declarations: AltCLIPOutput, AltRobertaEmbeddings, eager_attention_forward, AltRobertaSelfAttention, AltRobertaSelfOutput, AltRobertaAttention, AltRobertaIntermediate, AltRobertaOutput **Declarations:** `AltCLIPOutput` (L43), `AltRobertaEmbeddings` (L75), `eager_attention_forward` (L175), `AltRobertaSelfAttention` (L197), `AltRobertaSelfOutput` (L252), `AltRobertaAttention` (L266), `AltRobertaIntermediate` (L288), `AltRobertaOutput` (L303), `AltRobertaLayer` (L317), `AltRobertaEncoder` (L350), `AltRobertaPooler` (L384), `AltCLIPAttention` (L399) … 12 more top-level declarations. |
| [`src/transformers/models/altclip/modular_altclip.py`#L60](../../../../OSS/transformers/src/transformers/models/altclip/modular_altclip.py#L60) | Modular model source; the repository converter derives one or more standalone modeling/configuration files from this source. Edit and reason from this file, then inspect every generated output the converter updates. **Declarations:** `AltCLIPTextConfig` (L60), `AltCLIPVisionConfig` (L101), `AltCLIPConfig` (L121), `AltCLIPOutput` (L149), `AltRobertaEmbeddings` (L153), `AltRobertaSelfAttention` (L157), `AltRobertaSelfOutput` (L161), `AltRobertaAttention` (L165), `AltRobertaIntermediate` (L172), `AltRobertaOutput` (L176), `AltRobertaLayer` (L180), `AltRobertaEncoder` (L188) … 11 more top-level declarations. |
| [`src/transformers/models/altclip/processing_altclip.py`#L23](../../../../OSS/transformers/src/transformers/models/altclip/processing_altclip.py#L23) | Image/Text processor class for AltCLIP; key declarations: AltCLIPProcessor **Declarations:** `AltCLIPProcessor` (L23). |
| [`tests/models/altclip/__init__.py`](../../../../OSS/transformers/tests/models/altclip/__init__.py) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/altclip/test_modeling_altclip.py`#L49](../../../../OSS/transformers/tests/models/altclip/test_modeling_altclip.py#L49) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `AltCLIPVisionModelTester` (L49), `AltCLIPVisionModelTest` (L124), `AltCLIPTextModelTester` (L195), `AltCLIPTextModelTest` (L275), `AltCLIPModelTester` (L327), `prepare_img` (L387), `AltCLIPModelTest` (L394), `AltCLIPModelIntegrationTest` (L468). |
| [`tests/models/altclip/test_processing_altclip.py`#L25](../../../../OSS/transformers/tests/models/altclip/test_processing_altclip.py#L25) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `AltClipProcessorTest` (L25). |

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
