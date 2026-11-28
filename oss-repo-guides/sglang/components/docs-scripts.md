# Documentation: scripts

**Scope:** docs/scripts · **Tracked files:** 11 · **Revision:** 0d311f2508d8

Docs pages, recipes, snippets, and assets describe use. Verify behavioral claims against implementation and navigation; cookbook guides often capture one workload/model/platform configuration.

## How the files collaborate

Read page front matter/navigation and snippets with the page that imports them. Convert every command/config example into a source-backed claim by following flags to parser/validation and verify the target platform/model path; docs are versioned interface promises.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 11 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [docs/scripts/check_cookbook_configs.mjs :L1-L25](../../../../OSS/sglang/docs/scripts/check_cookbook_configs.mjs#L1-L25) | .mjs | .mjs file; use component purpose and neighboring imports/build rules/tests to assign exact role. |
| [docs/scripts/export_commands.mjs :L1-L25](../../../../OSS/sglang/docs/scripts/export_commands.mjs#L1-L25) | .mjs | .mjs file; use component purpose and neighboring imports/build rules/tests to assign exact role. |
| [docs/scripts/export_rating_ids.mjs :L1-L25](../../../../OSS/sglang/docs/scripts/export_rating_ids.mjs#L1-L25) | .mjs | .mjs file; use component purpose and neighboring imports/build rules/tests to assign exact role. |
| [docs/scripts/gen_redirects.py :L123-L147](../../../../OSS/sglang/docs/scripts/gen_redirects.py#L123-L147) | .py | doc: Generate Mintlify docs.json redirects from old Sphinx paths to new Mintlify paths. defines: old_url_from_path, new_url_for, list_new_urls, main |
| [docs/scripts/tests/cookbook-commands-snapshot.test.mjs :L1-L25](../../../../OSS/sglang/docs/scripts/tests/cookbook-commands-snapshot.test.mjs#L1-L25) | .mjs | .mjs file; use component purpose and neighboring imports/build rules/tests to assign exact role. |
| [docs/scripts/tests/cookbook-commands.snapshot.json :L1-L25](../../../../OSS/sglang/docs/scripts/tests/cookbook-commands.snapshot.json#L1-L25) | .json | JSON keys: BlackForestLabs/flux.jsx, CircleStone/anima.jsx, Cloudflare/clef.jsx, HY-Nomas/hy-nomas.jsx, HiDream/hidream-o1-image.jsx, IFM/jais-3.jsx, IFM/k2-horizon.jsx, IQuestLab/iquest-q1… |
| [docs/scripts/tests/diffusion-builders.test.mjs :L1-L25](../../../../OSS/sglang/docs/scripts/tests/diffusion-builders.test.mjs#L1-L25) | .mjs | .mjs file; use component purpose and neighboring imports/build rules/tests to assign exact role. |
| [docs/scripts/tests/kandinsky6-config.test.mjs :L1-L25](../../../../OSS/sglang/docs/scripts/tests/kandinsky6-config.test.mjs#L1-L25) | .mjs | .mjs file; use component purpose and neighboring imports/build rules/tests to assign exact role. |
| [docs/scripts/tests/minimax-m25-deployment.test.mjs :L1-L25](../../../../OSS/sglang/docs/scripts/tests/minimax-m25-deployment.test.mjs#L1-L25) | .mjs | .mjs file; use component purpose and neighboring imports/build rules/tests to assign exact role. |
| [docs/scripts/tests/wan-animate-2-config.test.mjs :L1-L25](../../../../OSS/sglang/docs/scripts/tests/wan-animate-2-config.test.mjs#L1-L25) | .mjs | .mjs file; use component purpose and neighboring imports/build rules/tests to assign exact role. |
| [docs/scripts/update_lmsys_sglang_blogs.py :L42-L66](../../../../OSS/sglang/docs/scripts/update_lmsys_sglang_blogs.py#L42-L66) | .py | doc: Sync SGLang-related LMSYS blog cards into index.mdx. defines: BlogPost, build_headers, download_blog_sources, split_frontmatter, first_image_from_body, to_absolute_url, is_relevant, pa… |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
