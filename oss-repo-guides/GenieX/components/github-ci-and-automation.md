# Github Ci And Automation

**Repository:** GenieX · **Pinned revision:** [`cbc93b313d6524b056d67975b8cc9f1f9977727b`](https://github.com/qualcomm/GenieX/tree/cbc93b313d6524b056d67975b8cc9f1f9977727b) · **Tracked files in this component:** 34

## Responsibility and boundaries

Github Ci And Automation groups a set of related repository files. Read the assigned paths as one subsystem: identify shared inputs, state ownership, outputs, and the neighboring component that consumes each result.

This page owns the files listed below and follows their contracts with adjacent components. Keep three questions in view: who creates the inputs, which state this component owns, and which output/error contract crosses its boundary. The repo-wide traversal and architecture are in the [GenieX README](../README.md); this component page explains its assigned files individually.

## Traversal

1. Start at [`.github/ISSUE_TEMPLATE/bug_report.md:L1-L19`](../../../../OSS/GenieX/.github/ISSUE_TEMPLATE/bug_report.md#L1-L19) and identify public types, entry functions, and initialization assumptions.
2. Follow declarations and headings from the file map to their callers and consumers. Separate API shape from implementation details.
3. Pair source files with the closest test and build target; pair docs/config/assets with the page, package, or CI job that consumes them.
4. Record error behavior, resource ownership, platform assumptions, and which neighboring component takes over next.

## File-by-file guide

The notes below are extracted from tracked source declarations and document headings at this commit. Read the complete file and trace its callers; this index is a starting point, not a substitute for understanding the implementation.

| Tracked file | Declarations, headings, or role |
|---|---|
| [`.github/ISSUE_TEMPLATE/bug_report.md:L1-L19`](../../../../OSS/GenieX/.github/ISSUE_TEMPLATE/bug_report.md#L1-L19) | Sections: read front matter, examples, and links |
| [`.github/ISSUE_TEMPLATE/feature_request.md:L1-L19`](../../../../OSS/GenieX/.github/ISSUE_TEMPLATE/feature_request.md#L1-L19) | Sections: read front matter, examples, and links |
| [`.github/PULL_REQUEST_TEMPLATE/pr_template.md:L1-L19`](../../../../OSS/GenieX/.github/PULL_REQUEST_TEMPLATE/pr_template.md#L1-L19) | Sections: L1 Pull Request |
| [`.github/actions/changed-files/action.yml:L1-L19`](../../../../OSS/GenieX/.github/actions/changed-files/action.yml#L1-L19) | Build/config artifact; begins: name: Changed Files; description: >- |
| [`.github/actions/install-qdc-sdk/action.yml:L1-L12`](../../../../OSS/GenieX/.github/actions/install-qdc-sdk/action.yml#L1-L12) | Build/config artifact; begins: name: Install QDC SDK; description: Download and install the Qualcomm Device Cloud SDK wheel. |
| [`.github/actions/run-in-ubuntu24/action.yml:L1-L19`](../../../../OSS/GenieX/.github/actions/run-in-ubuntu24/action.yml#L1-L19) | Build/config artifact; begins: name: Run in ubuntu:24.04; description: >- |
| [`.github/actions/setup-snapdragon-sdks/action.yml:L1-L19`](../../../../OSS/GenieX/.github/actions/setup-snapdragon-sdks/action.yml#L1-L19) | Build/config artifact; begins: name: "Setup Snapdragon SDKs"; description: "Install OpenCL and Hexagon SDKs on Windows ARM64 runner and expor |
| [`.github/actions/setup-vcvars/action.yml:L1-L19`](../../../../OSS/GenieX/.github/actions/setup-vcvars/action.yml#L1-L19) | Build/config artifact; begins: name: "Setup Visual Studio Environment"; description: > |
| [`.github/actions/version/action.yml:L1-L19`](../../../../OSS/GenieX/.github/actions/version/action.yml#L1-L19) | Build/config artifact; begins: name: "Detect build version"; description: "Derive SDK/CLI version and PEP 440 Python version from a tag." |
| [`.github/certs/hexagon/README.md:L1-L19`](../../../../OSS/GenieX/.github/certs/hexagon/README.md#L1-L19) | Sections: L1 Hexagon HTP Signing Certificate (fallback); L15 Private key; L25 End-user install (Windows on Snapdragon); L29 Import ggml-htp-v1.cer into both stores via certlm.msc:; L30 - Trusted Root Certification Authorities |
| [`.github/certs/hexagon/ggml-htp-v1.cer:L1-L19`](../../../../OSS/GenieX/.github/certs/hexagon/ggml-htp-v1.cer#L1-L19) | .cer file, 32 lines; inspect its callers and package contract. |
| [`.github/dependabot.yaml:L1-L11`](../../../../OSS/GenieX/.github/dependabot.yaml#L1-L11) | Build/config artifact; begins: # To get started with Dependabot version updates, you'll need to specify which; # package ecosystems to update |
| [`.github/docker/toolchain-android.Dockerfile:L1-L19`](../../../../OSS/GenieX/.github/docker/toolchain-android.Dockerfile#L1-L19) | .dockerfile file, 27 lines; inspect its callers and package contract. |
| [`.github/docker/toolchain-linux.Dockerfile:L1-L19`](../../../../OSS/GenieX/.github/docker/toolchain-linux.Dockerfile#L1-L19) | .dockerfile file, 44 lines; inspect its callers and package contract. |
| [`.github/scripts/release.js:L1-L19`](../../../../OSS/GenieX/.github/scripts/release.js#L1-L19) | .js file, 192 lines; inspect its callers and package contract. |
| [`.github/workflows/_build-android-aar.yml:L1-L19`](../../../../OSS/GenieX/.github/workflows/_build-android-aar.yml#L1-L19) | Build/config artifact; begins: name: Build Android AAR |
| [`.github/workflows/_build-cli.yml:L1-L19`](../../../../OSS/GenieX/.github/workflows/_build-cli.yml#L1-L19) | Build/config artifact; begins: name: Build CLI |
| [`.github/workflows/_build-docker.yml:L1-L19`](../../../../OSS/GenieX/.github/workflows/_build-docker.yml#L1-L19) | Build/config artifact; begins: name: Build Docker |
| [`.github/workflows/_build-python-sdist.yml:L1-L19`](../../../../OSS/GenieX/.github/workflows/_build-python-sdist.yml#L1-L19) | Build/config artifact; begins: name: Build Python sdist |
| [`.github/workflows/_build-sdk.yml:L1-L19`](../../../../OSS/GenieX/.github/workflows/_build-sdk.yml#L1-L19) | Build/config artifact; begins: name: Build SDK |
| [`.github/workflows/_build-toolchain-docker.yml:L1-L19`](../../../../OSS/GenieX/.github/workflows/_build-toolchain-docker.yml#L1-L19) | Build/config artifact; begins: name: Build Toolchain Docker |
| [`.github/workflows/_lint.yml:L1-L19`](../../../../OSS/GenieX/.github/workflows/_lint.yml#L1-L19) | Build/config artifact; begins: name: Lint |
| [`.github/workflows/_qdc-test.yml:L1-L19`](../../../../OSS/GenieX/.github/workflows/_qdc-test.yml#L1-L19) | Build/config artifact; begins: name: QDC Test |
| [`.github/workflows/_test-rust.yml:L1-L19`](../../../../OSS/GenieX/.github/workflows/_test-rust.yml#L1-L19) | Build/config artifact; begins: name: Test Rust |
| [`.github/workflows/_unit-test.yml:L1-L19`](../../../../OSS/GenieX/.github/workflows/_unit-test.yml#L1-L19) | Build/config artifact; begins: name: Unit Test |
| [`.github/workflows/accuracy.yml:L1-L19`](../../../../OSS/GenieX/.github/workflows/accuracy.yml#L1-L19) | Build/config artifact; begins: name: Geniex Accuracy; run-name: accuracy (${{ inputs.model }} · ${{ inputs.device // 'SM8850' }} · ${{ inputs |
| [`.github/workflows/bench.yml:L1-L19`](../../../../OSS/GenieX/.github/workflows/bench.yml#L1-L19) | Build/config artifact; begins: name: Geniex Bench; run-name: bench (${{ inputs.model // 'all models' }} · ${{ inputs.device // 'all chips' }} |
| [`.github/workflows/docs-check.yml:L1-L19`](../../../../OSS/GenieX/.github/workflows/docs-check.yml#L1-L19) | Build/config artifact; begins: name: Docs Check |
| [`.github/workflows/docs.yml:L1-L19`](../../../../OSS/GenieX/.github/workflows/docs.yml#L1-L19) | Build/config artifact; begins: name: Deploy Docs to GitHub Pages |
| [`.github/workflows/pr-check.yml:L1-L19`](../../../../OSS/GenieX/.github/workflows/pr-check.yml#L1-L19) | Build/config artifact; begins: name: PR Check |
| [`.github/workflows/qcom-preflight-checks.yml:L1-L19`](../../../../OSS/GenieX/.github/workflows/qcom-preflight-checks.yml#L1-L19) | Build/config artifact; begins: name: QC Preflight Checks |
| [`.github/workflows/release.yml:L1-L19`](../../../../OSS/GenieX/.github/workflows/release.yml#L1-L19) | Build/config artifact; begins: name: Release |
| [`.github/workflows/stale-issues.yaml:L1-L19`](../../../../OSS/GenieX/.github/workflows/stale-issues.yaml#L1-L19) | Build/config artifact; begins: name: 'Close stale issues and pull requests with no recent activity'; on: |
| [`.github/workflows/test.yml:L1-L19`](../../../../OSS/GenieX/.github/workflows/test.yml#L1-L19) | Build/config artifact; begins: name: Test |

## Study questions

- What is the component's stable input and output? Which values are borrowed, copied, allocated, or persisted?
- Which file owns the main decision, and which files only translate or execute it?
- What happens for invalid input, missing runtime/dependency, cancellation, and partial failure?
- Which tests or docs define the behavior that a contribution must preserve?

**Read ledger:** every row is assigned from `git ls-files` at `cbc93b313d6524b056d67975b8cc9f1f9977727b`. Check a path off only after reading the whole file and explaining its role; generated, binary, vendored, and fixture files require provenance-aware review.
