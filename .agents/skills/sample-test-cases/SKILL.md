---
name: sample-test-cases
description: Sample GLEIF test cases, extract suffixes with the LLM, and fix matching failures.
---

From the repository root, follow `scripts/gleif/README.md` to prepare the input and LLM configuration. Start a fresh sample with 20 codes per country:

```powershell
uv run python scripts/gleif/sample-test-cases.py --codes-per-country 20
uv run python -m scripts.gleif.extract-llm tmp/test-data/sampled-test-cases.csv
uv run python -m scripts.gleif.combine-llm
```

Wait for extraction to finish before combining, and select the extraction run explicitly if the newest run is not the intended one. Review the generated cases and uncertain results. Then run the `tests-fix` skill to analyze and resolve failures, and rerun the tests as that skill specifies. After running `add-legal-form.py`, run `update-suffixes-data` before verifying the fixes. Preserve case evidence and report any unresolved cases.
