# Cli Command Tree And Inference

**Repository:** GenieX · **Pinned revision:** [`cbc93b313d6524b056d67975b8cc9f1f9977727b`](https://github.com/qualcomm/GenieX/tree/cbc93b313d6524b056d67975b8cc9f1f9977727b) · **Tracked files in this component:** 16

## Responsibility and boundaries

Cli Command Tree And Inference groups a set of related repository files. Read the assigned paths as one subsystem: identify shared inputs, state ownership, outputs, and the neighboring component that consumes each result.

This page owns the files listed below and follows their contracts with adjacent components. Keep three questions in view: who creates the inputs, which state this component owns, and which output/error contract crosses its boundary. The repo-wide traversal and architecture are in the [GenieX README](../README.md); this component page explains its assigned files individually.

## Traversal

1. Start at [`cli/cmd/geniex/BUILD.bazel:L1-L19`](../../../../OSS/GenieX/cli/cmd/geniex/BUILD.bazel#L1-L19) and identify public types, entry functions, and initialization assumptions.
2. Follow declarations and headings from the file map to their callers and consumers. Separate API shape from implementation details.
3. Pair source files with the closest test and build target; pair docs/config/assets with the page, package, or CI job that consumes them.
4. Record error behavior, resource ownership, platform assumptions, and which neighboring component takes over next.

## File-by-file guide

The notes below are extracted from tracked source declarations and document headings at this commit. Read the complete file and trace its callers; this index is a starting point, not a substitute for understanding the implementation.

| Tracked file | Declarations, headings, or role |
|---|---|
| [`cli/cmd/geniex/BUILD.bazel:L1-L19`](../../../../OSS/GenieX/cli/cmd/geniex/BUILD.bazel#L1-L19) | Build/config artifact; begins: load("@io_bazel_rules_go//go:def.bzl", "go_binary", "go_library"); load("//scripts:cgo_test.bzl", "go_cgo_test |
| [`cli/cmd/geniex/config.go:L25-L45`](../../../../OSS/GenieX/cli/cmd/geniex/config.go#L25-L45) | Declarations: func configCmd() *cobra.Command { (L27); func validConfigKeyArg(cmd *cobra.Command, args []string) error { (L47); func configGetCmd() *cobra.Command { (L54); func configSetCmd() *cobra.Command { (L85); func ensureChipset() (string, error) { (L122); func pickChipset() (string, error) { (L134); … 1 more |
| [`cli/cmd/geniex/decide.go:L35-L55`](../../../../OSS/GenieX/cli/cmd/geniex/decide.go#L35-L55) | Declarations: func decisionFlagSet() *pflag.FlagSet { (L37); func decisionVLMFlagSet() *pflag.FlagSet { (L49); func decide() *cobra.Command { (L58); func decisionMediaPaths(flag string, raw []string) ([]string, error) { (L172); func validateDecision(kind decision.Kind, input, instructions string, rawChoices, rawLev (L198); func parseDecisionChoices(raw []string) ([]decision.Choice, error) { (L246); … 5 more |
| [`cli/cmd/geniex/decide_test.go:L16-L36`](../../../../OSS/GenieX/cli/cmd/geniex/decide_test.go#L16-L36) | Declarations: type fakeDecisionModel struct { (L18); func (f *fakeDecisionModel) Decide(input geniex_sdk.DecideInput) (geniex_sdk.DecideOutpu (L25); func TestDecideVisionComputeFlag(t *testing.T) { (L30); func TestDecideHelpFlagGroups(t *testing.T) { (L45); func TestParseDecisionChoicesWithDescription(t *testing.T) { (L71); func TestWriteDecisionResult(t *testing.T) { (L79); … 10 more |
| [`cli/cmd/geniex/help.go:L22-L42`](../../../../OSS/GenieX/cli/cmd/geniex/help.go#L22-L42) | Declarations: func colorPlaceholders(s string) string { (L24); func colorFlagUsages(usages string) string { (L38); func colorUseLine(c *cobra.Command) string { (L59); func colorNameAndAliases(c *cobra.Command) string { (L67); func flagGroupedUsage(c *cobra.Command) error { (L76); func groupedFlagUsage(c *cobra.Command, groups []*pflag.FlagSet) error { (L80); … 1 more |
| [`cli/cmd/geniex/infer.go:L129-L149`](../../../../OSS/GenieX/cli/cmd/geniex/infer.go#L129-L149) | Declarations: func infer() *cobra.Command { (L131); func ensureModelAvailable(ctx context.Context, name, quant string) (*geniex_sdk.ModelPat (L211); func pickCachedPrecision(name string) (string, error) { (L237); func resolveDraftModel(ctx context.Context, draft string) (string, error) { (L258); func getPromptOrInput() (string, error) { (L270); func loadStopSequences() ([]string, error) { (L299); … 5 more |
| [`cli/cmd/geniex/infer_test.go:L10-L30`](../../../../OSS/GenieX/cli/cmd/geniex/infer_test.go#L10-L30) | Declarations: func TestModelLoadedLine(t *testing.T) { (L12) |
| [`cli/cmd/geniex/main.go:L28-L48`](../../../../OSS/GenieX/cli/cmd/geniex/main.go#L28-L48) | Declarations: func RootCmd() *cobra.Command { (L30); func checkAudioDependency() { (L129); func main() { (L147) |
| [`cli/cmd/geniex/model.go:L37-L57`](../../../../OSS/GenieX/cli/cmd/geniex/model.go#L37-L57) | Declarations: func resolveHub() (geniex_sdk.HubSource, error) { (L39); func pull() *cobra.Command { (L65); func remove() *cobra.Command { (L92); func clean() *cobra.Command { (L143); func list() *cobra.Command { (L179); type listedModel struct { (L220); … 13 more |
| [`cli/cmd/geniex/model_test.go:L33-L53`](../../../../OSS/GenieX/cli/cmd/geniex/model_test.go#L33-L53) | Declarations: func TestDownloadedPrecisionsKeepsSDKOrder(t *testing.T) { (L35); func TestPrintListTable(t *testing.T) { (L42); func TestPrintListTableVerbose(t *testing.T) { (L58); func TestPrintListJSON(t *testing.T) { (L70); func TestPrintListCSV(t *testing.T) { (L99); func TestSkipDownloaded(t *testing.T) { (L125) |
| [`cli/cmd/geniex/run.go:L27-L47`](../../../../OSS/GenieX/cli/cmd/geniex/run.go#L27-L47) | Declarations: func tagServerError(err error) error { (L29); func tagStreamError(err error) error { (L40); func run() *cobra.Command { (L57); func grammarForRun(path, inline string) (string, error) { (L99); func runCompletions(ctx context.Context, name string, modelType geniex_sdk.ModelType) er (L110) |
| [`cli/cmd/geniex/run_test.go:L10-L30`](../../../../OSS/GenieX/cli/cmd/geniex/run_test.go#L10-L30) | Declarations: func TestGrammarForRun(t *testing.T) { (L12) |
| [`cli/cmd/geniex/serve.go:L22-L42`](../../../../OSS/GenieX/cli/cmd/geniex/serve.go#L22-L42) | Declarations: func serve() *cobra.Command { (L24) |
| [`cli/cmd/geniex/serve_test.go:L14-L34`](../../../../OSS/GenieX/cli/cmd/geniex/serve_test.go#L14-L34) | Declarations: func resetServeTestViper(t *testing.T) { (L16); func TestServeFlagGroups(t *testing.T) { (L32); func TestServeModelDefault(t *testing.T) { (L65); func TestServeThinkDefault(t *testing.T) { (L87); func TestServeSpeculativeDecodingFlags(t *testing.T) { (L109); func TestServeSpeculativeDecodingEnvironmentBindings(t *testing.T) { (L171) |
| [`cli/cmd/geniex/update.go:L49-L69`](../../../../OSS/GenieX/cli/cmd/geniex/update.go#L49-L69) | Declarations: func update() *cobra.Command { (L51); func runUpdate(silent bool) error { (L66); type index struct { (L162); type manifest struct { (L167); type asset struct { (L172); func (m manifest) find(kind, platform, arch string) (asset, error) { (L183); … 14 more |
| [`cli/cmd/geniex/version.go:L31-L51`](../../../../OSS/GenieX/cli/cmd/geniex/version.go#L31-L51) | Declarations: type pluginVersionCache struct { (L33); func pluginVersionCachePath() string { (L40); func loadPluginVersionCache(path, bridgeVersion string) (versions map[string]string, ok  (L47); func savePluginVersionCache(path, bridgeVersion string, versions map[string]string) { (L70); func resolvePluginVersions() map[string]string { (L84); func runVersion() { (L105); … 1 more |

## Command to model call

The CLI's root command establishes process policy before a leaf command runs. [`RootCmd`](../../../../OSS/GenieX/cli/cmd/geniex/main.go#L30-L128) registers Cobra subcommands, performs model-manager initialization only for commands that need it, and configures shared logging/configuration. This is a useful first place to check when a command unexpectedly touches the cache or fails before its own `RunE` callback.

[`infer`](../../../../OSS/GenieX/cli/cmd/geniex/infer.go#L131-L236) resolves the requested model and precision, checks cached files, and pulls missing files through the Go SDK wrapper. It then selects runtime/device/power settings and chooses LLM or VLM behavior. The command layer owns terminal prompts and defaults; the SDK owns native model lifetime and backend dispatch. Keep those responsibilities separate when adding flags.

The LLM path in [`inferLLM`](../../../../OSS/GenieX/cli/cmd/geniex/infer.go#L399-L620) owns the interactive request loop: model load banner, prompt or stdin acquisition, generation configuration, token callback, stop handling, and final profile output. The generation callback is synchronous at the C ABI boundary, so inspect terminal writes and cancellation together. A server request uses a different lifecycle; compare it with the `cli/server/handler` and `cli/server/service` component guides rather than assuming interactive terminal behavior carries over to HTTP streaming.

## Model manager and SDK handoff

The CLI wrapper in [`bindings/go/model_manager.go`](../../../../OSS/GenieX/bindings/go/model_manager.go#L1-L180) exposes cache and pull operations to command code. Model pull resolves a hub and target, receives file progress, and returns manifest-backed paths. The shared Rust flow is explained in [Model Manager Routing Cache And Transport](model-manager-routing-cache-and-transport.md). For inference, [`bindings/go/llm.go`](../../../../OSS/GenieX/bindings/go/llm.go#L1-L145) converts Go inputs/callbacks to the C ABI, calls create/generate, copies outputs, and frees native allocations. Follow this wrapper before interpreting a CLI flag as a native SDK option.

Use the existing focused Go tests to separate command policy from model semantics: `cli/cmd/geniex/infer_test.go` covers rendered model-load information; `cli/cmd/geniex/model_test.go` covers cache-list output and hub filtering; `bindings/go/model_manager_test.go` exercises the wrapper's cache contract. The API server and interactive CLI share SDK operations but intentionally have distinct request, cancellation, and output ownership paths.

## Contribution trace

For a new inference option, trace it in this order: Cobra flag/default and environment binding → command config → Go SDK call → C struct field → plugin consumer → output/profile display. At each step record whether the option is omitted, defaulted, or explicitly set. Then locate a unit test at the layer where the behavior belongs and make sure the same flag name does not accidentally acquire different defaults in `infer` and `serve`.

## Study questions

- What is the component's stable input and output? Which values are borrowed, copied, allocated, or persisted?
- Which file owns the main decision, and which files only translate or execute it?
- What happens for invalid input, missing runtime/dependency, cancellation, and partial failure?
- Which tests or docs define the behavior that a contribution must preserve?

**Read ledger:** every row is assigned from `git ls-files` at `cbc93b313d6524b056d67975b8cc9f1f9977727b`. Check a path off only after reading the whole file and explaining its role; generated, binary, vendored, and fixture files require provenance-aware review.
