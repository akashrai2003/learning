# SGLang router: src/policies

**Scope:** sgl-router/src/policies · **Tracked files:** 19 · **Revision:** 0d311f2508d8

Gateway and KV-indexer code discover engines and apply health, admission, cache-aware and routing policy; router selects an engine but does not execute model kernels.

## How the files collaborate

The router entrypoint constructs configuration, discovery and server state; handlers apply admission/auth/health, choose a policy, call an engine client and stream or aggregate its response. Follow cancellation and unhealthy-engine behavior. The router selects an SRT endpoint; it does not own model weights or GPU kernels.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 19 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [sgl-router/src/policies/admission.rs :L36-L60](../../../../OSS/sglang/sgl-router/src/policies/admission.rs#L36-L60) | .rs | Rust declarations: CandidateRange, global, RoutingStage, CandidateDomain, global_prefill, global_decode, bucket_prefill, bucket_decode, prefill_range, DecisionReason |
| [sgl-router/src/policies/buckets.rs :L15-L39](../../../../OSS/sglang/sgl-router/src/policies/buckets.rs#L15-L39) | .rs | Rust declarations: BucketRequest, BucketSelector, new, is_enabled, prefill_domains, prefill_domains_for_extend, prefill_domains_for_any_extend, prefill_domains_matching, decode_domains, pre… |
| [sgl-router/src/policies/cache_aware.rs :L19-L43](../../../../OSS/sglang/sgl-router/src/policies/cache_aware.rs#L19-L43) | .rs | Rust declarations: CacheAwarePolicy, new, cache_candidate_proposal, passes_cache_gate, candidate_limit, compare_candidate_seed, select, propose, propose_prefill, needs_request_tokens |
| [sgl-router/src/policies/decode.rs :L18-L42](../../../../OSS/sglang/sgl-router/src/policies/decode.rs#L18-L42) | .rs | Rust declarations: DecodeSelectionContext, new, with_load_snapshot, load_snapshot, with_prefill_url, prefill_url, DecodePolicy, propose, resolve_decode_with_capacity_fallback, DecodePowerOf… |
| [sgl-router/src/policies/dp_rank.rs :L35-L59](../../../../OSS/sglang/sgl-router/src/policies/dp_rank.rs#L35-L59) | .rs | Rust declarations: expected_rank_tokens, select_dp_rank, tests, worker, affinity_then_prefix_then_load, least_tokens_reads_engine_load_and_falls_back_to_in_flight, preferred_rank_breaks_onl… |
| [sgl-router/src/policies/factory.rs :L28-L52](../../../../OSS/sglang/sgl-router/src/policies/factory.rs#L28-L52) | .rs | Rust declarations: build_sticky_fallback, build_sticky, build_policy, validate_eligibility, build_kind, build_filter, build_score, build_fused, build_score_policy, build_policy_kind_only |
| [sgl-router/src/policies/load_based.rs :L12-L36](../../../../OSS/sglang/sgl-router/src/policies/load_based.rs#L12-L36) | .rs | Rust declarations: LoadBasedPolicy, new, needs_load_snapshot, needs_dispatch_timestamps, scores, tests, worker, empty_returns_none, scores_rank_strictly_by_load_and_the_choice_lands_on_the_… |
| [sgl-router/src/policies/mod.rs :L3-L27](../../../../OSS/sglang/sgl-router/src/policies/mod.rs#L3-L27) | .rs | Rust declarations: admission, buckets, cache_aware, decode, dp_rank, factory, load_based, power_of_two, random, registry |
| [sgl-router/src/policies/power_of_two.rs :L27-L51](../../../../OSS/sglang/sgl-router/src/policies/power_of_two.rs#L27-L51) | .rs | Rust declarations: PowerOfTwoChoicesPolicy, default, new, with_load_control, select, propose, uses_shared_prefill_admission, select_k_with_snapshot, sample_pool, best_two_of_sample |
| [sgl-router/src/policies/random.rs :L10-L34](../../../../OSS/sglang/sgl-router/src/policies/random.rs#L10-L34) | .rs | Rust declarations: RandomPolicy, new, scores, tests, worker, picks_uniformly_over_20k_draws_and_repeats_at_the_iid_rate |
| [sgl-router/src/policies/registry.rs :L51-L75](../../../../OSS/sglang/sgl-router/src/policies/registry.rs#L51-L75) | .rs | Rust declarations: PdPools, PdResolveError, PdPoolResolver, new, excluding, resolve, prefill_candidates, decode_candidates, decode_peers, decode_with_affinity |
| [sgl-router/src/policies/round_robin.rs :L10-L28](../../../../OSS/sglang/sgl-router/src/policies/round_robin.rs#L10-L28) | .rs | Rust declarations: RoundRobinPolicy, new, select |
| [sgl-router/src/policies/scoring/admission.rs :L13-L37](../../../../OSS/sglang/sgl-router/src/policies/scoring/admission.rs#L13-L37) | .rs | Rust declarations: Overloaded, new, keep, on_empty, select, as_filter, tests, worker, the_cap_is_a_strict_ceiling, a_full_fleet_refuses_rather_than_picking_the_least_bad |
| [sgl-router/src/policies/scoring/argmax.rs :L12-L36](../../../../OSS/sglang/sgl-router/src/policies/scoring/argmax.rs#L12-L36) | .rs | Rust declarations: Selector, pick, Argmax, pick, tests, worker, score_wins_unless_the_gap_is_inside_the_tie_band, nan_never_wins_from_either_position, a_total_tie_rotates_over_every_candida… |
| [sgl-router/src/policies/scoring/mod.rs :L5-L29](../../../../OSS/sglang/sgl-router/src/policies/scoring/mod.rs#L5-L29) | .rs | Rust declarations: admission, argmax, prefix_cache, OnEmpty, EligibilityFilter, keep, needs_tokens, on_empty, ScoringPolicy, scores |
| [sgl-router/src/policies/scoring/prefix_cache.rs :L17-L41](../../../../OSS/sglang/sgl-router/src/policies/scoring/prefix_cache.rs#L17-L41) | .rs | Rust declarations: PrefixCachePolicy, fmt, new, with_min_share, shares, scores, weight, as_filter, needs_tokens, keep |
| [sgl-router/src/policies/selection.rs :L49-L73](../../../../OSS/sglang/sgl-router/src/policies/selection.rs#L49-L73) | .rs | Rust declarations: PrefillSelectionInputs, cache_aware_fallback_decision, select_prefill_worker, best_reusable_tokens, Selector, run, extend_bucket_workers, idle_spill_domains, base_context… |
| [sgl-router/src/policies/session_aware.rs :L19-L43](../../../../OSS/sglang/sgl-router/src/policies/session_aware.rs#L19-L43) | .rs | Rust declarations: SessionAwarePolicy, new, with_clock, sweep_expired, assignment_count, assignment_key, initial_proposal, affinity_proposal, select, propose |
| [sgl-router/src/policies/sticky.rs :L46-L70](../../../../OSS/sglang/sgl-router/src/policies/sticky.rs#L46-L70) | .rs | Rust declarations: StickyPolicy, new, with_clock, sweep_expired, assignment_count, record, select, attach_metrics, needs_load_snapshot, needs_dispatch_timestamps |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
