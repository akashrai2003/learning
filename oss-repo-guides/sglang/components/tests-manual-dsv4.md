# Manual tests: dsv4

**Scope:** test/manual/dsv4 · **Tracked files:** 24 · **Revision:** 0d311f2508d8

Hardware-specific, expensive or exploratory tests. Their prerequisites, expected outputs and execution scope are part of the behavior.

## How the files collaborate

Tests define the observable boundary for their named subsystem. Start with registration metadata/fixtures and the assertion, then find the implementation under test; note skips, required accelerator, model assets, marks and cleanup. A passing test only covers the shapes, modes and platform it actually executes.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 24 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [test/manual/dsv4/__init__.py](../../../../OSS/sglang/test/manual/dsv4/__init__.py) | .py | Python implementation/support module; follow imports and callers. |
| [test/manual/dsv4/_common.py :L93-L117](../../../../OSS/sglang/test/manual/dsv4/_common.py#L93-L117) | .py | doc: Shared fixture for DeepSeek-V4 cookbook launch-command tests (manual, not CI). defines: multinode_args, DSV4Aime25TestBase, DSV4FlashAime25TestBase, DSV4ProAime25TestBase |
| [test/manual/dsv4/bench_npu_wo_a.py :L22-L46](../../../../OSS/sglang/test/manual/dsv4/bench_npu_wo_a.py#L22-L46) | .py | doc: Compare BF16 wo_a einsum and F.linear on one Ascend NPU. defines: _einsum, _capture, _time_graph, main |
| [test/manual/dsv4/test_b200_flash.py :L17-L41](../../../../OSS/sglang/test/manual/dsv4/test_b200_flash.py#L17-L41) | .py | doc: B200 (FP4) x DeepSeek-V4-Flash. defines: TestB200FlashLowLatency, TestB200FlashBalanced, TestB200FlashMaxThroughput, TestB200FlashCP |
| [test/manual/dsv4/test_b200_pro.py :L17-L41](../../../../OSS/sglang/test/manual/dsv4/test_b200_pro.py#L17-L41) | .py | doc: B200 (FP4) x DeepSeek-V4-Pro. defines: TestB200ProLowLatency, TestB200ProBalanced, TestB200ProMaxThroughput, TestB200ProCP |
| [test/manual/dsv4/test_b300_flash.py :L19-L43](../../../../OSS/sglang/test/manual/dsv4/test_b300_flash.py#L19-L43) | .py | doc: B300 x DeepSeek-V4-Flash. defines: TestB300FlashLowLatency, TestB300FlashBalanced, TestB300FlashMaxThroughput, TestB300FlashCP |
| [test/manual/dsv4/test_b300_pro.py :L19-L43](../../../../OSS/sglang/test/manual/dsv4/test_b300_pro.py#L19-L43) | .py | doc: B300 x DeepSeek-V4-Pro. defines: TestB300ProLowLatency, TestB300ProBalanced, TestB300ProMaxThroughput, TestB300ProCP |
| [test/manual/dsv4/test_dsv4_flash_mtp_dp4.py :L55-L79](../../../../OSS/sglang/test/manual/dsv4/test_dsv4_flash_mtp_dp4.py#L55-L79) | .py | doc: DSV4 Flash MTP test using EAGLE speculative algorithm. defines: DSV4FlashMTPServerBase, TestDSV4FlashMTPBasic |
| [test/manual/dsv4/test_dsv4_flash_mtp_tp8.py :L46-L70](../../../../OSS/sglang/test/manual/dsv4/test_dsv4_flash_mtp_tp8.py#L46-L70) | .py | doc: DSV4-Flash 285B MTP performance tests on H200 TP=8. defines: _launch_dsv4_flash_server, TestDSV4FlashMTPSimulatedAcc |
| [test/manual/dsv4/test_dsv4_flash_sanity_dp4.py :L24-L48](../../../../OSS/sglang/test/manual/dsv4/test_dsv4_flash_sanity_dp4.py#L24-L48) | .py | doc: DSV4-Flash 4-GPU server sanity matrix (TP4 variants). defines: _launch, TestDSV4FlashTP4DP4, TestDSV4FlashTP4EP, TestDSV4FlashTP4DP4ChunkedPrefillLarge |
| [test/manual/dsv4/test_dsv4_flash_sanity_tp8.py :L22-L46](../../../../OSS/sglang/test/manual/dsv4/test_dsv4_flash_sanity_tp8.py#L22-L46) | .py | doc: DSV4-Flash 8-GPU server sanity (TP8, no spec decoding). defines: TestDSV4FlashTP8NoSpec |
| [test/manual/dsv4/test_dsv4_pd_disagg_fp8_nixl.py :L69-L93](../../../../OSS/sglang/test/manual/dsv4/test_dsv4_pd_disagg_fp8_nixl.py#L69-L93) | .py | doc: DSV4 Flash PD-disagg: fp8 two-pool vs bf16, same CLI besides the env. defines: _probe_transfer, _transfer_backend_args, _moe_a2a_args, _DSV4FlashPDBase, TestDSV4FlashPDDisaggFp8, TestD… |
| [test/manual/dsv4/test_dsv4_pd_disagg_nixl.py :L32-L56](../../../../OSS/sglang/test/manual/dsv4/test_dsv4_pd_disagg_nixl.py#L32-L56) | .py | doc: DSV4 Flash PD-disagg with NIXL backend. Both sides run dp-attention defines: TestDSV4FlashPDDisaggNIXL |
| [test/manual/dsv4/test_dsv4_pro_mtp.py :L70-L94](../../../../OSS/sglang/test/manual/dsv4/test_dsv4_pro_mtp.py#L70-L94) | .py | doc: DSV4-Pro 1.6T MTP performance tests on B200 TP=8. defines: _launch_dsv4_pro_server, TestDSV4ProMTPSimulatedAcc, _build_hongloumeng_jsonl, TestDSV4ProMTPHongloumeng |
| [test/manual/dsv4/test_dsv4_swa_radix_retract.py :L58-L82](../../../../OSS/sglang/test/manual/dsv4/test_dsv4_swa_radix_retract.py#L58-L82) | .py | doc: DSV4 stress test for SWA radix cache + tombstone + retract interaction. defines: TestDSV4FlashSWARadixRetract |
| [test/manual/dsv4/test_fused_compress_attn_hip.py :L20-L44](../../../../OSS/sglang/test/manual/dsv4/test_fused_compress_attn_hip.py#L20-L44) | .py | doc: Unit tests for the fused compressor attention Triton kernel on HIP. defines: FusedCompressPlan, write_current_token_to_state, fused_compress_attn, _make_plan_from_params, _make_freqs_c… |
| [test/manual/dsv4/test_gb300_flash.py :L17-L41](../../../../OSS/sglang/test/manual/dsv4/test_gb300_flash.py#L17-L41) | .py | doc: GB300 x DeepSeek-V4-Flash. defines: TestGB300FlashLowLatency, TestGB300FlashBalanced, TestGB300FlashMaxThroughput, TestGB300FlashCP |
| [test/manual/dsv4/test_gb300_pro.py :L19-L43](../../../../OSS/sglang/test/manual/dsv4/test_gb300_pro.py#L19-L43) | .py | doc: GB300 x DeepSeek-V4-Pro. defines: TestGB300ProLowLatency, TestGB300ProBalanced, TestGB300ProMaxThroughput, TestGB300ProCP |
| [test/manual/dsv4/test_h200_fp4_flash.py :L18-L42](../../../../OSS/sglang/test/manual/dsv4/test_h200_fp4_flash.py#L18-L42) | .py | doc: H200 (FP4 / Marlin) x DeepSeek-V4-Flash. defines: TestH200Fp4FlashLowLatency, TestH200Fp4FlashBalanced, TestH200Fp4FlashMaxThroughput |
| [test/manual/dsv4/test_h200_fp4_pro.py :L18-L42](../../../../OSS/sglang/test/manual/dsv4/test_h200_fp4_pro.py#L18-L42) | .py | doc: H200 (FP4 / Marlin) x DeepSeek-V4-Pro. defines: TestH200Fp4ProLowLatency, TestH200Fp4ProBalanced, TestH200Fp4ProMaxThroughput |
| [test/manual/dsv4/test_h200_fp8_flash.py :L19-L43](../../../../OSS/sglang/test/manual/dsv4/test_h200_fp8_flash.py#L19-L43) | .py | doc: H200 (FP8) x DeepSeek-V4-Flash. defines: TestH200Fp8FlashLowLatency, TestH200Fp8FlashBalanced, TestH200Fp8FlashMaxThroughput, TestH200Fp8FlashCP |
| [test/manual/dsv4/test_h200_fp8_pro.py :L31-L55](../../../../OSS/sglang/test/manual/dsv4/test_h200_fp8_pro.py#L31-L55) | .py | doc: H200 (FP8) x DeepSeek-V4-Pro. defines: TestH200Fp8ProLowLatency, TestH200Fp8ProBalanced, TestH200Fp8ProMaxThroughput |
| [test/manual/dsv4/test_mori_epv2_dispatcher.py :L27-L51](../../../../OSS/sglang/test/manual/dsv4/test_mori_epv2_dispatcher.py#L27-L51) | .py | doc: Eight-GPU identity round trip through the SGLang MORI EPv2 adapter. defines: _fp4_lookup, _expert_output, _Group, _expected_unique_destinations, main, _run_tbo |
| [test/manual/dsv4/test_wo_a_fp8_sm90.py :L25-L49](../../../../OSS/sglang/test/manual/dsv4/test_wo_a_fp8_sm90.py#L25-L49) | .py | doc: Manual correctness check for DeepSeek-V4 fp8 wo_a (deep_gemm.fp8_einsum path). defines: WoACase, cosine, quantize_weight_by_group, run_wo_a_einsum, check, main |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
