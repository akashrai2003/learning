# English User Documentation

**Repository:** GenieX · **Pinned revision:** [`cbc93b313d6524b056d67975b8cc9f1f9977727b`](https://github.com/qualcomm/GenieX/tree/cbc93b313d6524b056d67975b8cc9f1f9977727b) · **Tracked files in this component:** 20

## Responsibility and boundaries

English User Documentation groups a set of related repository files. Read the assigned paths as one subsystem: identify shared inputs, state ownership, outputs, and the neighboring component that consumes each result.

This page owns the files listed below and follows their contracts with adjacent components. Keep three questions in view: who creates the inputs, which state this component owns, and which output/error contract crosses its boundary. The repo-wide traversal and architecture are in the [GenieX README](../README.md); this component page explains its assigned files individually.

## Traversal

1. Start at [`docs/en/get-started/platforms.mdx:L1-L19`](../../../../OSS/GenieX/docs/en/get-started/platforms.mdx#L1-L19) and identify public types, entry functions, and initialization assumptions.
2. Follow declarations and headings from the file map to their callers and consumers. Separate API shape from implementation details.
3. Pair source files with the closest test and build target; pair docs/config/assets with the page, package, or CI job that consumes them.
4. Record error behavior, resource ownership, platform assumptions, and which neighboring component takes over next.

## File-by-file guide

The notes below are extracted from tracked source declarations and document headings at this commit. Read the complete file and trace its callers; this index is a starting point, not a substitute for understanding the implementation.

| Tracked file | Declarations, headings, or role |
|---|---|
| [`docs/en/get-started/platforms.mdx:L1-L19`](../../../../OSS/GenieX/docs/en/get-started/platforms.mdx#L1-L19) | Sections: L10 **Snapdragon platforms**; L14 Supported chipsets; L42 Interfaces per OS; L54 **GenieX runtimes**; L72 Defaults |
| [`docs/en/get-started/quickstart.mdx:L1-L19`](../../../../OSS/GenieX/docs/en/get-started/quickstart.mdx#L1-L19) | Sections: L28 **Before you start** |
| [`docs/en/get-started/what-is-geniex.mdx:L1-L19`](../../../../OSS/GenieX/docs/en/get-started/what-is-geniex.mdx#L1-L19) | Sections: L12 **Architecture**; L32 **Why two runtimes?**; L41 **What you can do with GenieX**; L47 **Pick where to start**; L61 **Community** |
| [`docs/en/models/supported.mdx:L1-L19`](../../../../OSS/GenieX/docs/en/models/supported.mdx#L1-L19) | Sections: L13 **Input modalities**; L23 **Run a Qualcomm AI Hub Model**; L33 **Run a GGUF model from Hugging Face**; L50 Set up a Hugging Face token; L101 **Run a local Qualcomm AI Engine Direct bundle** |
| [`docs/en/resources/faq.mdx:L1-L19`](../../../../OSS/GenieX/docs/en/resources/faq.mdx#L1-L19) | Sections: L8 **General**; L29 **Runtimes**; L48 **Models**; L73 **Chipsets & devices**; L85 **QDC (Qualcomm Device Cloud)** |
| [`docs/en/resources/troubleshooting.mdx:L1-L19`](../../../../OSS/GenieX/docs/en/resources/troubleshooting.mdx#L1-L19) | Sections: L8 **Install / pip**; L20 **CLI**; L45 **Server**; L63 **Linux**; L155 **Android** |
| [`docs/en/run/android/api-reference.mdx:L1-L19`](../../../../OSS/GenieX/docs/en/run/android/api-reference.mdx#L1-L19) | Sections: L8 **Runtime & compute unit selection**; L10 Runtime; L26 Compute unit; L47 **Model manager**; L51 `ModelManagerWrapper` |
| [`docs/en/run/android/install.mdx:L1-L19`](../../../../OSS/GenieX/docs/en/run/android/install.mdx#L1-L19) | Sections: L10 **Try the sample app first**; L22 **Prerequisites**; L28 **Add the SDK to your app** |
| [`docs/en/run/android/quickstart.mdx:L1-L19`](../../../../OSS/GenieX/docs/en/run/android/quickstart.mdx#L1-L19) | Sections: L10 **Prerequisites**; L16 **Run your first model**; L97 **Switching models**; L104 Another GGUF model (llama.cpp); L118 A Qualcomm AI Hub Model (NPU via Qualcomm AI Engine Direct) |
| [`docs/en/run/cli/install.mdx:L1-L19`](../../../../OSS/GenieX/docs/en/run/cli/install.mdx#L1-L19) | Sections: read front matter, examples, and links |
| [`docs/en/run/cli/local-server.mdx:L1-L19`](../../../../OSS/GenieX/docs/en/run/cli/local-server.mdx#L1-L19) | Sections: L10 **Prerequisites**; L16 **Start the server**; L32 **POST /v1/chat/completions**; L36 **LLM request**; L50 **Separating reasoning (reasoning_content)** |
| [`docs/en/run/cli/quickstart.mdx:L1-L19`](../../../../OSS/GenieX/docs/en/run/cli/quickstart.mdx#L1-L19) | Sections: L8 **Prerequisites**; L14 **Run your first model**; L16 **Qualcomm AI Engine Direct runtime (Qualcomm AI Hub)**; L30 **llama.cpp runtime (GGUF)**; L51 **Run a local model** |
| [`docs/en/run/cli/reference.mdx:L1-L19`](../../../../OSS/GenieX/docs/en/run/cli/reference.mdx#L1-L19) | Sections: L8 **Model inference**; L10 **`geniex pull`**; L47 **`geniex infer` — LLM**; L65 llama.cpp models support all compute units; L70 Qualcomm AI Hub Models only support NPU |
| [`docs/en/run/linux/install.mdx:L1-L19`](../../../../OSS/GenieX/docs/en/run/linux/install.mdx#L1-L19) | Sections: L14 **Prerequisites**; L19 **Install host dependencies**; L23 **Pull the image**; L41 **Run interactively**; L52 **Verify** |
| [`docs/en/run/python/api-reference.mdx:L1-L19`](../../../../OSS/GenieX/docs/en/run/python/api-reference.mdx#L1-L19) | Sections: L12 AutoModelForCausalLM; L25 `from_pretrained()`; L48 AutoModelForVision2Seq; L58 `from_pretrained()`; L70 GenieXLLM |
| [`docs/en/run/python/install.mdx:L1-L19`](../../../../OSS/GenieX/docs/en/run/python/install.mdx#L1-L19) | Sections: L10 **Prerequisites**; L15 **Install via pip**; L59 **Verify** |
| [`docs/en/run/python/quickstart.mdx:L1-L19`](../../../../OSS/GenieX/docs/en/run/python/quickstart.mdx#L1-L19) | Sections: L8 **Prerequisites**; L15 **LLM inference (GGUF)**; L34 One-shot; L40 Streaming; L48 **LLM inference (QAIRT)** |
| [`docs/en/tutorials/audio-input.mdx:L1-L19`](../../../../OSS/GenieX/docs/en/tutorials/audio-input.mdx#L1-L19) | Sections: L12 **Step 1: Pull an audio-capable model**; L27 **Step 2: Run it with `geniex infer`**; L46 Record from the microphone with `/mic`; L68 then restart your terminal so sox is on PATH; L72 **Step 3: Use it on the local server** |
| [`docs/en/tutorials/benchmarking.mdx:L1-L19`](../../../../OSS/GenieX/docs/en/tutorials/benchmarking.mdx#L1-L19) | Sections: L10 **Prerequisites**; L30 **Step 1: Download and extract**; L75 **Step 2: Run your first benchmark**; L110 **Step 3: Compare compute backends**; L163 **Reading the numbers** |
| [`docs/en/tutorials/speculative-decoding-mtp.mdx:L1-L19`](../../../../OSS/GenieX/docs/en/tutorials/speculative-decoding-mtp.mdx#L1-L19) | Sections: L14 **Step 1: Pull the model pair**; L44 **Step 2: Run it with `geniex infer`**; L82 **Step 3: Use it on the local server**; L120 **Spreading across multiple HTP cores**; L133 **Next steps** |

## Study questions

- What is the component's stable input and output? Which values are borrowed, copied, allocated, or persisted?
- Which file owns the main decision, and which files only translate or execute it?
- What happens for invalid input, missing runtime/dependency, cancellation, and partial failure?
- Which tests or docs define the behavior that a contribution must preserve?

**Read ledger:** every row is assigned from `git ls-files` at `cbc93b313d6524b056d67975b8cc9f1f9977727b`. Check a path off only after reading the whole file and explaining its role; generated, binary, vendored, and fixture files require provenance-aware review.
