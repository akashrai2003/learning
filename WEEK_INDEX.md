# Weekly index

Follow these weeks in order. Each weekly plan includes direct code entry points plus links to component guides for its assigned original readings; the component pages link back to the connected weeks and theory chapters. Start at the [OSS guide index](oss-repo-guides/README.md) or use the [cross-repository language paths](oss-repo-guides/LANGUAGE_PATHS.md) to compare Python and C++/CUDA implementations. Buffer weeks 12, 24 and 36 are already included in the 39-week total. Day 7 is a protected rest day.

| Week | Days | Focus | Deliverable |
|---|---|---|---|
| [01](weeks/week-01.md) | 001–007 | Reproducible lab and a useful serving baseline | Environment manifest, one request record, C++ executable |
| [02](weeks/week-02.md) | 008–014 | Tensor shapes, layouts and C++ control flow | Shape notebook, layout inspector and runner validation |
| [03](weeks/week-03.md) | 015–021 | Numerical reasoning, pointers and ownership | Numerical-error notebook and a native debugging note |
| [04](weeks/week-04.md) | 022–028 | Autograd, RAII and the first case study | Gradient checks, an owning native buffer and baseline report v1 |
| [05](weeks/week-05.md) | 029–035 | Checkpoints, CMake and model-state discipline | Reloadable model state and a clean native build |
| [06](weeks/week-06.md) | 036–042 | Data pipelines, minimal training and Python/native boundaries | Tiny training loop and one safely bound native operator |
| [07](weeks/week-07.md) | 043–049 | One reference Transformer | Tested decoder block with explicit shape contracts |
| [08](weeks/week-08.md) | 050–056 | Positions, GQA and cached decoding | Token-by-token cached decoder and cache budget |
| [09](weeks/week-09.md) | 057–063 | Checkpoint parity and a small C++ forward path | Checkpoint mapping plus native linear/norm comparison |
| [10](weeks/week-10.md) | 064–070 | Quality evaluation and a stronger serving report | Held-out evaluation fixtures and benchmark report v2 |
| [11](weeks/week-11.md) | 071–077 | INT8 quantization and calibration | Scalar quantizer and calibration/evaluation matrix |
| [12](weeks/week-12.md) | 078–084 | Buffer 1 — repair fundamentals and assess the first quarter | Repaired prerequisite gates and a realistic next-quarter scope |
| [13](weeks/week-13.md) | 085–091 | INT4 packing and real storage cost | Bit-exact packed format and decode/prefill comparison |
| [14](weeks/week-14.md) | 092–098 | TorchAO, advanced quantization and low-bit limits | One supported framework quantization workflow and comparison memo |
| [15](weeks/week-15.md) | 099–105 | FX graphs and torch.compile | Eager/compiled comparison with an annotated graph |
| [16](weeks/week-16.md) | 106–112 | Guards, functionalization and compiler debugging | Dynamic-shape matrix and minimized graph-break case |
| [17](weeks/week-17.md) | 113–119 | Triton fundamentals and one fused operator | Masked vector kernel and a fused softmax or norm |
| [18](weeks/week-18.md) | 120–126 | Custom operators, dispatcher and native build boundaries | Registered CPU/native op with fake/meta behavior |
| [19](weeks/week-19.md) | 127–133 | CUDA programming and memory movement | Native vector/reduction kernels with checked launch bounds |
| [20](weeks/week-20.md) | 134–140 | GEMM, tiling and fusion | Small tiled GEMM experiment and library comparison |
| [21](weeks/week-21.md) | 141–147 | Online softmax and efficient attention | Tiled attention prototype and attention IO note |
| [22](weeks/week-22.md) | 148–154 | CUDA Graphs, profiling and optimization integration | One end-to-end optimized path and regression report |
| [23](weeks/week-23.md) | 155–161 | Cache allocation and serving schedules | Deterministic paged-cache and batching simulator |
| [24](weeks/week-24.md) | 162–168 | Buffer 2 — consolidate quantization, kernels and serving | Repaired optimization evidence and one selected specialization |
| [25](weeks/week-25.md) | 169–175 | A production runtime: vLLM as the default | Request-to-kernel source map and a real benchmark |
| [26](weeks/week-26.md) | 176–182 | Distributed fundamentals on available hardware | Two-process collective lab and inference communication model |
| [27](weeks/week-27.md) | 183–189 | DDP, sharding and failure recovery | Tiny distributed training check and reliability dossier |
| [28](weeks/week-28.md) | 190–196 | torch.export, ONNX and artifact contracts | Exported small model and runtime parity report |
| [29](weeks/week-29.md) | 197–203 | ExecuTorch export and a host edge baseline | Small ExecuTorch artifact and delegation report |
| [30](weeks/week-30.md) | 204–210 | Android NDK, JNI and native execution | On-device native baseline or documented host fallback |
| [31](weeks/week-31.md) | 211–217 | Edge lifecycle, sustained load and optional accelerator survey | Resource-policy tests and device/host comparison |
| [32](weeks/week-32.md) | 218–224 | Architecture breadth and one focused model port | Architecture dossier and one verified adaptation |
| [33](weeks/week-33.md) | 225–231 | Runtime alternatives and deployment choices | Evidence-based deployment decision record |
| [34](weeks/week-34.md) | 232–238 | Integrate the flagship | Reproducible benchmark/reliability lab with one user-facing slice |
| [35](weeks/week-35.md) | 239–245 | One upstream-quality contribution | Minimal patch, regression test and contribution dossier |
| [36](weeks/week-36.md) | 246–252 | Buffer 3 — deployment and contribution repairs | Clean reproducibility, closed correctness blockers and final scope |
| [37](weeks/week-37.md) | 253–259 | Regression suite and reproducible release | Tagged local release candidate and complete methods report |
| [38](weeks/week-38.md) | 260–266 | Portfolio, interviews and systems explanations | Three concise case studies and a skills evidence map |
| [39](weeks/week-39.md) | 267–273 | Final assessment and the next specialization | Capstone assessment and a targeted follow-up plan |
