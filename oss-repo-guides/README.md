# OSS repository learning guides

These guides turn the checkouts in `Desktop/OSS/` into a path from first principles through component internals and contribution work. **Agent-Reach is intentionally excluded.** The other nine repositories are in scope.

## Structure

Each repository gets its own folder:

```text
oss-repo-guides/
  <repo>/
    README.md             # whole-repository architecture, dependency order and traversal
    components/           # one Markdown guide per real component/module
      INDEX.md            # component list and tracked-file assignment
      <component>.md      # file-by-file role, symbols, relationships, tests and study path
```

The number of component guides follows the repository's actual boundaries. Large repositories may need 50–100 or more pages. Each tracked file should be assigned to a component page; that page explains what the file owns and how it connects to its neighbors. Full path inventories are coverage ledgers, while the component explanations provide the learning material. Generated code, binary fixtures, submodules and lockfiles need provenance-aware treatment rather than pretending they are ordinary source files.

Every guide records the checkout commit, links to local files (line ranges for key code), and pins upstream references to the same revision. Repository checkouts are not modified by this documentation work. No build or test is run unless the user asks.

## Repository status

| Repository | Traversal / component work |
|---|---|
| [GenieX](GenieX/README.md) · [component index](GenieX/components/INDEX.md) | 83 semantic component pages for all 609 tracked paths; selected core, FFI and backend flows are hand-written in depth. |
| [PyTorch](pytorch/README.md) | 102 component pages for the 22,407-file tree; subsystem flow, neighboring components and test routes are in the repo README and component pages. |
| [vLLM](vllm/README.md) · [component index](vllm/components/INDEX.md) | 480 component pages for all 9,911 tracked paths; request, scheduler/KV, worker, attention, model-family and kernel paths have focused walkthroughs. |
| [SGLang](sglang/README.md) · [component index](sglang/components/README.md) | 728 component pages covering the 13,126-file tree; code paths, Rust server and link/coverage checks are complete. |
| [llama.cpp](llama.cpp/README.md) | 261 module pages for all 4,815 tracked paths; C/C++, GGML, CUDA, model, tool and UI families are validated. |
| [ExecuTorch](executorch/README.md) · [component index](executorch/components/INDEX.md) | 474 component guides covering all 11,570 tracked paths; EXIR, runtime, portable kernels, serialization, example/QNN/ARM delegate paths have focused walkthroughs. Local links, line ranges and exact-once assignment audit pass. |
| [Transformers](transformers/README.md) · [component index](transformers/components/INDEX.md) | Architecture/loading/generation/training routes plus 682 component guides for all 6,909 tracked paths; family guides pair model implementation, tests, and docs. |
| [Basalt](basalt/README.md) · [component index](basalt/components/INDEX.md) | 140 component pages for all 1,750 tracked paths; request/protocol, adapter/load, memory, dense, CUDA and Python server flows have focused walkthroughs. Exact-once assignment and local-link audits pass. |
| [Strata](Strata/README.md) · [component index](Strata/components/INDEX.md) | 286 semantic component chapters cover all 8,592 tracked paths; engine memory/generation, server/API, Terminal/Control, App Host/Tauri, backend and benchmark paths have focused traversal. Local code-file links, pinned line anchors, exact-once path assignment and local Markdown links are audited. |

The file-to-component map is only the coverage layer. The completion audit checks that all tracked paths are assigned once, that links and line ranges resolve at the pinned revision, and that important components have explanatory data/control-flow notes, neighbors, tests, and practical study steps. A path ledger is not a claim that every source line, fixture byte, or vendor snapshot was read as prose; the guides state those limits and point to provenance/consumers where appropriate.

## Cross-repository language study

Each code-bearing original reading and combined weekly plan links to the component explanations for its exact source files. Referenced component pages link back to the readings and weekly plans. The [cross-repository language paths](LANGUAGE_PATHS.md) connect production Python across PyTorch, Transformers, vLLM, SGLang, and GenieX, and connect C++/CUDA across PyTorch, llama.cpp, ExecuTorch, Basalt, Strata, and vLLM. GenieX itself does not own CUDA kernels; its value is the C ABI, plugin architecture, and multi-language boundary.
