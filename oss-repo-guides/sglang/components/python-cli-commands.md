# Python package: cli/ commands

**Scope:** python/sglang/cli/_commands · **Tracked files:** 147 · **Revision:** 0d311f2508d8

Installable Python package component; trace public API, runtime imports, packaging and nearest tests.

## How the files collaborate

CLI parsing and command configuration must remain separate from serving execution. Follow command registration and argument normalization into backend selection and launch, then check lazy imports, subprocess lifecycle and user-facing failure messages. Model command presets are data consumed by this path.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 147 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [python/sglang/cli/_commands/Cloudflare--clef-flash.json :L1-L5](../../../../OSS/sglang/python/sglang/cli/_commands/Cloudflare--clef-flash.json#L1-L5) | .json | JSON data list (3 items). |
| [python/sglang/cli/_commands/Cloudflare--clef.json :L1-L5](../../../../OSS/sglang/python/sglang/cli/_commands/Cloudflare--clef.json#L1-L5) | .json | JSON data list (3 items). |
| [python/sglang/cli/_commands/IFM--Jais-3-0.9B.json :L1-L3](../../../../OSS/sglang/python/sglang/cli/_commands/IFM--Jais-3-0.9B.json#L1-L3) | .json | JSON data list (1 items). |
| [python/sglang/cli/_commands/IFM--Jais-3-3.7B.json :L1-L3](../../../../OSS/sglang/python/sglang/cli/_commands/IFM--Jais-3-3.7B.json#L1-L3) | .json | JSON data list (1 items). |
| [python/sglang/cli/_commands/IFM--Jais-3-32B.json :L1-L3](../../../../OSS/sglang/python/sglang/cli/_commands/IFM--Jais-3-32B.json#L1-L3) | .json | JSON data list (1 items). |
| [python/sglang/cli/_commands/IFM--Jais-3-7B.json :L1-L3](../../../../OSS/sglang/python/sglang/cli/_commands/IFM--Jais-3-7B.json#L1-L3) | .json | JSON data list (1 items). |
| [python/sglang/cli/_commands/IFM--Jais-3-MoVA-36B-A4B.json :L1-L3](../../../../OSS/sglang/python/sglang/cli/_commands/IFM--Jais-3-MoVA-36B-A4B.json#L1-L3) | .json | JSON data list (1 items). |
| [python/sglang/cli/_commands/IFM--K2-Horizon-0.9B.json :L1-L3](../../../../OSS/sglang/python/sglang/cli/_commands/IFM--K2-Horizon-0.9B.json#L1-L3) | .json | JSON data list (1 items). |
| [python/sglang/cli/_commands/IFM--K2-Horizon-3.7B.json :L1-L3](../../../../OSS/sglang/python/sglang/cli/_commands/IFM--K2-Horizon-3.7B.json#L1-L3) | .json | JSON data list (1 items). |
| [python/sglang/cli/_commands/IFM--K2-Horizon-32B.json :L1-L3](../../../../OSS/sglang/python/sglang/cli/_commands/IFM--K2-Horizon-32B.json#L1-L3) | .json | JSON data list (1 items). |
| [python/sglang/cli/_commands/IFM--K2-Horizon-375B-A23B.json :L1-L3](../../../../OSS/sglang/python/sglang/cli/_commands/IFM--K2-Horizon-375B-A23B.json#L1-L3) | .json | JSON data list (1 items). |
| [python/sglang/cli/_commands/IFM--K2-Horizon-7B.json :L1-L3](../../../../OSS/sglang/python/sglang/cli/_commands/IFM--K2-Horizon-7B.json#L1-L3) | .json | JSON data list (1 items). |
| [python/sglang/cli/_commands/IFM--K2-Horizon-MoVA-36B-A4B.json :L1-L3](../../../../OSS/sglang/python/sglang/cli/_commands/IFM--K2-Horizon-MoVA-36B-A4B.json#L1-L3) | .json | JSON data list (1 items). |
| [python/sglang/cli/_commands/LiquidAI--LFM2.5-1.2B-Instruct.json :L1-L5](../../../../OSS/sglang/python/sglang/cli/_commands/LiquidAI--LFM2.5-1.2B-Instruct.json#L1-L5) | .json | JSON data list (3 items). |
| [python/sglang/cli/_commands/LiquidAI--LFM2.5-1.2B-JP-202606.json :L1-L5](../../../../OSS/sglang/python/sglang/cli/_commands/LiquidAI--LFM2.5-1.2B-JP-202606.json#L1-L5) | .json | JSON data list (3 items). |
| [python/sglang/cli/_commands/LiquidAI--LFM2.5-1.2B-Thinking.json :L1-L5](../../../../OSS/sglang/python/sglang/cli/_commands/LiquidAI--LFM2.5-1.2B-Thinking.json#L1-L5) | .json | JSON data list (3 items). |
| [python/sglang/cli/_commands/LiquidAI--LFM2.5-230M.json :L1-L5](../../../../OSS/sglang/python/sglang/cli/_commands/LiquidAI--LFM2.5-230M.json#L1-L5) | .json | JSON data list (3 items). |
| [python/sglang/cli/_commands/LiquidAI--LFM2.5-350M.json :L1-L5](../../../../OSS/sglang/python/sglang/cli/_commands/LiquidAI--LFM2.5-350M.json#L1-L5) | .json | JSON data list (3 items). |
| [python/sglang/cli/_commands/LiquidAI--LFM2.5-8B-A1B.json :L1-L5](../../../../OSS/sglang/python/sglang/cli/_commands/LiquidAI--LFM2.5-8B-A1B.json#L1-L5) | .json | JSON data list (3 items). |
| [python/sglang/cli/_commands/LiquidAI--LFM2.5-VL-1.6B.json :L1-L5](../../../../OSS/sglang/python/sglang/cli/_commands/LiquidAI--LFM2.5-VL-1.6B.json#L1-L5) | .json | JSON data list (3 items). |
| [python/sglang/cli/_commands/LiquidAI--LFM2.5-VL-450M.json :L1-L5](../../../../OSS/sglang/python/sglang/cli/_commands/LiquidAI--LFM2.5-VL-450M.json#L1-L5) | .json | JSON data list (3 items). |
| [python/sglang/cli/_commands/LiquidAI--LFM3-1.7B.json :L1-L13](../../../../OSS/sglang/python/sglang/cli/_commands/LiquidAI--LFM3-1.7B.json#L1-L13) | .json | JSON data list (11 items). |
| [python/sglang/cli/_commands/LiquidAI--LFM3-VL-2B.json :L1-L13](../../../../OSS/sglang/python/sglang/cli/_commands/LiquidAI--LFM3-VL-2B.json#L1-L13) | .json | JSON data list (11 items). |
| [python/sglang/cli/_commands/MiniMaxAI--MiniMax-M3-MXFP8.json :L1-L10](../../../../OSS/sglang/python/sglang/cli/_commands/MiniMaxAI--MiniMax-M3-MXFP8.json#L1-L10) | .json | JSON data list (8 items). |
| [python/sglang/cli/_commands/MiniMaxAI--MiniMax-M3.1-Flash.json :L1-L20](../../../../OSS/sglang/python/sglang/cli/_commands/MiniMaxAI--MiniMax-M3.1-Flash.json#L1-L20) | .json | JSON data list (18 items). |
| [python/sglang/cli/_commands/MiniMaxAI--MiniMax-M3.json :L1-L3](../../../../OSS/sglang/python/sglang/cli/_commands/MiniMaxAI--MiniMax-M3.json#L1-L3) | .json | JSON data list (1 items). |
| [python/sglang/cli/_commands/OneNexus--GLM-5.3-Flash-MXFP4.json :L1-L4](../../../../OSS/sglang/python/sglang/cli/_commands/OneNexus--GLM-5.3-Flash-MXFP4.json#L1-L4) | .json | JSON data list (2 items). |
| [python/sglang/cli/_commands/PaddlePaddle--PaddleOCR-VL-1.5.json :L1-L5](../../../../OSS/sglang/python/sglang/cli/_commands/PaddlePaddle--PaddleOCR-VL-1.5.json#L1-L5) | .json | JSON data list (3 items). |
| [python/sglang/cli/_commands/PaddlePaddle--PaddleOCR-VL-1.6.json :L1-L5](../../../../OSS/sglang/python/sglang/cli/_commands/PaddlePaddle--PaddleOCR-VL-1.6.json#L1-L5) | .json | JSON data list (3 items). |
| [python/sglang/cli/_commands/PaddlePaddle--PaddleOCR-VL.json :L1-L5](../../../../OSS/sglang/python/sglang/cli/_commands/PaddlePaddle--PaddleOCR-VL.json#L1-L5) | .json | JSON data list (3 items). |
| [python/sglang/cli/_commands/Qwen--Qwen3.8-2.4T-A95B-FP8-MXFP4.json :L1-L4](../../../../OSS/sglang/python/sglang/cli/_commands/Qwen--Qwen3.8-2.4T-A95B-FP8-MXFP4.json#L1-L4) | .json | JSON data list (2 items). |
| [python/sglang/cli/_commands/Qwen--Qwen3.8-27B-FP8.json :L1-L10](../../../../OSS/sglang/python/sglang/cli/_commands/Qwen--Qwen3.8-27B-FP8.json#L1-L10) | .json | JSON data list (8 items). |
| [python/sglang/cli/_commands/Qwen--Qwen3.8-27B.json :L1-L10](../../../../OSS/sglang/python/sglang/cli/_commands/Qwen--Qwen3.8-27B.json#L1-L10) | .json | JSON data list (8 items). |
| [python/sglang/cli/_commands/Qwen--Qwen3.8-Flash-Next-FP8.json :L1-L12](../../../../OSS/sglang/python/sglang/cli/_commands/Qwen--Qwen3.8-Flash-Next-FP8.json#L1-L12) | .json | JSON data list (10 items). |
| [python/sglang/cli/_commands/Qwen--Qwen3.8-Flash-Next.json :L1-L12](../../../../OSS/sglang/python/sglang/cli/_commands/Qwen--Qwen3.8-Flash-Next.json#L1-L12) | .json | JSON data list (10 items). |
| [python/sglang/cli/_commands/RadixArk--DaisyRose-27B-FP8.json :L1-L10](../../../../OSS/sglang/python/sglang/cli/_commands/RadixArk--DaisyRose-27B-FP8.json#L1-L10) | .json | JSON data list (8 items). |
| [python/sglang/cli/_commands/RadixArk--DaisyRose-27B-NVFP4.json :L1-L10](../../../../OSS/sglang/python/sglang/cli/_commands/RadixArk--DaisyRose-27B-NVFP4.json#L1-L10) | .json | JSON data list (8 items). |
| [python/sglang/cli/_commands/RadixArk--DaisyRose-27B.json :L1-L10](../../../../OSS/sglang/python/sglang/cli/_commands/RadixArk--DaisyRose-27B.json#L1-L10) | .json | JSON data list (8 items). |
| [python/sglang/cli/_commands/RadixArk--GLM-5.3-Flash-NVFP4.json :L1-L10](../../../../OSS/sglang/python/sglang/cli/_commands/RadixArk--GLM-5.3-Flash-NVFP4.json#L1-L10) | .json | JSON data list (8 items). |
| [python/sglang/cli/_commands/RadixArk--GLM-5.3-NVFP4.json :L1-L9](../../../../OSS/sglang/python/sglang/cli/_commands/RadixArk--GLM-5.3-NVFP4.json#L1-L9) | .json | JSON data list (7 items). |
| [python/sglang/cli/_commands/RadixArk--Muse-Glimmer-NVFP4.json :L1-L6](../../../../OSS/sglang/python/sglang/cli/_commands/RadixArk--Muse-Glimmer-NVFP4.json#L1-L6) | .json | JSON data list (4 items). |
| [python/sglang/cli/_commands/RadixArk--Qwen3.8-2.4T-A95B-NVFP4.json :L1-L4](../../../../OSS/sglang/python/sglang/cli/_commands/RadixArk--Qwen3.8-2.4T-A95B-NVFP4.json#L1-L4) | .json | JSON data list (2 items). |
| [python/sglang/cli/_commands/RadixArk--Qwen3.8-27B-NVFP4-BF16-LMHead.json :L1-L10](../../../../OSS/sglang/python/sglang/cli/_commands/RadixArk--Qwen3.8-27B-NVFP4-BF16-LMHead.json#L1-L10) | .json | JSON data list (8 items). |
| [python/sglang/cli/_commands/RadixArk--Qwen3.8-27B-NVFP4.json :L1-L10](../../../../OSS/sglang/python/sglang/cli/_commands/RadixArk--Qwen3.8-27B-NVFP4.json#L1-L10) | .json | JSON data list (8 items). |
| [python/sglang/cli/_commands/RadixArk--Qwen3.8-Flash-Next-NVFP4.json :L1-L12](../../../../OSS/sglang/python/sglang/cli/_commands/RadixArk--Qwen3.8-Flash-Next-NVFP4.json#L1-L12) | .json | JSON data list (10 items). |
| [python/sglang/cli/_commands/RecursiveSI--flint.json :L1-L7](../../../../OSS/sglang/python/sglang/cli/_commands/RecursiveSI--flint.json#L1-L7) | .json | JSON data list (5 items). |
| [python/sglang/cli/_commands/ai-sage--GigaChat3.5-432B-A28B-Reasoning.json :L1-L6](../../../../OSS/sglang/python/sglang/cli/_commands/ai-sage--GigaChat3.5-432B-A28B-Reasoning.json#L1-L6) | .json | JSON data list (4 items). |
| [python/sglang/cli/_commands/ai-sage--GigaChat3.5-432B-A28B.json :L1-L6](../../../../OSS/sglang/python/sglang/cli/_commands/ai-sage--GigaChat3.5-432B-A28B.json#L1-L6) | .json | JSON data list (4 items). |
| [python/sglang/cli/_commands/ai-sage--GigaChat4-708B-A41B.json :L1-L5](../../../../OSS/sglang/python/sglang/cli/_commands/ai-sage--GigaChat4-708B-A41B.json#L1-L5) | .json | JSON data list (3 items). |
| [python/sglang/cli/_commands/amd--GLM-5.2-MXFP4.json :L1-L6](../../../../OSS/sglang/python/sglang/cli/_commands/amd--GLM-5.2-MXFP4.json#L1-L6) | .json | JSON data list (4 items). |
| [python/sglang/cli/_commands/amd--MiniMax-M3.1-Flash-Quark-MXFP4.json :L1-L4](../../../../OSS/sglang/python/sglang/cli/_commands/amd--MiniMax-M3.1-Flash-Quark-MXFP4.json#L1-L4) | .json | JSON data list (2 items). |
| [python/sglang/cli/_commands/amd--Muse-Spark-Open-816B-A42B-Quark-MXFP4.json :L1-L4](../../../../OSS/sglang/python/sglang/cli/_commands/amd--Muse-Spark-Open-816B-A42B-Quark-MXFP4.json#L1-L4) | .json | JSON data list (2 items). |
| [python/sglang/cli/_commands/baidu--ERNIE-5.5-Flash-Preview-BF16.json :L1-L8](../../../../OSS/sglang/python/sglang/cli/_commands/baidu--ERNIE-5.5-Flash-Preview-BF16.json#L1-L8) | .json | JSON data list (6 items). |
| [python/sglang/cli/_commands/baidu--ERNIE-5.5-Flash-Preview-FP8.json :L1-L12](../../../../OSS/sglang/python/sglang/cli/_commands/baidu--ERNIE-5.5-Flash-Preview-FP8.json#L1-L12) | .json | JSON data list (10 items). |
| [python/sglang/cli/_commands/baidu--ERNIE-5.5-Flash-Preview.json :L1-L10](../../../../OSS/sglang/python/sglang/cli/_commands/baidu--ERNIE-5.5-Flash-Preview.json#L1-L10) | .json | JSON data list (8 items). |
| [python/sglang/cli/_commands/baidu--Unlimited-OCR-2.json :L1-L9](../../../../OSS/sglang/python/sglang/cli/_commands/baidu--Unlimited-OCR-2.json#L1-L9) | .json | JSON data list (7 items). |
| [python/sglang/cli/_commands/baidu--Unlimited-OCR.json :L1-L3](../../../../OSS/sglang/python/sglang/cli/_commands/baidu--Unlimited-OCR.json#L1-L3) | .json | JSON data list (1 items). |
| [python/sglang/cli/_commands/deepseek-ai--DeepSeek-V4-Flash-0731.json :L1-L25](../../../../OSS/sglang/python/sglang/cli/_commands/deepseek-ai--DeepSeek-V4-Flash-0731.json#L1-L25) | .json | JSON data list (23 items). |
| [python/sglang/cli/_commands/deepseek-ai--DeepSeek-V4-Flash-Vision-Exp.json :L1-L17](../../../../OSS/sglang/python/sglang/cli/_commands/deepseek-ai--DeepSeek-V4-Flash-Vision-Exp.json#L1-L17) | .json | JSON data list (15 items). |
| [python/sglang/cli/_commands/deepseek-ai--DeepSeek-V4-Flash.json :L1-L24](../../../../OSS/sglang/python/sglang/cli/_commands/deepseek-ai--DeepSeek-V4-Flash.json#L1-L24) | .json | JSON data list (22 items). |
| [python/sglang/cli/_commands/deepseek-ai--DeepSeek-V4-Pro-0813.json :L1-L17](../../../../OSS/sglang/python/sglang/cli/_commands/deepseek-ai--DeepSeek-V4-Pro-0813.json#L1-L17) | .json | JSON data list (15 items). |
| [python/sglang/cli/_commands/deepseek-ai--DeepSeek-V4-Pro.json :L1-L17](../../../../OSS/sglang/python/sglang/cli/_commands/deepseek-ai--DeepSeek-V4-Pro.json#L1-L17) | .json | JSON data list (15 items). |
| [python/sglang/cli/_commands/deepseek-ai--DeepSeek-V4.1-Flash-1017.json :L1-L13](../../../../OSS/sglang/python/sglang/cli/_commands/deepseek-ai--DeepSeek-V4.1-Flash-1017.json#L1-L13) | .json | JSON data list (11 items). |
| [python/sglang/cli/_commands/deepseek-ai--DeepSeek-V4.1-Flash.json :L1-L12](../../../../OSS/sglang/python/sglang/cli/_commands/deepseek-ai--DeepSeek-V4.1-Flash.json#L1-L12) | .json | JSON data list (10 items). |
| [python/sglang/cli/_commands/dots-studio--dots3-note-prev-fp8.json :L1-L4](../../../../OSS/sglang/python/sglang/cli/_commands/dots-studio--dots3-note-prev-fp8.json#L1-L4) | .json | JSON data list (2 items). |
| [python/sglang/cli/_commands/dots-studio--dots3-note-prev.json :L1-L4](../../../../OSS/sglang/python/sglang/cli/_commands/dots-studio--dots3-note-prev.json#L1-L4) | .json | JSON data list (2 items). |
| [python/sglang/cli/_commands/ibm-granite--granite-4.2-30b.json :L1-L4](../../../../OSS/sglang/python/sglang/cli/_commands/ibm-granite--granite-4.2-30b.json#L1-L4) | .json | JSON data list (2 items). |
| [python/sglang/cli/_commands/ibm-granite--granite-4.2-3b.json :L1-L4](../../../../OSS/sglang/python/sglang/cli/_commands/ibm-granite--granite-4.2-3b.json#L1-L4) | .json | JSON data list (2 items). |
| [python/sglang/cli/_commands/ibm-granite--granite-4.2-8b.json :L1-L4](../../../../OSS/sglang/python/sglang/cli/_commands/ibm-granite--granite-4.2-8b.json#L1-L4) | .json | JSON data list (2 items). |
| [python/sglang/cli/_commands/inclusionAI--Ling-3.0-flash-VL-FP8.json :L1-L7](../../../../OSS/sglang/python/sglang/cli/_commands/inclusionAI--Ling-3.0-flash-VL-FP8.json#L1-L7) | .json | JSON data list (5 items). |
| [python/sglang/cli/_commands/inclusionAI--Ling-3.0-flash-VL-fp4.json :L1-L7](../../../../OSS/sglang/python/sglang/cli/_commands/inclusionAI--Ling-3.0-flash-VL-fp4.json#L1-L7) | .json | JSON data list (5 items). |
| [python/sglang/cli/_commands/inclusionAI--Ling-3.0-flash-VL-int4.json :L1-L8](../../../../OSS/sglang/python/sglang/cli/_commands/inclusionAI--Ling-3.0-flash-VL-int4.json#L1-L8) | .json | JSON data list (6 items). |
| [python/sglang/cli/_commands/inclusionAI--Ling-3.0-flash-VL.json :L1-L7](../../../../OSS/sglang/python/sglang/cli/_commands/inclusionAI--Ling-3.0-flash-VL.json#L1-L7) | .json | JSON data list (5 items). |
| [python/sglang/cli/_commands/inclusionAI--Ling-3.0-flash-fp4.json :L1-L7](../../../../OSS/sglang/python/sglang/cli/_commands/inclusionAI--Ling-3.0-flash-fp4.json#L1-L7) | .json | JSON data list (5 items). |
| [python/sglang/cli/_commands/inclusionAI--Ling-3.0-flash-fp8.json :L1-L16](../../../../OSS/sglang/python/sglang/cli/_commands/inclusionAI--Ling-3.0-flash-fp8.json#L1-L16) | .json | JSON data list (14 items). |
| [python/sglang/cli/_commands/inclusionAI--Ling-3.0-flash-int4.json :L1-L5](../../../../OSS/sglang/python/sglang/cli/_commands/inclusionAI--Ling-3.0-flash-int4.json#L1-L5) | .json | JSON data list (3 items). |
| [python/sglang/cli/_commands/inclusionAI--Ling-3.0-flash.json :L1-L16](../../../../OSS/sglang/python/sglang/cli/_commands/inclusionAI--Ling-3.0-flash.json#L1-L16) | .json | JSON data list (14 items). |
| [python/sglang/cli/_commands/inclusionAI--Ling-3.0-tiny-fp8.json :L1-L8](../../../../OSS/sglang/python/sglang/cli/_commands/inclusionAI--Ling-3.0-tiny-fp8.json#L1-L8) | .json | JSON data list (6 items). |
| [python/sglang/cli/_commands/inclusionAI--Ling-3.0-tiny-int4.json :L1-L8](../../../../OSS/sglang/python/sglang/cli/_commands/inclusionAI--Ling-3.0-tiny-int4.json#L1-L8) | .json | JSON data list (6 items). |
| [python/sglang/cli/_commands/inclusionAI--Ling-3.0-tiny.json :L1-L8](../../../../OSS/sglang/python/sglang/cli/_commands/inclusionAI--Ling-3.0-tiny.json#L1-L8) | .json | JSON data list (6 items). |
| [python/sglang/cli/_commands/inclusionAI--Ling-3.1-flash.json :L1-L18](../../../../OSS/sglang/python/sglang/cli/_commands/inclusionAI--Ling-3.1-flash.json#L1-L18) | .json | JSON data list (16 items). |
| [python/sglang/cli/_commands/inclusionAI--Ling-3.2-air.json :L1-L9](../../../../OSS/sglang/python/sglang/cli/_commands/inclusionAI--Ling-3.2-air.json#L1-L9) | .json | JSON data list (7 items). |
| [python/sglang/cli/_commands/internlm--Intern-S2-Mobius-FP8.json :L1-L6](../../../../OSS/sglang/python/sglang/cli/_commands/internlm--Intern-S2-Mobius-FP8.json#L1-L6) | .json | JSON data list (4 items). |
| [python/sglang/cli/_commands/internlm--Intern-S2-Mobius.json :L1-L6](../../../../OSS/sglang/python/sglang/cli/_commands/internlm--Intern-S2-Mobius.json#L1-L6) | .json | JSON data list (4 items). |
| [python/sglang/cli/_commands/meituan-longcat--LongCat-2.0-FP8.json :L1-L3](../../../../OSS/sglang/python/sglang/cli/_commands/meituan-longcat--LongCat-2.0-FP8.json#L1-L3) | .json | JSON data list (1 items). |
| [python/sglang/cli/_commands/meta-models--Muse-Glimmer-30B.json :L1-L6](../../../../OSS/sglang/python/sglang/cli/_commands/meta-models--Muse-Glimmer-30B.json#L1-L6) | .json | JSON data list (4 items). |
| [python/sglang/cli/_commands/meta-models--Muse-Spark-Open-816B-A42B-NVFP4.json :L1-L12](../../../../OSS/sglang/python/sglang/cli/_commands/meta-models--Muse-Spark-Open-816B-A42B-NVFP4.json#L1-L12) | .json | JSON data list (10 items). |
| [python/sglang/cli/_commands/meta-models--Muse-Spark-Open-816B-A42B.json :L1-L8](../../../../OSS/sglang/python/sglang/cli/_commands/meta-models--Muse-Spark-Open-816B-A42B.json#L1-L8) | .json | JSON data list (6 items). |
| [python/sglang/cli/_commands/mistralai--Mistral-Large-4-1T-A52B-NVFP4.json :L1-L8](../../../../OSS/sglang/python/sglang/cli/_commands/mistralai--Mistral-Large-4-1T-A52B-NVFP4.json#L1-L8) | .json | JSON data list (6 items). |
| [python/sglang/cli/_commands/mistralai--Mistral-Large-4-1T-A52B.json :L1-L6](../../../../OSS/sglang/python/sglang/cli/_commands/mistralai--Mistral-Large-4-1T-A52B.json#L1-L6) | .json | JSON data list (4 items). |
| [python/sglang/cli/_commands/moonshotai--Kimi-K3.1-Pro.json :L1-L8](../../../../OSS/sglang/python/sglang/cli/_commands/moonshotai--Kimi-K3.1-Pro.json#L1-L8) | .json | JSON data list (6 items). |
| [python/sglang/cli/_commands/moonshotai--Kimi-K3.json :L1-L6](../../../../OSS/sglang/python/sglang/cli/_commands/moonshotai--Kimi-K3.json#L1-L6) | .json | JSON data list (4 items). |
| [python/sglang/cli/_commands/nvidia--DeepSeek-V4-Flash-0731-NVFP4.json :L1-L6](../../../../OSS/sglang/python/sglang/cli/_commands/nvidia--DeepSeek-V4-Flash-0731-NVFP4.json#L1-L6) | .json | JSON data list (4 items). |
| [python/sglang/cli/_commands/nvidia--DeepSeek-V4-Flash-NVFP4.json :L1-L6](../../../../OSS/sglang/python/sglang/cli/_commands/nvidia--DeepSeek-V4-Flash-NVFP4.json#L1-L6) | .json | JSON data list (4 items). |
| [python/sglang/cli/_commands/nvidia--DeepSeek-V4-Pro-0813-NVFP4.json :L1-L5](../../../../OSS/sglang/python/sglang/cli/_commands/nvidia--DeepSeek-V4-Pro-0813-NVFP4.json#L1-L5) | .json | JSON data list (3 items). |
| [python/sglang/cli/_commands/nvidia--DeepSeek-V4-Pro-NVFP4.json :L1-L5](../../../../OSS/sglang/python/sglang/cli/_commands/nvidia--DeepSeek-V4-Pro-NVFP4.json#L1-L5) | .json | JSON data list (3 items). |
| [python/sglang/cli/_commands/nvidia--GLM-5.2-NVFP4.json :L1-L11](../../../../OSS/sglang/python/sglang/cli/_commands/nvidia--GLM-5.2-NVFP4.json#L1-L11) | .json | JSON data list (9 items). |
| [python/sglang/cli/_commands/nvidia--GLM-5.3-Flash-NVFP4.json :L1-L10](../../../../OSS/sglang/python/sglang/cli/_commands/nvidia--GLM-5.3-Flash-NVFP4.json#L1-L10) | .json | JSON data list (8 items). |
| [python/sglang/cli/_commands/nvidia--NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16.json :L1-L14](../../../../OSS/sglang/python/sglang/cli/_commands/nvidia--NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16.json#L1-L14) | .json | JSON data list (12 items). |
| [python/sglang/cli/_commands/nvidia--NVIDIA-Nemotron-3.5-Lightning-30B-A3B-NVFP4.json :L1-L14](../../../../OSS/sglang/python/sglang/cli/_commands/nvidia--NVIDIA-Nemotron-3.5-Lightning-30B-A3B-NVFP4.json#L1-L14) | .json | JSON data list (12 items). |
| [python/sglang/cli/_commands/nvidia--NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-BF16.json :L1-L6](../../../../OSS/sglang/python/sglang/cli/_commands/nvidia--NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-BF16.json#L1-L6) | .json | JSON data list (4 items). |
| [python/sglang/cli/_commands/nvidia--NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-NVFP4.json :L1-L8](../../../../OSS/sglang/python/sglang/cli/_commands/nvidia--NVIDIA-Nemotron-3.5-Super-VL-120B-A12B-NVFP4.json#L1-L8) | .json | JSON data list (6 items). |
| [python/sglang/cli/_commands/nvidia--Qwen3.8-27B-NVFP4.json :L1-L10](../../../../OSS/sglang/python/sglang/cli/_commands/nvidia--Qwen3.8-27B-NVFP4.json#L1-L10) | .json | JSON data list (8 items). |
| [python/sglang/cli/_commands/nvidia--Qwen3.8-Flash-Next-NVFP4.json :L1-L12](../../../../OSS/sglang/python/sglang/cli/_commands/nvidia--Qwen3.8-Flash-Next-NVFP4.json#L1-L12) | .json | JSON data list (10 items). |
| [python/sglang/cli/_commands/openbmb--MiniCPM-V-4.7-1B.json :L1-L5](../../../../OSS/sglang/python/sglang/cli/_commands/openbmb--MiniCPM-V-4.7-1B.json#L1-L5) | .json | JSON data list (3 items). |
| [python/sglang/cli/_commands/openbmb--MiniCPM-V-4.7-35B-A3B-FP8.json :L1-L5](../../../../OSS/sglang/python/sglang/cli/_commands/openbmb--MiniCPM-V-4.7-35B-A3B-FP8.json#L1-L5) | .json | JSON data list (3 items). |
| [python/sglang/cli/_commands/openbmb--MiniCPM-V-4.7-35B-A3B-int4.json :L1-L5](../../../../OSS/sglang/python/sglang/cli/_commands/openbmb--MiniCPM-V-4.7-35B-A3B-int4.json#L1-L5) | .json | JSON data list (3 items). |
| [python/sglang/cli/_commands/openbmb--MiniCPM-V-4.7-35B-A3B.json :L1-L4](../../../../OSS/sglang/python/sglang/cli/_commands/openbmb--MiniCPM-V-4.7-35B-A3B.json#L1-L4) | .json | JSON data list (2 items). |
| [python/sglang/cli/_commands/openbmb--MiniCPM5-2B.json :L1-L6](../../../../OSS/sglang/python/sglang/cli/_commands/openbmb--MiniCPM5-2B.json#L1-L6) | .json | JSON data list (4 items). |
| [python/sglang/cli/_commands/perplexity-ai--pplx-decider-v1-27b.json :L1-L4](../../../../OSS/sglang/python/sglang/cli/_commands/perplexity-ai--pplx-decider-v1-27b.json#L1-L4) | .json | JSON data list (2 items). |
| [python/sglang/cli/_commands/perplexity-ai--pplx-decider-v1.1-27b.json :L1-L4](../../../../OSS/sglang/python/sglang/cli/_commands/perplexity-ai--pplx-decider-v1.1-27b.json#L1-L4) | .json | JSON data list (2 items). |
| [python/sglang/cli/_commands/poolside--Laguna-M.1-FP8.json :L1-L7](../../../../OSS/sglang/python/sglang/cli/_commands/poolside--Laguna-M.1-FP8.json#L1-L7) | .json | JSON data list (5 items). |
| [python/sglang/cli/_commands/poolside--Laguna-M.1-NVFP4.json :L1-L6](../../../../OSS/sglang/python/sglang/cli/_commands/poolside--Laguna-M.1-NVFP4.json#L1-L6) | .json | JSON data list (4 items). |
| [python/sglang/cli/_commands/poolside--Laguna-M.1.json :L1-L7](../../../../OSS/sglang/python/sglang/cli/_commands/poolside--Laguna-M.1.json#L1-L7) | .json | JSON data list (5 items). |
| [python/sglang/cli/_commands/poolside--Laguna-S-2.1-FP8.json :L1-L8](../../../../OSS/sglang/python/sglang/cli/_commands/poolside--Laguna-S-2.1-FP8.json#L1-L8) | .json | JSON data list (6 items). |
| [python/sglang/cli/_commands/poolside--Laguna-S-2.1-INT4.json :L1-L8](../../../../OSS/sglang/python/sglang/cli/_commands/poolside--Laguna-S-2.1-INT4.json#L1-L8) | .json | JSON data list (6 items). |
| [python/sglang/cli/_commands/poolside--Laguna-S-2.1-NVFP4.json :L1-L6](../../../../OSS/sglang/python/sglang/cli/_commands/poolside--Laguna-S-2.1-NVFP4.json#L1-L6) | .json | JSON data list (4 items). |
| [python/sglang/cli/_commands/poolside--Laguna-S-2.1.json :L1-L8](../../../../OSS/sglang/python/sglang/cli/_commands/poolside--Laguna-S-2.1.json#L1-L8) | .json | JSON data list (6 items). |
| [python/sglang/cli/_commands/poolside--Laguna-XS-2.1-FP8.json :L1-L8](../../../../OSS/sglang/python/sglang/cli/_commands/poolside--Laguna-XS-2.1-FP8.json#L1-L8) | .json | JSON data list (6 items). |
| [python/sglang/cli/_commands/poolside--Laguna-XS-2.1-INT4.json :L1-L8](../../../../OSS/sglang/python/sglang/cli/_commands/poolside--Laguna-XS-2.1-INT4.json#L1-L8) | .json | JSON data list (6 items). |
| [python/sglang/cli/_commands/poolside--Laguna-XS-2.1-NVFP4.json :L1-L6](../../../../OSS/sglang/python/sglang/cli/_commands/poolside--Laguna-XS-2.1-NVFP4.json#L1-L6) | .json | JSON data list (4 items). |
| [python/sglang/cli/_commands/poolside--Laguna-XS-2.1.json :L1-L8](../../../../OSS/sglang/python/sglang/cli/_commands/poolside--Laguna-XS-2.1.json#L1-L8) | .json | JSON data list (6 items). |
| [python/sglang/cli/_commands/reflection--Beam-1.0-501B-A23B-FP8.json :L1-L8](../../../../OSS/sglang/python/sglang/cli/_commands/reflection--Beam-1.0-501B-A23B-FP8.json#L1-L8) | .json | JSON data list (6 items). |
| [python/sglang/cli/_commands/reflection--Beam-1.0-501B-A23B-NVFP4.json :L1-L6](../../../../OSS/sglang/python/sglang/cli/_commands/reflection--Beam-1.0-501B-A23B-NVFP4.json#L1-L6) | .json | JSON data list (4 items). |
| [python/sglang/cli/_commands/reflection--Beam-1.0-501B-A23B.json :L1-L6](../../../../OSS/sglang/python/sglang/cli/_commands/reflection--Beam-1.0-501B-A23B.json#L1-L6) | .json | JSON data list (4 items). |
| [python/sglang/cli/_commands/sgl-project--DeepSeek-V4-Flash-FP8.json :L1-L11](../../../../OSS/sglang/python/sglang/cli/_commands/sgl-project--DeepSeek-V4-Flash-FP8.json#L1-L11) | .json | JSON data list (9 items). |
| [python/sglang/cli/_commands/sgl-project--DeepSeek-V4-Pro-FP8.json :L1-L5](../../../../OSS/sglang/python/sglang/cli/_commands/sgl-project--DeepSeek-V4-Pro-FP8.json#L1-L5) | .json | JSON data list (3 items). |
| [python/sglang/cli/_commands/stepfun-ai--Step-5-Preview.json :L1-L5](../../../../OSS/sglang/python/sglang/cli/_commands/stepfun-ai--Step-5-Preview.json#L1-L5) | .json | JSON data list (3 items). |
| [python/sglang/cli/_commands/tencent--Hy3-FP8.json :L1-L12](../../../../OSS/sglang/python/sglang/cli/_commands/tencent--Hy3-FP8.json#L1-L12) | .json | JSON data list (10 items). |
| [python/sglang/cli/_commands/tencent--Hy3.json :L1-L12](../../../../OSS/sglang/python/sglang/cli/_commands/tencent--Hy3.json#L1-L12) | .json | JSON data list (10 items). |
| [python/sglang/cli/_commands/tencent--Hy4-FP8.json :L1-L10](../../../../OSS/sglang/python/sglang/cli/_commands/tencent--Hy4-FP8.json#L1-L10) | .json | JSON data list (8 items). |
| [python/sglang/cli/_commands/tencent--Hy4-flash-FP8.json :L1-L8](../../../../OSS/sglang/python/sglang/cli/_commands/tencent--Hy4-flash-FP8.json#L1-L8) | .json | JSON data list (6 items). |
| [python/sglang/cli/_commands/tencent--Hy4-flash.json :L1-L8](../../../../OSS/sglang/python/sglang/cli/_commands/tencent--Hy4-flash.json#L1-L8) | .json | JSON data list (6 items). |
| [python/sglang/cli/_commands/tencent--Hy4-preview-FP8.json :L1-L8](../../../../OSS/sglang/python/sglang/cli/_commands/tencent--Hy4-preview-FP8.json#L1-L8) | .json | JSON data list (6 items). |
| [python/sglang/cli/_commands/tencent--Hy4-preview.json :L1-L4](../../../../OSS/sglang/python/sglang/cli/_commands/tencent--Hy4-preview.json#L1-L4) | .json | JSON data list (2 items). |
| [python/sglang/cli/_commands/thinkingmachines--Inkling-2-Mini.json :L1-L16](../../../../OSS/sglang/python/sglang/cli/_commands/thinkingmachines--Inkling-2-Mini.json#L1-L16) | .json | JSON data list (14 items). |
| [python/sglang/cli/_commands/thinkingmachines--Inkling-2-Small-MXFP8.json :L1-L8](../../../../OSS/sglang/python/sglang/cli/_commands/thinkingmachines--Inkling-2-Small-MXFP8.json#L1-L8) | .json | JSON data list (6 items). |
| [python/sglang/cli/_commands/thinkingmachines--Inkling-2-Small.json :L1-L16](../../../../OSS/sglang/python/sglang/cli/_commands/thinkingmachines--Inkling-2-Small.json#L1-L16) | .json | JSON data list (14 items). |
| [python/sglang/cli/_commands/thinkingmachines--Inkling-NVFP4.json :L1-L17](../../../../OSS/sglang/python/sglang/cli/_commands/thinkingmachines--Inkling-NVFP4.json#L1-L17) | .json | JSON data list (15 items). |
| [python/sglang/cli/_commands/thinkingmachines--Inkling-Small-NVFP4.json :L1-L20](../../../../OSS/sglang/python/sglang/cli/_commands/thinkingmachines--Inkling-Small-NVFP4.json#L1-L20) | .json | JSON data list (18 items). |
| [python/sglang/cli/_commands/thinkingmachines--Inkling-Small.json :L1-L6](../../../../OSS/sglang/python/sglang/cli/_commands/thinkingmachines--Inkling-Small.json#L1-L6) | .json | JSON data list (4 items). |
| [python/sglang/cli/_commands/thinkingmachines--Inkling.json :L1-L6](../../../../OSS/sglang/python/sglang/cli/_commands/thinkingmachines--Inkling.json#L1-L6) | .json | JSON data list (4 items). |
| [python/sglang/cli/_commands/zai-org--GLM-5.2-FP8.json :L1-L23](../../../../OSS/sglang/python/sglang/cli/_commands/zai-org--GLM-5.2-FP8.json#L1-L23) | .json | JSON data list (21 items). |
| [python/sglang/cli/_commands/zai-org--GLM-5.2.json :L1-L11](../../../../OSS/sglang/python/sglang/cli/_commands/zai-org--GLM-5.2.json#L1-L11) | .json | JSON data list (9 items). |
| [python/sglang/cli/_commands/zai-org--GLM-5.3-BF16.json :L1-L11](../../../../OSS/sglang/python/sglang/cli/_commands/zai-org--GLM-5.3-BF16.json#L1-L11) | .json | JSON data list (9 items). |
| [python/sglang/cli/_commands/zai-org--GLM-5.3-Flash.json :L1-L16](../../../../OSS/sglang/python/sglang/cli/_commands/zai-org--GLM-5.3-Flash.json#L1-L16) | .json | JSON data list (14 items). |
| [python/sglang/cli/_commands/zai-org--GLM-5.3.json :L1-L19](../../../../OSS/sglang/python/sglang/cli/_commands/zai-org--GLM-5.3.json#L1-L19) | .json | JSON data list (17 items). |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
