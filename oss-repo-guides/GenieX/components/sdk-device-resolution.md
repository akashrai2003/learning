# SDK device resolution

**Repository:** GenieX · **Pinned revision:** [`cbc93b313d6524b056d67975b8cc9f1f9977727b`](https://github.com/qualcomm/GenieX/tree/cbc93b313d6524b056d67975b8cc9f1f9977727b) · **Tracked files:** 1

This resolver is the single shared translation from user-facing compute choice to backend-facing device ID and GPU-layer policy. Bindings may help select defaults, but the core resolver is the contract to compare against.

## File

| Source | Role |
|---|---|
| [`sdk/src/device.cpp`](../../../../OSS/GenieX/sdk/src/device.cpp#L1-L160) | Trims/canonicalizes aliases, recognizes explicit device lists, applies plugin-specific coercions, and fills the ABI output struct. |

The input/output contract is in [`geniex.h`](../../../../OSS/GenieX/sdk/include/geniex.h#L356-L433); alias values are in [`power_mode_alias.h`](../../../../OSS/GenieX/sdk/include/power_mode_alias.h#L1-L50). The Python factory uses it through `resolve_device_map` in [`auto.py`](../../../../OSS/GenieX/bindings/python/geniex/auto.py#L83-L127), and the CLI applies chipset defaults before dispatch in [`infer.go`](../../../../OSS/GenieX/cli/cmd/geniex/infer.go#L131-L210).

## Decision flow

1. Reject null input/output, initialize the output to a safe state, and validate `plugin_id` ([`device.cpp:L88-L112`](../../../../OSS/GenieX/sdk/src/device.cpp#L88-L112)).
2. Trim whitespace and lowercase the alias. The accepted simple aliases are `auto`, `cpu`, `gpu`, `npu`, and `hybrid`; explicit device lists such as `HTP0,HTP1` are separately parsed and passed through for llama.cpp ([`device.cpp:L36-L86`](../../../../OSS/GenieX/sdk/src/device.cpp#L36-L86)).
3. Empty input and `auto` select the plugin default. In CPU-only builds the fallback becomes CPU; otherwise it becomes NPU.
4. QAIRT is NPU-only: non-NPU aliases and explicit device lists produce a warning, device ID is set to NPU, and `ngl` is forced to zero.
5. llama.cpp preserves explicit lists. CPU forces zero GPU layers; GPU selects the OpenCL device; NPU selects HTP0; other accepted aliases leave device selection to the backend. `ngl_default` is preserved except where the resolver must force CPU/NPU-only behavior.

## Reason about this as a policy boundary

Do not merge three different choices into one variable:

- **Plugin/runtime:** which engine owns model loading (`llama_cpp` or `qairt`).
- **Compute alias:** what the user asked for (`cpu`, `gpu`, `npu`, `hybrid`, `auto`).
- **Concrete backend device:** what the runtime expects (`HTP0`, `GPUOpenCL`, `NPU`, a device list, or null/default).

The same alias can mean different things for different plugins. A warning is an observable contract: silently coercing to NPU can make a user think a GPU path was used. Likewise, `ngl = -1` has llama.cpp meaning (“all layers”); do not replace it with zero unless the chosen runtime requires CPU/NPU-only execution.

## Read and test plan

- Trace each return branch with a small table: plugin, requested alias, output device, output `ngl`, warning.
- Read the closest policy tests in `cli/internal/config/chipset_test.go` and Python unit tests such as `test_qairt_coerce.py`; do not assume those test the native resolver directly.
- Add cases for case-folding, whitespace, null mode, explicit device lists, CPU-only builds, QAIRT coercion, malformed lists, and output cleanup.
- When interpreting a benchmark, record both requested alias and resolved device. The requested flag alone does not prove which hardware executed the model.
