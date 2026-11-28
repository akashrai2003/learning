# benchmark: ocr

**Scope:** benchmark/ocr · **Tracked files:** 4 · **Revision:** 0d311f2508d8

Benchmark harnesses measure selected layers of the system; read workload, warmup, synchronization, device placement and result schema.

## How the files collaborate

Trace workload construction → warmup → timed region → synchronization → aggregation/output. Identify whether the result includes tokenization, queueing, prefill, decode, streaming and transport; benchmark comparisons are meaningful only when workload, model and measurement boundary match.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 4 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [benchmark/ocr/README.md :L1-L25](../../../../OSS/sglang/benchmark/ocr/README.md#L1-L25) | .md | Headings: OCR Accuracy Benchmark; Setup; Step 0 (one-time): download olmOCR-bench including PDFs (~2 GB via Git LFS); This places bench_data/ (7 JSONL files + pdfs/ directory) under ./olmOC… |
| [benchmark/ocr/bench_sglang.py :L92-L116](../../../../OSS/sglang/benchmark/ocr/bench_sglang.py#L92-L116) | .py | doc: Benchmark DeepSeek-OCR-2 (and similar OCR VLMs) on olmOCR-bench via a running sglang server. defines: BenchArgs, preflight_check, pdf_page_to_base64_png, run_ocr_request, load_jsonl_sp… |
| [benchmark/ocr/eval_utils.py :L36-L60](../../../../OSS/sglang/benchmark/ocr/eval_utils.py#L36-L60) | .py | doc: Evaluation utilities for the OCR benchmark (olmOCR-bench test classes). defines: normalize_text, strip_markdown, fuzzy_contains, exact_contains, _get_words_slice, eval_text_presence, e… |
| [benchmark/ocr/generate_report.py :L43-L67](../../../../OSS/sglang/benchmark/ocr/generate_report.py#L43-L67) | .py | doc: Generate a self-contained HTML verification report from olmOCR-bench results. defines: _ocr_to_html, _latex_to_display, _render_sample, generate_report, main |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
