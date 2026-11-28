# Ibert model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 7

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/ibert.md`#L18](../../../../OSS/transformers/docs/source/en/model_doc/ibert.md#L18) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `I-BERT` (L18), `Overview` (L21), `Resources` (L45), `IBertConfig` (L53), `IBertModel` (L57), `IBertForMaskedLM` (L62). |
| [`src/transformers/models/ibert/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/ibert/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/ibert/configuration_ibert.py`#L26](../../../../OSS/transformers/src/transformers/models/ibert/configuration_ibert.py#L26) | I-BERT configuration; key declarations: IBertConfig **Declarations:** `IBertConfig` (L26). |
| [`src/transformers/models/ibert/modeling_ibert.py`#L46](../../../../OSS/transformers/src/transformers/models/ibert/modeling_ibert.py#L46) | PyTorch I-BERT model.; key declarations: IBertEmbeddings, IBertSelfAttention, IBertSelfOutput, IBertAttention, IBertIntermediate, IBertOutput, IBertLayer, IBertEncoder **Declarations:** `IBertEmbeddings` (L46), `IBertSelfAttention` (L160), `IBertSelfOutput` (L291), `IBertAttention` (L338), `IBertIntermediate` (L366), `IBertOutput` (L400), `IBertLayer` (L447), `IBertEncoder` (L503), `IBertPooler` (L560), `IBertPreTrainedModel` (L577), `IBertModel` (L618), `IBertForMaskedLM` (L725) … 7 more top-level declarations. |
| [`src/transformers/models/ibert/quant_modules.py`#L30](../../../../OSS/transformers/src/transformers/models/ibert/quant_modules.py#L30) | Quantized version of `torch.nn.Embedding`. Adds quantization-specific arguments on top of `torch.nn.Embedding`.

Args:
    weight_bit (`int`, *optional*, defaults to `8`):
        Bitwidth for the quantized weight.
    m; key declarations: QuantEmbedding, QuantAct, QuantLinear, IntGELU, IntSoftmax, IntLayerNorm, get_percentile_min_max, linear_quantize **Declarations:** `QuantEmbedding` (L30), `QuantAct` (L113), `QuantLinear` (L219), `IntGELU` (L299), `IntSoftmax` (L356), `IntLayerNorm` (L427), `get_percentile_min_max` (L528), `linear_quantize` (L564), `symmetric_linear_quantization_params` (L599), `SymmetricQuantFunction` (L631), `floor_ste` (L676), `round_ste` (L690) … 2 more top-level declarations. |
| [`tests/models/ibert/__init__.py`](../../../../OSS/transformers/tests/models/ibert/__init__.py) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/ibert/test_modeling_ibert.py`#L52](../../../../OSS/transformers/tests/models/ibert/test_modeling_ibert.py#L52) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `IBertModelTester` (L52), `IBertModelTest` (L209), `IBertModelIntegrationTest` (L362). |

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
