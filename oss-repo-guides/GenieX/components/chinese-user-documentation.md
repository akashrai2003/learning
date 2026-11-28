# Chinese User Documentation

**Repository:** GenieX · **Pinned revision:** [`cbc93b313d6524b056d67975b8cc9f1f9977727b`](https://github.com/qualcomm/GenieX/tree/cbc93b313d6524b056d67975b8cc9f1f9977727b) · **Tracked files in this component:** 18

## Responsibility and boundaries

Chinese User Documentation groups a set of related repository files. Read the assigned paths as one subsystem: identify shared inputs, state ownership, outputs, and the neighboring component that consumes each result.

This page owns the files listed below and follows their contracts with adjacent components. Keep three questions in view: who creates the inputs, which state this component owns, and which output/error contract crosses its boundary. The repo-wide traversal and architecture are in the [GenieX README](../README.md); this component page explains its assigned files individually.

## Traversal

1. Start at [`docs/cn/get-started/platforms.mdx:L1-L19`](../../../../OSS/GenieX/docs/cn/get-started/platforms.mdx#L1-L19) and identify public types, entry functions, and initialization assumptions.
2. Follow declarations and headings from the file map to their callers and consumers. Separate API shape from implementation details.
3. Pair source files with the closest test and build target; pair docs/config/assets with the page, package, or CI job that consumes them.
4. Record error behavior, resource ownership, platform assumptions, and which neighboring component takes over next.

## File-by-file guide

The notes below are extracted from tracked source declarations and document headings at this commit. Read the complete file and trace its callers; this index is a starting point, not a substitute for understanding the implementation.

| Tracked file | Declarations, headings, or role |
|---|---|
| [`docs/cn/get-started/platforms.mdx:L1-L19`](../../../../OSS/GenieX/docs/cn/get-started/platforms.mdx#L1-L19) | Sections: L10 **骁龙平台**; L24 **GenieX 运行环境**; L42 默认值; L55 **llama.cpp**; L59 计算单元 |
| [`docs/cn/get-started/quickstart.mdx:L1-L19`](../../../../OSS/GenieX/docs/cn/get-started/quickstart.mdx#L1-L19) | Sections: L28 **开始之前** |
| [`docs/cn/get-started/what-is-geniex.mdx:L1-L19`](../../../../OSS/GenieX/docs/cn/get-started/what-is-geniex.mdx#L1-L19) | Sections: L12 **架构**; L32 **为什么是两种运行环境？**; L41 **GenieX 能做什么**; L47 **从这里开始**; L61 **社区** |
| [`docs/cn/models/supported.mdx:L1-L19`](../../../../OSS/GenieX/docs/cn/models/supported.mdx#L1-L19) | Sections: L13 **运行 Qualcomm AI Hub 模型**; L23 **运行 Hugging Face 上的 GGUF 模型**; L41 设置 Hugging Face 令牌; L92 **运行本地 Qualcomm AI Engine Direct 模型包**; L223 **运行本地 GGUF 模型** |
| [`docs/cn/resources/faq.mdx:L1-L19`](../../../../OSS/GenieX/docs/cn/resources/faq.mdx#L1-L19) | Sections: L8 **通用**; L29 **运行环境**; L48 **模型**; L73 **芯片与设备**; L85 **QDC（Qualcomm Device Cloud）** |
| [`docs/cn/resources/troubleshooting.mdx:L1-L19`](../../../../OSS/GenieX/docs/cn/resources/troubleshooting.mdx#L1-L19) | Sections: L8 **安装 / pip**; L20 **CLI**; L45 **服务器**; L63 **Linux**; L141 **Android** |
| [`docs/cn/run/android/api-reference.mdx:L1-L19`](../../../../OSS/GenieX/docs/cn/run/android/api-reference.mdx#L1-L19) | Sections: L8 **运行环境与计算单元选择**; L10 运行环境; L26 计算单元; L47 **模型管理器**; L51 `ModelManagerWrapper` |
| [`docs/cn/run/android/install.mdx:L1-L19`](../../../../OSS/GenieX/docs/cn/run/android/install.mdx#L1-L19) | Sections: L10 **先体验示例应用**; L22 **前置条件**; L28 **将 SDK 添加到你的应用** |
| [`docs/cn/run/android/quickstart.mdx:L1-L19`](../../../../OSS/GenieX/docs/cn/run/android/quickstart.mdx#L1-L19) | Sections: L10 **前置条件**; L16 **运行你的第一个模型**; L97 **切换模型**; L104 另一个 GGUF 模型 (llama.cpp); L118 Qualcomm AI Hub 模型（通过 Qualcomm AI Engine Direct 使用 NPU） |
| [`docs/cn/run/cli/install.mdx:L1-L19`](../../../../OSS/GenieX/docs/cn/run/cli/install.mdx#L1-L19) | Sections: read front matter, examples, and links |
| [`docs/cn/run/cli/local-server.mdx:L1-L19`](../../../../OSS/GenieX/docs/cn/run/cli/local-server.mdx#L1-L19) | Sections: L10 **前置条件**; L16 **启动服务器**; L32 **POST /v1/chat/completions**; L36 **LLM 请求**; L50 **分离推理内容（reasoning_content）** |
| [`docs/cn/run/cli/quickstart.mdx:L1-L19`](../../../../OSS/GenieX/docs/cn/run/cli/quickstart.mdx#L1-L19) | Sections: L8 **前置条件**; L14 **运行你的第一个模型**; L16 **Qualcomm AI Engine Direct 运行环境（Qualcomm AI Hub）**; L30 **llama.cpp 运行环境（GGUF）**; L51 **运行本地模型** |
| [`docs/cn/run/cli/reference.mdx:L1-L19`](../../../../OSS/GenieX/docs/cn/run/cli/reference.mdx#L1-L19) | Sections: L8 **模型推理**; L10 **`geniex pull`**; L47 **`geniex infer` — LLM**; L65 llama.cpp models support all compute units; L70 Qualcomm AI Hub Models only support NPU |
| [`docs/cn/run/linux/install.mdx:L1-L19`](../../../../OSS/GenieX/docs/cn/run/linux/install.mdx#L1-L19) | Sections: L14 **前置条件**; L19 **安装宿主机依赖**; L23 **拉取镜像**; L41 **交互式运行**; L52 **验证** |
| [`docs/cn/run/python/api-reference.mdx:L1-L19`](../../../../OSS/GenieX/docs/cn/run/python/api-reference.mdx#L1-L19) | Sections: L12 AutoModelForCausalLM; L25 `from_pretrained()`; L48 AutoModelForVision2Seq; L58 `from_pretrained()`; L70 GenieXLLM |
| [`docs/cn/run/python/install.mdx:L1-L19`](../../../../OSS/GenieX/docs/cn/run/python/install.mdx#L1-L19) | Sections: L10 **前置条件**; L15 **通过 pip 安装**; L59 **验证** |
| [`docs/cn/run/python/quickstart.mdx:L1-L19`](../../../../OSS/GenieX/docs/cn/run/python/quickstart.mdx#L1-L19) | Sections: L8 **前置条件**; L15 **LLM 推理（GGUF）**; L34 单次生成; L40 流式生成; L48 **LLM 推理（QAIRT）** |
| [`docs/cn/tutorials/benchmarking.mdx:L1-L19`](../../../../OSS/GenieX/docs/cn/tutorials/benchmarking.mdx#L1-L19) | Sections: L10 **前提条件**; L30 **第一步：下载并解压**; L75 **第二步：运行首次基准测试**; L110 **第三步：对比计算后端**; L163 **解读测试结果** |

## Study questions

- What is the component's stable input and output? Which values are borrowed, copied, allocated, or persisted?
- Which file owns the main decision, and which files only translate or execute it?
- What happens for invalid input, missing runtime/dependency, cancellation, and partial failure?
- Which tests or docs define the behavior that a contribution must preserve?

**Read ledger:** every row is assigned from `git ls-files` at `cbc93b313d6524b056d67975b8cc9f1f9977727b`. Check a path off only after reading the whole file and explaining its role; generated, binary, vendored, and fixture files require provenance-aware review.
