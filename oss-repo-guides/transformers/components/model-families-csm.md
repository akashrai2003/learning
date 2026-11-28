# Csm model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 11

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/csm.md`#L18](../../../../OSS/transformers/docs/source/en/model_doc/csm.md#L18) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `Csm` (L18), `Overview` (L20), `Usage Tips` (L36), `Without Conversational Context` (L38), `load the model and the processor` (L48), `prepare the inputs` (L52). |
| [`src/transformers/models/csm/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/csm/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/csm/configuration_csm.py`#L29](../../../../OSS/transformers/src/transformers/models/csm/configuration_csm.py#L29) | backbone_hidden_size (`int`, *optional*, defaults to 2048):
    Dimension of the hidden representations of the backbone model used with this depth decoder.

Example:

```python
>>> from transformers import CsmDepthDecode; key declarations: CsmDepthDecoderConfig, CsmConfig **Declarations:** `CsmDepthDecoderConfig` (L29), `CsmConfig` (L89). |
| [`src/transformers/models/csm/convert_csm.py`#L61](../../../../OSS/transformers/src/transformers/models/csm/convert_csm.py#L61) | When you go from the complex ROPE formulation to sin and cos one, you need
to permute the query and key weights (to avoid doing it on the fly); key declarations: permute_for_rope, convert_key, write_model, write_tokenizer, write_processor, main **Declarations:** `permute_for_rope` (L61), `convert_key` (L72), `write_model` (L78), `write_tokenizer` (L233), `write_processor` (L279), `main` (L294). |
| [`src/transformers/models/csm/generation_csm.py`#L42](../../../../OSS/transformers/src/transformers/models/csm/generation_csm.py#L42) | Outputs of CsmForConditionalGeneration.generate.

Args:
    sequences (`torch.LongTensor` of shape `(batch_size, sequence_length)`):
        The generated sequences. The second dimension (sequence_length) is either equal; key declarations: CsmGenerateOutput, CsmGenerationMixin **Declarations:** `CsmGenerateOutput` (L42), `CsmGenerationMixin` (L73). |
| [`src/transformers/models/csm/modeling_csm.py`#L57](../../../../OSS/transformers/src/transformers/models/csm/modeling_csm.py#L57) | loss (`torch.Tensor` of shape `(1,)`, *optional*, returned when `labels` is provided):
    Language modeling loss (for next-token prediction).
logits (`torch.Tensor` of shape `(batch_size, sequence_length, config.vocab_s; key declarations: CsmOutputWithPast, CsmRMSNorm, CsmRotaryEmbedding, CsmMLP, rotate_half, apply_rotary_pos_emb, repeat_kv, eager_attention_forward **Declarations:** `CsmOutputWithPast` (L57), `CsmRMSNorm` (L100), `CsmRotaryEmbedding` (L120), `CsmMLP` (L166), `rotate_half` (L182), `apply_rotary_pos_emb` (L190), `repeat_kv` (L215), `eager_attention_forward` (L227), `CsmAttention` (L253), `CsmDecoderLayer` (L321), `CsmPreTrainedModel` (L371), `CsmDepthDecoderModel` (L400) … 5 more top-level declarations. |
| [`src/transformers/models/csm/modular_csm.py`#L56](../../../../OSS/transformers/src/transformers/models/csm/modular_csm.py#L56) | Modular model source; the repository converter derives one or more standalone modeling/configuration files from this source. Edit and reason from this file, then inspect every generated output the converter updates. **Declarations:** `CsmOutputWithPast` (L56), `CsmRMSNorm` (L99), `CsmRotaryEmbedding` (L103), `CsmMLP` (L107), `CsmAttention` (L111), `CsmDecoderLayer` (L115), `CsmPreTrainedModel` (L125), `CsmDepthDecoderModel` (L154), `CsmCodebooksHead` (L247), `CsmDepthDecoderForCausalLM` (L274), `CsmBackboneModelEmbeddings` (L379), `CsmBackboneModel` (L394) … 1 more top-level declarations. |
| [`src/transformers/models/csm/processing_csm.py`#L37](../../../../OSS/transformers/src/transformers/models/csm/processing_csm.py#L37) | encoded_length_kwargs (`dict[str, Any]`, *optional*):
    Dictionary of keyword arguments used to compute the encoded audio sequence length. This includes parameters
    such as `kernel_sizes`, `strides`, `dilations`, an; key declarations: CsmAudioKwargs, CsmProcessorKwargs, CsmProcessor **Declarations:** `CsmAudioKwargs` (L37), `CsmProcessorKwargs` (L49), `CsmProcessor` (L55). |
| [`tests/models/csm/__init__.py`](../../../../OSS/transformers/tests/models/csm/__init__.py) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/csm/test_modeling_csm.py`#L52](../../../../OSS/transformers/tests/models/csm/test_modeling_csm.py#L52) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `CsmModelTester` (L52), `CsmForConditionalGenerationTest` (L144), `CsmForConditionalGenerationIntegrationTest` (L359). |
| [`tests/models/csm/test_processing_csm.py`#L34](../../../../OSS/transformers/tests/models/csm/test_processing_csm.py#L34) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `CsmProcessorTest` (L34). |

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
