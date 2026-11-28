# benchmark: root files

**Scope:** benchmark · **Tracked files:** 2 · **Revision:** 0d311f2508d8

Benchmark harnesses measure selected layers of the system; read workload, warmup, synchronization, device placement and result schema.

## How the files collaborate

Use the path and declaration cues below to locate this group’s entrypoint, contract, implementation, configuration/build inputs and nearest tests. Read these linked files in that order, then use repository-wide search to find call sites and consumers; preserve the state and error boundary described above.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 2 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [benchmark/bench_adaptive_speculative.py :L46-L70](../../../../OSS/sglang/benchmark/bench_adaptive_speculative.py#L46-L70) | .py | doc: Benchmark adaptive speculative decoding against static baselines. defines: build_phase_plan, send_request, run_phase, summarize_phases, main |
| [benchmark/lean_kernel_sweep.py :L44-L68](../../../../OSS/sglang/benchmark/lean_kernel_sweep.py#L44-L68) | .py | doc: Kernel-level Lean vs Standard (SplitK) decode-attention sweep, both GQA head defines: bench, run, main |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
