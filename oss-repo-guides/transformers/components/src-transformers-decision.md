# Src / Transformers / Decision

**Repository:** Transformers · **Pinned revision:** [`e5bbd1d6fe33295fa200d34dabfbc20579d249cf`](https://github.com/huggingface/transformers/tree/e5bbd1d6fe33295fa200d34dabfbc20579d249cf) · **Tracked files in this component:** 4

## Component responsibility

This package/module participates in the Transformers runtime. Read the file map from entry point to helper, record input/output types, optional dependencies and state ownership, then find its closest tests and public callers.

This page is both a component walkthrough and a file ledger. It lists every tracked file assigned to this unit exactly once. A symbol/doc heading cue is a navigation aid; read the full implementation and its callers before treating it as understood.

## File-by-file map

| Tracked file | What the file owns / where to start |
|---|---|
| [`src/transformers/decision/__init__.py`#L1](../../../../OSS/transformers/src/transformers/decision/__init__.py#L1) | Python implementation/support module |
| [`src/transformers/decision/configuration_utils.py`#L30](../../../../OSS/transformers/src/transformers/decision/configuration_utils.py#L30) | Settings of decision models, saved as `decision.json` and `decision_template.jinja`.; key declarations: DecisionConfig **Declarations:** `DecisionConfig` (L30). |
| [`src/transformers/decision/modeling_utils.py`#L29](../../../../OSS/transformers/src/transformers/decision/modeling_utils.py#L29) | `decide`, the `generate` of decision models: like the `GenerationMixin` of the models that generate.; key declarations: process_scores, _hub_kwargs, DecisionMixin **Declarations:** `process_scores` (L29), `_hub_kwargs` (L35), `DecisionMixin` (L39). |
| [`src/transformers/decision/template_utils.py`#L84](../../../../OSS/transformers/src/transformers/decision/template_utils.py#L84) | TLDR: decision models answer a question in a single forward pass, by reading the answer at a known position of the
prompt. A request is `{"state": ..., "questions": {name: question}}`, rendered with a chat template into ; key declarations: NoulQuestion, ChoiceQuestion, ScoreQuestion, Question, label_token_ids, parse_questions, _split_at_placeholders, _insert_images **Declarations:** `NoulQuestion` (L84), `ChoiceQuestion` (L94), `ScoreQuestion` (L104), `Question` (L139), `label_token_ids` (L207), `parse_questions` (L220), `_split_at_placeholders` (L238), `_insert_images` (L258), `read_marks` (L290), `prepare_inputs` (L307). |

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

**Coverage note:** these 4 paths are assigned to this component at `e5bbd1d6fe33295fa200d34dabfbc20579d249cf`. The ledger confirms repository-path coverage, not that every line of every file has been manually read; generated copies, model fixtures, media, vendored files and translations require the provenance/consumer method described above.
