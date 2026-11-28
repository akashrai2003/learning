# SGLang component-guide index

These guides target SGLang commit 0d311f2508d8cbdb1d5f9b804a1f39310264f5d1. Their coverage tables assign every one of the 13,126 tracked repository paths to exactly one component. The complete plain inventory is [file-inventory.txt](../file-inventory.txt).

File cues help you navigate by source declarations, headings, and configuration keys. The path links open the local checkout at a useful line anchor where source structure permits; the matching upstream revision is [pinned here](https://github.com/sgl-project/sglang/tree/0d311f2508d8cbdb1d5f9b804a1f39310264f5d1). Read implementation, tests, build rules, and generated-source relationships before making a change.

| Component | Scope | Files | Guide |
|---|---|---:|---|
| .agents: all | .agents | 112 | [agents-all.md](agents-all.md) |
| .claude: all | .claude | 12 | [claude-all.md](claude-all.md) |
| .devcontainer: all | .devcontainer | 2 | [devcontainer-all.md](devcontainer-all.md) |
| .github: root files | .github | 8 | [github-root-files.md](github-root-files.md) |
| .github: actions | .github/actions | 9 | [github-actions.md](github-actions.md) |
| .github: ISSUE TEMPLATE | .github/ISSUE_TEMPLATE | 3 | [github-issue-template.md](github-issue-template.md) |
| .github: linters | .github/linters | 2 | [github-linters.md](github-linters.md) |
| .github: scripts | .github/scripts | 3 | [github-scripts.md](github-scripts.md) |
| .github: workflows | .github/workflows | 135 | [github-workflows.md](github-workflows.md) |
| 3rdparty: all | 3rdparty | 17 | [3rdparty-all.md](3rdparty-all.md) |
| assets: all | assets | 25 | [assets-all.md](assets-all.md) |
| benchmark: root files | benchmark | 2 | [benchmark-root-files.md](benchmark-root-files.md) |
| benchmark: agentic rollout | benchmark/agentic-rollout | 13 | [benchmark-agentic-rollout.md](benchmark-agentic-rollout.md) |
| benchmark: asr | benchmark/asr | 2 | [benchmark-asr.md](benchmark-asr.md) |
| benchmark: bench attention sink | benchmark/bench_attention_sink | 1 | [benchmark-bench-attention-sink.md](benchmark-bench-attention-sink.md) |
| benchmark: bench linear attention | benchmark/bench_linear_attention | 10 | [benchmark-bench-linear-attention.md](benchmark-bench-linear-attention.md) |
| benchmark: bench pynccl allocator | benchmark/bench_pynccl_allocator | 1 | [benchmark-bench-pynccl-allocator.md](benchmark-bench-pynccl-allocator.md) |
| benchmark: bench rope | benchmark/bench_rope | 1 | [benchmark-bench-rope.md](benchmark-bench-rope.md) |
| benchmark: blog v0 2 | benchmark/blog_v0_2 | 5 | [benchmark-blog-v0-2.md](benchmark-blog-v0-2.md) |
| benchmark: boolq | benchmark/boolq | 4 | [benchmark-boolq.md](benchmark-boolq.md) |
| benchmark: deepseek v3 | benchmark/deepseek_v3 | 1 | [benchmark-deepseek-v3.md](benchmark-deepseek-v3.md) |
| benchmark: disaggregation | benchmark/disaggregation | 1 | [benchmark-disaggregation.md](benchmark-disaggregation.md) |
| benchmark: dllm | benchmark/dllm | 2 | [benchmark-dllm.md](benchmark-dllm.md) |
| benchmark: fla | benchmark/fla | 1 | [benchmark-fla.md](benchmark-fla.md) |
| benchmark: hellaswag | benchmark/hellaswag | 2 | [benchmark-hellaswag.md](benchmark-hellaswag.md) |
| benchmark: hf3fs | benchmark/hf3fs | 4 | [benchmark-hf3fs.md](benchmark-hf3fs.md) |
| benchmark: hicache | benchmark/hicache | 14 | [benchmark-hicache.md](benchmark-hicache.md) |
| benchmark: io | benchmark/io | 2 | [benchmark-io.md](benchmark-io.md) |
| benchmark: kernels | benchmark/kernels | 51 | [benchmark-kernels.md](benchmark-kernels.md) |
| benchmark: llava bench | benchmark/llava_bench | 7 | [benchmark-llava-bench.md](benchmark-llava-bench.md) |
| benchmark: lora | benchmark/lora | 2 | [benchmark-lora.md](benchmark-lora.md) |
| benchmark: mmmu | benchmark/mmmu | 6 | [benchmark-mmmu.md](benchmark-mmmu.md) |
| benchmark: ocr | benchmark/ocr | 4 | [benchmark-ocr.md](benchmark-ocr.md) |
| benchmark: prefill only | benchmark/prefill_only | 5 | [benchmark-prefill-only.md](benchmark-prefill-only.md) |
| benchmark: scheduler | benchmark/scheduler | 1 | [benchmark-scheduler.md](benchmark-scheduler.md) |
| benchmark: simulator | benchmark/simulator | 2 | [benchmark-simulator.md](benchmark-simulator.md) |
| benchmark: unified memory | benchmark/unified_memory | 1 | [benchmark-unified-memory.md](benchmark-unified-memory.md) |
| benchmark: uno | benchmark/uno | 5 | [benchmark-uno.md](benchmark-uno.md) |
| docker: all | docker | 32 | [docker-all.md](docker-all.md) |
| Documentation: cards | docs/cards | 61 | [docs-cards.md](docs-cards.md) |
| Documentation: cookbook/autoregressive | docs/cookbook/autoregressive | 132 | [docs-cookbook-autoregressive.md](docs-cookbook-autoregressive.md) |
| Documentation: cookbook/base | docs/cookbook/base | 3 | [docs-cookbook-base.md](docs-cookbook-base.md) |
| Documentation: cookbook/diffusion | docs/cookbook/diffusion | 41 | [docs-cookbook-diffusion.md](docs-cookbook-diffusion.md) |
| Documentation: cookbook/omni | docs/cookbook/omni | 2 | [docs-cookbook-omni.md](docs-cookbook-omni.md) |
| Documentation: cookbook/root-files | docs/cookbook/root-files | 1 | [docs-cookbook-root-files.md](docs-cookbook-root-files.md) |
| Documentation: cookbook/specbundle | docs/cookbook/specbundle | 2 | [docs-cookbook-specbundle.md](docs-cookbook-specbundle.md) |
| Documentation: cookbook/use-cases | docs/cookbook/use-cases | 1 | [docs-cookbook-use-cases.md](docs-cookbook-use-cases.md) |
| Documentation: cookbook/vla | docs/cookbook/vla | 4 | [docs-cookbook-vla.md](docs-cookbook-vla.md) |
| Documentation: demo | docs/demo | 1 | [docs-demo.md](docs-demo.md) |
| Documentation: docs/advanced features | docs/docs/advanced_features | 54 | [docs-docs-advanced-features.md](docs-docs-advanced-features.md) |
| Documentation: docs/basic usage | docs/docs/basic_usage | 12 | [docs-docs-basic-usage.md](docs-docs-basic-usage.md) |
| Documentation: docs/developer guide | docs/docs/developer_guide | 13 | [docs-docs-developer-guide.md](docs-docs-developer-guide.md) |
| Documentation: docs/get-started | docs/docs/get-started | 3 | [docs-docs-get-started.md](docs-docs-get-started.md) |
| Documentation: docs/hardware-platforms | docs/docs/hardware-platforms | 68 | [docs-docs-hardware-platforms.md](docs-docs-hardware-platforms.md) |
| Documentation: docs/references | docs/docs/references | 17 | [docs-docs-references.md](docs-docs-references.md) |
| Documentation: docs/root-files | docs/docs/root-files | 1 | [docs-docs-root-files.md](docs-docs-root-files.md) |
| Documentation: docs/sglang-diffusion | docs/docs/sglang-diffusion | 31 | [docs-docs-sglang-diffusion.md](docs-docs-sglang-diffusion.md) |
| Documentation: docs/supported-models | docs/docs/supported-models | 12 | [docs-docs-supported-models.md](docs-docs-supported-models.md) |
| Documentation: fonts | docs/fonts | 2 | [docs-fonts.md](docs-fonts.md) |
| Documentation: images | docs/images | 1 | [docs-images.md](docs-images.md) |
| Documentation: logo | docs/logo | 1 | [docs-logo.md](docs-logo.md) |
| Documentation: root-files | docs/root-files | 10 | [docs-root-files.md](docs-root-files.md) |
| Documentation: scripts | docs/scripts | 11 | [docs-scripts.md](docs-scripts.md) |
| Documentation: site/snippets/agentx | docs/site/snippets/agentx | 10 | [docs-site-snippets-agentx.md](docs-site-snippets-agentx.md) |
| Documentation: site/snippets/autoregressive | docs/site/snippets/autoregressive | 66 | [docs-site-snippets-autoregressive.md](docs-site-snippets-autoregressive.md) |
| Documentation: site/snippets/configs | docs/site/snippets/configs | 148 | [docs-site-snippets-configs.md](docs-site-snippets-configs.md) |
| Documentation: site/snippets/diffusion | docs/site/snippets/diffusion | 4 | [docs-site-snippets-diffusion.md](docs-site-snippets-diffusion.md) |
| Documentation: site/snippets/root-files | docs/site/snippets/root-files | 7 | [docs-site-snippets-root-files.md](docs-site-snippets-root-files.md) |
| Documentation: site/snippets/specbundle | docs/site/snippets/specbundle | 1 | [docs-site-snippets-specbundle.md](docs-site-snippets-specbundle.md) |
| examples: assets | examples/assets | 2 | [examples-assets.md](examples-assets.md) |
| examples: chat template | examples/chat_template | 9 | [examples-chat-template.md](examples-chat-template.md) |
| examples: checkpoint engine | examples/checkpoint_engine | 1 | [examples-checkpoint-engine.md](examples-checkpoint-engine.md) |
| examples: frontend language | examples/frontend_language | 37 | [examples-frontend-language.md](examples-frontend-language.md) |
| examples: monitoring | examples/monitoring | 8 | [examples-monitoring.md](examples-monitoring.md) |
| examples: profiler | examples/profiler | 3 | [examples-profiler.md](examples-profiler.md) |
| examples: runtime | examples/runtime | 32 | [examples-runtime.md](examples-runtime.md) |
| examples: sagemaker | examples/sagemaker | 1 | [examples-sagemaker.md](examples-sagemaker.md) |
| examples: usage | examples/usage | 8 | [examples-usage.md](examples-usage.md) |
| examples: watermark | examples/watermark | 2 | [examples-watermark.md](examples-watermark.md) |
| proto: all | proto | 16 | [proto-all.md](proto-all.md) |
| python: MANIFEST.in | python/MANIFEST.in | 1 | [python-manifest-in.md](python-manifest-in.md) |
| python: pyproject.toml | python/pyproject.toml | 1 | [python-pyproject-toml.md](python-pyproject-toml.md) |
| python: pyproject cpu.toml | python/pyproject_cpu.toml | 1 | [python-pyproject-cpu-toml.md](python-pyproject-cpu-toml.md) |
| python: pyproject npu.toml | python/pyproject_npu.toml | 1 | [python-pyproject-npu-toml.md](python-pyproject-npu-toml.md) |
| python: pyproject other.toml | python/pyproject_other.toml | 1 | [python-pyproject-other-toml.md](python-pyproject-other-toml.md) |
| python: pyproject xpu.toml | python/pyproject_xpu.toml | 1 | [python-pyproject-xpu-toml.md](python-pyproject-xpu-toml.md) |
| python: setup.py | python/setup.py | 1 | [python-setup-py.md](python-setup-py.md) |
| Python package: root-files | python/sglang | 11 | [python-root-files.md](python-root-files.md) |
| Python package: api/v1 | python/sglang/api/v1 | 1 | [python-api-v1.md](python-api-v1.md) |
| Python package: benchmark | python/sglang/benchmark | 16 | [python-benchmark.md](python-benchmark.md) |
| Python package: benchmark/datasets | python/sglang/benchmark/datasets | 13 | [python-benchmark-datasets.md](python-benchmark-datasets.md) |
| Python package: cli | python/sglang/cli | 8 | [python-cli.md](python-cli.md) |
| Python package: cli/ commands | python/sglang/cli/_commands | 147 | [python-cli-commands.md](python-cli-commands.md) |
| Python package: encoder/v1 | python/sglang/encoder/v1 | 3 | [python-encoder-v1.md](python-encoder-v1.md) |
| AOT kernels: root | python/sglang/kernels/aot | 20 | [kernels-aot-root.md](kernels-aot-root.md) |
| AOT kernels: benchmark | python/sglang/kernels/aot/benchmark | 19 | [kernels-aot-benchmark.md](kernels-aot-benchmark.md) |
| AOT kernels: cmake | python/sglang/kernels/aot/cmake | 1 | [kernels-aot-cmake.md](kernels-aot-cmake.md) |
| AOT kernels: csrc | python/sglang/kernels/aot/csrc | 4 | [kernels-aot-csrc.md](kernels-aot-csrc.md) |
| AOT kernels: csrc/allreduce | python/sglang/kernels/aot/csrc/allreduce | 9 | [kernels-aot-csrc-allreduce.md](kernels-aot-csrc-allreduce.md) |
| AOT kernels: csrc/attention | python/sglang/kernels/aot/csrc/attention | 1 | [kernels-aot-csrc-attention.md](kernels-aot-csrc-attention.md) |
| AOT kernels: csrc/cpu | python/sglang/kernels/aot/csrc/cpu | 45 | [kernels-aot-csrc-cpu.md](kernels-aot-csrc-cpu.md) |
| AOT kernels: csrc/cutlass extensions | python/sglang/kernels/aot/csrc/cutlass_extensions | 13 | [kernels-aot-csrc-cutlass-extensions.md](kernels-aot-csrc-cutlass-extensions.md) |
| AOT kernels: csrc/elementwise | python/sglang/kernels/aot/csrc/elementwise | 11 | [kernels-aot-csrc-elementwise.md](kernels-aot-csrc-elementwise.md) |
| AOT kernels: csrc/expert specialization | python/sglang/kernels/aot/csrc/expert_specialization | 10 | [kernels-aot-csrc-expert-specialization.md](kernels-aot-csrc-expert-specialization.md) |
| AOT kernels: csrc/gemm | python/sglang/kernels/aot/csrc/gemm | 6 | [kernels-aot-csrc-gemm.md](kernels-aot-csrc-gemm.md) |
| AOT kernels: csrc/grammar | python/sglang/kernels/aot/csrc/grammar | 1 | [kernels-aot-csrc-grammar.md](kernels-aot-csrc-grammar.md) |
| AOT kernels: csrc/infllm v2 | python/sglang/kernels/aot/csrc/infllm_v2 | 22 | [kernels-aot-csrc-infllm-v2.md](kernels-aot-csrc-infllm-v2.md) |
| AOT kernels: csrc/kvcacheio | python/sglang/kernels/aot/csrc/kvcacheio | 1 | [kernels-aot-csrc-kvcacheio.md](kernels-aot-csrc-kvcacheio.md) |
| AOT kernels: csrc/mamba | python/sglang/kernels/aot/csrc/mamba | 2 | [kernels-aot-csrc-mamba.md](kernels-aot-csrc-mamba.md) |
| AOT kernels: csrc/memory | python/sglang/kernels/aot/csrc/memory | 1 | [kernels-aot-csrc-memory.md](kernels-aot-csrc-memory.md) |
| AOT kernels: csrc/metal | python/sglang/kernels/aot/csrc/metal | 3 | [kernels-aot-csrc-metal.md](kernels-aot-csrc-metal.md) |
| AOT kernels: csrc/moe | python/sglang/kernels/aot/csrc/moe | 15 | [kernels-aot-csrc-moe.md](kernels-aot-csrc-moe.md) |
| AOT kernels: csrc/musa | python/sglang/kernels/aot/csrc/musa | 6 | [kernels-aot-csrc-musa.md](kernels-aot-csrc-musa.md) |
| AOT kernels: csrc/quantization | python/sglang/kernels/aot/csrc/quantization | 5 | [kernels-aot-csrc-quantization.md](kernels-aot-csrc-quantization.md) |
| AOT kernels: csrc/speculative | python/sglang/kernels/aot/csrc/speculative | 5 | [kernels-aot-csrc-speculative.md](kernels-aot-csrc-speculative.md) |
| AOT kernels: include | python/sglang/kernels/aot/include | 21 | [kernels-aot-include.md](kernels-aot-include.md) |
| AOT kernels: python | python/sglang/kernels/aot/python | 31 | [kernels-aot-python.md](kernels-aot-python.md) |
| AOT kernels: tests | python/sglang/kernels/aot/tests | 27 | [kernels-aot-tests.md](kernels-aot-tests.md) |
| Kernel package: arch | python/sglang/kernels/arch | 4 | [kernels-arch.md](kernels-arch.md) |
| Kernel package: cake_kernels | python/sglang/kernels/cake_kernels | 3 | [kernels-cake-kernels.md](kernels-cake-kernels.md) |
| Kernel package: control-plane | python/sglang/kernels/control-plane | 8 | [kernels-control-plane.md](kernels-control-plane.md) |
| JIT kernels: root | python/sglang/kernels/jit | 4 | [kernels-jit-root.md](kernels-jit-root.md) |
| JIT kernels: benchmark | python/sglang/kernels/jit/benchmark | 9 | [kernels-jit-benchmark.md](kernels-jit-benchmark.md) |
| JIT kernels: csrc/attention | python/sglang/kernels/jit/csrc/attention | 11 | [kernels-jit-csrc-attention.md](kernels-jit-csrc-attention.md) |
| JIT kernels: csrc/deep select | python/sglang/kernels/jit/csrc/deep_select | 22 | [kernels-jit-csrc-deep-select.md](kernels-jit-csrc-deep-select.md) |
| JIT kernels: csrc/deepseek v32 | python/sglang/kernels/jit/csrc/deepseek_v32 | 1 | [kernels-jit-csrc-deepseek-v32.md](kernels-jit-csrc-deepseek-v32.md) |
| JIT kernels: csrc/deepseek v4 | python/sglang/kernels/jit/csrc/deepseek_v4 | 31 | [kernels-jit-csrc-deepseek-v4.md](kernels-jit-csrc-deepseek-v4.md) |
| JIT kernels: csrc/diffusion | python/sglang/kernels/jit/csrc/diffusion | 22 | [kernels-jit-csrc-diffusion.md](kernels-jit-csrc-diffusion.md) |
| JIT kernels: csrc/distributed | python/sglang/kernels/jit/csrc/distributed | 16 | [kernels-jit-csrc-distributed.md](kernels-jit-csrc-distributed.md) |
| JIT kernels: csrc/dsa | python/sglang/kernels/jit/csrc/dsa | 12 | [kernels-jit-csrc-dsa.md](kernels-jit-csrc-dsa.md) |
| JIT kernels: csrc/dsa gfx950 | python/sglang/kernels/jit/csrc/dsa_gfx950 | 4 | [kernels-jit-csrc-dsa-gfx950.md](kernels-jit-csrc-dsa-gfx950.md) |
| JIT kernels: csrc/elementwise | python/sglang/kernels/jit/csrc/elementwise | 25 | [kernels-jit-csrc-elementwise.md](kernels-jit-csrc-elementwise.md) |
| JIT kernels: csrc/fast-hadamard-transform | python/sglang/kernels/jit/csrc/fast-hadamard-transform | 6 | [kernels-jit-csrc-fast-hadamard-transform.md](kernels-jit-csrc-fast-hadamard-transform.md) |
| JIT kernels: csrc/gemm | python/sglang/kernels/jit/csrc/gemm | 36 | [kernels-jit-csrc-gemm.md](kernels-jit-csrc-gemm.md) |
| JIT kernels: csrc/gemma4 | python/sglang/kernels/jit/csrc/gemma4 | 1 | [kernels-jit-csrc-gemma4.md](kernels-jit-csrc-gemma4.md) |
| JIT kernels: csrc/inkling | python/sglang/kernels/jit/csrc/inkling | 12 | [kernels-jit-csrc-inkling.md](kernels-jit-csrc-inkling.md) |
| JIT kernels: csrc/inkling2 | python/sglang/kernels/jit/csrc/inkling2 | 12 | [kernels-jit-csrc-inkling2.md](kernels-jit-csrc-inkling2.md) |
| JIT kernels: csrc/kimi k3 | python/sglang/kernels/jit/csrc/kimi_k3 | 10 | [kernels-jit-csrc-kimi-k3.md](kernels-jit-csrc-kimi-k3.md) |
| JIT kernels: csrc/kv canary | python/sglang/kernels/jit/csrc/kv_canary | 6 | [kernels-jit-csrc-kv-canary.md](kernels-jit-csrc-kv-canary.md) |
| JIT kernels: csrc/kvcacheio | python/sglang/kernels/jit/csrc/kvcacheio | 8 | [kernels-jit-csrc-kvcacheio.md](kernels-jit-csrc-kvcacheio.md) |
| JIT kernels: csrc/lora | python/sglang/kernels/jit/csrc/lora | 2 | [kernels-jit-csrc-lora.md](kernels-jit-csrc-lora.md) |
| JIT kernels: csrc/lplb | python/sglang/kernels/jit/csrc/lplb | 4 | [kernels-jit-csrc-lplb.md](kernels-jit-csrc-lplb.md) |
| JIT kernels: csrc/mamba | python/sglang/kernels/jit/csrc/mamba | 1 | [kernels-jit-csrc-mamba.md](kernels-jit-csrc-mamba.md) |
| JIT kernels: csrc/minicpm sala | python/sglang/kernels/jit/csrc/minicpm_sala | 1 | [kernels-jit-csrc-minicpm-sala.md](kernels-jit-csrc-minicpm-sala.md) |
| JIT kernels: csrc/minimax | python/sglang/kernels/jit/csrc/minimax | 6 | [kernels-jit-csrc-minimax.md](kernels-jit-csrc-minimax.md) |
| JIT kernels: csrc/moe | python/sglang/kernels/jit/csrc/moe | 19 | [kernels-jit-csrc-moe.md](kernels-jit-csrc-moe.md) |
| JIT kernels: csrc/muse spark | python/sglang/kernels/jit/csrc/muse_spark | 6 | [kernels-jit-csrc-muse-spark.md](kernels-jit-csrc-muse-spark.md) |
| JIT kernels: csrc/ngram corpus | python/sglang/kernels/jit/csrc/ngram_corpus | 11 | [kernels-jit-csrc-ngram-corpus.md](kernels-jit-csrc-ngram-corpus.md) |
| JIT kernels: csrc/occupancy | python/sglang/kernels/jit/csrc/occupancy | 1 | [kernels-jit-csrc-occupancy.md](kernels-jit-csrc-occupancy.md) |
| JIT kernels: csrc/qprep bf16 fp8 sm90 | python/sglang/kernels/jit/csrc/qprep_bf16_fp8_sm90 | 3 | [kernels-jit-csrc-qprep-bf16-fp8-sm90.md](kernels-jit-csrc-qprep-bf16-fp8-sm90.md) |
| JIT kernels: csrc/sampling | python/sglang/kernels/jit/csrc/sampling | 5 | [kernels-jit-csrc-sampling.md](kernels-jit-csrc-sampling.md) |
| JIT kernels: csrc/sparse mla q8kv8 prefill sm90 | python/sglang/kernels/jit/csrc/sparse_mla_q8kv8_prefill_sm90 | 8 | [kernels-jit-csrc-sparse-mla-q8kv8-prefill-sm90.md](kernels-jit-csrc-sparse-mla-q8kv8-prefill-sm90.md) |
| JIT kernels: csrc/speculative | python/sglang/kernels/jit/csrc/speculative | 6 | [kernels-jit-csrc-speculative.md](kernels-jit-csrc-speculative.md) |
| JIT kernels: debug | python/sglang/kernels/jit/debug | 2 | [kernels-jit-debug.md](kernels-jit-debug.md) |
| JIT kernels: include | python/sglang/kernels/jit/include | 46 | [kernels-jit-include.md](kernels-jit-include.md) |
| JIT kernels: utils | python/sglang/kernels/jit/utils | 18 | [kernels-jit-utils.md](kernels-jit-utils.md) |
| Kernel package: kda_kernels | python/sglang/kernels/kda_kernels | 30 | [kernels-kda-kernels.md](kernels-kda-kernels.md) |
| Kernel operation wrappers: root-files | python/sglang/kernels/ops/ | 1 | [kernels-ops-root-files.md](kernels-ops-root-files.md) |
| Kernel operation wrappers: activation | python/sglang/kernels/ops/activation | 14 | [kernels-ops-activation.md](kernels-ops-activation.md) |
| Kernel operation wrappers: attention-core | python/sglang/kernels/ops/attention | 104 | [kernels-ops-attention-core.md](kernels-ops-attention-core.md) |
| Kernel operation wrappers: attention/cute utils | python/sglang/kernels/ops/attention/cute_utils | 3 | [kernels-ops-attention-cute-utils.md](kernels-ops-attention-cute-utils.md) |
| Kernel operation wrappers: attention/dsa | python/sglang/kernels/ops/attention/dsa | 42 | [kernels-ops-attention-dsa.md](kernels-ops-attention-dsa.md) |
| Kernel operation wrappers: attention/dsv4 | python/sglang/kernels/ops/attention/dsv4 | 55 | [kernels-ops-attention-dsv4.md](kernels-ops-attention-dsv4.md) |
| Kernel operation wrappers: attention/fa4 sm120 | python/sglang/kernels/ops/attention/fa4_sm120 | 8 | [kernels-ops-attention-fa4-sm120.md](kernels-ops-attention-fa4-sm120.md) |
| Kernel operation wrappers: attention/fla | python/sglang/kernels/ops/attention/fla | 16 | [kernels-ops-attention-fla.md](kernels-ops-attention-fla.md) |
| Kernel operation wrappers: attention/flash attn | python/sglang/kernels/ops/attention/flash_attn | 41 | [kernels-ops-attention-flash-attn.md](kernels-ops-attention-flash-attn.md) |
| Kernel operation wrappers: attention/fp8 fa sm120 | python/sglang/kernels/ops/attention/fp8_fa_sm120 | 4 | [kernels-ops-attention-fp8-fa-sm120.md](kernels-ops-attention-fp8-fa-sm120.md) |
| Kernel operation wrappers: attention/helion | python/sglang/kernels/ops/attention/helion | 5 | [kernels-ops-attention-helion.md](kernels-ops-attention-helion.md) |
| Kernel operation wrappers: attention/kda flydsl | python/sglang/kernels/ops/attention/kda_flydsl | 5 | [kernels-ops-attention-kda-flydsl.md](kernels-ops-attention-kda-flydsl.md) |
| Kernel operation wrappers: attention/linear | python/sglang/kernels/ops/attention/linear | 28 | [kernels-ops-attention-linear.md](kernels-ops-attention-linear.md) |
| Kernel operation wrappers: attention/minicpm sala | python/sglang/kernels/ops/attention/minicpm_sala | 2 | [kernels-ops-attention-minicpm-sala.md](kernels-ops-attention-minicpm-sala.md) |
| Kernel operation wrappers: attention/minimax sparse | python/sglang/kernels/ops/attention/minimax_sparse | 19 | [kernels-ops-attention-minimax-sparse.md](kernels-ops-attention-minimax-sparse.md) |
| Kernel operation wrappers: attention/msa v1 | python/sglang/kernels/ops/attention/msa_v1 | 3 | [kernels-ops-attention-msa-v1.md](kernels-ops-attention-msa-v1.md) |
| Kernel operation wrappers: attention/unlimited ocr dash | python/sglang/kernels/ops/attention/unlimited_ocr_dash | 10 | [kernels-ops-attention-unlimited-ocr-dash.md](kernels-ops-attention-unlimited-ocr-dash.md) |
| Kernel operation wrappers: attention/vattn asm gfx950 | python/sglang/kernels/ops/attention/vattn_asm_gfx950 | 3 | [kernels-ops-attention-vattn-asm-gfx950.md](kernels-ops-attention-vattn-asm-gfx950.md) |
| Kernel operation wrappers: communication | python/sglang/kernels/ops/communication | 38 | [kernels-ops-communication.md](kernels-ops-communication.md) |
| Kernel operation wrappers: diffusion | python/sglang/kernels/ops/diffusion | 130 | [kernels-ops-diffusion.md](kernels-ops-diffusion.md) |
| Kernel operation wrappers: elementwise | python/sglang/kernels/ops/elementwise | 15 | [kernels-ops-elementwise.md](kernels-ops-elementwise.md) |
| Kernel operation wrappers: embeddings | python/sglang/kernels/ops/embeddings | 9 | [kernels-ops-embeddings.md](kernels-ops-embeddings.md) |
| Kernel operation wrappers: gemm | python/sglang/kernels/ops/gemm | 274 | [kernels-ops-gemm.md](kernels-ops-gemm.md) |
| Kernel operation wrappers: grammar | python/sglang/kernels/ops/grammar | 4 | [kernels-ops-grammar.md](kernels-ops-grammar.md) |
| Kernel operation wrappers: kv canary | python/sglang/kernels/ops/kv_canary | 16 | [kernels-ops-kv-canary.md](kernels-ops-kv-canary.md) |
| Kernel operation wrappers: kvcache | python/sglang/kernels/ops/kvcache | 34 | [kernels-ops-kvcache.md](kernels-ops-kvcache.md) |
| Kernel operation wrappers: layernorm | python/sglang/kernels/ops/layernorm | 39 | [kernels-ops-layernorm.md](kernels-ops-layernorm.md) |
| Kernel operation wrappers: lora | python/sglang/kernels/ops/lora | 69 | [kernels-ops-lora.md](kernels-ops-lora.md) |
| Kernel operation wrappers: lplb | python/sglang/kernels/ops/lplb | 4 | [kernels-ops-lplb.md](kernels-ops-lplb.md) |
| Kernel operation wrappers: mamba | python/sglang/kernels/ops/mamba | 23 | [kernels-ops-mamba.md](kernels-ops-mamba.md) |
| Kernel operation wrappers: memory | python/sglang/kernels/ops/memory | 13 | [kernels-ops-memory.md](kernels-ops-memory.md) |
| Kernel operation wrappers: mm | python/sglang/kernels/ops/mm | 4 | [kernels-ops-mm.md](kernels-ops-mm.md) |
| Kernel operation wrappers: moe | python/sglang/kernels/ops/moe | 93 | [kernels-ops-moe.md](kernels-ops-moe.md) |
| Kernel operation wrappers: quantization | python/sglang/kernels/ops/quantization | 38 | [kernels-ops-quantization.md](kernels-ops-quantization.md) |
| Kernel operation wrappers: sampling | python/sglang/kernels/ops/sampling | 16 | [kernels-ops-sampling.md](kernels-ops-sampling.md) |
| Kernel operation wrappers: speculative | python/sglang/kernels/ops/speculative | 48 | [kernels-ops-speculative.md](kernels-ops-speculative.md) |
| Kernel package: plugin_kernels | python/sglang/kernels/plugin_kernels | 6 | [kernels-plugin-kernels.md](kernels-plugin-kernels.md) |
| Python package: lang | python/sglang/lang | 7 | [python-lang.md](python-lang.md) |
| Python package: lang/backend | python/sglang/lang/backend | 7 | [python-lang-backend.md](python-lang-backend.md) |
| Diffusion package: root-files | python/sglang/multimodal_gen | 4 | [diffusion-root-files.md](diffusion-root-files.md) |
| Diffusion package: .agents | python/sglang/multimodal_gen/.agents | 11 | [diffusion-agents.md](diffusion-agents.md) |
| Diffusion package: .claude | python/sglang/multimodal_gen/.claude | 2 | [diffusion-claude.md](diffusion-claude.md) |
| Diffusion package: apps | python/sglang/multimodal_gen/apps | 57 | [diffusion-apps.md](diffusion-apps.md) |
| Diffusion package: benchmarks | python/sglang/multimodal_gen/benchmarks | 7 | [diffusion-benchmarks.md](diffusion-benchmarks.md) |
| Diffusion package: configs | python/sglang/multimodal_gen/configs | 5 | [diffusion-configs.md](diffusion-configs.md) |
| Diffusion configuration: backend/vmoba | python/sglang/multimodal_gen/configs/backend/vmoba | 2 | [diffusion-configs-backend-vmoba.md](diffusion-configs-backend-vmoba.md) |
| Diffusion configuration: models | python/sglang/multimodal_gen/configs/models | 3 | [diffusion-configs-models.md](diffusion-configs-models.md) |
| Diffusion configuration: models/adapter | python/sglang/multimodal_gen/configs/models/adapter | 4 | [diffusion-configs-models-adapter.md](diffusion-configs-models-adapter.md) |
| Diffusion configuration: models/bridges | python/sglang/multimodal_gen/configs/models/bridges | 2 | [diffusion-configs-models-bridges.md](diffusion-configs-models-bridges.md) |
| Diffusion configuration: models/decoders | python/sglang/multimodal_gen/configs/models/decoders | 2 | [diffusion-configs-models-decoders.md](diffusion-configs-models-decoders.md) |
| Diffusion configuration: models/dits | python/sglang/multimodal_gen/configs/models/dits | 49 | [diffusion-configs-models-dits.md](diffusion-configs-models-dits.md) |
| Diffusion configuration: models/encoders | python/sglang/multimodal_gen/configs/models/encoders | 20 | [diffusion-configs-models-encoders.md](diffusion-configs-models-encoders.md) |
| Diffusion configuration: models/upsamplers | python/sglang/multimodal_gen/configs/models/upsamplers | 2 | [diffusion-configs-models-upsamplers.md](diffusion-configs-models-upsamplers.md) |
| Diffusion configuration: models/vaes | python/sglang/multimodal_gen/configs/models/vaes | 28 | [diffusion-configs-models-vaes.md](diffusion-configs-models-vaes.md) |
| Diffusion configuration: models/vocoder | python/sglang/multimodal_gen/configs/models/vocoder | 3 | [diffusion-configs-models-vocoder.md](diffusion-configs-models-vocoder.md) |
| Diffusion configuration: pipeline_configs | python/sglang/multimodal_gen/configs/pipeline_configs | 54 | [diffusion-configs-pipeline-configs.md](diffusion-configs-pipeline-configs.md) |
| Diffusion configuration: post_training | python/sglang/multimodal_gen/configs/post_training | 2 | [diffusion-configs-post-training.md](diffusion-configs-post-training.md) |
| Diffusion configuration: post_training/pipeline_configs | python/sglang/multimodal_gen/configs/post_training/pipeline_configs | 3 | [diffusion-configs-post-training-pipeline-configs.md](diffusion-configs-post-training-pipeline-configs.md) |
| Diffusion configuration: quantization | python/sglang/multimodal_gen/configs/quantization | 2 | [diffusion-configs-quantization.md](diffusion-configs-quantization.md) |
| Diffusion configuration: sample | python/sglang/multimodal_gen/configs/sample | 55 | [diffusion-configs-sample.md](diffusion-configs-sample.md) |
| Diffusion package: csrc | python/sglang/multimodal_gen/csrc | 2 | [diffusion-csrc.md](diffusion-csrc.md) |
| Diffusion package: runtime | python/sglang/multimodal_gen/runtime | 5 | [diffusion-runtime.md](diffusion-runtime.md) |
| Diffusion runtime: breakable cuda graph | python/sglang/multimodal_gen/runtime/breakable_cuda_graph | 4 | [diffusion-runtime-breakable-cuda-graph.md](diffusion-runtime-breakable-cuda-graph.md) |
| Diffusion runtime: breakable cuda graph/model padders | python/sglang/multimodal_gen/runtime/breakable_cuda_graph/model_padders | 9 | [diffusion-runtime-breakable-cuda-graph-model-padders.md](diffusion-runtime-breakable-cuda-graph-model-padders.md) |
| Diffusion runtime: cache | python/sglang/multimodal_gen/runtime/cache | 5 | [diffusion-runtime-cache.md](diffusion-runtime-cache.md) |
| Diffusion runtime: disaggregation | python/sglang/multimodal_gen/runtime/disaggregation | 8 | [diffusion-runtime-disaggregation.md](diffusion-runtime-disaggregation.md) |
| Diffusion runtime: disaggregation/transport | python/sglang/multimodal_gen/runtime/disaggregation/transport | 8 | [diffusion-runtime-disaggregation-transport.md](diffusion-runtime-disaggregation-transport.md) |
| Diffusion runtime: distributed | python/sglang/multimodal_gen/runtime/distributed | 10 | [diffusion-runtime-distributed.md](diffusion-runtime-distributed.md) |
| Diffusion runtime: distributed/device communicators | python/sglang/multimodal_gen/runtime/distributed/device_communicators | 10 | [diffusion-runtime-distributed-device-communicators.md](diffusion-runtime-distributed-device-communicators.md) |
| Diffusion runtime: entrypoints | python/sglang/multimodal_gen/runtime/entrypoints | 5 | [diffusion-runtime-entrypoints.md](diffusion-runtime-entrypoints.md) |
| Diffusion runtime: entrypoints/action | python/sglang/multimodal_gen/runtime/entrypoints/action | 6 | [diffusion-runtime-entrypoints-action.md](diffusion-runtime-entrypoints-action.md) |
| Diffusion runtime: entrypoints/cli | python/sglang/multimodal_gen/runtime/entrypoints/cli | 6 | [diffusion-runtime-entrypoints-cli.md](diffusion-runtime-entrypoints-cli.md) |
| Diffusion runtime: entrypoints/openai | python/sglang/multimodal_gen/runtime/entrypoints/openai | 23 | [diffusion-runtime-entrypoints-openai.md](diffusion-runtime-entrypoints-openai.md) |
| Diffusion runtime: entrypoints/post training | python/sglang/multimodal_gen/runtime/entrypoints/post_training | 5 | [diffusion-runtime-entrypoints-post-training.md](diffusion-runtime-entrypoints-post-training.md) |
| Diffusion runtime: layers | python/sglang/multimodal_gen/runtime/layers | 15 | [diffusion-runtime-layers.md](diffusion-runtime-layers.md) |
| Diffusion runtime: layers/attention | python/sglang/multimodal_gen/runtime/layers/attention | 45 | [diffusion-runtime-layers-attention.md](diffusion-runtime-layers-attention.md) |
| Diffusion runtime: layers/kvcache | python/sglang/multimodal_gen/runtime/layers/kvcache | 4 | [diffusion-runtime-layers-kvcache.md](diffusion-runtime-layers-kvcache.md) |
| Diffusion runtime: layers/lora | python/sglang/multimodal_gen/runtime/layers/lora | 1 | [diffusion-runtime-layers-lora.md](diffusion-runtime-layers-lora.md) |
| Diffusion runtime: layers/quantization | python/sglang/multimodal_gen/runtime/layers/quantization | 33 | [diffusion-runtime-layers-quantization.md](diffusion-runtime-layers-quantization.md) |
| Diffusion runtime: layers/rotary embedding | python/sglang/multimodal_gen/runtime/layers/rotary_embedding | 5 | [diffusion-runtime-layers-rotary-embedding.md](diffusion-runtime-layers-rotary-embedding.md) |
| Diffusion runtime: loader | python/sglang/multimodal_gen/runtime/loader | 11 | [diffusion-runtime-loader.md](diffusion-runtime-loader.md) |
| Diffusion runtime: loader/comfyui checkpoints | python/sglang/multimodal_gen/runtime/loader/comfyui_checkpoints | 8 | [diffusion-runtime-loader-comfyui-checkpoints.md](diffusion-runtime-loader-comfyui-checkpoints.md) |
| Diffusion runtime: loader/component loaders | python/sglang/multimodal_gen/runtime/loader/component_loaders | 18 | [diffusion-runtime-loader-component-loaders.md](diffusion-runtime-loader-component-loaders.md) |
| Diffusion runtime: loader/weight readers | python/sglang/multimodal_gen/runtime/loader/weight_readers | 4 | [diffusion-runtime-loader-weight-readers.md](diffusion-runtime-loader-weight-readers.md) |
| Diffusion runtime: managers | python/sglang/multimodal_gen/runtime/managers | 12 | [diffusion-runtime-managers.md](diffusion-runtime-managers.md) |
| Diffusion runtime: managers/memory managers | python/sglang/multimodal_gen/runtime/managers/memory_managers | 12 | [diffusion-runtime-managers-memory-managers.md](diffusion-runtime-managers-memory-managers.md) |
| Diffusion runtime: models | python/sglang/multimodal_gen/runtime/models | 3 | [diffusion-runtime-models.md](diffusion-runtime-models.md) |
| Diffusion runtime: models/adapter | python/sglang/multimodal_gen/runtime/models/adapter | 3 | [diffusion-runtime-models-adapter.md](diffusion-runtime-models-adapter.md) |
| Diffusion runtime: models/bridges | python/sglang/multimodal_gen/runtime/models/bridges | 2 | [diffusion-runtime-models-bridges.md](diffusion-runtime-models-bridges.md) |
| Diffusion runtime: models/decoders | python/sglang/multimodal_gen/runtime/models/decoders | 1 | [diffusion-runtime-models-decoders.md](diffusion-runtime-models-decoders.md) |
| Diffusion runtime: models/dits | python/sglang/multimodal_gen/runtime/models/dits | 72 | [diffusion-runtime-models-dits.md](diffusion-runtime-models-dits.md) |
| Diffusion runtime: models/encoders | python/sglang/multimodal_gen/runtime/models/encoders | 26 | [diffusion-runtime-models-encoders.md](diffusion-runtime-models-encoders.md) |
| Diffusion runtime: models/schedulers | python/sglang/multimodal_gen/runtime/models/schedulers | 14 | [diffusion-runtime-models-schedulers.md](diffusion-runtime-models-schedulers.md) |
| Diffusion runtime: models/sensenova u1 | python/sglang/multimodal_gen/runtime/models/sensenova_u1 | 14 | [diffusion-runtime-models-sensenova-u1.md](diffusion-runtime-models-sensenova-u1.md) |
| Diffusion runtime: models/upsampler | python/sglang/multimodal_gen/runtime/models/upsampler | 3 | [diffusion-runtime-models-upsampler.md](diffusion-runtime-models-upsampler.md) |
| Diffusion runtime: models/vaes | python/sglang/multimodal_gen/runtime/models/vaes | 60 | [diffusion-runtime-models-vaes.md](diffusion-runtime-models-vaes.md) |
| Diffusion runtime: models/vlas | python/sglang/multimodal_gen/runtime/models/vlas | 3 | [diffusion-runtime-models-vlas.md](diffusion-runtime-models-vlas.md) |
| Diffusion runtime: models/vocoder | python/sglang/multimodal_gen/runtime/models/vocoder | 1 | [diffusion-runtime-models-vocoder.md](diffusion-runtime-models-vocoder.md) |
| Diffusion runtime: observability | python/sglang/multimodal_gen/runtime/observability | 2 | [diffusion-runtime-observability.md](diffusion-runtime-observability.md) |
| Diffusion runtime: pipelines | python/sglang/multimodal_gen/runtime/pipelines | 58 | [diffusion-runtime-pipelines.md](diffusion-runtime-pipelines.md) |
| Diffusion runtime: pipelines core | python/sglang/multimodal_gen/runtime/pipelines_core | 7 | [diffusion-runtime-pipelines-core.md](diffusion-runtime-pipelines-core.md) |
| Diffusion runtime: pipelines core/executors | python/sglang/multimodal_gen/runtime/pipelines_core/executors | 3 | [diffusion-runtime-pipelines-core-executors.md](diffusion-runtime-pipelines-core-executors.md) |
| Diffusion runtime: pipelines core/lora | python/sglang/multimodal_gen/runtime/pipelines_core/lora | 5 | [diffusion-runtime-pipelines-core-lora.md](diffusion-runtime-pipelines-core-lora.md) |
| Diffusion runtime: pipelines core/stages | python/sglang/multimodal_gen/runtime/pipelines_core/stages | 176 | [diffusion-runtime-pipelines-core-stages.md](diffusion-runtime-pipelines-core-stages.md) |
| Diffusion runtime: platforms | python/sglang/multimodal_gen/runtime/platforms | 11 | [diffusion-runtime-platforms.md](diffusion-runtime-platforms.md) |
| Diffusion runtime: post training | python/sglang/multimodal_gen/runtime/post_training | 10 | [diffusion-runtime-post-training.md](diffusion-runtime-post-training.md) |
| Diffusion runtime: postprocess | python/sglang/multimodal_gen/runtime/postprocess | 4 | [diffusion-runtime-postprocess.md](diffusion-runtime-postprocess.md) |
| Diffusion runtime: realtime | python/sglang/multimodal_gen/runtime/realtime | 6 | [diffusion-runtime-realtime.md](diffusion-runtime-realtime.md) |
| Diffusion runtime: realtime/states | python/sglang/multimodal_gen/runtime/realtime/states | 4 | [diffusion-runtime-realtime-states.md](diffusion-runtime-realtime-states.md) |
| Diffusion runtime: server args | python/sglang/multimodal_gen/runtime/server_args | 4 | [diffusion-runtime-server-args.md](diffusion-runtime-server-args.md) |
| Diffusion runtime: utils | python/sglang/multimodal_gen/runtime/utils | 24 | [diffusion-runtime-utils.md](diffusion-runtime-utils.md) |
| Diffusion runtime: vla | python/sglang/multimodal_gen/runtime/vla | 13 | [diffusion-runtime-vla.md](diffusion-runtime-vla.md) |
| Diffusion runtime: weights | python/sglang/multimodal_gen/runtime/weights | 2 | [diffusion-runtime-weights.md](diffusion-runtime-weights.md) |
| Diffusion tests: root-files | python/sglang/multimodal_gen/test/root-files | 5 | [diffusion-tests-root-files.md](diffusion-tests-root-files.md) |
| Diffusion tests: runner | python/sglang/multimodal_gen/test/runner | 4 | [diffusion-tests-runner.md](diffusion-tests-runner.md) |
| Diffusion tests: scripts | python/sglang/multimodal_gen/test/scripts | 2 | [diffusion-tests-scripts.md](diffusion-tests-scripts.md) |
| Diffusion tests: server | python/sglang/multimodal_gen/test/server | 19 | [diffusion-tests-server.md](diffusion-tests-server.md) |
| Diffusion tests: server/ascend | python/sglang/multimodal_gen/test/server/ascend | 6 | [diffusion-tests-server-ascend.md](diffusion-tests-server-ascend.md) |
| Diffusion tests: server/common | python/sglang/multimodal_gen/test/server/common | 4 | [diffusion-tests-server-common.md](diffusion-tests-server-common.md) |
| Diffusion tests: server/configs | python/sglang/multimodal_gen/test/server/configs | 3 | [diffusion-tests-server-configs.md](diffusion-tests-server-configs.md) |
| Diffusion tests: server/consistency thresholds | python/sglang/multimodal_gen/test/server/consistency_thresholds | 4 | [diffusion-tests-server-consistency-thresholds.md](diffusion-tests-server-consistency-thresholds.md) |
| Diffusion tests: server/musa | python/sglang/multimodal_gen/test/server/musa | 6 | [diffusion-tests-server-musa.md](diffusion-tests-server-musa.md) |
| Diffusion tests: server/perf baselines | python/sglang/multimodal_gen/test/server/perf_baselines | 5 | [diffusion-tests-server-perf-baselines.md](diffusion-tests-server-perf-baselines.md) |
| Diffusion tests: single test file | python/sglang/multimodal_gen/test/single_test_file | 25 | [diffusion-tests-single-test-file.md](diffusion-tests-single-test-file.md) |
| Diffusion tests: single test file/component accuracy | python/sglang/multimodal_gen/test/single_test_file/component_accuracy | 9 | [diffusion-tests-single-test-file-component-accuracy.md](diffusion-tests-single-test-file-component-accuracy.md) |
| Diffusion tests: unit/adapter | python/sglang/multimodal_gen/test/unit/adapter | 1 | [diffusion-tests-unit-adapter.md](diffusion-tests-unit-adapter.md) |
| Diffusion tests: unit/aiter | python/sglang/multimodal_gen/test/unit/aiter | 1 | [diffusion-tests-unit-aiter.md](diffusion-tests-unit-aiter.md) |
| Diffusion tests: unit/api | python/sglang/multimodal_gen/test/unit/api | 2 | [diffusion-tests-unit-api.md](diffusion-tests-unit-api.md) |
| Diffusion tests: unit/ascend | python/sglang/multimodal_gen/test/unit/ascend | 1 | [diffusion-tests-unit-ascend.md](diffusion-tests-unit-ascend.md) |
| Diffusion tests: unit/attention | python/sglang/multimodal_gen/test/unit/attention | 16 | [diffusion-tests-unit-attention.md](diffusion-tests-unit-attention.md) |
| Diffusion tests: unit/cache | python/sglang/multimodal_gen/test/unit/cache | 7 | [diffusion-tests-unit-cache.md](diffusion-tests-unit-cache.md) |
| Diffusion tests: unit/cfg | python/sglang/multimodal_gen/test/unit/cfg | 2 | [diffusion-tests-unit-cfg.md](diffusion-tests-unit-cfg.md) |
| Diffusion tests: unit/comfyui | python/sglang/multimodal_gen/test/unit/comfyui | 12 | [diffusion-tests-unit-comfyui.md](diffusion-tests-unit-comfyui.md) |
| Diffusion tests: unit/compile | python/sglang/multimodal_gen/test/unit/compile | 2 | [diffusion-tests-unit-compile.md](diffusion-tests-unit-compile.md) |
| Diffusion tests: unit/component | python/sglang/multimodal_gen/test/unit/component | 8 | [diffusion-tests-unit-component.md](diffusion-tests-unit-component.md) |
| Diffusion tests: unit/config | python/sglang/multimodal_gen/test/unit/config | 6 | [diffusion-tests-unit-config.md](diffusion-tests-unit-config.md) |
| Diffusion tests: unit/disagg | python/sglang/multimodal_gen/test/unit/disagg | 5 | [diffusion-tests-unit-disagg.md](diffusion-tests-unit-disagg.md) |
| Diffusion tests: unit/encoder | python/sglang/multimodal_gen/test/unit/encoder | 5 | [diffusion-tests-unit-encoder.md](diffusion-tests-unit-encoder.md) |
| Diffusion tests: unit/fixtures | python/sglang/multimodal_gen/test/unit/fixtures | 4 | [diffusion-tests-unit-fixtures.md](diffusion-tests-unit-fixtures.md) |
| Diffusion tests: unit/host | python/sglang/multimodal_gen/test/unit/host | 7 | [diffusion-tests-unit-host.md](diffusion-tests-unit-host.md) |
| Diffusion tests: unit/ipc | python/sglang/multimodal_gen/test/unit/ipc | 5 | [diffusion-tests-unit-ipc.md](diffusion-tests-unit-ipc.md) |
| Diffusion tests: unit/loader | python/sglang/multimodal_gen/test/unit/loader | 4 | [diffusion-tests-unit-loader.md](diffusion-tests-unit-loader.md) |
| Diffusion tests: unit/lora | python/sglang/multimodal_gen/test/unit/lora | 12 | [diffusion-tests-unit-lora.md](diffusion-tests-unit-lora.md) |
| Diffusion tests: unit/misc | python/sglang/multimodal_gen/test/unit/misc | 107 | [diffusion-tests-unit-misc.md](diffusion-tests-unit-misc.md) |
| Diffusion tests: unit/model-anima | python/sglang/multimodal_gen/test/unit/model-anima | 2 | [diffusion-tests-unit-model-anima.md](diffusion-tests-unit-model-anima.md) |
| Diffusion tests: unit/model-cosmos | python/sglang/multimodal_gen/test/unit/model-cosmos | 10 | [diffusion-tests-unit-model-cosmos.md](diffusion-tests-unit-model-cosmos.md) |
| Diffusion tests: unit/model-ernie | python/sglang/multimodal_gen/test/unit/model-ernie | 3 | [diffusion-tests-unit-model-ernie.md](diffusion-tests-unit-model-ernie.md) |
| Diffusion tests: unit/model-flux | python/sglang/multimodal_gen/test/unit/model-flux | 9 | [diffusion-tests-unit-model-flux.md](diffusion-tests-unit-model-flux.md) |
| Diffusion tests: unit/model-glm | python/sglang/multimodal_gen/test/unit/model-glm | 3 | [diffusion-tests-unit-model-glm.md](diffusion-tests-unit-model-glm.md) |
| Diffusion tests: unit/model-hidream | python/sglang/multimodal_gen/test/unit/model-hidream | 1 | [diffusion-tests-unit-model-hidream.md](diffusion-tests-unit-model-hidream.md) |
| Diffusion tests: unit/model-hunyuan | python/sglang/multimodal_gen/test/unit/model-hunyuan | 8 | [diffusion-tests-unit-model-hunyuan.md](diffusion-tests-unit-model-hunyuan.md) |
| Diffusion tests: unit/model-ideogram | python/sglang/multimodal_gen/test/unit/model-ideogram | 2 | [diffusion-tests-unit-model-ideogram.md](diffusion-tests-unit-model-ideogram.md) |
| Diffusion tests: unit/model-joy | python/sglang/multimodal_gen/test/unit/model-joy | 2 | [diffusion-tests-unit-model-joy.md](diffusion-tests-unit-model-joy.md) |
| Diffusion tests: unit/model-kandinsky | python/sglang/multimodal_gen/test/unit/model-kandinsky | 22 | [diffusion-tests-unit-model-kandinsky.md](diffusion-tests-unit-model-kandinsky.md) |
| Diffusion tests: unit/model-krea | python/sglang/multimodal_gen/test/unit/model-krea | 3 | [diffusion-tests-unit-model-krea.md](diffusion-tests-unit-model-krea.md) |
| Diffusion tests: unit/model-lingbot | python/sglang/multimodal_gen/test/unit/model-lingbot | 2 | [diffusion-tests-unit-model-lingbot.md](diffusion-tests-unit-model-lingbot.md) |
| Diffusion tests: unit/model-ltx | python/sglang/multimodal_gen/test/unit/model-ltx | 19 | [diffusion-tests-unit-model-ltx.md](diffusion-tests-unit-model-ltx.md) |
| Diffusion tests: unit/model-magi | python/sglang/multimodal_gen/test/unit/model-magi | 2 | [diffusion-tests-unit-model-magi.md](diffusion-tests-unit-model-magi.md) |
| Diffusion tests: unit/model-minimax | python/sglang/multimodal_gen/test/unit/model-minimax | 41 | [diffusion-tests-unit-model-minimax.md](diffusion-tests-unit-model-minimax.md) |
| Diffusion tests: unit/model-moss | python/sglang/multimodal_gen/test/unit/model-moss | 2 | [diffusion-tests-unit-model-moss.md](diffusion-tests-unit-model-moss.md) |
| Diffusion tests: unit/model-nomas | python/sglang/multimodal_gen/test/unit/model-nomas | 3 | [diffusion-tests-unit-model-nomas.md](diffusion-tests-unit-model-nomas.md) |
| Diffusion tests: unit/model-pi05 | python/sglang/multimodal_gen/test/unit/model-pi05 | 7 | [diffusion-tests-unit-model-pi05.md](diffusion-tests-unit-model-pi05.md) |
| Diffusion tests: unit/model-praxis | python/sglang/multimodal_gen/test/unit/model-praxis | 2 | [diffusion-tests-unit-model-praxis.md](diffusion-tests-unit-model-praxis.md) |
| Diffusion tests: unit/model-qwen | python/sglang/multimodal_gen/test/unit/model-qwen | 22 | [diffusion-tests-unit-model-qwen.md](diffusion-tests-unit-model-qwen.md) |
| Diffusion tests: unit/model-sana | python/sglang/multimodal_gen/test/unit/model-sana | 4 | [diffusion-tests-unit-model-sana.md](diffusion-tests-unit-model-sana.md) |
| Diffusion tests: unit/model-wan | python/sglang/multimodal_gen/test/unit/model-wan | 17 | [diffusion-tests-unit-model-wan.md](diffusion-tests-unit-model-wan.md) |
| Diffusion tests: unit/model-zimage | python/sglang/multimodal_gen/test/unit/model-zimage | 5 | [diffusion-tests-unit-model-zimage.md](diffusion-tests-unit-model-zimage.md) |
| Diffusion tests: unit/musa | python/sglang/multimodal_gen/test/unit/musa | 2 | [diffusion-tests-unit-musa.md](diffusion-tests-unit-musa.md) |
| Diffusion tests: unit/npu | python/sglang/multimodal_gen/test/unit/npu | 1 | [diffusion-tests-unit-npu.md](diffusion-tests-unit-npu.md) |
| Diffusion tests: unit/offload | python/sglang/multimodal_gen/test/unit/offload | 5 | [diffusion-tests-unit-offload.md](diffusion-tests-unit-offload.md) |
| Diffusion tests: unit/output | python/sglang/multimodal_gen/test/unit/output | 3 | [diffusion-tests-unit-output.md](diffusion-tests-unit-output.md) |
| Diffusion tests: unit/parallel | python/sglang/multimodal_gen/test/unit/parallel | 4 | [diffusion-tests-unit-parallel.md](diffusion-tests-unit-parallel.md) |
| Diffusion tests: unit/perf | python/sglang/multimodal_gen/test/unit/perf | 5 | [diffusion-tests-unit-perf.md](diffusion-tests-unit-perf.md) |
| Diffusion tests: unit/profil | python/sglang/multimodal_gen/test/unit/profil | 4 | [diffusion-tests-unit-profil.md](diffusion-tests-unit-profil.md) |
| Diffusion tests: unit/profiling | python/sglang/multimodal_gen/test/unit/profiling | 3 | [diffusion-tests-unit-profiling.md](diffusion-tests-unit-profiling.md) |
| Diffusion tests: unit/progressive resolution | python/sglang/multimodal_gen/test/unit/progressive_resolution | 1 | [diffusion-tests-unit-progressive-resolution.md](diffusion-tests-unit-progressive-resolution.md) |
| Diffusion tests: unit/prompt | python/sglang/multimodal_gen/test/unit/prompt | 2 | [diffusion-tests-unit-prompt.md](diffusion-tests-unit-prompt.md) |
| Diffusion tests: unit/quant | python/sglang/multimodal_gen/test/unit/quant | 2 | [diffusion-tests-unit-quant.md](diffusion-tests-unit-quant.md) |
| Diffusion tests: unit/realtime | python/sglang/multimodal_gen/test/unit/realtime | 9 | [diffusion-tests-unit-realtime.md](diffusion-tests-unit-realtime.md) |
| Diffusion tests: unit/request | python/sglang/multimodal_gen/test/unit/request | 6 | [diffusion-tests-unit-request.md](diffusion-tests-unit-request.md) |
| Diffusion tests: unit/residency | python/sglang/multimodal_gen/test/unit/residency | 2 | [diffusion-tests-unit-residency.md](diffusion-tests-unit-residency.md) |
| Diffusion tests: unit/rollout | python/sglang/multimodal_gen/test/unit/rollout | 3 | [diffusion-tests-unit-rollout.md](diffusion-tests-unit-rollout.md) |
| Diffusion tests: unit/sampling | python/sglang/multimodal_gen/test/unit/sampling | 1 | [diffusion-tests-unit-sampling.md](diffusion-tests-unit-sampling.md) |
| Diffusion tests: unit/sana wm | python/sglang/multimodal_gen/test/unit/sana_wm | 8 | [diffusion-tests-unit-sana-wm.md](diffusion-tests-unit-sana-wm.md) |
| Diffusion tests: unit/scheduler | python/sglang/multimodal_gen/test/unit/scheduler | 2 | [diffusion-tests-unit-scheduler.md](diffusion-tests-unit-scheduler.md) |
| Diffusion tests: unit/sdpa | python/sglang/multimodal_gen/test/unit/sdpa | 3 | [diffusion-tests-unit-sdpa.md](diffusion-tests-unit-sdpa.md) |
| Diffusion tests: unit/token | python/sglang/multimodal_gen/test/unit/token | 1 | [diffusion-tests-unit-token.md](diffusion-tests-unit-token.md) |
| Diffusion tests: unit/usp | python/sglang/multimodal_gen/test/unit/usp | 5 | [diffusion-tests-unit-usp.md](diffusion-tests-unit-usp.md) |
| Diffusion tests: unit/vae | python/sglang/multimodal_gen/test/unit/vae | 4 | [diffusion-tests-unit-vae.md](diffusion-tests-unit-vae.md) |
| Diffusion tests: unit/weight | python/sglang/multimodal_gen/test/unit/weight | 8 | [diffusion-tests-unit-weight.md](diffusion-tests-unit-weight.md) |
| Diffusion tests: unit/worker | python/sglang/multimodal_gen/test/unit/worker | 3 | [diffusion-tests-unit-worker.md](diffusion-tests-unit-worker.md) |
| Diffusion package: third party | python/sglang/multimodal_gen/third_party | 2 | [diffusion-third-party.md](diffusion-third-party.md) |
| Diffusion package: tools | python/sglang/multimodal_gen/tools | 9 | [diffusion-tools.md](diffusion-tools.md) |
| SRT root-files | python/sglang/srt | 3 | [srt-root-files.md](srt-root-files.md) |
| SRT arg groups | python/sglang/srt/arg_groups | 94 | [srt-arg-groups.md](srt-arg-groups.md) |
| SRT autotune configs | python/sglang/srt/autotune_configs | 1 | [srt-autotune-configs.md](srt-autotune-configs.md) |
| SRT batch invariant ops | python/sglang/srt/batch_invariant_ops | 2 | [srt-batch-invariant-ops.md](srt-batch-invariant-ops.md) |
| SRT batch overlap | python/sglang/srt/batch_overlap | 4 | [srt-batch-overlap.md](srt-batch-overlap.md) |
| SRT beam search | python/sglang/srt/beam_search | 18 | [srt-beam-search.md](srt-beam-search.md) |
| SRT checkpoint engine | python/sglang/srt/checkpoint_engine | 3 | [srt-checkpoint-engine.md](srt-checkpoint-engine.md) |
| SRT compilation | python/sglang/srt/compilation | 12 | [srt-compilation.md](srt-compilation.md) |
| SRT configs | python/sglang/srt/configs | 100 | [srt-configs.md](srt-configs.md) |
| SRT connector | python/sglang/srt/connector | 10 | [srt-connector.md](srt-connector.md) |
| SRT constrained | python/sglang/srt/constrained | 10 | [srt-constrained.md](srt-constrained.md) |
| SRT debug utils | python/sglang/srt/debug_utils | 92 | [srt-debug-utils.md](srt-debug-utils.md) |
| SRT disaggregation | python/sglang/srt/disaggregation | 51 | [srt-disaggregation.md](srt-disaggregation.md) |
| SRT distributed | python/sglang/srt/distributed | 40 | [srt-distributed.md](srt-distributed.md) |
| SRT dllm | python/sglang/srt/dllm | 10 | [srt-dllm.md](srt-dllm.md) |
| SRT elastic ep | python/sglang/srt/elastic_ep | 9 | [srt-elastic-ep.md](srt-elastic-ep.md) |
| SRT entrypoints | python/sglang/srt/entrypoints | 79 | [srt-entrypoints.md](srt-entrypoints.md) |
| SRT eplb | python/sglang/srt/eplb | 13 | [srt-eplb.md](srt-eplb.md) |
| SRT function call | python/sglang/srt/function_call | 54 | [srt-function-call.md](srt-function-call.md) |
| Hardware backend: cpu | python/sglang/srt/hardware_backend/cpu | 2 | [srt-hardware-cpu.md](srt-hardware-cpu.md) |
| Hardware backend: gpu | python/sglang/srt/hardware_backend/gpu | 3 | [srt-hardware-gpu.md](srt-hardware-gpu.md) |
| Hardware backend: mlu | python/sglang/srt/hardware_backend/mlu | 5 | [srt-hardware-mlu.md](srt-hardware-mlu.md) |
| Hardware backend: mlx | python/sglang/srt/hardware_backend/mlx | 22 | [srt-hardware-mlx.md](srt-hardware-mlx.md) |
| Hardware backend: mps | python/sglang/srt/hardware_backend/mps | 2 | [srt-hardware-mps.md](srt-hardware-mps.md) |
| Hardware backend: musa | python/sglang/srt/hardware_backend/musa | 7 | [srt-hardware-musa.md](srt-hardware-musa.md) |
| Hardware backend: npu | python/sglang/srt/hardware_backend/npu | 69 | [srt-hardware-npu.md](srt-hardware-npu.md) |
| Hardware backend: sail | python/sglang/srt/hardware_backend/sail | 8 | [srt-hardware-sail.md](srt-hardware-sail.md) |
| Hardware backend: xpu | python/sglang/srt/hardware_backend/xpu | 13 | [srt-hardware-xpu.md](srt-hardware-xpu.md) |
| SRT hf transformers | python/sglang/srt/hf_transformers | 7 | [srt-hf-transformers.md](srt-hf-transformers.md) |
| SRT kernel plugins | python/sglang/srt/kernel_plugins | 13 | [srt-kernel-plugins.md](srt-kernel-plugins.md) |
| SRT kv canary | python/sglang/srt/kv_canary | 57 | [srt-kv-canary.md](srt-kv-canary.md) |
| SRT layers: core | python/sglang/srt/layers/ | 42 | [srt-layers-core.md](srt-layers-core.md) |
| SRT layers: attention | python/sglang/srt/layers/attention | 47 | [srt-layers-attention.md](srt-layers-attention.md) |
| SRT layers: attention / dsa | python/sglang/srt/layers/attention/dsa | 26 | [srt-layers-attention-dsa.md](srt-layers-attention-dsa.md) |
| SRT layers: attention / dsv4 | python/sglang/srt/layers/attention/dsv4 | 17 | [srt-layers-attention-dsv4.md](srt-layers-attention-dsv4.md) |
| SRT layers: attention / linear | python/sglang/srt/layers/attention/linear | 29 | [srt-layers-attention-linear.md](srt-layers-attention-linear.md) |
| SRT layers: attention / mamba | python/sglang/srt/layers/attention/mamba | 7 | [srt-layers-attention-mamba.md](srt-layers-attention-mamba.md) |
| SRT layers: attention / minicpm | python/sglang/srt/layers/attention/minicpm | 7 | [srt-layers-attention-minicpm.md](srt-layers-attention-minicpm.md) |
| SRT layers: attention / minimax sparse | python/sglang/srt/layers/attention/minimax_sparse | 8 | [srt-layers-attention-minimax-sparse.md](srt-layers-attention-minimax-sparse.md) |
| SRT layers: attention / minimax sparse ops | python/sglang/srt/layers/attention/minimax_sparse_ops | 4 | [srt-layers-attention-minimax-sparse-ops.md](srt-layers-attention-minimax-sparse-ops.md) |
| SRT layers: attention / qsa | python/sglang/srt/layers/attention/qsa | 10 | [srt-layers-attention-qsa.md](srt-layers-attention-qsa.md) |
| SRT layers: attention / swa mla fallback | python/sglang/srt/layers/attention/swa_mla_fallback | 3 | [srt-layers-attention-swa-mla-fallback.md](srt-layers-attention-swa-mla-fallback.md) |
| SRT layers: attention / unlimited dash ops | python/sglang/srt/layers/attention/unlimited_dash_ops | 6 | [srt-layers-attention-unlimited-dash-ops.md](srt-layers-attention-unlimited-dash-ops.md) |
| SRT layers: attention / wave ops | python/sglang/srt/layers/attention/wave_ops | 3 | [srt-layers-attention-wave-ops.md](srt-layers-attention-wave-ops.md) |
| SRT layers: communication | python/sglang/srt/layers/communication | 12 | [srt-layers-communication.md](srt-layers-communication.md) |
| SRT layers: cp | python/sglang/srt/layers/cp | 13 | [srt-layers-cp.md](srt-layers-cp.md) |
| SRT layers: dcp | python/sglang/srt/layers/dcp | 5 | [srt-layers-dcp.md](srt-layers-dcp.md) |
| SRT layers: deep gemm wrapper | python/sglang/srt/layers/deep_gemm_wrapper | 4 | [srt-layers-deep-gemm-wrapper.md](srt-layers-deep-gemm-wrapper.md) |
| SRT layers: layer boundary | python/sglang/srt/layers/layer_boundary | 37 | [srt-layers-layer-boundary.md](srt-layers-layer-boundary.md) |
| SRT layers: moe | python/sglang/srt/layers/moe | 23 | [srt-layers-moe.md](srt-layers-moe.md) |
| SRT layers: moe / dwdp | python/sglang/srt/layers/moe/dwdp | 7 | [srt-layers-moe-dwdp.md](srt-layers-moe-dwdp.md) |
| SRT layers: moe / ep moe | python/sglang/srt/layers/moe/ep_moe | 2 | [srt-layers-moe-ep-moe.md](srt-layers-moe-ep-moe.md) |
| SRT layers: moe / fused moe triton | python/sglang/srt/layers/moe/fused_moe_triton | 4 | [srt-layers-moe-fused-moe-triton.md](srt-layers-moe-fused-moe-triton.md) |
| SRT layers: moe / moe runner | python/sglang/srt/layers/moe/moe_runner | 14 | [srt-layers-moe-moe-runner.md](srt-layers-moe-moe-runner.md) |
| SRT layers: moe / moe runner / triton utils | python/sglang/srt/layers/moe/moe_runner/triton_utils | 432 | [srt-layers-moe-moe-runner-triton-utils.md](srt-layers-moe-moe-runner-triton-utils.md) |
| SRT layers: moe / paged experts | python/sglang/srt/layers/moe/paged_experts | 11 | [srt-layers-moe-paged-experts.md](srt-layers-moe-paged-experts.md) |
| SRT layers: moe / token dispatcher | python/sglang/srt/layers/moe/token_dispatcher | 12 | [srt-layers-moe-token-dispatcher.md](srt-layers-moe-token-dispatcher.md) |
| SRT layers: muse spark | python/sglang/srt/layers/muse_spark | 9 | [srt-layers-muse-spark.md](srt-layers-muse-spark.md) |
| SRT layers: quantization | python/sglang/srt/layers/quantization | 126 | [srt-layers-quantization.md](srt-layers-quantization.md) |
| SRT layers: rotary embedding | python/sglang/srt/layers/rotary_embedding | 8 | [srt-layers-rotary-embedding.md](srt-layers-rotary-embedding.md) |
| SRT layers: utils | python/sglang/srt/layers/utils | 5 | [srt-layers-utils.md](srt-layers-utils.md) |
| SRT lora | python/sglang/srt/lora | 91 | [srt-lora.md](srt-lora.md) |
| SRT managers | python/sglang/srt/managers | 70 | [srt-managers.md](srt-managers.md) |
| KV memory/cache: allocator | python/sglang/srt/mem_cache/allocator | 8 | [srt-mem-cache-allocator.md](srt-mem-cache-allocator.md) |
| KV memory/cache: buffer mode | python/sglang/srt/mem_cache/buffer_mode | 3 | [srt-mem-cache-buffer-mode.md](srt-mem-cache-buffer-mode.md) |
| KV memory/cache: core | python/sglang/srt/mem_cache/core | 59 | [srt-mem-cache-core.md](srt-mem-cache-core.md) |
| KV memory/cache: cpp utils | python/sglang/srt/mem_cache/cpp_utils | 2 | [srt-mem-cache-cpp-utils.md](srt-mem-cache-cpp-utils.md) |
| KV memory/cache: engram | python/sglang/srt/mem_cache/engram | 3 | [srt-mem-cache-engram.md](srt-mem-cache-engram.md) |
| KV memory/cache: hybrid cache | python/sglang/srt/mem_cache/hybrid_cache | 4 | [srt-mem-cache-hybrid-cache.md](srt-mem-cache-hybrid-cache.md) |
| KV memory/cache: kv | python/sglang/srt/mem_cache/kv | 44 | [srt-mem-cache-kv.md](srt-mem-cache-kv.md) |
| KV memory/cache: layout | python/sglang/srt/mem_cache/layout | 4 | [srt-mem-cache-layout.md](srt-mem-cache-layout.md) |
| KV memory/cache: pool host | python/sglang/srt/mem_cache/pool_host | 18 | [srt-mem-cache-pool-host.md](srt-mem-cache-pool-host.md) |
| KV memory/cache: rust tree core | python/sglang/srt/mem_cache/rust_tree_core | 4 | [srt-mem-cache-rust-tree-core.md](srt-mem-cache-rust-tree-core.md) |
| KV memory/cache: sparsity | python/sglang/srt/mem_cache/sparsity | 10 | [srt-mem-cache-sparsity.md](srt-mem-cache-sparsity.md) |
| KV memory/cache: storage | python/sglang/srt/mem_cache/storage | 72 | [srt-mem-cache-storage.md](srt-mem-cache-storage.md) |
| KV memory/cache: unified cache | python/sglang/srt/mem_cache/unified_cache | 19 | [srt-mem-cache-unified-cache.md](srt-mem-cache-unified-cache.md) |
| SRT model executor | python/sglang/srt/model_executor | 75 | [srt-model-executor.md](srt-model-executor.md) |
| SRT model loader | python/sglang/srt/model_loader | 23 | [srt-model-loader.md](srt-model-loader.md) |
| SRT model architectures | python/sglang/srt/models | 279 | [srt-model-architectures.md](srt-model-architectures.md) |
| Model helpers: deepseek common | python/sglang/srt/models/deepseek_common | 26 | [srt-model-helpers-deepseek-common.md](srt-model-helpers-deepseek-common.md) |
| Model helpers: dots3 common | python/sglang/srt/models/dots3_common | 7 | [srt-model-helpers-dots3-common.md](srt-model-helpers-dots3-common.md) |
| Model helpers: inkling common | python/sglang/srt/models/inkling_common | 21 | [srt-model-helpers-inkling-common.md](srt-model-helpers-inkling-common.md) |
| Model helpers: minimax common | python/sglang/srt/models/minimax_common | 5 | [srt-model-helpers-minimax-common.md](srt-model-helpers-minimax-common.md) |
| Model helpers: unlimited ocr v2 support | python/sglang/srt/models/unlimited_ocr_v2_support | 15 | [srt-model-helpers-unlimited-ocr-v2-support.md](srt-model-helpers-unlimited-ocr-v2-support.md) |
| SRT monokernels | python/sglang/srt/monokernels | 2 | [srt-monokernels.md](srt-monokernels.md) |
| SRT multimodal | python/sglang/srt/multimodal | 133 | [srt-multimodal.md](srt-multimodal.md) |
| SRT observability | python/sglang/srt/observability | 18 | [srt-observability.md](srt-observability.md) |
| SRT parser | python/sglang/srt/parser | 23 | [srt-parser.md](srt-parser.md) |
| SRT platforms | python/sglang/srt/platforms | 12 | [srt-platforms.md](srt-platforms.md) |
| SRT plugins | python/sglang/srt/plugins | 2 | [srt-plugins.md](srt-plugins.md) |
| SRT ray | python/sglang/srt/ray | 5 | [srt-ray.md](srt-ray.md) |
| SRT rocm muse spark | python/sglang/srt/rocm_muse_spark | 24 | [srt-rocm-muse-spark.md](srt-rocm-muse-spark.md) |
| SRT rust extensions | python/sglang/srt/rust_extensions | 3 | [srt-rust-extensions.md](srt-rust-extensions.md) |
| SRT rust server | python/sglang/srt/rust_server | 6 | [srt-rust-server.md](srt-rust-server.md) |
| SRT sampling | python/sglang/srt/sampling | 30 | [srt-sampling.md](srt-sampling.md) |
| SRT server args | python/sglang/srt/server_args | 1 | [srt-server-args.md](srt-server-args.md) |
| SRT session | python/sglang/srt/session | 3 | [srt-session.md](srt-session.md) |
| SRT speculative | python/sglang/srt/speculative | 77 | [srt-speculative.md](srt-speculative.md) |
| SRT state capturer | python/sglang/srt/state_capturer | 4 | [srt-state-capturer.md](srt-state-capturer.md) |
| SRT tokenizer | python/sglang/srt/tokenizer | 1 | [srt-tokenizer.md](srt-tokenizer.md) |
| SRT utils | python/sglang/srt/utils | 66 | [srt-utils.md](srt-utils.md) |
| SRT weight cache | python/sglang/srt/weight_cache | 7 | [srt-weight-cache.md](srt-weight-cache.md) |
| SRT weight sync | python/sglang/srt/weight_sync | 2 | [srt-weight-sync.md](srt-weight-sync.md) |
| Python package: test | python/sglang/test | 70 | [python-test.md](python-test.md) |
| Python package: test/ascend | python/sglang/test/ascend | 27 | [python-test-ascend.md](python-test-ascend.md) |
| Python package: test/ci | python/sglang/test/ci | 6 | [python-test-ci.md](python-test-ci.md) |
| Python package: test/cuda graph lifetime | python/sglang/test/cuda_graph_lifetime | 6 | [python-test-cuda-graph-lifetime.md](python-test-cuda-graph-lifetime.md) |
| Python package: test/external models | python/sglang/test/external_models | 1 | [python-test-external-models.md](python-test-external-models.md) |
| Python package: test/kernels | python/sglang/test/kernels | 40 | [python-test-kernels.md](python-test-kernels.md) |
| Python package: test/kits | python/sglang/test/kits | 65 | [python-test-kits.md](python-test-kits.md) |
| Python package: test/kv canary | python/sglang/test/kv_canary | 13 | [python-test-kv-canary.md](python-test-kv-canary.md) |
| Python package: test/manual | python/sglang/test/manual | 3 | [python-test-manual.md](python-test-manual.md) |
| Python package: test/mock model | python/sglang/test/mock_model | 3 | [python-test-mock-model.md](python-test-mock-model.md) |
| Python package: test/observability | python/sglang/test/observability | 2 | [python-test-observability.md](python-test-observability.md) |
| Python package: test/scripted runtime | python/sglang/test/scripted_runtime | 20 | [python-test-scripted-runtime.md](python-test-scripted-runtime.md) |
| Python package: test/server fixtures | python/sglang/test/server_fixtures | 12 | [python-test-server-fixtures.md](python-test-server-fixtures.md) |
| Python package: test/xpu | python/sglang/test/xpu | 3 | [python-test-xpu.md](python-test-xpu.md) |
| Repository root files | repository root | 10 | [repo-root.md](repo-root.md) |
| Rust workspace: .cargo | rust/.cargo | 1 | [rust-cargo.md](rust-cargo.md) |
| Rust workspace: root-files | rust/root-files | 3 | [rust-root-files.md](rust-root-files.md) |
| Rust workspace: sglang-api-codegen | rust/sglang-api-codegen | 5 | [rust-sglang-api-codegen.md](rust-sglang-api-codegen.md) |
| Rust workspace: sglang-api-types | rust/sglang-api-types | 10 | [rust-sglang-api-types.md](rust-sglang-api-types.md) |
| Rust workspace: sglang-bench | rust/sglang-bench | 10 | [rust-sglang-bench.md](rust-sglang-bench.md) |
| Rust workspace: sglang-grpc | rust/sglang-grpc | 12 | [rust-sglang-grpc.md](rust-sglang-grpc.md) |
| Rust workspace: sglang-mm | rust/sglang-mm | 23 | [rust-sglang-mm.md](rust-sglang-mm.md) |
| Rust workspace: sglang-processor | rust/sglang-processor | 106 | [rust-sglang-processor.md](rust-sglang-processor.md) |
| Rust workspace: sglang-radix-tree | rust/sglang-radix-tree | 24 | [rust-sglang-radix-tree.md](rust-sglang-radix-tree.md) |
| Rust workspace: sglang-runtime-v1-types | rust/sglang-runtime-v1-types | 4 | [rust-sglang-runtime-v1-types.md](rust-sglang-runtime-v1-types.md) |
| Rust workspace: sglang-server | rust/sglang-server | 125 | [rust-sglang-server.md](rust-sglang-server.md) |
| scripts: root files | scripts | 17 | [scripts-root-files.md](scripts-root-files.md) |
| scripts: ci | scripts/ci | 145 | [scripts-ci.md](scripts-ci.md) |
| scripts: ci monitor | scripts/ci_monitor | 7 | [scripts-ci-monitor.md](scripts-ci-monitor.md) |
| scripts: code sync | scripts/code_sync | 6 | [scripts-code-sync.md](scripts-code-sync.md) |
| scripts: lint | scripts/lint | 10 | [scripts-lint.md](scripts-lint.md) |
| scripts: playground | scripts/playground | 16 | [scripts-playground.md](scripts-playground.md) |
| scripts: release | scripts/release | 16 | [scripts-release.md](scripts-release.md) |
| SGLang router: assets | sgl-router/assets | 1 | [router-assets.md](router-assets.md) |
| SGLang router: benches | sgl-router/benches | 2 | [router-benches.md](router-benches.md) |
| SGLang router: monitoring | sgl-router/monitoring | 2 | [router-monitoring.md](router-monitoring.md) |
| SGLang router: root-files | sgl-router/root-files | 11 | [router-root-files.md](router-root-files.md) |
| SGLang router: scripts | sgl-router/scripts | 1 | [router-scripts.md](router-scripts.md) |
| SGLang router: sgl-kv-indexer/proto | sgl-router/sgl-kv-indexer/proto | 1 | [router-sgl-kv-indexer-proto.md](router-sgl-kv-indexer-proto.md) |
| SGLang router: sgl-kv-indexer/root-files | sgl-router/sgl-kv-indexer/root-files | 4 | [router-sgl-kv-indexer-root-files.md](router-sgl-kv-indexer-root-files.md) |
| SGLang router: sgl-kv-indexer/src | sgl-router/sgl-kv-indexer/src | 10 | [router-sgl-kv-indexer-src.md](router-sgl-kv-indexer-src.md) |
| SGLang router: sgl-kv-indexer/tests | sgl-router/sgl-kv-indexer/tests | 5 | [router-sgl-kv-indexer-tests.md](router-sgl-kv-indexer-tests.md) |
| SGLang router: src/config | sgl-router/src/config | 5 | [router-src-config.md](router-src-config.md) |
| SGLang router: src/discovery | sgl-router/src/discovery | 5 | [router-src-discovery.md](router-src-discovery.md) |
| SGLang router: src/health | sgl-router/src/health | 2 | [router-src-health.md](router-src-health.md) |
| SGLang router: src/policies | sgl-router/src/policies | 19 | [router-src-policies.md](router-src-policies.md) |
| SGLang router: src/policies reorg | sgl-router/src/policies_reorg | 7 | [router-src-policies-reorg.md](router-src-policies-reorg.md) |
| SGLang router: src/protocol | sgl-router/src/protocol | 10 | [router-src-protocol.md](router-src-protocol.md) |
| SGLang router: src/proxy | sgl-router/src/proxy | 4 | [router-src-proxy.md](router-src-proxy.md) |
| SGLang router: src/root-files | sgl-router/src/root-files | 4 | [router-src-root-files.md](router-src-root-files.md) |
| SGLang router: src/server | sgl-router/src/server | 26 | [router-src-server.md](router-src-server.md) |
| SGLang router: src/state | sgl-router/src/state | 31 | [router-src-state.md](router-src-state.md) |
| SGLang router: src/tokenizer | sgl-router/src/tokenizer | 6 | [router-src-tokenizer.md](router-src-tokenizer.md) |
| SGLang router: src/workers | sgl-router/src/workers | 7 | [router-src-workers.md](router-src-workers.md) |
| SGLang router: tests | sgl-router/tests | 145 | [router-tests.md](router-tests.md) |
| Test root and suite runner | test | 4 | [tests-root.md](tests-root.md) |
| Manual tests: 4-gpu-models | test/manual/4-gpu-models | 4 | [tests-manual-4-gpu-models.md](tests-manual-4-gpu-models.md) |
| Manual tests: 8-gpu-models | test/manual/8-gpu-models | 3 | [tests-manual-8-gpu-models.md](tests-manual-8-gpu-models.md) |
| Manual tests: ascend | test/manual/ascend | 24 | [tests-manual-ascend.md](tests-manual-ascend.md) |
| Manual tests: attention | test/manual/attention | 7 | [tests-manual-attention.md](tests-manual-attention.md) |
| Manual tests: beam search | test/manual/beam_search | 3 | [tests-manual-beam-search.md](tests-manual-beam-search.md) |
| Manual tests: core | test/manual/core | 1 | [tests-manual-core.md](tests-manual-core.md) |
| Manual tests: debug utils | test/manual/debug_utils | 4 | [tests-manual-debug-utils.md](tests-manual-debug-utils.md) |
| Manual tests: disaggregation | test/manual/disaggregation | 1 | [tests-manual-disaggregation.md](tests-manual-disaggregation.md) |
| Manual tests: distributed | test/manual/distributed | 2 | [tests-manual-distributed.md](tests-manual-distributed.md) |
| Manual tests: dsv4 | test/manual/dsv4 | 24 | [tests-manual-dsv4.md](tests-manual-dsv4.md) |
| Manual tests: entrypoints | test/manual/entrypoints | 1 | [tests-manual-entrypoints.md](tests-manual-entrypoints.md) |
| Manual tests: ep | test/manual/ep | 14 | [tests-manual-ep.md](tests-manual-ep.md) |
| Manual tests: eval | test/manual/eval | 1 | [tests-manual-eval.md](tests-manual-eval.md) |
| Manual tests: hicache | test/manual/hicache | 5 | [tests-manual-hicache.md](tests-manual-hicache.md) |
| Manual tests: kernels | test/manual/kernels | 19 | [tests-manual-kernels.md](tests-manual-kernels.md) |
| Manual tests: kv canary | test/manual/kv_canary | 3 | [tests-manual-kv-canary.md](tests-manual-kv-canary.md) |
| Manual tests: kv transfer | test/manual/kv_transfer | 3 | [tests-manual-kv-transfer.md](tests-manual-kv-transfer.md) |
| Manual tests: lang frontend | test/manual/lang_frontend | 6 | [tests-manual-lang-frontend.md](tests-manual-lang-frontend.md) |
| Manual tests: layers | test/manual/layers | 9 | [tests-manual-layers.md](tests-manual-layers.md) |
| Manual tests: lora | test/manual/lora | 10 | [tests-manual-lora.md](tests-manual-lora.md) |
| Manual tests: mem cache | test/manual/mem_cache | 13 | [tests-manual-mem-cache.md](tests-manual-mem-cache.md) |
| Manual tests: minimax m3 | test/manual/minimax_m3 | 2 | [tests-manual-minimax-m3.md](tests-manual-minimax-m3.md) |
| Manual tests: mla | test/manual/mla | 5 | [tests-manual-mla.md](tests-manual-mla.md) |
| Manual tests: models | test/manual/models | 17 | [tests-manual-models.md](tests-manual-models.md) |
| Manual tests: multimodal gen | test/manual/multimodal_gen | 1 | [tests-manual-multimodal-gen.md](tests-manual-multimodal-gen.md) |
| Manual tests: nightly | test/manual/nightly | 5 | [tests-manual-nightly.md](tests-manual-nightly.md) |
| Manual tests: openai server | test/manual/openai_server | 4 | [tests-manual-openai-server.md](tests-manual-openai-server.md) |
| Manual tests: parser | test/manual/parser | 2 | [tests-manual-parser.md](tests-manual-parser.md) |
| Manual tests: perf | test/manual/perf | 1 | [tests-manual-perf.md](tests-manual-perf.md) |
| Manual tests: prefill only | test/manual/prefill_only | 2 | [tests-manual-prefill-only.md](tests-manual-prefill-only.md) |
| Manual tests: quant | test/manual/quant | 18 | [tests-manual-quant.md](tests-manual-quant.md) |
| Manual tests: quantization | test/manual/quantization | 3 | [tests-manual-quantization.md](tests-manual-quantization.md) |
| Manual tests: root-files | test/manual/root-files | 52 | [tests-manual-root-files.md](tests-manual-root-files.md) |
| Manual tests: scheduler | test/manual/scheduler | 3 | [tests-manual-scheduler.md](tests-manual-scheduler.md) |
| Manual tests: spec | test/manual/spec | 3 | [tests-manual-spec.md](tests-manual-spec.md) |
| Manual tests: vlm | test/manual/vlm | 4 | [tests-manual-vlm.md](tests-manual-vlm.md) |
| Registered tests: accuracy | test/registered/accuracy | 3 | [tests-registered-accuracy.md](tests-registered-accuracy.md) |
| Registered tests: amd | test/registered/amd | 177 | [tests-registered-amd.md](tests-registered-amd.md) |
| Registered tests: attention | test/registered/attention | 111 | [tests-registered-attention.md](tests-registered-attention.md) |
| Registered tests: backends | test/registered/backends | 5 | [tests-registered-backends.md](tests-registered-backends.md) |
| Registered tests: basic perf | test/registered/basic_perf | 11 | [tests-registered-basic-perf.md](tests-registered-basic-perf.md) |
| Registered tests: bench fn | test/registered/bench_fn | 3 | [tests-registered-bench-fn.md](tests-registered-bench-fn.md) |
| Registered tests: chunked prefill | test/registered/chunked_prefill | 4 | [tests-registered-chunked-prefill.md](tests-registered-chunked-prefill.md) |
| Registered tests: constrained decoding | test/registered/constrained_decoding | 1 | [tests-registered-constrained-decoding.md](tests-registered-constrained-decoding.md) |
| Registered tests: core | test/registered/core | 15 | [tests-registered-core.md](tests-registered-core.md) |
| Registered tests: cp | test/registered/cp | 6 | [tests-registered-cp.md](tests-registered-cp.md) |
| Registered tests: cpu | test/registered/cpu | 45 | [tests-registered-cpu.md](tests-registered-cpu.md) |
| Registered tests: cuda graph | test/registered/cuda_graph | 8 | [tests-registered-cuda-graph.md](tests-registered-cuda-graph.md) |
| Registered tests: dcp | test/registered/dcp | 11 | [tests-registered-dcp.md](tests-registered-dcp.md) |
| Registered tests: debug utils | test/registered/debug_utils | 66 | [tests-registered-debug-utils.md](tests-registered-debug-utils.md) |
| Registered tests: disaggregation | test/registered/disaggregation | 24 | [tests-registered-disaggregation.md](tests-registered-disaggregation.md) |
| Registered tests: dllm | test/registered/dllm | 3 | [tests-registered-dllm.md](tests-registered-dllm.md) |
| Registered tests: dp attn | test/registered/dp_attn | 3 | [tests-registered-dp-attn.md](tests-registered-dp-attn.md) |
| Registered tests: dp engine | test/registered/dp_engine | 1 | [tests-registered-dp-engine.md](tests-registered-dp-engine.md) |
| Registered tests: e2e | test/registered/e2e | 159 | [tests-registered-e2e.md](tests-registered-e2e.md) |
| Registered tests: ep | test/registered/ep | 9 | [tests-registered-ep.md](tests-registered-ep.md) |
| Registered tests: eplb | test/registered/eplb | 1 | [tests-registered-eplb.md](tests-registered-eplb.md) |
| Registered tests: expert pack | test/registered/expert_pack | 3 | [tests-registered-expert-pack.md](tests-registered-expert-pack.md) |
| Registered tests: function call | test/registered/function_call | 2 | [tests-registered-function-call.md](tests-registered-function-call.md) |
| Registered tests: gb300 | test/registered/gb300 | 1 | [tests-registered-gb300.md](tests-registered-gb300.md) |
| Registered tests: hicache | test/registered/hicache | 18 | [tests-registered-hicache.md](tests-registered-hicache.md) |
| Registered tests: input embedding | test/registered/input_embedding | 1 | [tests-registered-input-embedding.md](tests-registered-input-embedding.md) |
| Registered tests: kernels/benchmark/activation | test/registered/kernels/benchmark/activation | 2 | [tests-registered-kernels-benchmark-activation.md](tests-registered-kernels-benchmark-activation.md) |
| Registered tests: kernels/benchmark/attention | test/registered/kernels/benchmark/attention | 22 | [tests-registered-kernels-benchmark-attention.md](tests-registered-kernels-benchmark-attention.md) |
| Registered tests: kernels/benchmark/attention/minicpm sala | test/registered/kernels/benchmark/attention/minicpm_sala | 1 | [tests-registered-kernels-benchmark-attention-minicpm-sala.md](tests-registered-kernels-benchmark-attention-minicpm-sala.md) |
| Registered tests: kernels/benchmark/communication | test/registered/kernels/benchmark/communication | 4 | [tests-registered-kernels-benchmark-communication.md](tests-registered-kernels-benchmark-communication.md) |
| Registered tests: kernels/benchmark/diffusion | test/registered/kernels/benchmark/diffusion | 18 | [tests-registered-kernels-benchmark-diffusion.md](tests-registered-kernels-benchmark-diffusion.md) |
| Registered tests: kernels/benchmark/elementwise | test/registered/kernels/benchmark/elementwise | 3 | [tests-registered-kernels-benchmark-elementwise.md](tests-registered-kernels-benchmark-elementwise.md) |
| Registered tests: kernels/benchmark/embeddings | test/registered/kernels/benchmark/embeddings | 1 | [tests-registered-kernels-benchmark-embeddings.md](tests-registered-kernels-benchmark-embeddings.md) |
| Registered tests: kernels/benchmark/gemm | test/registered/kernels/benchmark/gemm | 7 | [tests-registered-kernels-benchmark-gemm.md](tests-registered-kernels-benchmark-gemm.md) |
| Registered tests: kernels/benchmark/kv canary | test/registered/kernels/benchmark/kv_canary | 5 | [tests-registered-kernels-benchmark-kv-canary.md](tests-registered-kernels-benchmark-kv-canary.md) |
| Registered tests: kernels/benchmark/kvcache | test/registered/kernels/benchmark/kvcache | 7 | [tests-registered-kernels-benchmark-kvcache.md](tests-registered-kernels-benchmark-kvcache.md) |
| Registered tests: kernels/benchmark/layernorm | test/registered/kernels/benchmark/layernorm | 3 | [tests-registered-kernels-benchmark-layernorm.md](tests-registered-kernels-benchmark-layernorm.md) |
| Registered tests: kernels/benchmark/mamba | test/registered/kernels/benchmark/mamba | 1 | [tests-registered-kernels-benchmark-mamba.md](tests-registered-kernels-benchmark-mamba.md) |
| Registered tests: kernels/benchmark/memory | test/registered/kernels/benchmark/memory | 1 | [tests-registered-kernels-benchmark-memory.md](tests-registered-kernels-benchmark-memory.md) |
| Registered tests: kernels/benchmark/moe | test/registered/kernels/benchmark/moe | 8 | [tests-registered-kernels-benchmark-moe.md](tests-registered-kernels-benchmark-moe.md) |
| Registered tests: kernels/benchmark/quantization | test/registered/kernels/benchmark/quantization | 8 | [tests-registered-kernels-benchmark-quantization.md](tests-registered-kernels-benchmark-quantization.md) |
| Registered tests: kernels/benchmark/sampling | test/registered/kernels/benchmark/sampling | 5 | [tests-registered-kernels-benchmark-sampling.md](tests-registered-kernels-benchmark-sampling.md) |
| Registered tests: kernels/benchmark/speculative | test/registered/kernels/benchmark/speculative | 3 | [tests-registered-kernels-benchmark-speculative.md](tests-registered-kernels-benchmark-speculative.md) |
| Registered tests: kernels/ops/activation | test/registered/kernels/ops/activation | 6 | [tests-registered-kernels-ops-activation.md](tests-registered-kernels-ops-activation.md) |
| Registered tests: kernels/ops/attention | test/registered/kernels/ops/attention | 153 | [tests-registered-kernels-ops-attention.md](tests-registered-kernels-ops-attention.md) |
| Registered tests: kernels/ops/attention/dsv4 | test/registered/kernels/ops/attention/dsv4 | 10 | [tests-registered-kernels-ops-attention-dsv4.md](tests-registered-kernels-ops-attention-dsv4.md) |
| Registered tests: kernels/ops/attention/kda flydsl | test/registered/kernels/ops/attention/kda_flydsl | 2 | [tests-registered-kernels-ops-attention-kda-flydsl.md](tests-registered-kernels-ops-attention-kda-flydsl.md) |
| Registered tests: kernels/ops/attention/minicpm sala | test/registered/kernels/ops/attention/minicpm_sala | 2 | [tests-registered-kernels-ops-attention-minicpm-sala.md](tests-registered-kernels-ops-attention-minicpm-sala.md) |
| Registered tests: kernels/ops/attention/qsa | test/registered/kernels/ops/attention/qsa | 9 | [tests-registered-kernels-ops-attention-qsa.md](tests-registered-kernels-ops-attention-qsa.md) |
| Registered tests: kernels/ops/communication | test/registered/kernels/ops/communication | 18 | [tests-registered-kernels-ops-communication.md](tests-registered-kernels-ops-communication.md) |
| Registered tests: kernels/ops/diffusion | test/registered/kernels/ops/diffusion | 57 | [tests-registered-kernels-ops-diffusion.md](tests-registered-kernels-ops-diffusion.md) |
| Registered tests: kernels/ops/elementwise | test/registered/kernels/ops/elementwise | 11 | [tests-registered-kernels-ops-elementwise.md](tests-registered-kernels-ops-elementwise.md) |
| Registered tests: kernels/ops/embeddings | test/registered/kernels/ops/embeddings | 4 | [tests-registered-kernels-ops-embeddings.md](tests-registered-kernels-ops-embeddings.md) |
| Registered tests: kernels/ops/gemm | test/registered/kernels/ops/gemm | 33 | [tests-registered-kernels-ops-gemm.md](tests-registered-kernels-ops-gemm.md) |
| Registered tests: kernels/ops/kv canary | test/registered/kernels/ops/kv_canary | 13 | [tests-registered-kernels-ops-kv-canary.md](tests-registered-kernels-ops-kv-canary.md) |
| Registered tests: kernels/ops/kvcache | test/registered/kernels/ops/kvcache | 29 | [tests-registered-kernels-ops-kvcache.md](tests-registered-kernels-ops-kvcache.md) |
| Registered tests: kernels/ops/layernorm | test/registered/kernels/ops/layernorm | 24 | [tests-registered-kernels-ops-layernorm.md](tests-registered-kernels-ops-layernorm.md) |
| Registered tests: kernels/ops/lora | test/registered/kernels/ops/lora | 27 | [tests-registered-kernels-ops-lora.md](tests-registered-kernels-ops-lora.md) |
| Registered tests: kernels/ops/mamba | test/registered/kernels/ops/mamba | 14 | [tests-registered-kernels-ops-mamba.md](tests-registered-kernels-ops-mamba.md) |
| Registered tests: kernels/ops/memory | test/registered/kernels/ops/memory | 10 | [tests-registered-kernels-ops-memory.md](tests-registered-kernels-ops-memory.md) |
| Registered tests: kernels/ops/mm | test/registered/kernels/ops/mm | 2 | [tests-registered-kernels-ops-mm.md](tests-registered-kernels-ops-mm.md) |
| Registered tests: kernels/ops/moe | test/registered/kernels/ops/moe | 64 | [tests-registered-kernels-ops-moe.md](tests-registered-kernels-ops-moe.md) |
| Registered tests: kernels/ops/quantization | test/registered/kernels/ops/quantization | 28 | [tests-registered-kernels-ops-quantization.md](tests-registered-kernels-ops-quantization.md) |
| Registered tests: kernels/ops/sampling | test/registered/kernels/ops/sampling | 11 | [tests-registered-kernels-ops-sampling.md](tests-registered-kernels-ops-sampling.md) |
| Registered tests: kernels/ops/speculative | test/registered/kernels/ops/speculative | 27 | [tests-registered-kernels-ops-speculative.md](tests-registered-kernels-ops-speculative.md) |
| Registered tests: kv canary | test/registered/kv_canary | 34 | [tests-registered-kv-canary.md](tests-registered-kv-canary.md) |
| Registered tests: layers | test/registered/layers | 7 | [tests-registered-layers.md](tests-registered-layers.md) |
| Registered tests: lora | test/registered/lora | 19 | [tests-registered-lora.md](tests-registered-lora.md) |
| Registered tests: mem cache | test/registered/mem_cache | 2 | [tests-registered-mem-cache.md](tests-registered-mem-cache.md) |
| Registered tests: mla | test/registered/mla | 2 | [tests-registered-mla.md](tests-registered-mla.md) |
| Registered tests: mlx | test/registered/mlx | 6 | [tests-registered-mlx.md](tests-registered-mlx.md) |
| Registered tests: mock model | test/registered/mock_model | 11 | [tests-registered-mock-model.md](tests-registered-mock-model.md) |
| Registered tests: model loading | test/registered/model_loading | 11 | [tests-registered-model-loading.md](tests-registered-model-loading.md) |
| Registered tests: moe | test/registered/moe | 22 | [tests-registered-moe.md](tests-registered-moe.md) |
| Registered tests: mps | test/registered/mps | 3 | [tests-registered-mps.md](tests-registered-mps.md) |
| Registered tests: musa | test/registered/musa | 1 | [tests-registered-musa.md](tests-registered-musa.md) |
| Registered tests: npu | test/registered/npu | 165 | [tests-registered-npu.md](tests-registered-npu.md) |
| Registered tests: observability | test/registered/observability | 7 | [tests-registered-observability.md](tests-registered-observability.md) |
| Registered tests: openai server | test/registered/openai_server | 11 | [tests-registered-openai-server.md](tests-registered-openai-server.md) |
| Registered tests: ops | test/registered/ops | 3 | [tests-registered-ops.md](tests-registered-ops.md) |
| Registered tests: page major | test/registered/page_major | 2 | [tests-registered-page-major.md](tests-registered-page-major.md) |
| Registered tests: perf | test/registered/perf | 2 | [tests-registered-perf.md](tests-registered-perf.md) |
| Registered tests: pp | test/registered/pp | 4 | [tests-registered-pp.md](tests-registered-pp.md) |
| Registered tests: ppu | test/registered/ppu | 1 | [tests-registered-ppu.md](tests-registered-ppu.md) |
| Registered tests: prefill only | test/registered/prefill_only | 10 | [tests-registered-prefill-only.md](tests-registered-prefill-only.md) |
| Registered tests: profiling | test/registered/profiling | 2 | [tests-registered-profiling.md](tests-registered-profiling.md) |
| Registered tests: radix cache | test/registered/radix_cache | 24 | [tests-registered-radix-cache.md](tests-registered-radix-cache.md) |
| Registered tests: reasoning | test/registered/reasoning | 1 | [tests-registered-reasoning.md](tests-registered-reasoning.md) |
| Registered tests: rl | test/registered/rl | 14 | [tests-registered-rl.md](tests-registered-rl.md) |
| Registered tests: root-files | test/registered/root-files | 1 | [tests-registered-root-files.md](tests-registered-root-files.md) |
| Registered tests: rotary | test/registered/rotary | 4 | [tests-registered-rotary.md](tests-registered-rotary.md) |
| Registered tests: rust | test/registered/rust | 2 | [tests-registered-rust.md](tests-registered-rust.md) |
| Registered tests: sampling | test/registered/sampling | 6 | [tests-registered-sampling.md](tests-registered-sampling.md) |
| Registered tests: scheduler | test/registered/scheduler | 11 | [tests-registered-scheduler.md](tests-registered-scheduler.md) |
| Registered tests: scripted runtime | test/registered/scripted_runtime | 1 | [tests-registered-scripted-runtime.md](tests-registered-scripted-runtime.md) |
| Registered tests: sessions | test/registered/sessions | 6 | [tests-registered-sessions.md](tests-registered-sessions.md) |
| Registered tests: spec | test/registered/spec | 48 | [tests-registered-spec.md](tests-registered-spec.md) |
| Registered tests: stress | test/registered/stress | 4 | [tests-registered-stress.md](tests-registered-stress.md) |
| Registered tests: tokenizer | test/registered/tokenizer | 2 | [tests-registered-tokenizer.md](tests-registered-tokenizer.md) |
| Registered tests: unit/api/v1 | test/registered/unit/api/v1 | 2 | [tests-registered-unit-api-v1.md](tests-registered-unit-api-v1.md) |
| Registered tests: unit/attention | test/registered/unit/attention | 3 | [tests-registered-unit-attention.md](tests-registered-unit-attention.md) |
| Registered tests: unit/batch invariant ops | test/registered/unit/batch_invariant_ops | 6 | [tests-registered-unit-batch-invariant-ops.md](tests-registered-unit-batch-invariant-ops.md) |
| Registered tests: unit/batch overlap | test/registered/unit/batch_overlap | 3 | [tests-registered-unit-batch-overlap.md](tests-registered-unit-batch-overlap.md) |
| Registered tests: unit/beam search | test/registered/unit/beam_search | 7 | [tests-registered-unit-beam-search.md](tests-registered-unit-beam-search.md) |
| Registered tests: unit/bench | test/registered/unit/bench | 10 | [tests-registered-unit-bench.md](tests-registered-unit-bench.md) |
| Registered tests: unit/cli | test/registered/unit/cli | 2 | [tests-registered-unit-cli.md](tests-registered-unit-cli.md) |
| Registered tests: unit/compilation | test/registered/unit/compilation | 1 | [tests-registered-unit-compilation.md](tests-registered-unit-compilation.md) |
| Registered tests: unit/configs | test/registered/unit/configs | 18 | [tests-registered-unit-configs.md](tests-registered-unit-configs.md) |
| Registered tests: unit/connector | test/registered/unit/connector | 1 | [tests-registered-unit-connector.md](tests-registered-unit-connector.md) |
| Registered tests: unit/constrained | test/registered/unit/constrained | 11 | [tests-registered-unit-constrained.md](tests-registered-unit-constrained.md) |
| Registered tests: unit/cp | test/registered/unit/cp | 2 | [tests-registered-unit-cp.md](tests-registered-unit-cp.md) |
| Registered tests: unit/cpu | test/registered/unit/cpu | 1 | [tests-registered-unit-cpu.md](tests-registered-unit-cpu.md) |
| Registered tests: unit/disaggregation | test/registered/unit/disaggregation | 57 | [tests-registered-unit-disaggregation.md](tests-registered-unit-disaggregation.md) |
| Registered tests: unit/distributed | test/registered/unit/distributed | 19 | [tests-registered-unit-distributed.md](tests-registered-unit-distributed.md) |
| Registered tests: unit/dllm | test/registered/unit/dllm | 4 | [tests-registered-unit-dllm.md](tests-registered-unit-dllm.md) |
| Registered tests: unit/dllm/algorithm | test/registered/unit/dllm/algorithm | 2 | [tests-registered-unit-dllm-algorithm.md](tests-registered-unit-dllm-algorithm.md) |
| Registered tests: unit/dsa | test/registered/unit/dsa | 3 | [tests-registered-unit-dsa.md](tests-registered-unit-dsa.md) |
| Registered tests: unit/elastic ep | test/registered/unit/elastic_ep | 18 | [tests-registered-unit-elastic-ep.md](tests-registered-unit-elastic-ep.md) |
| Registered tests: unit/entrypoints | test/registered/unit/entrypoints | 19 | [tests-registered-unit-entrypoints.md](tests-registered-unit-entrypoints.md) |
| Registered tests: unit/entrypoints/anthropic | test/registered/unit/entrypoints/anthropic | 1 | [tests-registered-unit-entrypoints-anthropic.md](tests-registered-unit-entrypoints-anthropic.md) |
| Registered tests: unit/entrypoints/openai | test/registered/unit/entrypoints/openai | 28 | [tests-registered-unit-entrypoints-openai.md](tests-registered-unit-entrypoints-openai.md) |
| Registered tests: unit/entrypoints/systemone | test/registered/unit/entrypoints/systemone | 1 | [tests-registered-unit-entrypoints-systemone.md](tests-registered-unit-entrypoints-systemone.md) |
| Registered tests: unit/eplb | test/registered/unit/eplb | 10 | [tests-registered-unit-eplb.md](tests-registered-unit-eplb.md) |
| Registered tests: unit/function call | test/registered/unit/function_call | 30 | [tests-registered-unit-function-call.md](tests-registered-unit-function-call.md) |
| Registered tests: unit/hardware backend/mlu | test/registered/unit/hardware_backend/mlu | 3 | [tests-registered-unit-hardware-backend-mlu.md](tests-registered-unit-hardware-backend-mlu.md) |
| Registered tests: unit/hardware backend/mlx | test/registered/unit/hardware_backend/mlx | 21 | [tests-registered-unit-hardware-backend-mlx.md](tests-registered-unit-hardware-backend-mlx.md) |
| Registered tests: unit/hardware backend/npu | test/registered/unit/hardware_backend/npu | 3 | [tests-registered-unit-hardware-backend-npu.md](tests-registered-unit-hardware-backend-npu.md) |
| Registered tests: unit/hardware backend/xpu | test/registered/unit/hardware_backend/xpu | 1 | [tests-registered-unit-hardware-backend-xpu.md](tests-registered-unit-hardware-backend-xpu.md) |
| Registered tests: unit/kernel plugins/amd | test/registered/unit/kernel_plugins/amd | 2 | [tests-registered-unit-kernel-plugins-amd.md](tests-registered-unit-kernel-plugins-amd.md) |
| Registered tests: unit/kernel plugins/nvidia | test/registered/unit/kernel_plugins/nvidia | 7 | [tests-registered-unit-kernel-plugins-nvidia.md](tests-registered-unit-kernel-plugins-nvidia.md) |
| Registered tests: unit/kernels | test/registered/unit/kernels | 9 | [tests-registered-unit-kernels.md](tests-registered-unit-kernels.md) |
| Registered tests: unit/lang | test/registered/unit/lang | 1 | [tests-registered-unit-lang.md](tests-registered-unit-lang.md) |
| Registered tests: unit/layer boundary | test/registered/unit/layer_boundary | 41 | [tests-registered-unit-layer-boundary.md](tests-registered-unit-layer-boundary.md) |
| Registered tests: unit/layers | test/registered/unit/layers | 67 | [tests-registered-unit-layers.md](tests-registered-unit-layers.md) |
| Registered tests: unit/layers/attention | test/registered/unit/layers/attention | 62 | [tests-registered-unit-layers-attention.md](tests-registered-unit-layers-attention.md) |
| Registered tests: unit/layers/deep gemm wrapper | test/registered/unit/layers/deep_gemm_wrapper | 1 | [tests-registered-unit-layers-deep-gemm-wrapper.md](tests-registered-unit-layers-deep-gemm-wrapper.md) |
| Registered tests: unit/layers/moe | test/registered/unit/layers/moe | 32 | [tests-registered-unit-layers-moe.md](tests-registered-unit-layers-moe.md) |
| Registered tests: unit/layers/muse spark | test/registered/unit/layers/muse_spark | 2 | [tests-registered-unit-layers-muse-spark.md](tests-registered-unit-layers-muse-spark.md) |
| Registered tests: unit/layers/quantization | test/registered/unit/layers/quantization | 71 | [tests-registered-unit-layers-quantization.md](tests-registered-unit-layers-quantization.md) |
| Registered tests: unit/lora | test/registered/unit/lora | 29 | [tests-registered-unit-lora.md](tests-registered-unit-lora.md) |
| Registered tests: unit/managers | test/registered/unit/managers | 117 | [tests-registered-unit-managers.md](tests-registered-unit-managers.md) |
| Registered tests: unit/managers/scheduler components | test/registered/unit/managers/scheduler_components | 9 | [tests-registered-unit-managers-scheduler-components.md](tests-registered-unit-managers-scheduler-components.md) |
| Registered tests: unit/mem cache | test/registered/unit/mem_cache | 225 | [tests-registered-unit-mem-cache.md](tests-registered-unit-mem-cache.md) |
| Registered tests: unit/mem cache/kv | test/registered/unit/mem_cache/kv | 14 | [tests-registered-unit-mem-cache-kv.md](tests-registered-unit-mem-cache-kv.md) |
| Registered tests: unit/mem cache/pool host | test/registered/unit/mem_cache/pool_host | 1 | [tests-registered-unit-mem-cache-pool-host.md](tests-registered-unit-mem-cache-pool-host.md) |
| Registered tests: unit/mem cache/unified radix cache | test/registered/unit/mem_cache/unified_radix_cache | 8 | [tests-registered-unit-mem-cache-unified-radix-cache.md](tests-registered-unit-mem-cache-unified-radix-cache.md) |
| Registered tests: unit/memory | test/registered/unit/memory | 1 | [tests-registered-unit-memory.md](tests-registered-unit-memory.md) |
| Registered tests: unit/model executor | test/registered/unit/model_executor | 36 | [tests-registered-unit-model-executor.md](tests-registered-unit-model-executor.md) |
| Registered tests: unit/model executor/model runner components | test/registered/unit/model_executor/model_runner_components | 10 | [tests-registered-unit-model-executor-model-runner-components.md](tests-registered-unit-model-executor-model-runner-components.md) |
| Registered tests: unit/model executor/runner | test/registered/unit/model_executor/runner | 15 | [tests-registered-unit-model-executor-runner.md](tests-registered-unit-model-executor-runner.md) |
| Registered tests: unit/model executor/runner backend | test/registered/unit/model_executor/runner_backend | 3 | [tests-registered-unit-model-executor-runner-backend.md](tests-registered-unit-model-executor-runner-backend.md) |
| Registered tests: unit/model executor/runner utils | test/registered/unit/model_executor/runner_utils | 2 | [tests-registered-unit-model-executor-runner-utils.md](tests-registered-unit-model-executor-runner-utils.md) |
| Registered tests: unit/model loader | test/registered/unit/model_loader | 15 | [tests-registered-unit-model-loader.md](tests-registered-unit-model-loader.md) |
| Registered tests: unit/models | test/registered/unit/models | 136 | [tests-registered-unit-models.md](tests-registered-unit-models.md) |
| Registered tests: unit/models/unlimited ocr v2 | test/registered/unit/models/unlimited_ocr_v2 | 1 | [tests-registered-unit-models-unlimited-ocr-v2.md](tests-registered-unit-models-unlimited-ocr-v2.md) |
| Registered tests: unit/moe | test/registered/unit/moe | 1 | [tests-registered-unit-moe.md](tests-registered-unit-moe.md) |
| Registered tests: unit/multimodal | test/registered/unit/multimodal | 48 | [tests-registered-unit-multimodal.md](tests-registered-unit-multimodal.md) |
| Registered tests: unit/multimodal/rust | test/registered/unit/multimodal/rust | 14 | [tests-registered-unit-multimodal-rust.md](tests-registered-unit-multimodal-rust.md) |
| Registered tests: unit/multimodal gen | test/registered/unit/multimodal_gen | 7 | [tests-registered-unit-multimodal-gen.md](tests-registered-unit-multimodal-gen.md) |
| Registered tests: unit/npu | test/registered/unit/npu | 5 | [tests-registered-unit-npu.md](tests-registered-unit-npu.md) |
| Registered tests: unit/npu/attention | test/registered/unit/npu/attention | 9 | [tests-registered-unit-npu-attention.md](tests-registered-unit-npu-attention.md) |
| Registered tests: unit/npu/disaggregation | test/registered/unit/npu/disaggregation | 1 | [tests-registered-unit-npu-disaggregation.md](tests-registered-unit-npu-disaggregation.md) |
| Registered tests: unit/npu/graph runner | test/registered/unit/npu/graph_runner | 5 | [tests-registered-unit-npu-graph-runner.md](tests-registered-unit-npu-graph-runner.md) |
| Registered tests: unit/npu/mem cache | test/registered/unit/npu/mem_cache | 2 | [tests-registered-unit-npu-mem-cache.md](tests-registered-unit-npu-mem-cache.md) |
| Registered tests: unit/npu/quantization | test/registered/unit/npu/quantization | 4 | [tests-registered-unit-npu-quantization.md](tests-registered-unit-npu-quantization.md) |
| Registered tests: unit/observability | test/registered/unit/observability | 20 | [tests-registered-unit-observability.md](tests-registered-unit-observability.md) |
| Registered tests: unit/parser | test/registered/unit/parser | 19 | [tests-registered-unit-parser.md](tests-registered-unit-parser.md) |
| Registered tests: unit/platforms | test/registered/unit/platforms | 2 | [tests-registered-unit-platforms.md](tests-registered-unit-platforms.md) |
| Registered tests: unit/plugins | test/registered/unit/plugins | 3 | [tests-registered-unit-plugins.md](tests-registered-unit-plugins.md) |
| Registered tests: unit/root-files | test/registered/unit/root-files | 27 | [tests-registered-unit-root-files.md](tests-registered-unit-root-files.md) |
| Registered tests: unit/sampling | test/registered/unit/sampling | 11 | [tests-registered-unit-sampling.md](tests-registered-unit-sampling.md) |
| Registered tests: unit/scripted runtime | test/registered/unit/scripted_runtime | 1 | [tests-registered-unit-scripted-runtime.md](tests-registered-unit-scripted-runtime.md) |
| Registered tests: unit/server args | test/registered/unit/server_args | 18 | [tests-registered-unit-server-args.md](tests-registered-unit-server-args.md) |
| Registered tests: unit/session | test/registered/unit/session | 3 | [tests-registered-unit-session.md](tests-registered-unit-session.md) |
| Registered tests: unit/spec | test/registered/unit/spec | 71 | [tests-registered-unit-spec.md](tests-registered-unit-spec.md) |
| Registered tests: unit/speculative | test/registered/unit/speculative | 4 | [tests-registered-unit-speculative.md](tests-registered-unit-speculative.md) |
| Registered tests: unit/state capturer | test/registered/unit/state_capturer | 2 | [tests-registered-unit-state-capturer.md](tests-registered-unit-state-capturer.md) |
| Registered tests: unit/tokenizer | test/registered/unit/tokenizer | 3 | [tests-registered-unit-tokenizer.md](tests-registered-unit-tokenizer.md) |
| Registered tests: unit/utils | test/registered/unit/utils | 25 | [tests-registered-unit-utils.md](tests-registered-unit-utils.md) |
| Registered tests: utils | test/registered/utils | 7 | [tests-registered-utils.md](tests-registered-utils.md) |
| Registered tests: vlm | test/registered/vlm | 13 | [tests-registered-vlm.md](tests-registered-vlm.md) |
| Registered tests: xpu | test/registered/xpu | 54 | [tests-registered-xpu.md](tests-registered-xpu.md) |
| tools: sglang simulator | tools/sglang-simulator | 85 | [tools-sglang-simulator.md](tools-sglang-simulator.md) |
