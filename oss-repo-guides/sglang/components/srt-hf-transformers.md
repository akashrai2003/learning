# SRT hf transformers

**Scope:** python/sglang/srt/hf_transformers · **Tracked files:** 7 · **Revision:** 0d311f2508d8

SRT subsystem; follow public entry points into state owners, shared contracts and registered tests.

## How the files collaborate

Use the path and declaration cues below to locate this group’s entrypoint, contract, implementation, configuration/build inputs and nearest tests. Read these linked files in that order, then use repository-wide search to find call sites and consumers; preserve the state and error boundary described above.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 7 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [python/sglang/srt/hf_transformers/__init__.py :L1-L25](../../../../OSS/sglang/python/sglang/srt/hf_transformers/__init__.py#L1-L25) | .py | doc: Hugging Face Transformers utilities. |
| [python/sglang/srt/hf_transformers/common.py :L358-L382](../../../../OSS/sglang/python/sglang/srt/hf_transformers/common.py#L358-L382) | .py | doc: Shared helpers used by config, tokenizer, and processor modules. defines: download_from_hf, resolve_runai_obj_uri, _resolve_local_or_cached_file, _cached_file_exists, _remote_file_exis… |
| [python/sglang/srt/hf_transformers/config.py :L59-L83](../../../../OSS/sglang/python/sglang/srt/hf_transformers/config.py#L59-L83) | .py | doc: Config loading utilities. defines: _set_architectures, _apply_deepseek_ocr_overrides, _gemma4_attention_shapes, _apply_gemma4_attention_overrides, _try_load_speculators_qwen3_dense_con… |
| [python/sglang/srt/hf_transformers/gguf_native.py :L44-L68](../../../../OSS/sglang/python/sglang/srt/hf_transformers/gguf_native.py#L44-L68) | .py | doc: Reading config and tokenizer from a GGUF whose architecture transformers lacks. defines: read_gguf_architecture, has_native_gguf_support, build_gguf_config, build_gguf_generation_confi… |
| [python/sglang/srt/hf_transformers/mistral_utils.py :L22-L46](../../../../OSS/sglang/python/sglang/srt/hf_transformers/mistral_utils.py#L22-L46) | .py | defines: adapt_config_dict, _remap_mistral_vision_args, _remap_mistral_yarn_args, _remap_general_mistral_args, _remap_mistral_quantization_args, _remap_mistral_audio_args, _remap_moe_args, … |
| [python/sglang/srt/hf_transformers/processor.py :L62-L86](../../../../OSS/sglang/python/sglang/srt/hf_transformers/processor.py#L62-L86) | .py | doc: Processor loading utilities. defines: _normalize_image_processor_backend, _apply_image_processor_backend, _build_processor_manually, _get_minimax_m31_processor, get_processor, _load_fa… |
| [python/sglang/srt/hf_transformers/tokenizer.py :L56-L80](../../../../OSS/sglang/python/sglang/srt/hf_transformers/tokenizer.py#L56-L80) | .py | doc: Tokenizer loading utilities. defines: _load_tokenizer_by_declared_class, TokenizerWarningsFilter, _install_tokenizer_warnings_filter, _resolve_tokenizer_name, _auto_tokenizer_from_pret… |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
