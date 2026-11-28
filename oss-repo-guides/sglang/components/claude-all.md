# .claude: all

**Scope:** .claude · **Tracked files:** 12 · **Revision:** 0d311f2508d8

Repository-local contributor configuration and prompts; check which tools/workflows consume them.

## How the files collaborate

Use the path and declaration cues below to locate this group’s entrypoint, contract, implementation, configuration/build inputs and nearest tests. Read these linked files in that order, then use repository-wide search to find call sites and consumers; preserve the state and error boundary described above.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 12 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [.claude/rules/comment-style.md :L11-L35](../../../../OSS/sglang/.claude/rules/comment-style.md#L11-L35) | .md | Headings: Comment Style; Two modes; Cleanup: what a comment-only diff may remove; What a comment is for; Form and tags |
| [.claude/rules/cookbook-first.md :L1-L21](../../../../OSS/sglang/.claude/rules/cookbook-first.md#L1-L21) | .md | Headings: Serving a model? Read its cookbook page first |
| [.claude/rules/forward-batch-init-new-purity.md :L6-L17](../../../../OSS/sglang/.claude/rules/forward-batch-init-new-purity.md#L6-L17) | .md | Headings: `ForwardBatch.init_new` must not mutate the ScheduleBatch |
| [.claude/rules/general-code-style.md :L6-L19](../../../../OSS/sglang/.claude/rules/general-code-style.md#L6-L19) | .md | Headings: General Code Style |
| [.claude/rules/kernel-benchmark.md :L8-L20](../../../../OSS/sglang/.claude/rules/kernel-benchmark.md#L8-L20) | .md | Headings: Kernel benchmarks; Tools; L2 cache reuse |
| [.claude/rules/modify-component-must-read.md :L1-L12](../../../../OSS/sglang/.claude/rules/modify-component-must-read.md#L1-L12) | .md | Headings: Must-Read Skills Before Modifying Components |
| [.claude/rules/no-dataclasses.md :L6-L23](../../../../OSS/sglang/.claude/rules/no-dataclasses.md#L6-L23) | .md | Headings: Use `msgspec.Struct`, not `@dataclass` |
| [.claude/rules/no-getattr-defensive.md :L6-L30](../../../../OSS/sglang/.claude/rules/no-getattr-defensive.md#L6-L30) | .md | Headings: Don't use `getattr` / `hasattr` for defensive access |
| [.claude/rules/prefer-sgl-eval.md :L1-L25](../../../../OSS/sglang/.claude/rules/prefer-sgl-eval.md#L1-L25) | .md | Headings: Accuracy evals: use sgl-eval |
| [.claude/rules/schedule-batch-out-of-place-mutation.md :L6-L30](../../../../OSS/sglang/.claude/rules/schedule-batch-out-of-place-mutation.md#L6-L30) | .md | Headings: Mutate ScheduleBatch fields out of place; Bad; Good |
| [.claude/rules/unit-test-admission.md :L7-L31](../../../../OSS/sglang/.claude/rules/unit-test-admission.md#L7-L31) | .md | Headings: Unit Test Admission Criteria |
| [.claude/skills](../../../../OSS/sglang/.claude/skills) | [none] | Tracked symlink to ../.agents/skills; follows the shared repository instruction directory. |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
