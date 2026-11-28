# Gemma4 Assistant model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 6

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/gemma4_assistant.md`#L22](../../../../OSS/transformers/docs/source/en/model_doc/gemma4_assistant.md#L22) | Licensed under the Apache License, Version 2.0 (the "License"); **Headings:** `Gemma 4 Assistant` (L22), `Overview` (L24), `Usage examples` (L52), `Gemma4AssistantConfig` (L119), `Gemma4AssistantForCausalLM` (L123). |
| [`src/transformers/models/gemma4_assistant/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/gemma4_assistant/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/gemma4_assistant/configuration_gemma4_assistant.py`#L29](../../../../OSS/transformers/src/transformers/models/gemma4_assistant/configuration_gemma4_assistant.py#L29) | backbone_hidden_size (`int`, defaults to 1536):
    Hidden size of the target model this assistant was trained with.
use_ordered_embeddings (`bool`, defaults to False):
    If True, uses an embedding table ordered for op; key declarations: Gemma4AssistantConfig **Declarations:** `Gemma4AssistantConfig` (L29). |
| [`src/transformers/models/gemma4_assistant/modeling_gemma4_assistant.py`#L33](../../../../OSS/transformers/src/transformers/models/gemma4_assistant/modeling_gemma4_assistant.py#L33) | logits (`torch.Tensor` of shape `(batch_size, sequence_length, config.vocab_size)`):
    Prediction scores of the language modeling head (scores for each vocabulary token before SoftMax).; key declarations: Gemma4AssistantOutput, Gemma4AssistantMaskedEmbedder, Gemma4AssistantPreTrainedModel, Gemma4AssistantForCausalLM **Declarations:** `Gemma4AssistantOutput` (L33), `Gemma4AssistantMaskedEmbedder` (L42), `Gemma4AssistantPreTrainedModel` (L90), `Gemma4AssistantForCausalLM` (L108). |
| [`tests/models/gemma4_assistant/__init__.py`](../../../../OSS/transformers/tests/models/gemma4_assistant/__init__.py) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/gemma4_assistant/test_modeling_gemma4_assistant.py`#L40](../../../../OSS/transformers/tests/models/gemma4_assistant/test_modeling_gemma4_assistant.py#L40) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `Gemma4IntegrationTest` (L40). |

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

**Coverage note:** these 6 paths are assigned to this component at `e5bbd1d6fe33295fa200d34dabfbc20579d249cf`. The ledger confirms repository-path coverage, not that every line of every file has been manually read; generated copies, model fixtures, media, vendored files and translations require the provenance/consumer method described above.
