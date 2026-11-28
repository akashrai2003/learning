# Examples / Qualcomm / Scripts

**Repository:** ExecuTorch · **Pinned revision:** [`48afcd7b824eb6e1a8e82c5916699c9a0812fa28`](https://github.com/pytorch/executorch/tree/48afcd7b824eb6e1a8e82c5916699c9a0812fa28) · **Tracked files:** 12

## Component responsibility

This study unit covers `examples/qualcomm/scripts` and the files assigned below. Treat them as a module boundary: start with its public inputs or build entry, identify the graph/runtime/device state it owns, follow the call to the neighboring layer, then read the matching tests. The complete repository flow is in the [ExecuTorch traversal guide](../README.md).

## File-by-file map

Each tracked file is linked to a local code location when it has a readable declaration. The role/symbol cue gives you an entry point; read through callers, helpers, cleanup/error paths and the relevant test before marking a file understood.

| Tracked file | Entry symbol and role |
|---|---|
| [`examples/qualcomm/scripts/README.md#L1`](../../../../OSS/executorch/examples/qualcomm/scripts/README.md#L1) | The following models in two folders can be categorized based on their primary use cases. |
| [`examples/qualcomm/scripts/deeplab_v3.py#L31`](../../../../OSS/executorch/examples/qualcomm/scripts/deeplab_v3.py#L31) | Python module: get_dataset, main, post_process. Trace callers, graph/state ownership, errors, and the nearest test. **Symbols:** `get_dataset` (L31), `main` (L66), `post_process` (L136). |
| [`examples/qualcomm/scripts/edsr.py#L37`](../../../../OSS/executorch/examples/qualcomm/scripts/edsr.py#L37) | Python module: SrDataset, __init__, __getitem__, __len__, _resize_img, get_b100. Trace callers, graph/state ownership, errors, and the nearest test. **Symbols:** `SrDataset` (L37), `__init__` (L38), `__getitem__` (L55), `__len__` (L58), `_resize_img` (L61), `get_b100` (L66), `get_Div2K` (L78), `get_dataset` (L88). |
| [`examples/qualcomm/scripts/export_example.py#L27`](../../../../OSS/executorch/examples/qualcomm/scripts/export_example.py#L27) | Python module: main. Trace callers, graph/state ownership, errors, and the nearest test. **Symbols:** `main` (L27). |
| [`examples/qualcomm/scripts/inception_v3.py#L34`](../../../../OSS/executorch/examples/qualcomm/scripts/inception_v3.py#L34) | Python module: main. Trace callers, graph/state ownership, errors, and the nearest test. **Symbols:** `main` (L34). |
| [`examples/qualcomm/scripts/inception_v4.py#L33`](../../../../OSS/executorch/examples/qualcomm/scripts/inception_v4.py#L33) | Python module: main. Trace callers, graph/state ownership, errors, and the nearest test. **Symbols:** `main` (L33). |
| [`examples/qualcomm/scripts/install_requirement.sh#L1`](../../../../OSS/executorch/examples/qualcomm/scripts/install_requirement.sh#L1) | Tracked support artifact; determine whether it is generated, data, fixture, vendor material or source, then follow its producer and consumer. |
| [`examples/qualcomm/scripts/mobilebert_fine_tune.py#L36`](../../../../OSS/executorch/examples/qualcomm/scripts/mobilebert_fine_tune.py#L36) | Python module: evaluate, accuracy_per_class, get_dataset, get_fine_tuned_mobilebert, main, calibrator. Trace callers, graph/state ownership, errors, and the nearest test. **Symbols:** `evaluate` (L36), `accuracy_per_class` (L55), `get_dataset` (L69), `get_fine_tuned_mobilebert` (L88), `main` (L225), `calibrator` (L254). |
| [`examples/qualcomm/scripts/mobilenet_v2.py#L34`](../../../../OSS/executorch/examples/qualcomm/scripts/mobilenet_v2.py#L34) | Python module: main. Trace callers, graph/state ownership, errors, and the nearest test. **Symbols:** `main` (L34). |
| [`examples/qualcomm/scripts/mobilenet_v3.py#L36`](../../../../OSS/executorch/examples/qualcomm/scripts/mobilenet_v3.py#L36) | Python module: main. Trace callers, graph/state ownership, errors, and the nearest test. **Symbols:** `main` (L36). |
| [`examples/qualcomm/scripts/torchvision_vit.py#L37`](../../../../OSS/executorch/examples/qualcomm/scripts/torchvision_vit.py#L37) | Python module: _in_projection_packed_custom, PermuteInProjectionPacked, main. Trace callers, graph/state ownership, errors, and the nearest test. **Symbols:** `_in_projection_packed_custom` (L37), `PermuteInProjectionPacked` (L74), `main` (L84). |
| [`examples/qualcomm/scripts/wav2letter.py#L27`](../../../../OSS/executorch/examples/qualcomm/scripts/wav2letter.py#L27) | Python module: Conv2D, __init__, forward, get_dataset, collate_fun, eval_metric. Trace callers, graph/state ownership, errors, and the nearest test. **Symbols:** `Conv2D` (L27), `__init__` (L28), `forward` (L43), `get_dataset` (L47), `collate_fun` (L51), `eval_metric` (L81), `parse` (L84), `main` (L98). |

## How to learn this module

1. Identify the input contract: model graph, exported program, serialized buffer, runtime value, delegate request, build option, or test fixture.
2. Follow one representative operation through this module. Record data layout, dtype, device, memory ownership, error propagation, and whether control returns to Python, the portable runtime, or a delegated backend.
3. Pair implementation with its closest test and docs. For generated files, locate the generator; for binary/model artifacts, identify the producer and consumer.
4. Compare the local path with the repository-wide diagram in the [traversal guide](../README.md), then write one invariant and one smallest contribution-sized exercise. No build or test is run as part of this guide.

## Questions to answer

- Which layer owns this decision and which layer only executes it?
- What representation crosses the boundary, and who owns/frees each buffer?
- What fallback or error is selected when an operator/backend/target is unsupported?
- Which test demonstrates the behavior on the actual public or runtime path?

**Coverage ledger:** 12 Git-tracked paths at `48afcd7b824eb6e1a8e82c5916699c9a0812fa28` are assigned to this component. The ledger is not evidence that every source line or binary byte was reviewed.
