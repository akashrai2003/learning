# Include / Basalt / Models / Inkling2

**Repository:** Basalt · **Pinned revision:** [`e284ecf934c6`](https://github.com/jesdga95/basalt/tree/e284ecf934c622ba1c358f820cf3c6dba272a3b5) · **Tracked files in this component:** 4

## Responsibility and boundaries

Model-specific code and headers in `include/basalt/models/inkling2`. Keep architecture-specific tensor names, geometry and state in this area; shared loading/serving consumes the adapter/session contract.

The repo-wide architecture and request path are in the [Basalt study README](../README.md). This page is the component file map: read the complete implementation, then trace caller, state, error/cleanup path and closest test/build target.

## File-by-file map

| Tracked path | Declaration / file role |
|---|---|
| [`include/basalt/models/inkling2/dflash2_kernels.hpp:L12`](../../../../OSS/basalt/include/basalt/models/inkling2/dflash2_kernels.hpp#L12) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/include/basalt/models/inkling2/dflash2_kernels.hpp#L12) | Architecture-owned model implementation/interface with entry points `basalt::models::inkling2` (L12), `dflash2_pack_tap_bf16` (L32), `dflash2_pack_tap_q8_1` (L35), `dflash2_split_fc_q8` (L39). Trace adapter, pack geometry, session state and shared engine contract. |
| [`include/basalt/models/inkling2/dspark_kernels.hpp:L14`](../../../../OSS/basalt/include/basalt/models/inkling2/dspark_kernels.hpp#L14) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/include/basalt/models/inkling2/dspark_kernels.hpp#L14) | Architecture-owned model implementation/interface with entry points `basalt::models::inkling2` (L14), `DsMixArgs` (L24), `dspark_mix` (L34), `dspark_block_inputs` (L41). Trace adapter, pack geometry, session state and shared engine contract. |
| [`include/basalt/models/inkling2/kernels.hpp:L17`](../../../../OSS/basalt/include/basalt/models/inkling2/kernels.hpp#L17) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/include/basalt/models/inkling2/kernels.hpp#L17) | Architecture-owned model implementation/interface with entry points `basalt::models::inkling2` (L17), `kv_cache_row_bytes` (L24), `MixStates` (L45), `attnres_mix` (L53). Trace adapter, pack geometry, session state and shared engine contract. |
| [`include/basalt/models/inkling2/prompt_kernels.hpp:L14`](../../../../OSS/basalt/include/basalt/models/inkling2/prompt_kernels.hpp#L14) · [pinned upstream](https://github.com/jesdga95/basalt/blob/e284ecf934c622ba1c358f820cf3c6dba272a3b5/include/basalt/models/inkling2/prompt_kernels.hpp#L14) | Architecture-owned model implementation/interface with entry points `basalt::models::inkling2` (L14), `AttnPromptArgs` (L17), `attention_prompt` (L38), `remap_ids` (L41). Trace adapter, pack geometry, session state and shared engine contract. |

## Study path

1. Write the input/output and state/resource this component owns.
2. Trace one representative call through the next owner; include failures, cancellation, buffer lifetime and async completion.
3. Pair implementation with the nearest tests/fixtures and build target. For CUDA, record the reference, model geometry, parity result and benchmark required by the contributor guide.
4. Return to the [repository traversal](../README.md) and connect this component to model load, prompt/prefill, decode, sampling and response.

## Questions to answer

- Which invariants does this component promise to its caller?
- Who owns each buffer, model state, stream, cache entry or protocol message before and after the call?
- What happens for unsupported geometry/device, missing memory, malformed input, cancellation or partial failure?
- Which regression check protects the contract, and which end-to-end quality/performance check would be needed for a numerical or speed change?

**Coverage ledger:** 4 Git-tracked paths at `e284ecf934c622ba1c358f820cf3c6dba272a3b5` are assigned here. The table is a navigation aid, not a claim that every line or fixture byte has already been read.
