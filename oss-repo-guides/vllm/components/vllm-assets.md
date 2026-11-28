# Vllm / Assets

**Repository:** vLLM · **Pinned revision:** [`d9c167204953cfa654e512b96453524f756e64e6`](https://github.com/vllm-project/vllm/tree/d9c167204953cfa654e512b96453524f756e64e6) · **Tracked files:** 5

## Component responsibility

This guide groups the tracked files owned by `vllm/assets` (or this directory’s direct files) into one study unit. Read the files as a connected subsystem: locate the public or local entry point, identify the state it creates and mutates, follow calls into adjacent components, and finish at the tests/build/configuration that enforce its contract. The repository-wide process and request path is in the [vLLM traversal README](../README.md).

## File-by-file map

Each row links to a real source line when the file has a discoverable declaration; the name/docstring note helps you choose what to read first. For every implementation file, continue beyond the first symbol to its callers, helpers, error path, and nearest test.

| Tracked file | Entry symbols / file role |
|---|---|
| [`vllm/assets/__init__.py`](../../../../OSS/vllm/vllm/assets/__init__.py) | Empty package marker; the namespace/package boundary is represented by neighboring implementation modules. |
| [`vllm/assets/audio.py#L21`](../../../../OSS/vllm/vllm/assets/audio.py#L21) | Python implementation module: AudioAsset, filename, audio_and_sample_rate, get_local_path, url. Trace its callers, state owner, return contract, and nearest test. **Symbols:** `AudioAsset` (L21), `filename` (L25), `audio_and_sample_rate` (L29), `get_local_path` (L33), `url` (L37). |
| [`vllm/assets/base.py#L13`](../../../../OSS/vllm/vllm/assets/base.py#L13) | Get the path to the cache for storing downloaded assets. **Symbols:** `get_cache_dir` (L13), `get_vllm_public_assets` (L22). |
| [`vllm/assets/image.py#L33`](../../../../OSS/vllm/vllm/assets/image.py#L33) | Python implementation module: ImageAsset, get_path, pil_image, pil_image_ext, image_embeds, read_bytes. Trace its callers, state owner, return contract, and nearest test. **Symbols:** `ImageAsset` (L33), `get_path` (L36), `pil_image` (L43), `pil_image_ext` (L46), `image_embeds` (L51), `read_bytes` (L56). |
| [`vllm/assets/video.py#L18`](../../../../OSS/vllm/vllm/assets/video.py#L18) | Download and open an image from huggingface **Symbols:** `_sample_frame_indices` (L18), `download_video_asset` (L23), `video_to_ndarrays` (L42), `video_to_pil_images_list` (L74), `video_get_metadata` (L79), `VideoAsset` (L111), `filename` (L120), `video_path` (L124). |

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

**Coverage ledger:** 5 tracked paths at `d9c167204953cfa654e512b96453524f756e64e6` are assigned to this page. A file is understood only after you have read its full implementation or identified its generated/binary/vendor provenance and followed its producer/consumer.
