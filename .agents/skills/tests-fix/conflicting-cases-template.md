# Conflicting test case decisions

This file records MatchingDataTests cases that a scoped test-fixer cannot resolve confidently from repository context. Entries are grouped by <legal-form-place>-<country-code> so each subagent handles only its assigned prefix.

When reviewing an entry, select one option with [x] or add the requested resolution after Other:. Keep the case details and prefix heading so the next tests-fix run can match the decision to the correct fixture. The scoped subagent reads this file on each run, follows the user's selection, and leaves cases without a selection unresolved.

Use this format for each case:

## <legal-form-place>-<country-code>

### <test or fixture identifier> — <LEI when available>

- Expected suffix: <suffix>
- Full entity name: <entity-name>
- ELF code: <code>
- Decision needed: <briefly state the unresolved question>
- [ ] Option 1: <resolution>
- [ ] Option 2: <resolution>
- [ ] Other: <user-decision>


! DON'T EDIT THIS FILE IT'S TEMPLATE
