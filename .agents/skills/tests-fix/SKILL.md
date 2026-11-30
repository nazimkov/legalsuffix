---
name: tests-fix
description: Fix failed MatchingDataTests by delegating each failing data prefix to a sequential subagent.
---

Run all `MatchingDataTests`. For each distinct failing fixture prefix, invoke one `test-fixer` sub-agent scoped to that prefix, and wait for it to finish before starting the next. Follow `.codex/agents/test-fixer.toml` for case analysis and fixes. Review each fixer's evidence and changes, then rerun all `MatchingDataTests`.

Resolve cases in the active fixtures; do not move them to a disputed-cases file. When a form is missing, use `scripts/test-fix/add-legal-form.py`: add a supported suffix to its existing ELF code, or add an independently identified unmatched form as a `NEW` record with code `8888`, including cases assigned `9999`. Run the `update-suffixes-data` skill after any invocation. Investigate matching behavior and correct erroneous fixture expectations when supported. Do not introduce unsupported aliases or silently discard cases to make tests pass. Report any case that cannot yet be resolved, with the evidence and remaining uncertainty.
