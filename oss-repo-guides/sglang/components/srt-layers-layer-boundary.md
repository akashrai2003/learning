# SRT layers: layer boundary

**Scope:** python/sglang/srt/layers/layer_boundary · **Tracked files:** 37 · **Revision:** 0d311f2508d8

Shared neural-network layers are called by model implementations and delegate platform-sensitive work to backend/kernel APIs.

## How the files collaborate

Use the path and declaration cues below to locate this group’s entrypoint, contract, implementation, configuration/build inputs and nearest tests. Read these linked files in that order, then use repository-wide search to find call sites and consumers; preserve the state and error boundary described above.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 37 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [python/sglang/srt/layers/layer_boundary/__init__.py :L1-L25](../../../../OSS/sglang/python/sglang/srt/layers/layer_boundary/__init__.py#L1-L25) | .py | doc: Stage boundaries: layout transport, residual updates, reads, and fusion. |
| [python/sglang/srt/layers/layer_boundary/adapters/__init__.py :L1-L14](../../../../OSS/sglang/python/sglang/srt/layers/layer_boundary/adapters/__init__.py#L1-L14) | .py | doc: What the stage boundaries take from the modules they serve. |
| [python/sglang/srt/layers/layer_boundary/adapters/attention.py :L44-L68](../../../../OSS/sglang/python/sglang/srt/layers/layer_boundary/adapters/attention.py#L44-L68) | .py | doc: The attention's inputs: the attention-TP context, its cached inputs, and defines: AttentionInputs, AttnTpContext, get_attn_tp_context, attn_tp_gather, tp_gather, attn_tp_slice |
| [python/sglang/srt/layers/layer_boundary/adapters/branch.py :L30-L54](../../../../OSS/sglang/python/sglang/srt/layers/layer_boundary/adapters/branch.py#L30-L54) | .py | doc: Move prepared branch inputs and merge complete branch contributions. defines: branch_input, branch_output, merge_branch |
| [python/sglang/srt/layers/layer_boundary/adapters/lora.py :L20-L32](../../../../OSS/sglang/python/sglang/srt/layers/layer_boundary/adapters/lora.py#L20-L32) | .py | doc: Publish the token rows consumed by the selected stage to LoRA kernels. defines: publish_attn_lora_rows, publish_ffn_lora_rows |
| [python/sglang/srt/layers/layer_boundary/adapters/overlap.py :L8-L25](../../../../OSS/sglang/python/sglang/srt/layers/layer_boundary/adapters/overlap.py#L8-L25) | .py | doc: Row requirements at the entrance to two-batch overlap. defines: tbo_exit_rows, resolve_exit_rows |
| [python/sglang/srt/layers/layer_boundary/boundary.py :L75-L99](../../../../OSS/sglang/python/sglang/srt/layers/layer_boundary/boundary.py#L75-L99) | .py | doc: What each stage produces and needs, and the boundary steps chosen from those defines: tbo_split_moves, _cp_moves, ExitMove, EntryStep, input_rows, _capture_move, _TransformedRead, bind… |
| [python/sglang/srt/layers/layer_boundary/construction.py :L65-L89](../../../../OSS/sglang/python/sglang/srt/layers/layer_boundary/construction.py#L65-L89) | .py | doc: Bind one stage to predeclared boundaries and reusable batch paths. defines: _rows_indivisible_over_attn_tp, VariantEdges, _requires_branch_input, StagePlan, _bound_for, _bind_stage |
| [python/sglang/srt/layers/layer_boundary/contracts.py :L29-L53](../../../../OSS/sglang/python/sglang/srt/layers/layer_boundary/contracts.py#L29-L53) | .py | doc: Immutable stage declarations and bound input/output paths. defines: ProducerReduction, ExitRows, BatchVariant, InputContract, OutputContract, StageContract, EdgeContract, FfnInputFusio… |
| [python/sglang/srt/layers/layer_boundary/exit.py :L76-L100](../../../../OSS/sglang/python/sglang/srt/layers/layer_boundary/exit.py#L76-L100) | .py | doc: Producer output choices, reduction scopes, and completion. defines: _select_dp_reduce_scatter, exit_facts, _sum_deferral_allowed, _fused_consumer_sum, ExitPolicy, _batch_allows_deferre… |
| [python/sglang/srt/layers/layer_boundary/factories.py :L64-L88](../../../../OSS/sglang/python/sglang/srt/layers/layer_boundary/factories.py#L64-L88) | .py | doc: Construct one computing stage and its transport from a predecessor contract. defines: _reject_unsupported_cp_moe, _unpadded_possible, _active_variants, _row_layouts, _ffn_on_rank_rows,… |
| [python/sglang/srt/layers/layer_boundary/facts.py :L28-L52](../../../../OSS/sglang/python/sglang/srt/layers/layer_boundary/facts.py#L28-L52) | .py | doc: What binding reads of a stage it does not run: the stage before or after defines: UpdateFacts, ReadFacts, TransformFacts, residual_facts, facts_of |
| [python/sglang/srt/layers/layer_boundary/fusions/__init__.py :L1-L4](../../../../OSS/sglang/python/sglang/srt/layers/layer_boundary/fusions/__init__.py#L1-L4) | .py | doc: Backend implementations of stage-boundary fusion. |
| [python/sglang/srt/layers/layer_boundary/fusions/allreduce.py :L45-L69](../../../../OSS/sglang/python/sglang/srt/layers/layer_boundary/fusions/allreduce.py#L45-L69) | .py | doc: Select fused completion and read kernels for each consumer. defines: _warn_cp_fusion_peer_mismatch, attn_input_fusions, fused_attn_input, ffn_input_fusions, flashinfer_preserves_residu… |
| [python/sglang/srt/layers/layer_boundary/fusions/custom_all_reduce_fusion.py :L41-L65](../../../../OSS/sglang/python/sglang/srt/layers/layer_boundary/fusions/custom_all_reduce_fusion.py#L41-L65) | .py | doc: TP all-reduce + residual add + RMSNorm on the TP symmetric workspace push plane. defines: _bf16_norm_gamma, CustomAllReduceFusion, install_terminal_finalize |
| [python/sglang/srt/layers/layer_boundary/fusions/cutedsl.py :L43-L67](../../../../OSS/sglang/python/sglang/srt/layers/layer_boundary/fusions/cutedsl.py#L43-L67) | .py | doc: FlashInfer MNNVL CuTe DSL AllReduce fusion, shared across architectures. defines: _is_supported_forward_mode, _resolve_max_m, CuteDSLWorkspace, CuteDSLFusion, _fusion_of, install_cuted… |
| [python/sglang/srt/layers/layer_boundary/fusions/moe_finalize.py :L12-L36](../../../../OSS/sglang/python/sglang/srt/layers/layer_boundary/fusions/moe_finalize.py#L12-L36) | .py | doc: Deferred MoE finalize handoff shared by boundary providers. defines: MoeDeferredFinalize |
| [python/sglang/srt/layers/layer_boundary/fusions/norm.py :L12-L18](../../../../OSS/sglang/python/sglang/srt/layers/layer_boundary/fusions/norm.py#L12-L18) | .py | doc: Normalization weights shared by fused boundary providers. defines: fused_norm_gamma |
| [python/sglang/srt/layers/layer_boundary/layout.py :L42-L66](../../../../OSS/sglang/python/sglang/srt/layers/layer_boundary/layout.py#L42-L66) | .py | doc: Token axes, layouts and process groups of what a layer hands across its defines: TokenAxis, Layout, SumGroup, is_dense_ffn_fully_dp, batches_are_unpadded, _prefill_cp_shards_tokens, in… |
| [python/sglang/srt/layers/layer_boundary/ops.py :L69-L93](../../../../OSS/sglang/python/sglang/srt/layers/layer_boundary/ops.py#L69-L93) | .py | doc: The communication a boundary runs: the attention input, the FFN input and the defines: tp_reduce_scatter, tp_slice, GatheredInput, attn_tp_gather_input, attn_tp_reduce_scatter, attn_cp… |
| [python/sglang/srt/layers/layer_boundary/output.py :L24-L48](../../../../OSS/sglang/python/sglang/srt/layers/layer_boundary/output.py#L24-L48) | .py | doc: Outputs that carry work their consumer still owes. defines: OutputTransform, SumImplementation, UnreducedOutput, DeferredFinalize, complete_owed |
| [python/sglang/srt/layers/layer_boundary/prepare.py :L84-L108](../../../../OSS/sglang/python/sglang/srt/layers/layer_boundary/prepare.py#L84-L108) | .py | doc: Complete pending output, update the residual, and read the consumer input. defines: _run_read_fusions, _reduce_update_read, _reduce_update_read_dp_gather, _dp_gather_sum_read, _attn_in… |
| [python/sglang/srt/layers/layer_boundary/residual/__init__.py :L24-L48](../../../../OSS/sglang/python/sglang/srt/layers/layer_boundary/residual/__init__.py#L24-L48) | .py | doc: How a stage writes its output into the residual (its update) and how a defines: ResidualUpdate, ResidualReadout, bind_read, bind_update, takes_pending_update, PendingUpdateRead, FinalR… |
| [python/sglang/srt/layers/layer_boundary/residual/access.py :L25-L49](../../../../OSS/sglang/python/sglang/srt/layers/layer_boundary/residual/access.py#L25-L49) | .py | doc: Access to a layer output outside the next stage's prepare call. defines: buffer, final_norm_pair, from_pp |
| [python/sglang/srt/layers/layer_boundary/residual/add_norm.py :L80-L104](../../../../OSS/sglang/python/sglang/srt/layers/layer_boundary/residual/add_norm.py#L80-L104) | .py | doc: The plain residual: add and RMSNorm, and the fused all-reduce + add + norm defines: _fused_rmsnorm_fp8_per_token_quant, flashinfer_ar_fusion_applies, aiter_ar_fusion_enabled_for, aiter… |
| [python/sglang/srt/layers/layer_boundary/residual/add_norm_hip.py :L11-L35](../../../../OSS/sglang/python/sglang/srt/layers/layer_boundary/residual/add_norm_hip.py#L11-L35) | .py | doc: gfx95 fp8 reads of a GemmaRMSNorm on add_norm's aiter paths. defines: gemma_norm_fp8 |
| [python/sglang/srt/layers/layer_boundary/residual/attn_bank.py :L36-L60](../../../../OSS/sglang/python/sglang/srt/layers/layer_boundary/residual/attn_bank.py#L36-L60) | .py | doc: A residual read that aggregates a bank of snapshots of itself. defines: AttnBank, _bank_rows, AttnBankState, _BankReadout, _AttnReadout, _FfnReadout, AttnBankOutputRead |
| [python/sglang/srt/layers/layer_boundary/residual/attn_bank_hip.py :L25-L49](../../../../OSS/sglang/python/sglang/srt/layers/layer_boundary/residual/attn_bank_hip.py#L25-L49) | .py | doc: The FFN read of Kimi-K3's gfx950 row-sharded latent-MoE tail defines: RowShardRead, row_shard, gather_row_shards, stream_rows, gather_stream_read, gather_stream_output, _padded_rows, r… |
| [python/sglang/srt/layers/layer_boundary/residual/batch.py :L24-L48](../../../../OSS/sglang/python/sglang/srt/layers/layer_boundary/residual/batch.py#L24-L48) | .py | doc: Residual access for one layer-stack invocation or TBO microbatch. defines: start, stream_of, ReplayHandoff, clear, export_replay_handoff, import_replay_handoff, written_residual, compl… |
| [python/sglang/srt/layers/layer_boundary/residual/gated.py :L27-L51](../../../../OSS/sglang/python/sglang/srt/layers/layer_boundary/residual/gated.py#L27-L51) | .py | doc: Gated-injection hyper-connection residual streams. defines: GatedResidualState, _AttnReadout, _AttnUpdate, _FfnReadout, _FfnUpdate |
| [python/sglang/srt/layers/layer_boundary/residual/ihc.py :L26-L50](../../../../OSS/sglang/python/sglang/srt/layers/layer_boundary/residual/ihc.py#L26-L50) | .py | doc: Gated hyper-connection residual streams. defines: IHCState, _AttnReadout, _AttnUpdate, _FfnReadout, _FfnUpdate |
| [python/sglang/srt/layers/layer_boundary/residual/mhc.py :L28-L52](../../../../OSS/sglang/python/sglang/srt/layers/layer_boundary/residual/mhc.py#L28-L52) | .py | doc: Hyper-connection residual streams. defines: MHCState, _AttnReadout, _AttnUpdate, _FfnReadout, _FfnUpdate |
| [python/sglang/srt/layers/layer_boundary/residual/post_norm.py :L23-L47](../../../../OSS/sglang/python/sglang/srt/layers/layer_boundary/residual/post_norm.py#L23-L47) | .py | doc: A post-norm residual: each stage reads the residual as it is, and its defines: PostNormAdd, PlainReadout |
| [python/sglang/srt/layers/layer_boundary/residual/short_conv.py :L24-L48](../../../../OSS/sglang/python/sglang/srt/layers/layer_boundary/residual/short_conv.py#L24-L48) | .py | doc: Deferred channelwise convolution followed by residual add and normalization. defines: _UpdateFacts, ShortConvUpdate, ShortConvInvocation, NormalizationHandoff, ShortConvRead, _pair, _N… |
| [python/sglang/srt/layers/layer_boundary/residual/stream.py :L26-L50](../../../../OSS/sglang/python/sglang/srt/layers/layer_boundary/residual/stream.py#L26-L50) | .py | doc: One forward's residual and its producer's outstanding contribution. defines: DeclaredSum, Contribution, OwedOutput, ResidualStream |
| [python/sglang/srt/layers/layer_boundary/row_transport.py :L18-L42](../../../../OSS/sglang/python/sglang/srt/layers/layer_boundary/row_transport.py#L18-L42) | .py | doc: Transport a compute operand without moving its source residual. defines: TransportRows, RowTransport, ComputeTransport, validate_invocation, TransportExit |
| [python/sglang/srt/layers/layer_boundary/stage.py :L57-L81](../../../../OSS/sglang/python/sglang/srt/layers/layer_boundary/stage.py#L57-L81) | .py | doc: A stage's model-facing input and output boundary. defines: StageBoundary, check_stage_producers |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
