# Src / Transformers / Quantizers

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 30

## Component responsibility

This package/module participates in the Transformers runtime. Read the file map from entry point to helper, record input/output types, optional dependencies and state ownership, then find its closest tests and public callers.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`src/transformers/quantizers/__init__.py`#L1](../../../../OSS/transformers/src/transformers/quantizers/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/quantizers/auto.py`#L154](../../../../OSS/transformers/src/transformers/quantizers/auto.py#L154) | The Auto-HF quantization config class that takes care of automatically dispatching to the correct
quantization config given a quantization config stored in a dictionary.; key declarations: AutoQuantizationConfig, AutoHfQuantizer, register_quantization_config, register_quantizer, get_hf_quantizer **Declarations:** `AutoQuantizationConfig` (L154), `AutoHfQuantizer` (L195), `register_quantization_config` (L306), `register_quantizer` (L322), `get_hf_quantizer` (L338). |
| [`src/transformers/quantizers/base.py`#L39](../../../../OSS/transformers/src/transformers/quantizers/base.py#L39) | Function to automatically detect keys to not convert for usage like quantization. For example for CausalLM modules
we may want to keep the lm_head in full precision for numerical stability reasons.; key declarations: get_keys_to_not_convert, _assign_is_quantized, HfQuantizer, SequentialLlama4TextExperts **Declarations:** `get_keys_to_not_convert` (L39), `_assign_is_quantized` (L66), `HfQuantizer` (L74), `SequentialLlama4TextExperts` (L383). |
| [`src/transformers/quantizers/quantizer_aqlm.py`#L33](../../../../OSS/transformers/src/transformers/quantizers/quantizer_aqlm.py#L33) | Quantizer of the AQLM method. Enables the loading of prequantized models.; key declarations: AqlmHfQuantizer **Declarations:** `AqlmHfQuantizer` (L33). |
| [`src/transformers/quantizers/quantizer_auto_round.py`#L28](../../../../OSS/transformers/src/transformers/quantizers/quantizer_auto_round.py#L28) | Quantizer of the AutoRound method. (https://huggingface.co/papers/2309.05516); key declarations: AutoRoundQuantizer **Declarations:** `AutoRoundQuantizer` (L28). |
| [`src/transformers/quantizers/quantizer_awq.py`#L36](../../../../OSS/transformers/src/transformers/quantizers/quantizer_awq.py#L36) | 4-bit quantization for Activation-aware Weight Quantization(AWQ) (https://huggingface.co/papers/2306.00978); key declarations: AwqQuantizer **Declarations:** `AwqQuantizer` (L36). |
| [`src/transformers/quantizers/quantizer_bitnet.py`#L33](../../../../OSS/transformers/src/transformers/quantizers/quantizer_bitnet.py#L33) | 1.58-bit quantization from BitNet quantization method:
Before loading: it converts the linear layers into BitLinear layers during loading.

Check out the paper introducing this method: https://huggingface.co/papers/2402.; key declarations: BitNetHfQuantizer **Declarations:** `BitNetHfQuantizer` (L33). |
| [`src/transformers/quantizers/quantizer_bnb_4bit.py`#L44](../../../../OSS/transformers/src/transformers/quantizers/quantizer_bnb_4bit.py#L44) | 4-bit quantization from bitsandbytes quantization method; key declarations: Bnb4BitHfQuantizer **Declarations:** `Bnb4BitHfQuantizer` (L44). |
| [`src/transformers/quantizers/quantizer_bnb_8bit.py`#L44](../../../../OSS/transformers/src/transformers/quantizers/quantizer_bnb_8bit.py#L44) | 8-bit quantization from bitsandbytes quantization method; key declarations: Bnb8BitHfQuantizer **Declarations:** `Bnb8BitHfQuantizer` (L44). |
| [`src/transformers/quantizers/quantizer_compressed_tensors.py`#L32](../../../../OSS/transformers/src/transformers/quantizers/quantizer_compressed_tensors.py#L32) | Whether a compressed-tensors quantization scheme quantizes weights to FP8.; key declarations: _is_fp8_scheme, CompressedTensorsHfQuantizer **Declarations:** `_is_fp8_scheme` (L32), `CompressedTensorsHfQuantizer` (L38). |
| [`src/transformers/quantizers/quantizer_eetq.py`#L34](../../../../OSS/transformers/src/transformers/quantizers/quantizer_eetq.py#L34) | 8-bit quantization from EETQ quantization method; key declarations: EetqHfQuantizer **Declarations:** `EetqHfQuantizer` (L34). |
| [`src/transformers/quantizers/quantizer_fbgemm_fp8.py`#L41](../../../../OSS/transformers/src/transformers/quantizers/quantizer_fbgemm_fp8.py#L41) | FP8 quantization using fbgemm kernels; key declarations: FbgemmFp8HfQuantizer **Declarations:** `FbgemmFp8HfQuantizer` (L41). |
| [`src/transformers/quantizers/quantizer_finegrained_fp8.py`#L18](../../../../OSS/transformers/src/transformers/quantizers/quantizer_finegrained_fp8.py#L18) | FP8 quantization implementation supporting both standard and MoE models.
Supports both e4m3fn formats based on platform.; key declarations: FineGrainedFP8HfQuantizer **Declarations:** `FineGrainedFP8HfQuantizer` (L18). |
| [`src/transformers/quantizers/quantizer_fouroversix.py`#L21](../../../../OSS/transformers/src/transformers/quantizers/quantizer_fouroversix.py#L21) | FP4 quantization with fouroversix.; key declarations: FourOverSixHfQuantizer **Declarations:** `FourOverSixHfQuantizer` (L21). |
| [`src/transformers/quantizers/quantizer_fp_quant.py`#L33](../../../../OSS/transformers/src/transformers/quantizers/quantizer_fp_quant.py#L33) | Quantizer for the FP-Quant method. Enables the loading of prequantized models and in-flight quantization of full-precision models.; key declarations: FPQuantHfQuantizer **Declarations:** `FPQuantHfQuantizer` (L33). |
| [`src/transformers/quantizers/quantizer_gemma.py`#L34](../../../../OSS/transformers/src/transformers/quantizers/quantizer_gemma.py#L34) | HfQuantizer implementation for pre-quantized Gemma checkpoints.

Handles loading of checkpoints that contain:
  - Packed integer weights (INT2/4/8) with per-channel scales
  - Static Range Quantization (SRQ) activation s; key declarations: GemmaQuantizer **Declarations:** `GemmaQuantizer` (L34). |
| [`src/transformers/quantizers/quantizer_gguf.py`#L39](../../../../OSS/transformers/src/transformers/quantizers/quantizer_gguf.py#L39) | Keeping GGUF weights in their blocks instead of unpacking them at load time.; key declarations: GgufHfQuantizer **Declarations:** `GgufHfQuantizer` (L39). |
| [`src/transformers/quantizers/quantizer_gptq.py`#L39](../../../../OSS/transformers/src/transformers/quantizers/quantizer_gptq.py#L39) | Quantizer of the GPTQ method - for GPTQ the quantizer support calibration of the model through
the GPT-QModel package (Python import name `gptqmodel`). Quantization is done under the hood for users if they
load a non-pre; key declarations: GptqHfQuantizer **Declarations:** `GptqHfQuantizer` (L39). |
| [`src/transformers/quantizers/quantizer_higgs.py`#L34](../../../../OSS/transformers/src/transformers/quantizers/quantizer_higgs.py#L34) | Quantizer of the HIGGS method. Enables the loading of prequantized models and in-flight quantization of full-precision models.; key declarations: HiggsHfQuantizer **Declarations:** `HiggsHfQuantizer` (L34). |
| [`src/transformers/quantizers/quantizer_hqq.py`#L34](../../../../OSS/transformers/src/transformers/quantizers/quantizer_hqq.py#L34) | HQQ quantizer base HF class.
nn.Linear modules are first tagged with quant_config in _process_model_before_weight_loading().; key declarations: HqqHfQuantizer **Declarations:** `HqqHfQuantizer` (L34). |
| [`src/transformers/quantizers/quantizer_metal.py`#L31](../../../../OSS/transformers/src/transformers/quantizers/quantizer_metal.py#L31) | Quantizer for Metal affine quantization on Apple Silicon (MPS) devices.

Uses the ``quantization-mlx`` Metal kernels from the Hub to pack weights into
low-bit (2/4/8) uint32 tensors with per-group scales and biases, and ; key declarations: MetalHfQuantizer **Declarations:** `MetalHfQuantizer` (L31). |
| [`src/transformers/quantizers/quantizer_mxfp4.py`#L42](../../../../OSS/transformers/src/transformers/quantizers/quantizer_mxfp4.py#L42) | FP4 quantization using fbgemm kernels; key declarations: Mxfp4HfQuantizer **Declarations:** `Mxfp4HfQuantizer` (L42). |
| [`src/transformers/quantizers/quantizer_nvfp4.py`#L32](../../../../OSS/transformers/src/transformers/quantizers/quantizer_nvfp4.py#L32) | Quantize eligible linear weights to NVFP4 while loading a full-precision checkpoint.; key declarations: _as_cuda_device, NVFP4HfQuantizer **Declarations:** `_as_cuda_device` (L32), `NVFP4HfQuantizer` (L42). |
| [`src/transformers/quantizers/quantizer_quanto.py`#L34](../../../../OSS/transformers/src/transformers/quantizers/quantizer_quanto.py#L34) | Quantizer for the quanto library; key declarations: QuantoHfQuantizer **Declarations:** `QuantoHfQuantizer` (L34). |
| [`src/transformers/quantizers/quantizer_quark.py`#L42](../../../../OSS/transformers/src/transformers/quantizers/quantizer_quark.py#L42) | Quark quantizer (https://quark.docs.amd.com/latest/).; key declarations: QuarkHfQuantizer **Declarations:** `QuarkHfQuantizer` (L42). |
| [`src/transformers/quantizers/quantizer_sinq.py`#L33](../../../../OSS/transformers/src/transformers/quantizers/quantizer_sinq.py#L33) | HF v5 quantizer for SINQ.

Modes:
  - method="sinq" (default):
      * weight-only SINQ
      * param-level ConversionOps (`SinqQuantize`) during load for pure language models
        (each Linear.weight is turned into a; key declarations: SinqHfQuantizer **Declarations:** `SinqHfQuantizer` (L33). |
| [`src/transformers/quantizers/quantizer_spqr.py`#L33](../../../../OSS/transformers/src/transformers/quantizers/quantizer_spqr.py#L33) | Quantizer of the SpQR method. Enables the loading of prequantized models.; key declarations: SpQRHfQuantizer **Declarations:** `SpQRHfQuantizer` (L33). |
| [`src/transformers/quantizers/quantizer_torchao.py`#L46](../../../../OSS/transformers/src/transformers/quantizers/quantizer_torchao.py#L46) | Extract the size digit from torchao config class names like "Int4WeightOnlyConfig", "Int8WeightOnlyConfig".
Returns the digit as a string if found, otherwise None.; key declarations: _fuzzy_match_size, TorchAoHfQuantizer **Declarations:** `_fuzzy_match_size` (L46), `TorchAoHfQuantizer` (L55). |
| [`src/transformers/quantizers/quantizer_vptq.py`#L32](../../../../OSS/transformers/src/transformers/quantizers/quantizer_vptq.py#L32) | Quantizer of the VPTQ method. Enables the loading of prequantized models.; key declarations: VptqHfQuantizer **Declarations:** `VptqHfQuantizer` (L32). |
| [`src/transformers/quantizers/quantizers_utils.py`#L19](../../../../OSS/transformers/src/transformers/quantizers/quantizers_utils.py#L19) | Align the current accelerator device with a tensor or device-like object.; key declarations: get_module_from_name, should_convert_module, on_device **Declarations:** `get_module_from_name` (L19), `should_convert_module` (L26), `on_device` (L41). |

## Read this component as a system

1. Start from the file that defines the public entry point or main responsibility. Follow imports and callers into the neighboring package instead of reading the list alphabetically.
2. Record the input contract, key state, return/output contract, failure path and external dependencies. For tests, state what regression the assertions would catch.
3. Identify the closest production caller, documentation promise, or CI/test selector. Search adjacent package paths when a file is only a registration, generated artifact, fixture or script.
4. For documentation/assets/configuration, identify the page builder/runtime/test that consumes each file. For generated/vendor/lockfile/binary content, follow its source/provenance rather than treating it as handwritten implementation.

## Questions for the study notebook

- Which layer owns this component’s rule, and which layer consumes its output?
- Which user-visible behavior or test changes if a declaration, config value, or generated file changes?
- What are the important type, shape, serialization, optional-dependency, error and compatibility boundaries?
- Which other component must be read before a safe contribution can be proposed?

**Coverage note:** these 30 paths are assigned to this component at `e5bbd1d6fe33295fa200d34dabfbc20579d249cf`. The ledger confirms repository-path coverage, not that every line of every file has been manually read; generated copies, model fixtures, media, vendored files and translations require the provenance/consumer method described above.
