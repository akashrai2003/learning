# Week 15: Android NDK deployment and native diagnostics

Days 099–105 • Six 150-minute sessions plus one 120-minute review • Optional extensions up to three hours per day.

## Reading for this week

- [Android NDK](https://developer.android.com/ndk/guides): Primary reference for native builds, ABI, native APIs and tooling.
- [C++ language curriculum](https://www.learncpp.com/): Use the site index to find the daily topic; chapter numbering can change. Read the relevant subsection, not an entire chapter by default.
- [Android Simpleperf](https://developer.android.com/ndk/guides/simpleperf): Use supported profiling modes and document permission limits; combine with your own stage timings.

Read the subsection matching the daily study prompt. The assignment is original curriculum design; linked sources explain APIs and concepts rather than supplying a prescribed solution.

## Daily sessions

### Day 099 — Cross-compilation fundamentals

**Time:** 150 minutes: 15 recall, 30 study, 75 implementation, 20 verification, 10 logging.

**Study:** Target triple, ABI, API level, libc and host tools.

**Build:** Create an Android CMake configuration for your educational engine; retain host tests.

**Verify:** The same source builds for host and arm64-v8a with separate build directories.

**Save:** code or configuration changes, any raw observations, and `notes/day-099.md` using the daily-log template. Record unfinished work honestly.

**Optional extension:** Use up to 30 extra minutes for one additional edge case or a closed-book reconstruction of today's central function. Avoid starting an unrelated feature.

### Day 100 — Deploy the tiny engine

**Time:** 150 minutes: 15 recall, 30 study, 75 implementation, 20 verification, 10 logging.

**Study:** Executable permissions, library paths and file locations.

**Build:** Push the native CLI and tiny checkpoint through ADB and run fixed token-ID input.

**Verify:** On-phone logits match the host within justified tolerance; distinguish ISA-related numeric differences from bugs.

**Save:** code or configuration changes, any raw observations, and `notes/day-100.md` using the daily-log template. Record unfinished work honestly.

**Optional extension:** Use up to 30 extra minutes for one additional edge case or a closed-book reconstruction of today's central function. Avoid starting an unrelated feature.

### Day 101 — Symbols and crashes

**Time:** 150 minutes: 15 recall, 30 study, 75 implementation, 20 verification, 10 logging.

**Study:** Debug symbols, backtraces and address-to-line mapping.

**Build:** Create an isolated debug crash and symbolize it; repair the bug.

**Verify:** The trace identifies your source function; do not distribute the intentional crash in the app.

**Save:** code or configuration changes, any raw observations, and `notes/day-101.md` using the daily-log template. Record unfinished work honestly.

**Optional extension:** Use up to 30 extra minutes for one additional edge case or a closed-book reconstruction of today's central function. Avoid starting an unrelated feature.

### Day 102 — Android logs and errors

**Time:** 150 minutes: 15 recall, 30 study, 75 implementation, 20 verification, 10 logging.

**Study:** logcat, native error propagation and app-visible diagnostics.

**Build:** Add structured stage logs without logging document contents by default.

**Verify:** A missing checkpoint and unsupported format generate useful diagnostics and a nonzero CLI status.

**Save:** code or configuration changes, any raw observations, and `notes/day-102.md` using the daily-log template. Record unfinished work honestly.

**Optional extension:** Use up to 30 extra minutes for one additional edge case or a closed-book reconstruction of today's central function. Avoid starting an unrelated feature.

### Day 103 — Native profiling

**Time:** 150 minutes: 15 recall, 30 study, 75 implementation, 20 verification, 10 logging.

**Study:** Simpleperf permissions, sample collection and symbol resolution.

**Build:** Profile a debuggable or otherwise supported native target; fall back to scoped timing if restricted.

**Verify:** State which counters and traces are actually available; never fabricate unavailable hardware measurements.

**Save:** code or configuration changes, any raw observations, and `notes/day-103.md` using the daily-log template. Record unfinished work honestly.

**Optional extension:** Use up to 30 extra minutes for one additional edge case or a closed-book reconstruction of today's central function. Avoid starting an unrelated feature.

### Day 104 — Memory accounting

**Time:** 150 minutes: 15 recall, 30 study, 75 implementation, 20 verification, 10 logging.

**Study:** RSS/PSS, file mappings, shared pages and allocator behavior.

**Build:** Collect available process memory information while loading, prefilling and decoding.

**Verify:** Explain why mapped bytes, RSS and PSS differ; preserve raw tool output alongside parsed values.

**Save:** code or configuration changes, any raw observations, and `notes/day-104.md` using the daily-log template. Record unfinished work honestly.

**Optional extension:** Use up to 30 extra minutes for one additional edge case or a closed-book reconstruction of today's central function. Avoid starting an unrelated feature.

### Day 105 — Device parity gate

**Time:** 120 minutes: 20 recall, 60 repair/reconstruction, 25 milestone review, 15 planning.

**Study:** Host-target reproducibility and compatibility.

**Build:** Write exact build, deploy and run instructions for the pinned versions.

**Verify:** Recreate the run from a clean shell; document ABI, Android version, model revision and backend.

**Save:** code or configuration changes, any raw observations, and `notes/day-105.md` using the daily-log template. Record unfinished work honestly.

**Optional extension:** Spend up to 60 additional minutes closing the most important failed check. If all checks pass, teach the week's core idea aloud and write next week's first failing test.

## Weekly evidence

- One working or explicitly diagnosed implementation.
- An independent correctness check or concrete failure reproduction.
- A short explanation of ownership, numerics or measurement relevant to this week.
- A list of open issues and the next action for each.

[Back to navigation](../02-week-index.md) · [Milestone rubric](../guides/milestones.md)

<!-- OSS_SOURCE_WALK:v1 -->
<a id="local-source-walk"></a>
## Local OSS source walk — Week 15: Android NDK deployment and native diagnostics

These line links are resolved against the clean local checkout and the upstream commit shown in the companion link. The local link opens the file in `Desktop/OSS`; the pinned link preserves the exact snapshot used for this reading.

- **Open:** [llama.cpp/examples/llama.android/lib/src/main/cpp/ai_chat.cpp:L40-L66](../../../../OSS/llama.cpp/examples/llama.android/lib/src/main/cpp/ai_chat.cpp#L40-L66) · [pinned upstream `786da85942d2`](https://github.com/ggml-org/llama.cpp/blob/786da85942d22520a5384a7a8f447422a6b4994e/examples/llama.android/lib/src/main/cpp/ai_chat.cpp#L40-L66).
  **What to learn here:** This JNI bridge connects the Android-facing API to native model execution. Trace string/buffer conversion, error return, and native resource lifetime across the boundary.

**Read the slice actively:** write down its input contract, important state before and after the call, output or side effect, and the next caller/helper to follow. Then connect that trace to this module’s exercise and mastery gate; record a smallest reproducible behavior and the test you would add before proposing a code change.

<!-- OSS_COMPONENT_LOOP:v1 -->
## Component guide loop

Start from the line-linked source walk above. Each component page explains the referenced file together with its neighboring files, callers, tests, build rules, and ownership boundaries; return here to connect that implementation trace to the module or project exercises.
[Return to this reading’s source walk](#local-source-walk).

### [llama.cpp](../../../oss-repo-guides/llama.cpp/README.md)
- [Examples Llama Android](../../../oss-repo-guides/llama.cpp/components/examples-llama-android.md) — explains the 1 source file linked from this page as part of its full component ledger of 57 tracked files.
