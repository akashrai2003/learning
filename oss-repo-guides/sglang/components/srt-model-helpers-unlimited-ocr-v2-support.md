# Model helpers: unlimited ocr v2 support

**Scope:** python/sglang/srt/models/unlimited_ocr_v2_support · **Tracked files:** 15 · **Revision:** 0d311f2508d8

Shared model-family helpers; read each helper with its importers, checkpoint conventions, and architecture tests.

## How the files collaborate

Model adapters are selected from model configuration/registry, load checkpoint-specific names and tensor layouts, then compose shared layers and return logits/features through ModelRunner. Pick one architecture and follow config → weight mapping → forward → attention/cache → output head; compare neighboring model tests for the contract that is shared.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 15 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [python/sglang/srt/models/unlimited_ocr_v2_support/__init__.py :L1-L1](../../../../OSS/sglang/python/sglang/srt/models/unlimited_ocr_v2_support/__init__.py#L1-L1) | .py | doc: Unlimited-OCR v2 serving and execution support. |
| [python/sglang/srt/models/unlimited_ocr_v2_support/admission.py :L6-L24](../../../../OSS/sglang/python/sglang/srt/models/unlimited_ocr_v2_support/admission.py#L6-L24) | .py | doc: prefill admission for retained Unlimited-OCR v2 document windows defines: UocrPrefillAdder |
| [python/sglang/srt/models/unlimited_ocr_v2_support/async_shm.py :L32-L56](../../../../OSS/sglang/python/sglang/srt/models/unlimited_ocr_v2_support/async_shm.py#L32-L56) | .py | doc: Materialize shared-memory request data outside the scheduler thread. defines: AsyncShmEntry, AsyncShmStats, _validate_positive, AsyncShmMaterializer, create_async_shm_materializer, _po… |
| [python/sglang/srt/models/unlimited_ocr_v2_support/chat.py :L52-L76](../../../../OSS/sglang/python/sglang/srt/models/unlimited_ocr_v2_support/chat.py#L52-L76) | .py | doc: Serve Unlimited-OCR v2 multi-page documents as a chain of page windows. defines: _is_context_error_message, _is_doc_split_context_error, _PrefetchedStream, _WindowStream, _window_pages… |
| [python/sglang/srt/models/unlimited_ocr_v2_support/crop_transfer.py :L26-L50](../../../../OSS/sglang/python/sglang/srt/models/unlimited_ocr_v2_support/crop_transfer.py#L26-L50) | .py | doc: Pinned host staging and asynchronous crop transfer for Unlimited OCR. defines: CropTransferConfig, CropSignature, CropEntry, RetiredTransfer, PinnedSlot, _read_config, _signature, _sta… |
| [python/sglang/srt/models/unlimited_ocr_v2_support/decode_graph_io.py :L18-L42](../../../../OSS/sglang/python/sglang/srt/models/unlimited_ocr_v2_support/decode_graph_io.py#L18-L42) | .py | doc: Relay Unlimited-OCR decode inputs and outputs through CUDA graphs. defines: UOCRDecodeGraphIO, resolve_uocr_decode_graph_io |
| [python/sglang/srt/models/unlimited_ocr_v2_support/document_prefetch.py :L51-L75](../../../../OSS/sglang/python/sglang/srt/models/unlimited_ocr_v2_support/document_prefetch.py#L51-L75) | .py | doc: Overlap a split document's next window with the one decoding. defines: _after, _is_predecessor, _apply_budget, _token_count, EarlyEmbeddings, DocPrefetch |
| [python/sglang/srt/models/unlimited_ocr_v2_support/document_reuse.py :L71-L95](../../../../OSS/sglang/python/sglang/srt/models/unlimited_ocr_v2_support/document_reuse.py#L71-L95) | .py | doc: Copy-splice KV reuse between Unlimited-OCR document windows. defines: window_reused, is_image_token, PromptPages, parse_prompt, TailCopyPlan, plan_tail_copy, text_tail, tail_ranges … |
| [python/sglang/srt/models/unlimited_ocr_v2_support/document_split.py :L38-L62](../../../../OSS/sglang/python/sglang/srt/models/unlimited_ocr_v2_support/document_split.py#L38-L62) | .py | doc: Split oversized Unlimited-OCR v2 documents into page batches. defines: _normalize_mode, tokens_per_page, count_images, completion_capacity, requested_max_page_tokens, effective_max_pag… |
| [python/sglang/srt/models/unlimited_ocr_v2_support/greedy_graph.py :L21-L45](../../../../OSS/sglang/python/sglang/srt/models/unlimited_ocr_v2_support/greedy_graph.py#L21-L45) | .py | doc: Greedy argmax recorded inside Unlimited-OCR v2 decode CUDA graphs. defines: UocrGreedyGraph |
| [python/sglang/srt/models/unlimited_ocr_v2_support/overlap_release.py :L7-L26](../../../../OSS/sglang/python/sglang/srt/models/unlimited_ocr_v2_support/overlap_release.py#L7-L26) | .py | doc: Release retired overlap snapshots outside the scheduler thread. defines: DeferredOverlapRelease |
| [python/sglang/srt/models/unlimited_ocr_v2_support/request_receiver.py :L17-L41](../../../../OSS/sglang/python/sglang/srt/models/unlimited_ocr_v2_support/request_receiver.py#L17-L41) | .py | doc: bounded host preparation for Unlimited-OCR v2 requests defines: UocrRequestReceiver |
| [python/sglang/srt/models/unlimited_ocr_v2_support/retained_window.py :L10-L24](../../../../OSS/sglang/python/sglang/srt/models/unlimited_ocr_v2_support/retained_window.py#L10-L24) | .py | doc: KV-row holder for a finished Unlimited-OCR document window. defines: RetainedWindow |
| [python/sglang/srt/models/unlimited_ocr_v2_support/scheduler_runtime.py :L50-L74](../../../../OSS/sglang/python/sglang/srt/models/unlimited_ocr_v2_support/scheduler_runtime.py#L50-L74) | .py | doc: Unlimited-OCR v2 scheduler resources and document-window lifecycle defines: _v2_backend, UocrSchedulerRuntime |
| [python/sglang/srt/models/unlimited_ocr_v2_support/window_params.py :L1-L20](../../../../OSS/sglang/python/sglang/srt/models/unlimited_ocr_v2_support/window_params.py#L1-L20) | .py | doc: ``custom_params`` keys of a split-document window (Unlimited-OCR v2). |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
