# Tests / Repo Utils

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 16

## Component responsibility

This test component defines executable behavioral contracts. Read fixtures and shared testers before assertions; connect each test to the production owner, and distinguish fast tiny-config coverage from slow/checkpoint/hardware integration coverage.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`tests/repo_utils/modular/test_conversion_order.py`#L46](../../../../OSS/transformers/tests/repo_utils/modular/test_conversion_order.py#L46) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `appear_after` (L46), `ConversionOrderTest` (L59). |
| [`tests/repo_utils/test_add_pr_ci_dashboard_badge.py`#L35](../../../../OSS/transformers/tests/repo_utils/test_add_pr_ci_dashboard_badge.py#L35) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `RenderBadgeTest` (L35), `BadgeUpdateTest` (L59), `ReplaceMarkedBlockTest` (L115), `InjectBadgeTest` (L132). |
| [`tests/repo_utils/test_check_auto.py`#L33](../../../../OSS/transformers/tests/repo_utils/test_check_auto.py#L33) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `cwd` (L33), `_write_config` (L42), `BuildConfigMappingNamesTest` (L60). |
| [`tests/repo_utils/test_check_copies.py`#L237](../../../../OSS/transformers/tests/repo_utils/test_check_copies.py#L237) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. Copied-from marker points to `transformers.models.bert.modeling_bert.bert_function`. **Declarations:** `replace_in_file` (L237), `create_tmp_repo` (L247), `patch_transformer_repo_path` (L275), `CopyCheckTester` (L294). |
| [`tests/repo_utils/test_check_docstrings.py`#L37](../../../../OSS/transformers/tests/repo_utils/test_check_docstrings.py#L37) | Test/support module; exercises TestGetAutoDocstringNames, TestBuildAstIndexes, TestFindTypedDictClasses **Declarations:** `CheckDostringsTested` (L37), `TestGetAutoDocstringNames` (L111), `TestBuildAstIndexes` (L221), `TestFindTypedDictClasses` (L289). |
| [`tests/repo_utils/test_check_inits.py`#L31](../../../../OSS/transformers/tests/repo_utils/test_check_inits.py#L31) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `CheckInitsTest` (L31). |
| [`tests/repo_utils/test_check_mic.py`#L17](../../../../OSS/transformers/tests/repo_utils/test_check_mic.py#L17) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `CheckMicTest` (L17). |
| [`tests/repo_utils/test_check_modular_conversion.py`#L29](../../../../OSS/transformers/tests/repo_utils/test_check_modular_conversion.py#L29) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `ConverterChangedInDiffTest` (L29). |
| [`tests/repo_utils/test_check_noisy_comments.py`#L61](../../../../OSS/transformers/tests/repo_utils/test_check_noisy_comments.py#L61) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `_StubOwners` (L61), `_StubResolver` (L71), `NoisyCommentsTest` (L85). |
| [`tests/repo_utils/test_check_repo.py`#L33](../../../../OSS/transformers/tests/repo_utils/test_check_repo.py#L33) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `RecordingNamespace` (L33), `patch_transformers_path` (L54), `CheckRepoTest` (L64). |
| [`tests/repo_utils/test_checkers.py`#L34](../../../../OSS/transformers/tests/repo_utils/test_checkers.py#L34) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `patch_checkers_paths` (L34), `CheckersCacheTest` (L44), `EnsureRequirementsTest` (L214), `InPlaceLineTest` (L249). |
| [`tests/repo_utils/test_get_test_info.py`#L35](../../../../OSS/transformers/tests/repo_utils/test_get_test_info.py#L35) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `GetTestInfoTester` (L35). |
| [`tests/repo_utils/test_github_utils.py`#L36](../../../../OSS/transformers/tests/repo_utils/test_github_utils.py#L36) | Test/support module; exercises test_github_diagnostics_logger_uses_stream_handler_not_stdout, test_github_request_diagnostics_are_logged_not_printed_to_stdout **Declarations:** `Headers` (L36), `_response` (L43), `BuildGithubHeadersTest` (L48), `RateLimitWaitTest` (L60), `LogTokenStatusTest` (L94), `GithubRequestTest` (L167), `test_github_diagnostics_logger_uses_stream_handler_not_stdout` (L295), `test_github_request_diagnostics_are_logged_not_printed_to_stdout` (L302). |
| [`tests/repo_utils/test_post_mic_gate_comment.py`#L53](../../../../OSS/transformers/tests/repo_utils/test_post_mic_gate_comment.py#L53) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `BlockedCasesTest` (L53), `ModelNamesTest` (L76), `RenderTest` (L91), `CleanShaTest` (L143), `RecordRepliesTest` (L169), `MainTest` (L193). |
| [`tests/repo_utils/test_split_model_tests.py`#L33](../../../../OSS/transformers/tests/repo_utils/test_split_model_tests.py#L33) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `SplitModelTestsTester` (L33). |
| [`tests/repo_utils/test_tests_fetcher.py`#L91](../../../../OSS/transformers/tests/repo_utils/test_tests_fetcher.py#L91) | Test/support module; exercises TestFetcherTester **Declarations:** `create_tmp_repo` (L91), `patch_transformer_repo_path` (L169), `commit_changes` (L185), `TestFetcherTester` (L203). |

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

**Coverage note:** these 16 paths are assigned to this component at `e5bbd1d6fe33295fa200d34dabfbc20579d249cf`. The ledger confirms repository-path coverage, not that every line of every file has been manually read; generated copies, model fixtures, media, vendored files and translations require the provenance/consumer method described above.
