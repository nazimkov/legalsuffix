---
name: tests-fix
description: Fix failed MatchingDataTests by delegating each failing data prefix to a sequential subagent.
---

Before invoking subagents, create docs/conflicting-cases.md by copying .agents/skills/tests-fix/conflicting-cases-template.md only if the decision file does not already exist. Never overwrite an existing decision file or edit the template. The template's do-not-edit notice applies to the source template, not the decision file copied from it. Pass docs/conflicting-cases.md as the decision reference; subagents must read existing entries and may only append new unresolved cases to it.

Run all MatchingDataTests. For each distinct failing fixture prefix, invoke one test-fixer sub-agent scoped to that <legal-form-place>-<country-code> prefix, and wait for it to finish before starting the next. Follow .codex/agents/test-fixer.toml for case analysis and fixes.

The decision file is grouped by fixture prefix. When a user has selected an option or supplied an Other decision, preserve that edit and pass the file as the reference on the next tests-fix run. The subagent applies each decision only to its identified case and prefix. After reviewing each subagent's evidence and changes, rerun all MatchingDataTests.
