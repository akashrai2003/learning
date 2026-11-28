# Mamba model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 7

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/mamba.md`#L19](../../../../OSS/transformers/docs/source/en/model_doc/mamba.md#L19) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `Mamba` (L19), `Notes` (L84), `MambaConfig` (L110), `MambaModel` (L114), `MambaLMHeadModel` (L119). |
| [`src/transformers/models/mamba/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/mamba/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/mamba/configuration_mamba.py`#L26](../../../../OSS/transformers/src/transformers/models/mamba/configuration_mamba.py#L26) | MAMBA configuration; key declarations: MambaConfig **Declarations:** `MambaConfig` (L26). |
| [`src/transformers/models/mamba/convert_mamba_ssm_checkpoint_to_pytorch.py`#L52](../../../../OSS/transformers/src/transformers/models/mamba/convert_mamba_ssm_checkpoint_to_pytorch.py#L52) | This script can be used to convert checkpoints provided in the `mamba_ssm` library into the format provided in HuggingFace `transformers`. It depends on the `mamba_ssm` package to be installed.; key declarations: convert_mamba_ssm_checkpoint_to_huggingface_model, validate_converted_model, convert_mamba_checkpoint_file_to_huggingface_model_file **Declarations:** `convert_mamba_ssm_checkpoint_to_huggingface_model` (L52), `validate_converted_model` (L74), `convert_mamba_checkpoint_file_to_huggingface_model_file` (L96). |
| [`src/transformers/models/mamba/modeling_mamba.py`#L49](../../../../OSS/transformers/src/transformers/models/mamba/modeling_mamba.py#L49) | PyTorch MAMBA model.; key declarations: apply_mask_to_padding_states, causal_conv1d_update, causal_conv1d_fn, causal_conv1d_forward, mamba_inner_fn, mamba_selective_state_update, mamba_selective_scan, mamba_scan_forward **Declarations:** `apply_mask_to_padding_states` (L49), `causal_conv1d_update` (L62), `causal_conv1d_fn` (L82), `causal_conv1d_forward` (L105), `mamba_inner_fn` (L158), `mamba_selective_state_update` (L182), `mamba_selective_scan` (L228), `mamba_scan_forward` (L336), `MambaMixer` (L482), `MambaRMSNorm` (L621), `MambaBlock` (L641), `MambaPreTrainedModel` (L669) … 4 more top-level declarations. |
| [`tests/models/mamba/__init__.py`](../../../../OSS/transformers/tests/models/mamba/__init__.py) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/mamba/test_modeling_mamba.py`#L38](../../../../OSS/transformers/tests/models/mamba/test_modeling_mamba.py#L38) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `MambaModelTester` (L38), `MambaModelTest` (L223), `MambaIntegrationTests` (L369). |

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
