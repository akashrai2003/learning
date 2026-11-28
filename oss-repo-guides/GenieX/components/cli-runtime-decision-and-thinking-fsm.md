# Cli Runtime Decision And Thinking Fsm

**Repository:** GenieX · **Pinned revision:** [`cbc93b313d6524b056d67975b8cc9f1f9977727b`](https://github.com/qualcomm/GenieX/tree/cbc93b313d6524b056d67975b8cc9f1f9977727b) · **Tracked files in this component:** 6

## Responsibility and boundaries

Cli Runtime Decision And Thinking Fsm groups a set of related repository files. Read the assigned paths as one subsystem: identify shared inputs, state ownership, outputs, and the neighboring component that consumes each result.

This page owns the files listed below and follows their contracts with adjacent components. Keep three questions in view: who creates the inputs, which state this component owns, and which output/error contract crosses its boundary. The repo-wide traversal and architecture are in the [GenieX README](../README.md); this component page explains its assigned files individually.

## Traversal

1. Start at [`cli/internal/decision/BUILD.bazel:L1-L16`](../../../../OSS/GenieX/cli/internal/decision/BUILD.bazel#L1-L16) and identify public types, entry functions, and initialization assumptions.
2. Follow declarations and headings from the file map to their callers and consumers. Separate API shape from implementation details.
3. Pair source files with the closest test and build target; pair docs/config/assets with the page, package, or CI job that consumes them.
4. Record error behavior, resource ownership, platform assumptions, and which neighboring component takes over next.

## File-by-file guide

The notes below are extracted from tracked source declarations and document headings at this commit. Read the complete file and trace its callers; this index is a starting point, not a substitute for understanding the implementation.

| Tracked file | Declarations, headings, or role |
|---|---|
| [`cli/internal/decision/BUILD.bazel:L1-L16`](../../../../OSS/GenieX/cli/internal/decision/BUILD.bazel#L1-L16) | Build/config artifact; begins: load("@io_bazel_rules_go//go:def.bzl", "go_library"); load("//scripts:cgo_test.bzl", "go_cgo_test") |
| [`cli/internal/decision/decision.go:L16-L36`](../../../../OSS/GenieX/cli/internal/decision/decision.go#L16-L36) | Declarations: type Choice struct { (L18); type Level struct { (L23); type Question struct { (L37); func candidateCount(question Question) (int, error) { (L45); func Questions(questions []Question) ([]geniex_sdk.DecideQuestion, error) { (L77); type Probability struct { (L120); … 6 more |
| [`cli/internal/decision/decision_test.go:L9-L29`](../../../../OSS/GenieX/cli/internal/decision/decision_test.go#L9-L29) | Declarations: func TestQuestionsPreserveSystemoneVariables(t *testing.T) { (L11); func TestAnswerComputesPredicateAndChoiceOutputs(t *testing.T) { (L37); func TestAnswerComputesScoreOutput(t *testing.T) { (L53); func TestAnswerProbabilities(t *testing.T) { (L65); func TestAnswerRejectsWrongAndNonFiniteValues(t *testing.T) { (L83); func TestRejectsInvalidQuestions(t *testing.T) { (L101) |
| [`cli/internal/thinkfsm/BUILD.bazel:L1-L14`](../../../../OSS/GenieX/cli/internal/thinkfsm/BUILD.bazel#L1-L14) | Build/config artifact; begins: load("@io_bazel_rules_go//go:def.bzl", "go_library", "go_test") |
| [`cli/internal/thinkfsm/thinkfsm.go:L65-L85`](../../../../OSS/GenieX/cli/internal/thinkfsm/thinkfsm.go#L65-L85) | Declarations: type Event struct { (L67); type transition struct { (L72); type key struct { (L77); type Splitter struct { (L266); func New() *Splitter { (L270); func (s *Splitter) Feed(token string) Event { (L274); … 1 more |
| [`cli/internal/thinkfsm/thinkfsm_test.go:L10-L30`](../../../../OSS/GenieX/cli/internal/thinkfsm/thinkfsm_test.go#L10-L30) | Declarations: type parseCase struct { (L12); func checkTokens(t *testing.T, s *Splitter, tokens []string, kinds []EventKind) { (L18); func checkCases(t *testing.T, cases []parseCase) { (L47); func TestBasicFunctions(t *testing.T) { (L57); func TestOrdinaryModelParsing(t *testing.T) { (L122); func TestMinistral3Parsing(t *testing.T) { (L162); … 8 more |

## Study questions

- What is the component's stable input and output? Which values are borrowed, copied, allocated, or persisted?
- Which file owns the main decision, and which files only translate or execute it?
- What happens for invalid input, missing runtime/dependency, cancellation, and partial failure?
- Which tests or docs define the behavior that a contribution must preserve?

**Read ledger:** every row is assigned from `git ls-files` at `cbc93b313d6524b056d67975b8cc9f1f9977727b`. Check a path off only after reading the whole file and explaining its role; generated, binary, vendored, and fixture files require provenance-aware review.
