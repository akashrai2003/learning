# Nemotron H model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 7

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/nemotron_h.md`#L26](../../../../OSS/transformers/docs/source/en/model_doc/nemotron_h.md#L26) | Copyright (c) 2026, NVIDIA CORPORATION. All rights reserved. **Headings:** `NemotronH` (L26), `Notes` (L67), `NemotronHConfig` (L71), `NemotronHModel` (L75), `NemotronHForCausalLM` (L80). |
| [`src/transformers/models/nemotron_h/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/nemotron_h/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/nemotron_h/configuration_nemotron_h.py`#L27](../../../../OSS/transformers/src/transformers/models/nemotron_h/configuration_nemotron_h.py#L27) | NemotronH model configuration; key declarations: NemotronHConfig **Declarations:** `NemotronHConfig` (L27). |
| [`src/transformers/models/nemotron_h/modeling_nemotron_h.py`#L56](../../../../OSS/transformers/src/transformers/models/nemotron_h/modeling_nemotron_h.py#L56) | Causal depthwise convolution of a linear attention layer, reading and updating its conv state in `cache`.
Layers list it in `use_kernelized_func`, so that `kernelize` can replace it, e.g. with a runtime that manages
the ; key declarations: NemotronHRMSNormGated, causal_conv1d_update, causal_conv1d_fn, causal_conv1d_forward, apply_mask_to_padding_states, pad_tensor_by_size, reshape_into_chunks, segment_sum **Declarations:** `NemotronHRMSNormGated` (L56), `causal_conv1d_update` (L78), `causal_conv1d_fn` (L98), `causal_conv1d_forward` (L121), `apply_mask_to_padding_states` (L173), `pad_tensor_by_size` (L185), `reshape_into_chunks` (L196), `segment_sum` (L216), `mamba2_selective_state_update` (L237), `mamba2_chunk_scan` (L299), `mamba2_scan_forward` (L407), `mamba2_split_conv1d_scan_combined` (L538) … 12 more top-level declarations. |
| [`src/transformers/models/nemotron_h/modular_nemotron_h.py`#L48](../../../../OSS/transformers/src/transformers/models/nemotron_h/modular_nemotron_h.py#L48) | Modular model source; the repository converter derives one or more standalone modeling/configuration files from this source. Edit and reason from this file, then inspect every generated output the converter updates. **Declarations:** `NemotronHRMSNormGated` (L48), `NemotronHMamba2Mixer` (L52), `NemotronHRMSNorm` (L90), `NemotronHMLP` (L101), `NemotronHExperts` (L113), `NemotronHMoE` (L160), `NemotronHTopkRouter` (L203), `NemotronHAttention` (L207), `NemotronHBlock` (L219), `NemotronHPreTrainedModel` (L281), `NemotronHModel` (L360), `NemotronHForCausalLM` (L441). |
| [`tests/models/nemotron_h/__init__.py`](../../../../OSS/transformers/tests/models/nemotron_h/__init__.py) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/nemotron_h/test_modeling_nemotron_h.py`#L53](../../../../OSS/transformers/tests/models/nemotron_h/test_modeling_nemotron_h.py#L53) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `NemotronHModelTester` (L53), `NemotronHModelTest` (L386), `NemotronHModelIntegrationTest` (L940). |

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
