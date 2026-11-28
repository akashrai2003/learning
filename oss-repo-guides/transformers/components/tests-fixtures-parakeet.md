# Tests / Fixtures / Parakeet

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 12

## Component responsibility

This test component defines executable behavioral contracts. Read fixtures and shared testers before assertions; connect each test to the production owner, and distinguish fast tiny-config coverage from slow/checkpoint/hardware integration coverage.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`tests/fixtures/parakeet/expected_loss_rnnt.json`#L1](../../../../OSS/transformers/tests/fixtures/parakeet/expected_loss_rnnt.json#L1) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/fixtures/parakeet/expected_loss_tdt.json`#L1](../../../../OSS/transformers/tests/fixtures/parakeet/expected_loss_tdt.json#L1) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/fixtures/parakeet/expected_results_batch.json`#L1](../../../../OSS/transformers/tests/fixtures/parakeet/expected_results_batch.json#L1) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/fixtures/parakeet/expected_results_batch_rnnt.json`#L1](../../../../OSS/transformers/tests/fixtures/parakeet/expected_results_batch_rnnt.json#L1) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/fixtures/parakeet/expected_results_batch_rnnt_timestamp.json`#L1](../../../../OSS/transformers/tests/fixtures/parakeet/expected_results_batch_rnnt_timestamp.json#L1) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/fixtures/parakeet/expected_results_batch_tdt.json`#L1](../../../../OSS/transformers/tests/fixtures/parakeet/expected_results_batch_tdt.json#L1) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/fixtures/parakeet/expected_results_batch_tdt_timestamp.json`#L1](../../../../OSS/transformers/tests/fixtures/parakeet/expected_results_batch_tdt_timestamp.json#L1) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/fixtures/parakeet/expected_results_single.json`#L1](../../../../OSS/transformers/tests/fixtures/parakeet/expected_results_single.json#L1) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/fixtures/parakeet/expected_results_single_rnnt.json`#L1](../../../../OSS/transformers/tests/fixtures/parakeet/expected_results_single_rnnt.json#L1) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/fixtures/parakeet/expected_results_single_tdt.json`#L1](../../../../OSS/transformers/tests/fixtures/parakeet/expected_results_single_tdt.json#L1) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/fixtures/parakeet/expected_rnnt_loss.json`#L1](../../../../OSS/transformers/tests/fixtures/parakeet/expected_rnnt_loss.json#L1) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |
| [`tests/fixtures/parakeet/expected_tdt_loss.json`#L1](../../../../OSS/transformers/tests/fixtures/parakeet/expected_tdt_loss.json#L1) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. |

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

**Coverage note:** these 12 paths are assigned to this component at `e5bbd1d6fe33295fa200d34dabfbc20579d249cf`. The ledger confirms repository-path coverage, not that every line of every file has been manually read; generated copies, model fixtures, media, vendored files and translations require the provenance/consumer method described above.
