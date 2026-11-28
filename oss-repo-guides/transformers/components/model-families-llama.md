# Llama model family

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 9

## Component responsibility

This family folder is the self-contained architecture adapter: configuration and optional processor/tokenizer files describe checkpoint inputs; modeling files translate checkpoint tensors into Transformers modules and define forward/output behavior; family tests and model documentation state the expected contract. The Auto registry connects model_type/architecture metadata to the exported class.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`docs/source/en/model_doc/llama.md`#L26](../../../../OSS/transformers/docs/source/en/model_doc/llama.md#L26) | Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file except in compliance with **Headings:** `Llama` (L26), `pip install torchao` (L83), `Notes` (L115), `LlamaConfig` (L119), `LlamaTokenizer` (L123), `LlamaTokenizerFast` (L130). |
| [`src/transformers/models/llama/__init__.py`#L1](../../../../OSS/transformers/src/transformers/models/llama/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/models/llama/configuration_llama.py`#L31](../../../../OSS/transformers/src/transformers/models/llama/configuration_llama.py#L31) | LLaMA model configuration; key declarations: LlamaConfig **Declarations:** `LlamaConfig` (L31). |
| [`src/transformers/models/llama/convert_llama_weights_to_hf.py`#L166](../../../../OSS/transformers/src/transformers/models/llama/convert_llama_weights_to_hf.py#L166) | Python implementation/support module; key declarations: is_llama_3, compute_intermediate_size, read_json, write_json, write_model, Llama3Converter, write_tokenizer, main **Declarations:** `is_llama_3` (L166), `compute_intermediate_size` (L170), `read_json` (L174), `write_json` (L179), `write_model` (L184), `Llama3Converter` (L436), `write_tokenizer` (L492), `main` (L522). |
| [`src/transformers/models/llama/modeling_llama.py`#L53](../../../../OSS/transformers/src/transformers/models/llama/modeling_llama.py#L53) | Rotates half the hidden dims of the input.; key declarations: LlamaRMSNorm, LlamaRotaryEmbedding, rotate_half, apply_rotary_pos_emb, LlamaMLP, repeat_kv, eager_attention_forward, LlamaAttention **Declarations:** `LlamaRMSNorm` (L53), `LlamaRotaryEmbedding` (L73), `rotate_half` (L119), `apply_rotary_pos_emb` (L127), `LlamaMLP` (L152), `repeat_kv` (L168), `eager_attention_forward` (L180), `LlamaAttention` (L206), `LlamaDecoderLayer` (L274), `LlamaPreTrainedModel` (L319), `LlamaModel` (L337), `LlamaForCausalLM` (L412) … 3 more top-level declarations. |
| [`src/transformers/models/llama/tokenization_llama.py`#L39](../../../../OSS/transformers/src/transformers/models/llama/tokenization_llama.py#L39) | Construct a Llama tokenizer. Based on byte-level Byte-Pair-Encoding.

This uses notably ByteFallback and no normalization.

```python
>>> from transformers import LlamaTokenizer

>>> tokenizer = LlamaTokenizer.from_pretr; key declarations: LlamaTokenizer **Declarations:** `LlamaTokenizer` (L39). |
| [`tests/models/llama/__init__.py`](../../../../OSS/transformers/tests/models/llama/__init__.py) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/models/llama/test_modeling_llama.py`#L47](../../../../OSS/transformers/tests/models/llama/test_modeling_llama.py#L47) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `LlamaModelTester` (L47), `LlamaModelTest` (L53), `LlamaIntegrationTest` (L66), `Mask4DTestHard` (L336). |
| [`tests/models/llama/test_tokenization_llama.py`#L13](../../../../OSS/transformers/tests/models/llama/test_tokenization_llama.py#L13) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `LlamaTokenizationTest` (L13). |

## Walk one Llama forward pass

At this revision, [`LlamaConfig`](../../../../OSS/transformers/src/transformers/models/llama/configuration_llama.py#L31) sets vocabulary/hidden/intermediate sizes, layer and attention-head counts, optional grouped key/value heads, RoPE parameters, normalization epsilon, bias choices, and cache defaults. Its `__post_init__` derives `head_dim` and defaults `num_key_value_heads` to `num_attention_heads`; `validate_architecture` checks hidden-size/head divisibility. Put actual checkpoint values beside these fields before computing any tensor shapes.

The model code is organized so the main computation can be read top to bottom:

1. [`LlamaModel.forward`](../../../../OSS/transformers/src/transformers/models/llama/modeling_llama.py#L358) requires exactly one of `input_ids` or `inputs_embeds`. It embeds token IDs if needed, creates a `DynamicCache` when caching is enabled and no cache was passed, derives missing positions from the cache's seen sequence length, and builds a causal mask.
2. The model computes rotary cosine/sine embeddings once for the current positions, then runs the configured `LlamaDecoderLayer` stack and applies the final RMS norm. The returned `BaseModelOutputWithPast` carries hidden states and the cache. Track whether prompt prefill or incremental decode is running: the cache changes both how many positions are fed and the position offset.
3. Each [`LlamaDecoderLayer`](../../../../OSS/transformers/src/transformers/models/llama/modeling_llama.py#L274) is pre-norm with two residual additions: RMSNorm → self-attention → residual, then RMSNorm → gated MLP → residual. The norm implementation accumulates the mean-square in float32 and casts back to the incoming hidden-state dtype before applying the learned weight ([`LlamaRMSNorm`](../../../../OSS/transformers/src/transformers/models/llama/modeling_llama.py#L53)).
4. [`LlamaAttention`](../../../../OSS/transformers/src/transformers/models/llama/modeling_llama.py#L206) projects query heads separately from key/value heads. It reshapes to head dimensions, applies RoPE to Q/K, appends K/V to the layer-indexed cache, asks `ALL_ATTENTION_FUNCTIONS` for the configured attention backend, merges heads, and applies `o_proj`. With grouped-query attention, `num_attention_heads / num_key_value_heads` is the group ratio; the eager path's [`repeat_kv`](../../../../OSS/transformers/src/transformers/models/llama/modeling_llama.py#L168) expands K/V groups for attention, while optimized backends can have their own implementation.
5. [`LlamaMLP`](../../../../OSS/transformers/src/transformers/models/llama/modeling_llama.py#L152) uses separate gate/up projections and a down projection: `down_proj(activation(gate_proj(x)) * up_proj(x))`. The activation name comes from config (`silu` in the base config). Compare the intermediate tensor width with `intermediate_size` and check the weight names in the checkpoint converter.
6. [`LlamaForCausalLM.forward`](../../../../OSS/transformers/src/transformers/models/llama/modeling_llama.py#L430) delegates to `LlamaModel`, optionally retains only selected sequence positions for logits, projects hidden states through `lm_head`, computes a loss when labels are supplied, and returns `CausalLMOutputWithPast`. Its `GenerationMixin` inheritance connects this forward contract to the shared generation path; the family still owns its input, cache, and output details.

### From tokenizer and checkpoint to model parameters

[`LlamaTokenizer`](../../../../OSS/transformers/src/transformers/models/llama/tokenization_llama.py#L39) is byte-level BPE with byte fallback and no normalization. Learn the exact tokenizer JSON/vocabulary/merges and special-token configuration for the checkpoint you choose; same architecture does not imply identical prompt/chat-template assets. [`convert_llama_weights_to_hf.py`](../../../../OSS/transformers/src/transformers/models/llama/convert_llama_weights_to_hf.py#L166) converts the original checkpoint layout and tokenizer data, so trace a few tensor names through `write_model` and the converter class before assuming source names match `state_dict` names.

For each family test, identify whether it checks shapes, cache parity, mask layouts, serialization, tokenizer IDs, or a downloaded integration checkpoint. [`LlamaModelTester`](../../../../OSS/transformers/tests/models/llama/test_modeling_llama.py#L47) is the tiny-config harness; [`Mask4DTestHard`](../../../../OSS/transformers/tests/models/llama/test_modeling_llama.py#L336) protects attention-mask edge behavior. The model docs describe supported checkpoints and backend/quantization examples, but source, checkpoint metadata, and tests together determine the actual contract.

### Llama study drills

- For a concrete config, compute `head_dim`, Q width, K/V width, and the number of K/V repetitions. Follow these shapes through projection, RoPE, cache, attention output, and `o_proj`.
- Write down the cache length and `position_ids` for a prompt prefill followed by one-token decode. Trace the mask and cache update in both steps.
- Compare eager attention with an enabled optimized backend. Find where dispatch occurs and what the backend contract receives; do not assume the eager helper is always used.
- Follow a converted checkpoint tensor through any split/concat/transpose into a Llama parameter. Relate the final parameter to a named projection in `forward` and to a regression test.
- Compare `LlamaModel` hidden-state output with `LlamaForCausalLM` logits/loss; identify which class the Auto causal-LM mapping selects.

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
