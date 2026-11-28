# Openai model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 8

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`src/transformers/models/openai/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/openai/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/openai/configuration_openai.py`#L25](../../../../OSS/transformers/src/transformers/models/openai/configuration_openai.py#L25) | OpenAI GPT configuration; key declarations: OpenAIGPTConfig **Declarations:** `OpenAIGPTConfig` (L25). |
| [`src/transformers/models/openai/convert_openai_original_tf_checkpoint_to_pytorch.py`#L30](../../../../OSS/transformers/src/transformers/models/openai/convert_openai_original_tf_checkpoint_to_pytorch.py#L30) | Convert OpenAI GPT checkpoint.; key declarations: load_tf_weights_in_openai_gpt, convert_openai_checkpoint_to_pytorch **Declarations:** `load_tf_weights_in_openai_gpt` (L30), `convert_openai_checkpoint_to_pytorch` (L108). |
| [`src/transformers/models/openai/modeling_openai.py`#L46](../../../../OSS/transformers/src/transformers/models/openai/modeling_openai.py#L46) | PyTorch OpenAI GPT model.; key declarations: Attention, MLP, Block, OpenAIGPTSequenceSummary, OpenAIGPTPreTrainedModel, OpenAIGPTDoubleHeadsModelOutput, OpenAIGPTModel, OpenAIGPTLMHeadModel **Declarations:** `Attention` (L46), `MLP` (L116), `Block` (L131), `OpenAIGPTSequenceSummary` (L157), `OpenAIGPTPreTrainedModel` (L255), `OpenAIGPTDoubleHeadsModelOutput` (L276), `OpenAIGPTModel` (L297), `OpenAIGPTLMHeadModel` (L412), `OpenAIGPTDoubleHeadsModel` (L496), `OpenAIGPTForSequenceClassification` (L613). |
| [`src/transformers/models/openai/tokenization_openai.py`#L28](../../../../OSS/transformers/src/transformers/models/openai/tokenization_openai.py#L28) | Tokenization classes for OpenAI GPT.; key declarations: OpenAIGPTTokenizer **Declarations:** `OpenAIGPTTokenizer` (L28). |
| [`tests/models/openai/__init__.py`](../../../../OSS/transformers/tests/models/openai/__init__.py) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/openai/test_modeling_openai.py`#L39](../../../../OSS/transformers/tests/models/openai/test_modeling_openai.py#L39) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `OpenAIGPTModelTester` (L39), `OpenAIGPTModelTest` (L184), `OPENAIGPTModelLanguageGenerationTest` (L298). |
| [`tests/models/openai/test_tokenization_openai.py`#L25](../../../../OSS/transformers/tests/models/openai/test_tokenization_openai.py#L25) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `OpenAIGPTTokenizationTest` (L25). |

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

**Coverage note:** these 8 paths are assigned to this component at `e5bbd1d6fe33295fa200d34dabfbc20579d249cf`. The ledger confirms repository-path coverage, not that every line of every file has been manually read; generated copies, model fixtures, media, vendored files and translations require the provenance/consumer method described above.
