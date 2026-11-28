# Rust workspace: sglang-radix-tree

**Scope:** rust/sglang-radix-tree · **Tracked files:** 24 · **Revision:** 0d311f2508d8

Rust crate/workspace files define API types, server processing, message ownership, async tasks, code generation and parity tests. Read crate manifests and module roots before tracing handlers.

## How the files collaborate

Start at the crate manifest and module root, follow API/schema types into handler/processor logic, then trace Tokio task/channel ownership and error conversion to response. Generated code must be traced back to its schema/generator. Read unit and integration/parity tests together to preserve the wire contract.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 24 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [rust/sglang-radix-tree/.gitignore :L1-L1](../../../../OSS/sglang/rust/sglang-radix-tree/.gitignore#L1-L1) | [none] | extensionless file; use component purpose and neighboring imports/build rules/tests to assign exact role. |
| [rust/sglang-radix-tree/Cargo.lock :L1-L25](../../../../OSS/sglang/rust/sglang-radix-tree/Cargo.lock#L1-L25) | .lock | .lock file; use component purpose and neighboring imports/build rules/tests to assign exact role. |
| [rust/sglang-radix-tree/Cargo.toml :L1-L25](../../../../OSS/sglang/rust/sglang-radix-tree/Cargo.toml#L1-L25) | .toml | Config sections/keys: package, package.metadata.sglang, lib, workspace, dependencies, target.'cfg(all(target_arch = "aarch64", target_os = "linux"))'.dependencies, features, profile.ci |
| [rust/sglang-radix-tree/README.md :L1-L25](../../../../OSS/sglang/rust/sglang-radix-tree/README.md#L1-L25) | .md | Headings: sglang-radix-tree; Usage; Use the Python implementation instead:; Development; Build (libtorch from the installed torch package): |
| [rust/sglang-radix-tree/src/cache_action.rs :L9-L33](../../../../OSS/sglang/rust/sglang-radix-tree/src/cache_action.rs#L9-L33) | .rs | Rust declarations: CacheAction, tag, requires_insert_barrier, into_py_tagged, as_any, CacheActions, tag, into_py_tagged, as_any, FreeDeviceKV |
| [rust/sglang-radix-tree/src/components/full.rs :L20-L44](../../../../OSS/sglang/rust/sglang-radix-tree/src/components/full.rs#L20-L44) | .rs | Rust declarations: FullComponent, component_type, family, create_match_validator, finalize_match_result_in_tree_core, redistribute_on_node_split, evict_component, eviction_priority, evict_d… |
| [rust/sglang-radix-tree/src/components/mamba.rs :L24-L48](../../../../OSS/sglang/rust/sglang-radix-tree/src/components/mamba.rs#L24-L48) | .rs | Rust declarations: MambaComponent, new, cost_mark_used_, cost_forget_gains_, cost_priority_, cost_refresh_priority_, cost_begin_walk_, cost_is_candidate_, cost_pop_, cost_next_node_ |
| [rust/sglang-radix-tree/src/components/mod.rs :L14-L38](../../../../OSS/sglang/rust/sglang-radix-tree/src/components/mod.rs#L14-L38) | .rs | Rust declarations: full, mamba, swa, node_has_component_data, all_values_flatten, TreeComponent, component_type, family, reclaimable_value_len, on_node_removed |
| [rust/sglang-radix-tree/src/components/swa.rs :L26-L50](../../../../OSS/sglang/rust/sglang-radix-tree/src/components/swa.rs#L26-L50) | .rs | Rust declarations: SwaComponent, new, maybe_split_leaf_for_swa_lock_, has_value, lock_ref, inc_lock_ref, dec_lock_ref, swa_uuid, collect_unbacked_swa_nodes_, collect_unbacked_swa_nodes_in_w… |
| [rust/sglang-radix-tree/src/lib.rs :L18-L28](../../../../OSS/sglang/rust/sglang-radix-tree/src/lib.rs#L18-L28) | .rs | Rust declarations: cache_action, components, node, python_bindings, test_utils, unified_lru_list, unified_tree_core |
| [rust/sglang-radix-tree/src/node.rs :L19-L43](../../../../OSS/sglang/rust/sglang-radix-tree/src/node.rs#L19-L43) | .rs | Rust declarations: KeyNamespaceData, KeyNamespace, KeyNamespaceRef, key_namespace_hash, new, to_owned, eq, hash, new, as_ref |
| [rust/sglang-radix-tree/src/python_bindings.rs :L30-L54](../../../../OSS/sglang/rust/sglang-radix-tree/src/python_bindings.rs#L30-L54) | .rs | Rust declarations: catch_native_panic, parse_component_type, parse_family, parse_evict_layer, node_access_error, tree_core_runtime_error, tree_core_assertion_error, component_type_to_u8, Py… |
| [rust/sglang-radix-tree/src/python_bindings/cache_action.rs :L11-L35](../../../../OSS/sglang/rust/sglang-radix-tree/src/python_bindings/cache_action.rs#L11-L35) | .rs | Rust declarations: into_py_tagged, into_py_tagged, into_py_tagged, into_py_tagged, into_py_tagged, into_py_tagged, into_py_tagged, into_py_tagged, into_py_tagged, into_py_tagged |
| [rust/sglang-radix-tree/src/tests/components/base.rs :L11-L35](../../../../OSS/sglang/rust/sglang-radix-tree/src/tests/components/base.rs#L11-L35) | .rs | Rust declarations: DefaultComponentForTest, default, component_type, family, reclaimable_value_len, on_node_removed, create_match_validator, redistribute_on_node_split, evict_component, evi… |
| [rust/sglang-radix-tree/src/tests/components/full.rs :L7-L31](../../../../OSS/sglang/rust/sglang-radix-tree/src/tests/components/full.rs#L7-L31) | .rs | Rust declarations: core, dec_params, set_value_no_check, eviction_priority_is_lower_for_leaf_than_internal, evict_walk_setup, match_params, insert, tracker, frees, evict_walk_pops_leaves_lo… |
| [rust/sglang-radix-tree/src/tests/components/mamba.rs :L6-L30](../../../../OSS/sglang/rust/sglang-radix-tree/src/tests/components/mamba.rs#L6-L30) | .rs | Rust declarations: mamba_core, mamba_core_with_cap, mamba_core_with_chunk, hybrid_lock_core, insert_params_mamba, match_params, two_node_path, mamba_component, chain, set_mamba_device |
| [rust/sglang-radix-tree/src/tests/components/swa.rs :L12-L36](../../../../OSS/sglang/rust/sglang-radix-tree/src/tests/components/swa.rs#L12-L36) | .rs | Rust declarations: swa_window_ranges_coalesce_clip_and_stop_only_without_full, swa_window_attach_splits_both_edges_preserving_full_and_pending_actions, swa_window_attach_under_lock_restamps… |
| [rust/sglang-radix-tree/src/tests/node.rs :L13-L37](../../../../OSS/sglang/rust/sglang-radix-tree/src/tests/node.rs#L13-L37) | .rs | Rust declarations: ByteCountingHasher, finish, write, CountedKey, as_ref, borrow, from, Atom, key_from, hash_words |
| [rust/sglang-radix-tree/src/tests/test_utils.rs :L10-L34](../../../../OSS/sglang/rust/sglang-radix-tree/src/tests/test_utils.rs#L10-L34) | .rs | Rust declarations: matched_device_indices, accumulate_step, action_kinds, expect_action |
| [rust/sglang-radix-tree/src/tests/unified_lru_list.rs :L4-L28](../../../../OSS/sglang/rust/sglang-radix-tree/src/tests/unified_lru_list.rs#L4-L28) | .rs | Rust declarations: order, fresh_list_reads_are_empty, insert_mru_orders_most_recent_first, insert_mru_panics_when_already_a_member, remove_node_updates_membership_immediately, remove_node_p… |
| [rust/sglang-radix-tree/src/tests/unified_tree_core.rs :L12-L36](../../../../OSS/sglang/rust/sglang-radix-tree/src/tests/unified_tree_core.rs#L12-L36) | .rs | Rust declarations: core, add_leaf, component_size_adjustment_tracks_changed_backing_through_locks_and_eviction, component_size_adjustment_errors_preserve_both_ledgers, component_size_adjust… |
| [rust/sglang-radix-tree/src/unified_lru_list.rs :L15-L39](../../../../OSS/sglang/rust/sglang-radix-tree/src/unified_lru_list.rs#L15-L39) | .rs | Rust declarations: CellId, Cell, UnifiedLRUList, new, add_node_after_, add_node_, remove_node_, cell_of_, node_of_, cell_ |
| [rust/sglang-radix-tree/src/unified_tree_core.rs :L51-L75](../../../../OSS/sglang/rust/sglang-radix-tree/src/unified_tree_core.rs#L51-L75) | .rs | Rust declarations: next_coexist_reclaim_digest, TreePathNodeInfo, IncLockRefResult, set_lock_uuid, to_dec_params, DecLockRefParams, get_lock_uuid, DecLockRefResult, MatchResult, MatchPrefix… |
| [rust/sglang-radix-tree/torch_compat.h :L33-L57](../../../../OSS/sglang/rust/sglang-radix-tree/torch_compat.h#L33-L57) | .h | Native source/header; connect binding, launcher, build rule, and test. |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
