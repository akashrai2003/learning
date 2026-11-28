# Utils  /  Direct Files

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 80

## Component responsibility

Repository maintenance and CI utilities encode checks that keep model files, docs, generated copies, metadata and test selection consistent. Identify their invocation point and the files they read or rewrite before editing a model.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`utils/add_dates.py`#L55](../../../../OSS/transformers/utils/add_dates.py#L55) | Check if a file exists on the main branch of the GitHub repository.

Args:
    file_path: Relative path from repository root

Returns:
    True if file exists on GitHub main branch (or if check failed), False only if con; key declarations: check_file_exists_on_github, get_modified_cards, get_paper_link, get_first_commit_date, get_release_date, replace_paper_links, _normalize_model_card_name, _should_skip_model_card **Declarations:** `check_file_exists_on_github` (L55), `get_modified_cards` (L93), `get_paper_link` (L128), `get_first_commit_date` (L149), `get_release_date` (L178), `replace_paper_links` (L193), `_normalize_model_card_name` (L231), `_should_skip_model_card` (L236), `_read_model_card_content` (L241), `_get_dates_pattern_match` (L248), `_dates_differ_significantly` (L254), `check_missing_dates` (L264) … 4 more top-level declarations. |
| [`utils/add_pipeline_model_mapping_to_test.py`#L49](../../../../OSS/transformers/utils/add_pipeline_model_mapping_to_test.py#L49) | A script to add and/or update the attribute `pipeline_model_mapping` in model test files.

This script will be (mostly) used in the following 2 situations:

  - run within a (scheduled) CI job to:
    - check if model te; key declarations: get_mapping_for_task, get_model_for_pipeline_test, get_pipeline_model_mapping, get_pipeline_model_mapping_string, is_valid_test_class, find_test_class, find_block_ending, add_pipeline_model_mapping **Declarations:** `get_mapping_for_task` (L49), `get_model_for_pipeline_test` (L71), `get_pipeline_model_mapping` (L89), `get_pipeline_model_mapping_string` (L97), `is_valid_test_class` (L122), `find_test_class` (L129), `find_block_ending` (L146), `add_pipeline_model_mapping` (L159), `add_pipeline_model_mapping_to_test_file` (L271). |
| [`utils/add_pr_ci_dashboard_badge.py`#L35](../../../../OSS/transformers/utils/add_pr_ci_dashboard_badge.py#L35) | Inject a Grafana CI badge into the PR description.; key declarations: replace_marked_block, render_ci_badge, inject_ci_badge, main **Declarations:** `replace_marked_block` (L35), `render_ci_badge` (L44), `inject_ci_badge` (L49), `main` (L58). |
| [`utils/aggregate_failure_reports.py`#L29](../../../../OSS/transformers/utils/aggregate_failure_reports.py#L29) | Aggregate multiple failure report JSON files into a single file.

This script reads all JSON files from a directory and combines them
into a single JSON array.; key declarations: aggregate_failures, main **Declarations:** `aggregate_failures` (L29), `main` (L60). |
| [`utils/analyze_ci_report.py`#L89](../../../../OSS/transformers/utils/analyze_ci_report.py#L89) | Generate CI failure report files from a GitHub Actions workflow run (e.g. the vLLM and SGLang
integration workflows).

Fetches job logs via the GitHub REST API (no gh CLI dependency — works inside
Docker containers that ; key declarations: _api_get, fetch_run_jobs, _NoRedirect, fetch_job_log, get_previous_run, collect_run_failures, root_cause_error, group_by_category **Declarations:** `_api_get` (L89), `fetch_run_jobs` (L109), `_NoRedirect` (L126), `fetch_job_log` (L133), `get_previous_run` (L181), `collect_run_failures` (L204), `root_cause_error` (L327), `group_by_category` (L379), `compute_new_failures` (L409), `_format_jobs` (L428), `write_job_results` (L444), `write_reports` (L486) … 1 more top-level declarations. |
| [`utils/analyze_gh_wf_runs.py`#L56](../../../../OSS/transformers/utils/analyze_gh_wf_runs.py#L56) | Fetch and parse raw logs from GitHub Actions workflow or job runs.

Low-level utilities for:
- Fetching job metadata and raw logs via the gh CLI
- Parsing pytest failure output (summary section + failure blocks)
- Extrac; key declarations: gh_api, parse_url, get_run_jobs, get_job_info, get_job_log, _strip_timestamp, extract_failures_with_errors, extract_failures **Declarations:** `gh_api` (L56), `parse_url` (L70), `get_run_jobs` (L86), `get_job_info` (L94), `get_job_log` (L102), `_strip_timestamp` (L119), `extract_failures_with_errors` (L131), `extract_failures` (L190), `extract_test_counts` (L200), `extract_all_failure_blocks` (L222), `classify_by_scanning_log` (L260), `TracePlugin` (L293) … 3 more top-level declarations. |
| [`utils/check_auto.py`#L69](../../../../OSS/transformers/utils/check_auto.py#L69) | Run `ruff` linter and formatter on `file`, as in `make style` and sort the mappings order; key declarations: build_config_mapping_names, build_processor_mapping, get_all_config_mappings, get_all_processor_mappings, run_ruff_and_sort, format_dict_value, format_ordered_dict, check_duplicates **Declarations:** `build_config_mapping_names` (L69), `build_processor_mapping` (L124), `get_all_config_mappings` (L155), `get_all_processor_mappings` (L181), `run_ruff_and_sort` (L245), `format_dict_value` (L252), `format_ordered_dict` (L265), `check_duplicates` (L280), `main` (L289). |
| [`utils/check_bad_commit.py`#L34](../../../../OSS/transformers/utils/check_bad_commit.py#L34) | Create a python script to be run by `git bisect run` to determine if `target_test` passes or fails.
If a test is not found in a commit, the script with exit code `0` (i.e. `Success`).

Args:
    target_test (`str`): The ; key declarations: create_script, is_bad_commit, find_bad_commit, get_commit_info **Declarations:** `create_script` (L34), `is_bad_commit` (L88), `find_bad_commit` (L126), `get_commit_info` (L279). |
| [`utils/check_config_attributes.py`#L410](../../../../OSS/transformers/utils/check_config_attributes.py#L410) | Check if any name in `attributes` is used in one of the strings in `source_strings`

Args:
    config_class (`type`):
        The configuration class for which the arguments in its `__init__` will be checked.
    attribu; key declarations: check_attribute_being_used, check_config_attributes_being_used, check_config_attributes **Declarations:** `check_attribute_being_used` (L410), `check_config_attributes_being_used` (L466), `check_config_attributes` (L511). |
| [`utils/check_config_docstrings.py`#L73](../../../../OSS/transformers/utils/check_config_docstrings.py#L73) | Python implementation/support module; key declarations: get_checkpoint_from_config_class, check_config_docstrings_have_checkpoints **Declarations:** `get_checkpoint_from_config_class` (L73), `check_config_docstrings_have_checkpoints` (L98). |
| [`utils/check_copies.py`#L180](../../../../OSS/transformers/utils/check_copies.py#L180) | Utility that checks whether the copies defined in the library match the original or not. This includes:
- All code commented with `# Copied from` comments,
- The list of models in the main README.md matches the ones in t; key declarations: _is_definition_header_ending_line, _should_continue, _sanity_check_splits, find_block_end, split_code_into_blocks, find_code_in_transformers, replace_code, find_code_and_splits **Declarations:** `_is_definition_header_ending_line` (L180), `_should_continue` (L185), `_sanity_check_splits` (L191), `find_block_end` (L260), `split_code_into_blocks` (L288), `find_code_in_transformers` (L396), `replace_code` (L473), `find_code_and_splits` (L498), `get_indent` (L547), `run_ruff` (L566), `stylify` (L576), `check_codes_match` (L594) … 4 more top-level declarations. |
| [`utils/check_doc_toc.py`#L54](../../../../OSS/transformers/utils/check_doc_toc.py#L54) | This script is responsible for ensuring that all model docs are part of the `_toctree.yml` and cleaning the model
section of the table of content by removing duplicates and sorting the entries in alphabetical order.

Usa; key declarations: clean_model_doc_toc, ensure_all_models_in_toctree, check_model_doc **Declarations:** `clean_model_doc_toc` (L54), `ensure_all_models_in_toctree` (L90), `check_model_doc` (L122). |
| [`utils/check_docstrings.py`#L78](../../../../OSS/transformers/utils/check_docstrings.py#L78) | Utility that checks all docstrings of public objects have an argument section matching their signature.

Use from the root of the repo with:

```bash
python utils/check_docstrings.py
```

for a check that will error in c; key declarations: DecoratedItem, _get_auto_docstring_names, has_auto_docstring_decorator, find_indent, stringify_default, eval_math_expression, eval_node, replace_default_in_arg_description **Declarations:** `DecoratedItem` (L78), `_get_auto_docstring_names` (L379), `has_auto_docstring_decorator` (L411), `find_indent` (L420), `stringify_default` (L430), `eval_math_expression` (L460), `eval_node` (L489), `replace_default_in_arg_description` (L500), `get_default_description` (L565), `find_source_file` (L591), `match_docstring_with_signature` (L608), `fix_docstring` (L734) … 12 more top-level declarations. |
| [`utils/check_doctest_list.py`#L58](../../../../OSS/transformers/utils/check_doctest_list.py#L58) | This script is responsible for cleaning the list of doctests by making sure the entries all exist and are in
alphabetical order.

Usage (from the root of the repo):

Check that the doctest list is properly sorted and all; key declarations: clean_doctest_list **Declarations:** `clean_doctest_list` (L58). |
| [`utils/check_dummies.py`#L85](../../../../OSS/transformers/utils/check_dummies.py#L85) | This script is responsible for making sure the dummies in utils/dummies_xxx.py are up to date with the main init.

Why dummies? This is to make sure that a user can always import all objects from `transformers`, even if ; key declarations: find_backend, read_init, create_dummy_object, create_dummy_files, check_dummies **Declarations:** `find_backend` (L85), `read_init` (L104), `create_dummy_object` (L149), `create_dummy_files` (L168), `check_dummies` (L195). |
| [`utils/check_import_complexity.py`#L48](../../../../OSS/transformers/utils/check_import_complexity.py#L48) | Check that `import transformers` does not pull in too many modules.

Traces the full import tree triggered by `import transformers` using a custom
``importlib.abc.MetaPathFinder`` and counts every module that gets loaded; key declarations: ImportNode, LoaderProxy, ImportTreeFinder, ImportTreeTracer, trace_import, format_tree, main **Declarations:** `ImportNode` (L48), `LoaderProxy` (L53), `ImportTreeFinder` (L82), `ImportTreeTracer` (L112), `trace_import` (L170), `format_tree` (L190), `main` (L210). |
| [`utils/check_inits.py`#L79](../../../../OSS/transformers/utils/check_inits.py#L79) | Utility that generates `src/transformers/models/__init__.py` and all `src/transformers/models/<model>/__init__.py` files.

Usage (from the root of the repo):

Check that the inits are up to date (used in `make check-repo; key declarations: natural_sort_key, get_import_structure, extract_license_header, get_license_header, generate_init, generate_all_inits, main **Declarations:** `natural_sort_key` (L79), `get_import_structure` (L84), `extract_license_header` (L97), `get_license_header` (L115), `generate_init` (L121), `generate_all_inits` (L134), `main` (L163). |
| [`utils/check_mic.py`#L61](../../../../OSS/transformers/utils/check_mic.py#L61) | Run pinned Model Integration Contract (MIC) fixtures against this checkout.

Usage (see "Run Model Integration Contracts locally" in the testing guide):

    make run-mic                # contracts affected by local chan; key declarations: red, git, changed_files, use_local_source, fleet_contracts, fixture_configs, human_size, cached_snapshot **Declarations:** `red` (L61), `git` (L70), `changed_files` (L74), `use_local_source` (L86), `fleet_contracts` (L92), `fixture_configs` (L100), `human_size` (L131), `cached_snapshot` (L138), `download_fixtures` (L170), `normalize_model_name` (L220), `resolve_model` (L224), `match_models` (L265) … 12 more top-level declarations. |
| [`utils/check_model_tester.py`#L1](../../../../OSS/transformers/utils/check_model_tester.py#L1) | Python implementation/support module |
| [`utils/check_modeling_rules_doc.py`#L55](../../../../OSS/transformers/utils/check_modeling_rules_doc.py#L55) | Keep `## Rules reference` section of docs/source/en/modeling_rules.md in sync
with the rules defined in utils/rules.toml via the installed mlinter package.

Usage (from the root of the repo):

Check everything is up to d; key declarations: _require_mlinter, _resolve_path, generate_rules_reference, check_modeling_rules_doc **Declarations:** `_require_mlinter` (L55), `_resolve_path` (L68), `generate_rules_reference` (L72), `check_modeling_rules_doc` (L79). |
| [`utils/check_modeling_structure.py`#L36](../../../../OSS/transformers/utils/check_modeling_structure.py#L36) | Thin local entrypoint for the external mlinter package.; key declarations: _require_mlinter, _add_default_rules_toml **Declarations:** `_require_mlinter` (L36), `_add_default_rules_toml` (L48). |
| [`utils/check_modular_conversion.py`#L35](../../../../OSS/transformers/utils/check_modular_conversion.py#L35) | From a modular file, convert it and return all the contents of the file as string.
We need this function, because `ruff` needs the final filename to apply all rules correctly, so to get the
output as a string, we need to; key declarations: process_file, convert_and_run_ruff, compare_files, _get_modified_files, get_models_in_diff, converter_changed_in_diff, guaranteed_no_diff **Declarations:** `process_file` (L35), `convert_and_run_ruff` (L74), `compare_files` (L100), `_get_modified_files` (L117), `get_models_in_diff` (L126), `converter_changed_in_diff` (L144), `guaranteed_no_diff` (L149). |
| [`utils/check_noisy_comments.py`#L109](../../../../OSS/transformers/utils/check_noisy_comments.py#L109) | Flag comment blocks that are long enough to read as verbose, low-signal AI output.

Blocking on what a patch adds in PR CI; reporting only on a full scan.; key declarations: Comment, LineBlame, Finding, CommentCache, _display_path, _comment_body, _is_full_line_comment, _is_directive **Declarations:** `Comment` (L109), `LineBlame` (L117), `Finding` (L123), `CommentCache` (L133), `_display_path` (L192), `_comment_body` (L199), `_is_full_line_comment` (L203), `_is_directive` (L207), `_is_structured_metadata_block` (L213), `_is_autogenerated_modular_file` (L218), `_parse_cutoff_date` (L232), `_read_source` (L239) … 12 more top-level declarations. |
| [`utils/check_pipeline_typing.py`#L38](../../../../OSS/transformers/utils/check_pipeline_typing.py#L38) | Python implementation/support module; key declarations: main **Declarations:** `main` (L38). |
| [`utils/check_repo.py`#L543](../../../../OSS/transformers/utils/check_repo.py#L543) | Utility that performs several consistency checks on the repo. This includes:
- checking all models are properly defined in the __init__ of models/
- checking all models are in the main __init__
- checking all models are ; key declarations: check_missing_backends, check_model_list, get_model_modules, get_models, is_building_block, is_a_private_model, check_models_are_in_init, get_model_test_files **Declarations:** `check_missing_backends` (L543), `check_model_list` (L568), `get_model_modules` (L602), `get_models` (L627), `is_building_block` (L654), `is_a_private_model` (L668), `check_models_are_in_init` (L675), `get_model_test_files` (L692), `find_tested_models` (L729), `filter_out_non_tested_backbones` (L824), `should_be_tested` (L849), `check_models_are_tested` (L858) … 12 more top-level declarations. |
| [`utils/check_reviewers.py`#L100](../../../../OSS/transformers/utils/check_reviewers.py#L100) | Check that every model — and every rule in the reviewer file — can still reach a reviewer.

Reviewers are resolved from `.github/scripts/codeowners_for_review_action` by the shared resolver in
`transformersci.reviewers` ; key declarations: load_resolver, tracked_files, model_directories, check_models_have_owners, check_rules_match_something, check_modalities, check_owner_spellings, check_reviewer_tags **Declarations:** `load_resolver` (L100), `tracked_files` (L114), `model_directories` (L119), `check_models_have_owners` (L124), `check_rules_match_something` (L152), `check_modalities` (L164), `check_owner_spellings` (L181), `check_reviewer_tags` (L194), `uncovered_paths` (L216), `main` (L229). |
| [`utils/check_self_hosted_runner.py`#L7](../../../../OSS/transformers/utils/check_self_hosted_runner.py#L7) | Python implementation/support module; key declarations: get_runner_status **Declarations:** `get_runner_status` (L7). |
| [`utils/check_types.py`#L55](../../../../OSS/transformers/utils/check_types.py#L55) | Run ty type checking on specified directories.

Usage:
    python utils/check_types.py src/transformers/utils src/transformers/generation; key declarations: main **Declarations:** `main` (L55). |
| [`utils/checkers-requirements.txt`#L1](../../../../OSS/transformers/utils/checkers-requirements.txt#L1) | Configuration/data input consumed by an adjacent runtime, model test, documentation build, dependency resolver, or CI job; locate that reader and defaults. |
| [`utils/checkers.py`#L76](../../../../OSS/transformers/utils/checkers.py#L76) | Unified runner for check/fix scripts.

Usage:
    python utils/checkers.py copies,modular_conversion,doc_toc
    python utils/checkers.py copies,modular_conversion,doc_toc --fix
    python utils/checkers.py copies,doc_to; key declarations: _NullTrace, _discover_checkers, get_checker_cache_globs, CheckerCache, _file_md5, format_elapsed, SlidingWindow, _print_output **Declarations:** `_NullTrace` (L76), `_discover_checkers` (L108), `get_checker_cache_globs` (L224), `CheckerCache` (L237), `_file_md5` (L293), `format_elapsed` (L305), `SlidingWindow` (L313), `_print_output` (L394), `_run_cmd` (L402), `run_deps_table_checker` (L423), `run_imports_checker` (L446), `run_ruff_check` (L466) … 5 more top-level declarations. |
| [`utils/ci_report_notify.py`#L40](../../../../OSS/transformers/utils/ci_report_notify.py#L40) | Upload the CI failure report files of a workflow run (written by analyze_ci_report.py) to a Hub dataset repo,
then post a summary of the run to Slack.

Hub layout (like the daily CI's `hf-internal-testing/transformers_da; key declarations: _load, hub_folder, upload_reports, _escape, _section, _button, _commit_line, build_slack_blocks **Declarations:** `_load` (L40), `hub_folder` (L51), `upload_reports` (L58), `_escape` (L76), `_section` (L81), `_button` (L87), `_commit_line` (L91), `build_slack_blocks` (L103), `post_to_slack` (L179), `main` (L192). |
| [`utils/collate_ci_source_deps.py`#L49](../../../../OSS/transformers/utils/collate_ci_source_deps.py#L49) | Collate per-shard deps_by_file.json artifacts into one JSON per CI job.

Each CI shard writes a ``deps_by_file.json`` into its report directory.  Format::

    {
        "tests/models/clip/test_processing_clip.py": {
   ; key declarations: merge_deps_files, main **Declarations:** `merge_deps_files` (L49), `main` (L63). |
| [`utils/collated_reports.py`#L25](../../../../OSS/transformers/utils/collated_reports.py#L25) | Python implementation/support module; key declarations: simplify_gpu_name, parse_short_summary_line, get_missing_summary_result, validate_path, get_gpu_name, get_commit_hash, Args, get_arguments **Declarations:** `simplify_gpu_name` (L25), `parse_short_summary_line` (L35), `get_missing_summary_result` (L49), `validate_path` (L57), `get_gpu_name` (L64), `get_commit_hash` (L81), `Args` (L94), `get_arguments` (L103), `upload_collated_report` (L113). |
| [`utils/compare_test_runs.py`#L18](../../../../OSS/transformers/utils/compare_test_runs.py#L18) | Python implementation/support module; key declarations: normalize_test_line, parse_summary_file, compare_job_sets **Declarations:** `normalize_test_line` (L18), `parse_summary_file` (L34), `compare_job_sets` (L50). |
| [`utils/create_dependency_mapping.py`#L7](../../../../OSS/transformers/utils/create_dependency_mapping.py#L7) | Given the dependencies graph, construct a sorted list of list of modular files.

Examples:

    The returned list of lists might be:
    [
        ["../modular_mistral.py", "../modular_gemma.py"],  # level 0
        ["..; key declarations: topological_sort, is_model_import, extract_model_imports_from_file, find_priority_list **Declarations:** `topological_sort` (L7), `is_model_import` (L62), `extract_model_imports_from_file` (L77), `find_priority_list` (L91). |
| [`utils/create_dummy_models.py`#L244](../../../../OSS/transformers/utils/create_dummy_models.py#L244) | Return a tuple of processors for `config_class`.

We use `tuple` here to include (potentially) both slow & fast tokenizers.; key declarations: get_processor_types_from_config_class, get_architectures_from_config_class, get_config_class_from_processor_class, build_processor, _get_exact_config, _build_model_tester_and_get_config, get_tiny_config, convert_tokenizer **Declarations:** `get_processor_types_from_config_class` (L244), `get_architectures_from_config_class` (L298), `get_config_class_from_processor_class` (L348), `build_processor` (L381), `_get_exact_config` (L551), `_build_model_tester_and_get_config` (L592), `get_tiny_config` (L634), `convert_tokenizer` (L767), `convert_feature_extractor` (L779), `convert_processors` (L847), `get_checkpoint_dir` (L1081), `build_model` (L1087) … 12 more top-level declarations. |
| [`utils/custom_init_isort.py`#L67](../../../../OSS/transformers/utils/custom_init_isort.py#L67) | Utility that sorts the imports in the custom inits of Transformers. Transformers uses init files that delay the
import of an object to when it's actually needed. This is to avoid the main init importing all models, which; key declarations: get_indent, split_code_in_indented_blocks, ignore_underscore_and_lowercase, sort_objects, sort_objects_in_import, sort_imports, sort_imports_in_all_inits **Declarations:** `get_indent` (L67), `split_code_in_indented_blocks` (L73), `ignore_underscore_and_lowercase` (L140), `sort_objects` (L151), `sort_objects_in_import` (L185), `sort_imports` (L243), `sort_imports_in_all_inits` (L316). |
| [`utils/deprecate_models.py`#L28](../../../../OSS/transformers/utils/deprecate_models.py#L28) | Script which deprecates a list of given models

Example usage:
python utils/deprecate_models.py --models bert distilbert; key declarations: get_last_stable_minor_release, build_tip_message, insert_tip_to_model_doc, get_model_doc_path, extract_model_info, update_relative_imports, remove_copied_from_statements, move_model_files_to_deprecated **Declarations:** `get_last_stable_minor_release` (L28), `build_tip_message` (L44), `insert_tip_to_model_doc` (L58), `get_model_doc_path` (L79), `extract_model_info` (L92), `update_relative_imports` (L111), `remove_copied_from_statements` (L126), `move_model_files_to_deprecated` (L145), `delete_model_tests` (L161), `get_line_indent` (L168), `update_main_init_file` (L172), `remove_model_references_from_file` (L195) … 3 more top-level declarations. |
| [`utils/extract_metadata.py`#L29](../../../../OSS/transformers/utils/extract_metadata.py#L29) | Extract metadata from setup.py for CI testing.

Usage:
    python utils/extract_metadata.py extras          # List all extras (one per line)
    python utils/extract_metadata.py python-versions # Output JSON array of Pyt; key declarations: get_setup_module, extract_extras, extract_python_versions **Declarations:** `get_setup_module` (L29), `extract_extras` (L38), `extract_python_versions` (L45). |
| [`utils/extract_pr_number_from_circleci.py`#L1](../../../../OSS/transformers/utils/extract_pr_number_from_circleci.py#L1) | Used by `.github/workflows/trigger_circleci.yml` to get the pull request number in CircleCI job runs. |
| [`utils/extract_warnings.py`#L15](../../../../OSS/transformers/utils/extract_warnings.py#L15) | Extract warnings from a downloaded artifact (in .zip format); key declarations: extract_warnings_from_single_artifact, extract_warnings **Declarations:** `extract_warnings_from_single_artifact` (L15), `extract_warnings` (L67). |
| [`utils/fetch_hub_objects_for_ci.py`#L175](../../../../OSS/transformers/utils/fetch_hub_objects_for_ci.py#L175) | This script downloads files from the HuggingFace Hub to be used for CI tests.; key declarations: _check_basename_collisions, url_to_local_path, parse_hf_url, validate_downloaded_content, download_test_file **Declarations:** `_check_basename_collisions` (L175), `url_to_local_path` (L197), `parse_hf_url` (L206), `validate_downloaded_content` (L227), `download_test_file` (L245). |
| [`utils/format_ci_report.py`#L40](../../../../OSS/transformers/utils/format_ci_report.py#L40) | Format a new_failures_with_bad_commit.json artifact into GitHub markdown files
for use in PR CI comments (self-comment-ci.yml and self-comment-ci-amd.yml).

Failures are bucketed into three categories:
- new          : b; key declarations: bucket_failures, format_entries_by_model, format_report, main **Declarations:** `bucket_failures` (L40), `format_entries_by_model` (L65), `format_report` (L94), `main` (L181). |
| [`utils/format_extras_slack_message.py`#L29](../../../../OSS/transformers/utils/format_extras_slack_message.py#L29) | Format extras smoke test results for Slack notification.

This script reads failure reports from a JSON file and outputs environment
variables for GitHub Actions to use in Slack notifications.; key declarations: format_slack_message, main **Declarations:** `format_slack_message` (L29), `main` (L90). |
| [`utils/get_ci_error_statistics.py`#L22](../../../../OSS/transformers/utils/get_ci_error_statistics.py#L22) | Redirect handler that refuses to follow redirects, so the caller can read ``Location`` itself.; key declarations: _NoRedirect, _get_paginated_items, get_jobs, get_job_links, get_artifacts_links, download_artifact, get_errors_from_single_artifact, get_all_errors **Declarations:** `_NoRedirect` (L22), `_get_paginated_items` (L29), `get_jobs` (L51), `get_job_links` (L63), `get_artifacts_links` (L76), `download_artifact` (L100), `get_errors_from_single_artifact` (L127), `get_all_errors` (L174), `reduce_by_error` (L186), `get_model` (L201), `reduce_by_model` (L212), `make_github_table` (L234) … 1 more top-level declarations. |
| [`utils/get_github_job_time.py`#L10](../../../../OSS/transformers/utils/get_github_job_time.py#L10) | Extract time info from a single job in a GitHub Actions workflow run; key declarations: extract_time_from_single_job, get_job_time **Declarations:** `extract_time_from_single_job` (L10), `get_job_time` (L30). |
| [`utils/get_modified_files.py`#L1](../../../../OSS/transformers/utils/get_modified_files.py#L1) | Python implementation/support module |
| [`utils/get_pr_run_slow_jobs.py`#L13](../../../../OSS/transformers/utils/get_pr_run_slow_jobs.py#L13) | Yield the model_type of every sub-config under `config`, at any depth, each once.; key declarations: _iter_descendants, _reverse_backbone_map, get_composite_files, get_jobs_to_run, parse_message, get_jobs, check_name **Declarations:** `_iter_descendants` (L13), `_reverse_backbone_map` (L26), `get_composite_files` (L44), `get_jobs_to_run` (L49), `parse_message` (L90), `get_jobs` (L117), `check_name` (L122). |
| [`utils/get_previous_daily_ci.py`#L20](../../../../OSS/transformers/utils/get_previous_daily_ci.py#L20) | Get the most recent workflow runs of the scheduled (daily) CI on the main branch.

Queries event=schedule; falls back to event=workflow_run when no results are found
(AMD CI is triggered via workflow_run, not schedule). ; key declarations: get_daily_ci_runs, get_last_daily_ci_run, get_last_daily_ci_workflow_run_id, get_last_daily_ci_run_commit, get_last_daily_ci_artifacts, get_last_daily_ci_reports **Declarations:** `get_daily_ci_runs` (L20), `get_last_daily_ci_run` (L115), `get_last_daily_ci_workflow_run_id` (L152), `get_last_daily_ci_run_commit` (L175), `get_last_daily_ci_artifacts` (L187), `get_last_daily_ci_reports` (L219). |
| [`utils/get_test_info.py`#L31](../../../../OSS/transformers/utils/get_test_info.py#L31) | Return the module path of a model test file.; key declarations: get_module_path, get_test_module, get_tester_classes, get_test_classes, get_model_classes, get_model_tester_from_test_class, get_test_classes_for_model, get_tester_classes_for_model **Declarations:** `get_module_path` (L31), `get_test_module` (L53), `get_tester_classes` (L69), `get_test_classes` (L81), `get_model_classes` (L109), `get_model_tester_from_test_class` (L125), `get_test_classes_for_model` (L140), `get_tester_classes_for_model` (L160), `get_test_to_tester_mapping` (L174), `get_model_to_test_mapping` (L184), `get_model_to_tester_mapping` (L193), `to_json` (L202). |
| [`utils/get_test_reports.py`#L41](../../../../OSS/transformers/utils/get_test_reports.py#L41) | This util provides a way to manually run the tests of the transformers repo as they would be run by the CI.
It was mainly used for models tests, so if you find features missing for another suite, do not hesitate to open ; key declarations: is_valid_test_dir, run_pytest, handle_suite **Declarations:** `is_valid_test_dir` (L41), `run_pytest` (L46), `handle_suite` (L80). |
| [`utils/github_utils.py`#L51](../../../../OSS/transformers/utils/github_utils.py#L51) | Shared helper for talking to the GitHub REST API from CI utilities.

Every GitHub API call in ``utils/`` should go through :func:`github_request` (or the
:func:`get_github_json` GET shortcut) so that rate limiting, trans; key declarations: build_github_headers, _log_rate_limit_headers, _log_token_status, _rate_limit_wait, _request, github_request, get_github_json **Declarations:** `build_github_headers` (L51), `_log_rate_limit_headers` (L63), `_log_token_status` (L95), `_rate_limit_wait` (L167), `_request` (L211), `github_request` (L232), `get_github_json` (L308). |
| [`utils/important_files.py`#L1](../../../../OSS/transformers/utils/important_files.py#L1) | Python implementation/support module |
| [`utils/important_models.txt`#L1](../../../../OSS/transformers/utils/important_models.txt#L1) | Configuration/data input consumed by an adjacent runtime, model test, documentation build, dependency resolver, or CI job; locate that reader and defaults. |
| [`utils/models_to_deprecate.py`#L134](../../../../OSS/transformers/utils/models_to_deprecate.py#L134) | Script to find a candidate list of models to deprecate based on the number of downloads and the date of the last
commit.; key declarations: HubModelLister, _extract_commit_hash, get_list_of_repo_model_paths, get_list_of_models_to_deprecate **Declarations:** `HubModelLister` (L134), `_extract_commit_hash` (L151), `get_list_of_repo_model_paths` (L158), `get_list_of_models_to_deprecate` (L175). |
| [`utils/modular_integrations.py`#L13](../../../../OSS/transformers/utils/modular_integrations.py#L13) | Modular model source; the repository converter derives one or more standalone modeling/configuration files from this source. Edit and reason from this file, then inspect every generated output the converter updates. **Declarations:** `convert_relative_import_to_absolute` (L13), `convert_to_relative_import` (L87), `AbsoluteImportTransformer` (L165), `RelativeImportTransformer` (L177). |
| [`utils/modular_model_converter.py`#L56](../../../../OSS/transformers/utils/modular_model_converter.py#L56) | Modular model source; the repository converter derives one or more standalone modeling/configuration files from this source. Edit and reason from this file, then inspect every generated output the converter updates. **Declarations:** `get_module_source_and_tree_from_name` (L56), `get_module_source_from_name` (L75), `preserve_case_replace` (L97), `get_cased_name` (L125), `get_lowercase_name` (L136), `ReplaceNameTransformer` (L145), `get_full_attribute_name` (L217), `get_assign_target` (L238), `ReplaceParentClassCallTransformer` (L248), `ReplaceSuperCallTransformer` (L287), `find_all_dependencies` (L430), `ClassDependencyMapper` (L524) … 12 more top-level declarations. |
| [`utils/modular_model_detector.py`#L149](../../../../OSS/transformers/utils/modular_model_detector.py#L149) | Modular model source; the repository converter derives one or more standalone modeling/configuration files from this source. Edit and reason from this file, then inspect every generated output the converter updates. **Declarations:** `_normalize` (L149), `_strip_source_for_tokens` (L162), `_tokenize` (L177), `_leading_symbol_prefix` (L190), `_sanitize_for_embedding` (L204), `CodeSimilarityAnalyzer` (L235), `build_date_data` (L586), `_format_table` (L618), `_parse_release_date` (L650), `_load_definition_line_map` (L659), `_resolve_definition_location` (L681), `_colorize_heading` (L689) … 1 more top-level declarations. |
| [`utils/not_doctested.txt`#L1](../../../../OSS/transformers/utils/not_doctested.txt#L1) | Configuration/data input consumed by an adjacent runtime, model test, documentation build, dependency resolver, or CI job; locate that reader and defaults. |
| [`utils/notification_service.py`#L72](../../../../OSS/transformers/utils/notification_service.py#L72) | Python implementation/support module; key declarations: handle_test_results, handle_stacktraces, dicts_to_sum, Message, retrieve_artifact, retrieve_available_artifacts, prepare_reports, pop_default **Declarations:** `handle_test_results` (L72), `handle_stacktraces` (L103), `dicts_to_sum` (L124), `Message` (L136), `retrieve_artifact` (L931), `retrieve_available_artifacts` (L949), `prepare_reports` (L1001), `pop_default` (L1024). |
| [`utils/notification_service_doc_tests.py`#L27](../../../../OSS/transformers/utils/notification_service_doc_tests.py#L27) | Python implementation/support module; key declarations: handle_test_results, extract_first_line_failure, Message, retrieve_artifact, retrieve_available_artifacts **Declarations:** `handle_test_results` (L27), `extract_first_line_failure` (L46), `Message` (L61), `retrieve_artifact` (L276), `retrieve_available_artifacts` (L291). |
| [`utils/patch_helper.py`#L47](../../../../OSS/transformers/utils/patch_helper.py#L47) | This should help you prepare a patch, automatically extracting the commits to cherry-pick
in chronological order to avoid merge conflicts. An equivalent way to do this is to use
`git log --pretty=oneline HEAD...v4.41.0` ; key declarations: get_release_branch_name, checkout_branch, get_prs_by_label, get_commit_timestamp, cherry_pick_commit, commit_in_history, main **Declarations:** `get_release_branch_name` (L47), `checkout_branch` (L62), `get_prs_by_label` (L72), `get_commit_timestamp` (L97), `cherry_pick_commit` (L106), `commit_in_history` (L115), `main` (L126). |
| [`utils/post_mic_gate_comment.py`#L60](../../../../OSS/transformers/utils/post_mic_gate_comment.py#L60) | Post the model integration contracts gate on the PR, as one comment kept up to date.

Runs in the workflow_run privileged job (pull-requests: write), after `PR CI`. Reads
`contracts-gate.json` from the `contracts` artifa; key declarations: clean_name, clean_error, blocked_cases, model_names, clean_sha, run_url, render, record_replies **Declarations:** `clean_name` (L60), `clean_error` (L65), `blocked_cases` (L72), `model_names` (L85), `clean_sha` (L108), `run_url` (L113), `render` (L121), `record_replies` (L180), `render_resolved` (L203), `find_pr` (L220), `find_job_url` (L229), `list_comments` (L237) … 3 more top-level declarations. |
| [`utils/post_mlinter_review.py`#L46](../../../../OSS/transformers/utils/post_mlinter_review.py#L46) | Post mlinter findings as an inline PR review.

Runs in the workflow_run privileged job (pull-requests: write). Reads
mlinter-findings.json and mlinter-pr-number.txt produced by the
check_code_quality job. Never checks ou; key declarations: _findings_hash, _read_pr_state, _delete_old_review_comments, _update_pr_description, _paginate, _commentable_lines, _comment_body, _review_body **Declarations:** `_findings_hash` (L46), `_read_pr_state` (L54), `_delete_old_review_comments` (L70), `_update_pr_description` (L85), `_paginate` (L111), `_commentable_lines` (L126), `_comment_body` (L145), `_review_body` (L161), `main` (L189). |
| [`utils/pr_slow_ci_models.py`#L42](../../../../OSS/transformers/utils/pr_slow_ci_models.py#L42) | This script is used to get the models for which to run slow CI.

A new model added in a pull request will be included, as well as models specified in a GitHub pull request's comment
with a prefix `run-slow`, `run_slow` o; key declarations: get_new_python_files_between_commits, get_new_python_files, get_new_model, parse_message, get_models, check_model_names **Declarations:** `get_new_python_files_between_commits` (L42), `get_new_python_files` (L67), `get_new_model` (L99), `parse_message` (L113), `get_models` (L140), `check_model_names` (L145). |
| [`utils/print_env.py`#L1](../../../../OSS/transformers/utils/print_env.py#L1) | Python implementation/support module |
| [`utils/process_bad_commit_report.py`#L1](../../../../OSS/transformers/utils/process_bad_commit_report.py#L1) | An internal script to process `new_failures_with_bad_commit.json` produced by `utils/check_bad_commit.py`.

This is used by `.github/workflows/check_failed_model_tests.yml` to produce a slack report of the following form |
| [`utils/process_circleci_workflow_test_reports.py`#L1](../../../../OSS/transformers/utils/process_circleci_workflow_test_reports.py#L1) | Python implementation/support module |
| [`utils/process_test_artifacts.py`#L29](../../../../OSS/transformers/utils/process_test_artifacts.py#L29) | This helper computes the "ideal" number of nodes to use in circle CI.
For each job, we compute this parameter and pass it to the `generated_config.yaml`.; key declarations: count_lines, compute_parallel_nodes, process_artifacts **Declarations:** `count_lines` (L29), `compute_parallel_nodes` (L38), `process_artifacts` (L46). |
| [`utils/release.py`#L80](../../../../OSS/transformers/utils/release.py#L80) | Utility that prepares the repository for releases (or patches) by updating all versions in the relevant places. It
also performs some post-release cleanup, by updating the links in the main README to respective model doc; key declarations: update_version_in_file, update_version_in_examples, global_version_update, remove_conversion_scripts, remove_internal_utils, get_version, pre_release_work, post_release_work **Declarations:** `update_version_in_file` (L80), `update_version_in_examples` (L98), `global_version_update` (L121), `remove_conversion_scripts` (L135), `remove_internal_utils` (L146), `get_version` (L153), `pre_release_work` (L163), `post_release_work` (L198). |
| [`utils/rules.toml`#L1](../../../../OSS/transformers/utils/rules.toml#L1) | Configuration/data input consumed by an adjacent runtime, model test, documentation build, dependency resolver, or CI job; locate that reader and defaults. |
| [`utils/scan_skipped_tests.py`#L32](../../../../OSS/transformers/utils/scan_skipped_tests.py#L32) | Extract all common test function names (e.g., 'test_forward').; key declarations: get_common_tests, get_models_and_test_files, _extract_reason_from_decorators, extract_test_info, build_model_overrides, save_json, summarize_single_test, summarize_all_tests **Declarations:** `get_common_tests` (L32), `get_models_and_test_files` (L44), `_extract_reason_from_decorators` (L52), `extract_test_info` (L63), `build_model_overrides` (L78), `save_json` (L88), `summarize_single_test` (L93), `summarize_all_tests` (L127), `main` (L161). |
| [`utils/set_cuda_devices_for_ci.py`#L1](../../../../OSS/transformers/utils/set_cuda_devices_for_ci.py#L1) | A simple script to set flexibly CUDA_VISIBLE_DEVICES in GitHub Actions CI workflow files. |
| [`utils/slow_documentation_tests.txt`#L1](../../../../OSS/transformers/utils/slow_documentation_tests.txt#L1) | Configuration/data input consumed by an adjacent runtime, model test, documentation build, dependency resolver, or CI job; locate that reader and defaults. |
| [`utils/sort_auto_mappings.py`#L55](../../../../OSS/transformers/utils/sort_auto_mappings.py#L55) | Utility that sorts the names in the auto mappings defines in the auto modules in alphabetical order.

Use from the root of the repo with:

```bash
python utils/sort_auto_mappings.py
```

to auto-fix all the auto mappings; key declarations: sort_auto_mapping, sort_all_auto_mappings **Declarations:** `sort_auto_mapping` (L55), `sort_all_auto_mappings` (L107). |
| [`utils/split_doctest_jobs.py`#L1](../../../../OSS/transformers/utils/split_doctest_jobs.py#L1) | This script is used to get the files against which we will run doc testing.
This uses `tests_fetcher.get_all_doctest_files` then groups the test files by their directory paths.

The files in `docs/source/en/model_doc` or |
| [`utils/split_model_tests.py`#L1](../../../../OSS/transformers/utils/split_model_tests.py#L1) | This script is used to get the list of folders under `tests/models` and split the list into `NUM_SLICES` splits.
The main use case is a GitHub Actions workflow file calling this script to get the (nested) list of folders |
| [`utils/tests_fetcher.py`#L90](../../../../OSS/transformers/utils/tests_fetcher.py#L90) | Test/support module; read fixtures, assertions, test mixins and the behavior they protect. **Declarations:** `checkout_commit` (L90), `clean_code` (L108), `keep_doc_examples_only` (L140), `get_all_tests` (L167), `diff_is_docstring_only` (L196), `diff_contains_doc_examples` (L222), `get_impacted_files_from_tiny_model_summary` (L248), `get_diff` (L327), `get_modified_python_files` (L365), `get_diff_for_doctesting` (L395), `get_all_doctest_files` (L436), `get_new_doctest_files` (L467) … 12 more top-level declarations. |
| [`utils/update_metadata.py`#L137](../../../../OSS/transformers/utils/update_metadata.py#L137) | Utility that updates the metadata of the Transformers library in the repository `huggingface/transformers-metadata`.

Usage for an update (as used by the GitHub action `update_metadata`):

```bash
python utils/update_met; key declarations: camel_case_split, get_frameworks_table, update_pipeline_and_auto_class_table, update_metadata, check_pipeline_tags, check_multimodal_auto_class_assignment **Declarations:** `camel_case_split` (L137), `get_frameworks_table` (L159), `update_pipeline_and_auto_class_table` (L215), `update_metadata` (L248), `check_pipeline_tags` (L331), `check_multimodal_auto_class_assignment` (L355). |
| [`utils/update_tiny_models.py`#L39](../../../../OSS/transformers/utils/update_tiny_models.py#L39) | A script running `create_dummy_models.py` with a pre-defined set of arguments.

This file is intended to be used in a CI workflow file without the need of specifying arguments. It creates and uploads
tiny models for all ; key declarations: get_all_model_names, get_tiny_model_names_from_repo, get_tiny_model_summary_from_hub **Declarations:** `get_all_model_names` (L39), `get_tiny_model_names_from_repo` (L59), `get_tiny_model_summary_from_hub` (L69). |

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

**Coverage note:** these 80 paths are assigned to this component at `e5bbd1d6fe33295fa200d34dabfbc20579d249cf`. The ledger confirms repository-path coverage, not that every line of every file has been manually read; generated copies, model fixtures, media, vendored files and translations require the provenance/consumer method described above.
