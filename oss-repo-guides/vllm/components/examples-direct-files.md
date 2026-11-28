# Examples

**Repository:** vLLM · **Pinned revision:** [`d9c167204953cfa654e512b96453524f756e64e6`](https://github.com/vllm-project/vllm/tree/d9c167204953cfa654e512b96453524f756e64e6) · **Tracked files:** 35

## Component responsibility

This guide groups the tracked files owned by `examples` (or this directory’s direct files) into one study unit. Read the files as a connected subsystem: locate the public or local entry point, identify the state it creates and mutates, follow calls into adjacent components, and finish at the tests/build/configuration that enforce its contract. The repository-wide process and request path is in the [vLLM traversal README](../README.md).

## File-by-file map

Each row links to a real source line when the file has a discoverable declaration; the name/docstring note helps you choose what to read first. For every implementation file, continue beyond the first symbol to its callers, helpers, error path, and nearest test.

| Tracked file | Entry symbols / file role |
|---|---|
| [`examples/__init__.py`](../../../../OSS/vllm/examples/__init__.py) | Empty package marker; the namespace/package boundary is represented by neighboring implementation modules. |
| [`examples/template_alpaca.jinja#L1`](../../../../OSS/vllm/examples/template_alpaca.jinja#L1) | Prompt/chat template contract; inspect the model tokenizer and parser that consume emitted markers and whitespace. |
| [`examples/template_chatglm.jinja#L1`](../../../../OSS/vllm/examples/template_chatglm.jinja#L1) | Prompt/chat template contract; inspect the model tokenizer and parser that consume emitted markers and whitespace. |
| [`examples/template_chatglm2.jinja#L1`](../../../../OSS/vllm/examples/template_chatglm2.jinja#L1) | Prompt/chat template contract; inspect the model tokenizer and parser that consume emitted markers and whitespace. |
| [`examples/template_chatml.jinja#L1`](../../../../OSS/vllm/examples/template_chatml.jinja#L1) | Prompt/chat template contract; inspect the model tokenizer and parser that consume emitted markers and whitespace. |
| [`examples/template_falcon.jinja#L1`](../../../../OSS/vllm/examples/template_falcon.jinja#L1) | Prompt/chat template contract; inspect the model tokenizer and parser that consume emitted markers and whitespace. |
| [`examples/template_falcon_180b.jinja#L1`](../../../../OSS/vllm/examples/template_falcon_180b.jinja#L1) | Prompt/chat template contract; inspect the model tokenizer and parser that consume emitted markers and whitespace. |
| [`examples/template_inkbot.jinja#L1`](../../../../OSS/vllm/examples/template_inkbot.jinja#L1) | Prompt/chat template contract; inspect the model tokenizer and parser that consume emitted markers and whitespace. |
| [`examples/tool_chat_template_apertus.jinja#L1`](../../../../OSS/vllm/examples/tool_chat_template_apertus.jinja#L1) | Prompt/chat template contract; inspect the model tokenizer and parser that consume emitted markers and whitespace. |
| [`examples/tool_chat_template_deepseekr1.jinja#L1`](../../../../OSS/vllm/examples/tool_chat_template_deepseekr1.jinja#L1) | Prompt/chat template contract; inspect the model tokenizer and parser that consume emitted markers and whitespace. |
| [`examples/tool_chat_template_deepseekv3.jinja#L1`](../../../../OSS/vllm/examples/tool_chat_template_deepseekv3.jinja#L1) | Prompt/chat template contract; inspect the model tokenizer and parser that consume emitted markers and whitespace. |
| [`examples/tool_chat_template_deepseekv31.jinja#L1`](../../../../OSS/vllm/examples/tool_chat_template_deepseekv31.jinja#L1) | Prompt/chat template contract; inspect the model tokenizer and parser that consume emitted markers and whitespace. |
| [`examples/tool_chat_template_functiongemma.jinja#L1`](../../../../OSS/vllm/examples/tool_chat_template_functiongemma.jinja#L1) | Prompt/chat template contract; inspect the model tokenizer and parser that consume emitted markers and whitespace. |
| [`examples/tool_chat_template_gemma3_pythonic.jinja#L1`](../../../../OSS/vllm/examples/tool_chat_template_gemma3_pythonic.jinja#L1) | Prompt/chat template contract; inspect the model tokenizer and parser that consume emitted markers and whitespace. |
| [`examples/tool_chat_template_gemma4.jinja#L1`](../../../../OSS/vllm/examples/tool_chat_template_gemma4.jinja#L1) | Prompt/chat template contract; inspect the model tokenizer and parser that consume emitted markers and whitespace. |
| [`examples/tool_chat_template_glm4.jinja#L1`](../../../../OSS/vllm/examples/tool_chat_template_glm4.jinja#L1) | Prompt/chat template contract; inspect the model tokenizer and parser that consume emitted markers and whitespace. |
| [`examples/tool_chat_template_granite.jinja#L1`](../../../../OSS/vllm/examples/tool_chat_template_granite.jinja#L1) | Prompt/chat template contract; inspect the model tokenizer and parser that consume emitted markers and whitespace. |
| [`examples/tool_chat_template_granite_20b_fc.jinja#L1`](../../../../OSS/vllm/examples/tool_chat_template_granite_20b_fc.jinja#L1) | Prompt/chat template contract; inspect the model tokenizer and parser that consume emitted markers and whitespace. |
| [`examples/tool_chat_template_hermes.jinja#L1`](../../../../OSS/vllm/examples/tool_chat_template_hermes.jinja#L1) | Prompt/chat template contract; inspect the model tokenizer and parser that consume emitted markers and whitespace. |
| [`examples/tool_chat_template_hunyuan_a13b.jinja#L1`](../../../../OSS/vllm/examples/tool_chat_template_hunyuan_a13b.jinja#L1) | Prompt/chat template contract; inspect the model tokenizer and parser that consume emitted markers and whitespace. |
| [`examples/tool_chat_template_internlm2_tool.jinja#L1`](../../../../OSS/vllm/examples/tool_chat_template_internlm2_tool.jinja#L1) | Prompt/chat template contract; inspect the model tokenizer and parser that consume emitted markers and whitespace. |
| [`examples/tool_chat_template_llama3.1_json.jinja#L1`](../../../../OSS/vllm/examples/tool_chat_template_llama3.1_json.jinja#L1) | Prompt/chat template contract; inspect the model tokenizer and parser that consume emitted markers and whitespace. |
| [`examples/tool_chat_template_llama3.2_json.jinja#L1`](../../../../OSS/vllm/examples/tool_chat_template_llama3.2_json.jinja#L1) | Prompt/chat template contract; inspect the model tokenizer and parser that consume emitted markers and whitespace. |
| [`examples/tool_chat_template_llama3.2_pythonic.jinja#L1`](../../../../OSS/vllm/examples/tool_chat_template_llama3.2_pythonic.jinja#L1) | Prompt/chat template contract; inspect the model tokenizer and parser that consume emitted markers and whitespace. |
| [`examples/tool_chat_template_llama4_json.jinja#L1`](../../../../OSS/vllm/examples/tool_chat_template_llama4_json.jinja#L1) | Prompt/chat template contract; inspect the model tokenizer and parser that consume emitted markers and whitespace. |
| [`examples/tool_chat_template_llama4_pythonic.jinja#L1`](../../../../OSS/vllm/examples/tool_chat_template_llama4_pythonic.jinja#L1) | Prompt/chat template contract; inspect the model tokenizer and parser that consume emitted markers and whitespace. |
| [`examples/tool_chat_template_mistral.jinja#L1`](../../../../OSS/vllm/examples/tool_chat_template_mistral.jinja#L1) | Prompt/chat template contract; inspect the model tokenizer and parser that consume emitted markers and whitespace. |
| [`examples/tool_chat_template_mistral3.jinja#L1`](../../../../OSS/vllm/examples/tool_chat_template_mistral3.jinja#L1) | Prompt/chat template contract; inspect the model tokenizer and parser that consume emitted markers and whitespace. |
| [`examples/tool_chat_template_mistral_parallel.jinja#L1`](../../../../OSS/vllm/examples/tool_chat_template_mistral_parallel.jinja#L1) | Prompt/chat template contract; inspect the model tokenizer and parser that consume emitted markers and whitespace. |
| [`examples/tool_chat_template_muse_glimmer.jinja#L1`](../../../../OSS/vllm/examples/tool_chat_template_muse_glimmer.jinja#L1) | Prompt/chat template contract; inspect the model tokenizer and parser that consume emitted markers and whitespace. |
| [`examples/tool_chat_template_phi4_mini.jinja#L1`](../../../../OSS/vllm/examples/tool_chat_template_phi4_mini.jinja#L1) | Prompt/chat template contract; inspect the model tokenizer and parser that consume emitted markers and whitespace. |
| [`examples/tool_chat_template_qwen3coder.jinja#L1`](../../../../OSS/vllm/examples/tool_chat_template_qwen3coder.jinja#L1) | Prompt/chat template contract; inspect the model tokenizer and parser that consume emitted markers and whitespace. |
| [`examples/tool_chat_template_toolace.jinja#L1`](../../../../OSS/vllm/examples/tool_chat_template_toolace.jinja#L1) | Prompt/chat template contract; inspect the model tokenizer and parser that consume emitted markers and whitespace. |
| [`examples/tool_chat_template_xlam_llama.jinja#L1`](../../../../OSS/vllm/examples/tool_chat_template_xlam_llama.jinja#L1) | Prompt/chat template contract; inspect the model tokenizer and parser that consume emitted markers and whitespace. |
| [`examples/tool_chat_template_xlam_qwen.jinja#L1`](../../../../OSS/vllm/examples/tool_chat_template_xlam_qwen.jinja#L1) | Prompt/chat template contract; inspect the model tokenizer and parser that consume emitted markers and whitespace. |

## Read the component as a system

1. Start from the file that accepts the component’s input: route/CLI, engine request, model/config loader, operator wrapper, or build target. Write down the exact input type and which validation belongs here.
2. Follow the main implementation symbol into the next owner. Record state before and after, allocations/ownership, synchronization, errors, and observable output.
3. Pair each behavior with the closest test. For CUDA/native code, also trace Python/custom-op registration, CMake source selection, architecture guards, and fallback behavior.
4. Return to the [repository traversal](../README.md) to connect this local module to the full request lifecycle. Read repository `AGENTS.md` before changing a domain; this guide performs no build or tests.

## Questions to answer while reading

- Which invariant does this component own, and which neighboring layer assumes it?
- What happens for unsupported dtype/shape/device, missing dependency, cancellation, and partial failure?
- Which values are borrowed, copied, persisted, sent over IPC, or freed here?
- Which test fails if its public or cross-process contract changes?

**Coverage ledger:** 35 tracked paths at `d9c167204953cfa654e512b96453524f756e64e6` are assigned to this page. A file is understood only after you have read its full implementation or identified its generated/binary/vendor provenance and followed its producer/consumer.
