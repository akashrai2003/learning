# Tools Server Benchmarks

The server combines HTTP/protocol handling with queued generation tasks, slots, model/context lifecycle, token streaming, and cancellation. Read routes alongside task state and server tests. A request is complete only when prompt formatting, decode, response framing, and cancellation behavior agree.

**Scope:** 9 tracked paths. **Pinned snapshot:** 786da85942d2.

## How the files work together

Treat these files as one module: start at a public declaration, entry point, or build target; follow calls/imports through paired implementations and helpers; use tests, fixtures, or consumers to see the behavior contract. Related routes: [Src Context Decode And Memory](src-context-decode-and-memory.md), [Src Tokenizer Sampler And Grammar](src-tokenizer-sampler-and-grammar.md), [Common Core Arguments Chat And Io](common-core-arguments-chat-and-io.md).

For C/C++, read declarations beside definitions and trace ownership across create/use/free. For GPU code, follow type/shape dispatch before launch details. For UI, trace an event through state and the service boundary. File notes identify a symbol or likely role; they are navigation aids, not claims of complete line-by-line review.

## Reading path

1. Inspect build/configuration files to learn target membership, feature flags, and platform constraints.
2. Read the interface and entry point, then follow one representative call/data path across paired source files.
3. Read the narrowest test or fixture and map each assertion to the implementation branch it exercises.
4. Read the remaining checklist by dependency order and note path/type/device or lifetime assumptions.

## Tracked file checklist

Every tracked path assigned to this module appears once. Check each file off as you read it.

- [ ] [tools/server/bench/README.md:L1](../../../../OSS/llama.cpp/tools/server/bench/README.md#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/tools/server/bench/README.md#L1) — Human-facing entry point describing this subproject, workflow, or supported behavior.
- [ ] [tools/server/bench/bench.py:L24](../../../../OSS/llama.cpp/tools/server/bench/bench.py#L24) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/tools/server/bench/bench.py#L24) — Defines or implements main at L24, print at L60.
- [ ] [tools/server/bench/prometheus.yml:L1](../../../../OSS/llama.cpp/tools/server/bench/prometheus.yml#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/tools/server/bench/prometheus.yml#L1) — Configuration or structured metadata consumed by the named build, test, UI, or runtime workflow.
- [ ] [tools/server/bench/requirements.txt:L1](../../../../OSS/llama.cpp/tools/server/bench/requirements.txt#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/tools/server/bench/requirements.txt#L1) — Documentation or explanatory fixture; follow its code links into the implementation.
- [ ] [tools/server/bench/script.js:L28](../../../../OSS/llama.cpp/tools/server/bench/script.js#L28) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/tools/server/bench/script.js#L28) — Defines or implements setup at L28, function at L78.
- [ ] [tools/server/bench/speed-bench/README.md:L1](../../../../OSS/llama.cpp/tools/server/bench/speed-bench/README.md#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/tools/server/bench/speed-bench/README.md#L1) — Human-facing entry point describing this subproject, workflow, or supported behavior.
- [ ] [tools/server/bench/speed-bench/requirements.txt:L1](../../../../OSS/llama.cpp/tools/server/bench/speed-bench/requirements.txt#L1) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/tools/server/bench/speed-bench/requirements.txt#L1) — Documentation or explanatory fixture; follow its code links into the implementation.
- [ ] [tools/server/bench/speed-bench/speed_bench.py:L22](../../../../OSS/llama.cpp/tools/server/bench/speed-bench/speed_bench.py#L22) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/tools/server/bench/speed-bench/speed_bench.py#L22) — Defines or implements Sample at L22, RequestResult at L29.
- [ ] [tools/server/bench/speed-bench/speed_bench_compare.py:L12](../../../../OSS/llama.cpp/tools/server/bench/speed-bench/speed_bench_compare.py#L12) · [pinned upstream](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/tools/server/bench/speed-bench/speed_bench_compare.py#L12) — Defines or implements load_summary at L12, ValueError at L17.

## Contribution practice

Before changing this module, read the exact implementation and callers, preserve local conventions, and update the smallest relevant test. For numeric/backend work, state supported types, shapes, layouts, devices, and correctness evidence. For API/protocol changes, trace compatibility through examples, bindings, server/UI clients, and cleanup/error paths.

[Back to the llama.cpp repo map](../README.md)

<!-- OSS_CURRICULUM_BACKLINKS:v1 -->
## Curriculum connections

These readings connect the implementation in this component to its theory and practice. Use the source line in each reading to follow the same behavior back into code.

### Original readings and projects
- [Week 11: Profiling and the memory hierarchy](../../../originals/edge-inference-roadmap/weeks/week-11.md)

### Combined weekly plans
- [Week 10: Quality evaluation and a stronger serving report](../../../weeks/week-10.md)
