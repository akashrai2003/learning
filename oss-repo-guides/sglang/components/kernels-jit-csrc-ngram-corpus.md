# JIT kernels: csrc/ngram corpus

**Scope:** python/sglang/kernels/jit/csrc/ngram_corpus · **Tracked files:** 11 · **Revision:** 0d311f2508d8

Build rules, bindings, device sources, Python wrappers and tests cooperate to compile or JIT-load operations; trace the full call path and supported platform matrix.

## How the files collaborate

Follow operation registration and the Python wrapper into the binding/launcher, build or JIT source, architecture specialization, and tests. Build metadata and generated outputs determine what actually compiles; check synchronization, buffer lifetime and ABI at each language boundary.

## File-by-file coverage

Every tracked path assigned to this scope is listed exactly once. The cue is derived from Python docstrings/declarations, Rust or native declarations, documentation headings, configuration keys, file type, and path. It is a navigation aid—not a claim that this whole file has been read line by line.

<details>
<summary>Show all 11 tracked files and content cues</summary>

| File | Kind | Content cue |
|---|---|---|
| [python/sglang/kernels/jit/csrc/ngram_corpus/ngram.cpp :L42-L66](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/ngram_corpus/ngram.cpp#L42-L66) | .cpp | Native source/header; connect binding, launcher, build rule, and test. |
| [python/sglang/kernels/jit/csrc/ngram_corpus/ngram.h :L21-L45](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/ngram_corpus/ngram.h#L21-L45) | .h | Native symbols: Ngram, synchronize, asyncInsert, startExternalCorpusLoad, appendExternalCorpusTokens, finishExternalCorpusLoad, removeExternalCorpus, resetStagingSam |
| [python/sglang/kernels/jit/csrc/ngram_corpus/ngram_corpus_ffi.cpp :L16-L40](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/ngram_corpus/ngram_corpus_ffi.cpp#L16-L40) | .cpp | Native symbols: NgramCorpusObj, async_insert, batch_match_stateful, erase_match_state, start_external_corpus_load, append_external_corpus_tokens, finish_external_corpus_load, remove_externa… |
| [python/sglang/kernels/jit/csrc/ngram_corpus/param.h :L9-L22](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/ngram_corpus/param.h#L9-L22) | .h | Native symbols: Param |
| [python/sglang/kernels/jit/csrc/ngram_corpus/queue.h :L13-L37](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/ngram_corpus/queue.h#L13-L37) | .h | Native symbols: Queue, enqueue, dequeue, close |
| [python/sglang/kernels/jit/csrc/ngram_corpus/result.cpp :L25-L49](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/ngram_corpus/result.cpp#L25-L49) | .cpp | Native source/header; connect binding, launcher, build rule, and test. |
| [python/sglang/kernels/jit/csrc/ngram_corpus/result.h :L11-L28](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/ngram_corpus/result.h#L11-L28) | .h | Native symbols: Result, Node |
| [python/sglang/kernels/jit/csrc/ngram_corpus/suffix_automaton.cpp :L17-L41](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/ngram_corpus/suffix_automaton.cpp#L17-L41) | .cpp | Native symbols: CompareByProb, operator |
| [python/sglang/kernels/jit/csrc/ngram_corpus/suffix_automaton.h :L14-L38](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/ngram_corpus/suffix_automaton.h#L14-L38) | .h | Native symbols: SamAnchor, SamState, SuffixAutomaton, appendTokens, finalize, empty, reset_, extend_ |
| [python/sglang/kernels/jit/csrc/ngram_corpus/trie.cpp :L24-L48](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/ngram_corpus/trie.cpp#L24-L48) | .cpp | Native symbols: CompareByLastDouble, operator |
| [python/sglang/kernels/jit/csrc/ngram_corpus/trie.h :L18-L42](../../../../OSS/sglang/python/sglang/kernels/jit/csrc/ngram_corpus/trie.h#L18-L42) | .h | Native symbols: TrieNode, CompareByFreq, NodeRef, MatchState, Trie, operator, insert, squeeze |

</details>

## Study steps

1. Read the component entrypoint, public data contract, and nearest unit/integration test completely.
2. Follow imports and call sites to identify who owns state, who mutates it, and which layer owns errors and cleanup.
3. Read build/config/generated files to find the actual source of truth and supported backend matrix.
4. Trace at least one regression/accuracy/parity test into the implementation; for hardware paths, record device, dtype, shape, and synchronization assumptions.
5. Change one invariant at a time and preserve behavior on adjacent modes/backends.

[Return to the SGLang repository map](../README.md).
