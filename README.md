![LegalSuffix logo](https://raw.githubusercontent.com/nazimkov/legalsuffix/main/assets/logo.png)

# legalsuffix

![Coverage](https://img.shields.io/badge/coverage-99%25-brightgreen)
![Test cases](https://img.shields.io/badge/test%20cases-1842-blue)
[![PyPI](https://img.shields.io/pypi/v/legalsuffix)](https://pypi.org/project/legalsuffix/)
[![Python](https://img.shields.io/badge/python-3.12%2B-blue)](https://www.python.org/)
[![License: MIT](https://img.shields.io/badge/license-MIT-green)](LICENSE)

Detect, normalize, and strip legal entity suffixes (LLC, LTD, GmbH, OOO, 株式会社…) in 20+ languages. Parse company names safely.

# Operations

The package exposes these operations from `legalsuffix`. Country and language
filters are optional; country codes use ISO 3166-1 alpha-2 and language codes use
ISO 639-1 two-letter codes. Each filter accepts either one code (for example,
`"DE"`) or a sequence of codes (for example, `["DE", "FR"]`). A sequence
matches any listed code; when both filters are provided, records must match a
listed country and a listed language. An empty sequence matches no records.

```python
from legalsuffix import (
    list_legal_suffixes,
    match_legal_suffix,
    normalize_legal_suffix,
    parse_company_name,
    strip_legal_suffix,
)
```

### Get suffix records

`list_legal_suffixes` returns `LegalSuffix` records. Filters are optional.

```python
suffixes = list_legal_suffixes(country_code="DE", language_code="de")
for suffix in suffixes[:5]:
    print(suffix.elf_code, suffix.entity_legal_form_name_local_name)
```

### Match a suffix

`match_legal_suffix` finds a legal form in the company name. Some registry names
place the legal form before additional descriptive text. It returns `None` if
there is no match. The end offset is exclusive.

```python
company = "Musterfirma GmbH"
match = match_legal_suffix(company, country_code="DE")
if match is not None:
    print(match.suffix)  # "GmbH"
    print(match.start_pos, match.end_pos)  # 12 16
    print(match.records[0].elf_code)  # ELF code for this legal form
```

### Normalize a suffix

Normalization trims surrounding whitespace, ignores punctuation and accents,
and lowercases the suffix.

```python
normalize_legal_suffix(" GmbH. ")  # "gmbh"
```

### Parse a company name

`parse_company_name` returns the company name with the matched legal form
removed, along with the optional suffix match. Text after the form is preserved.

```python
parsed = parse_company_name("Musterfirma GmbH", country_code="DE")
print(parsed.name)  # "Musterfirma"
if parsed.suffix is not None:
    print(parsed.suffix.suffix)  # "GmbH"
```

### Strip a suffix

`strip_legal_suffix` removes the recognized legal form and preserves any text
that follows it.

```python
strip_legal_suffix("Musterfirma GmbH", country_code="DE")  # "Musterfirma"
```

Country codes use ISO 3166-1 alpha-2, and language codes use ISO 639-1 two-letter
codes.

# Data Sources

The library uses the [ISO 20275 Entity Legal Forms Code List (Version 1.6)](https://www.gleif.org/lei-data/code-lists/iso-20275-entity-legal-forms-code-list/2026-02-19-elf-code-list-v1.6.xlsx). It also includes additional legal form codes not listed in ISO 20275, identified from a sample of company records in the [GLEIF Golden Copy](https://www.gleif.org/en/lei-data/gleif-golden-copy/download-the-golden-copy#/), which contains [LEI-CDF v3.1 Level 1 data](https://www.gleif.org/en/lei-data/access-and-use-lei-data/level-1-data-who-is-who).

# Development

See the [development guide](docs/development.md) for setup, pre-commit hooks,
and test instructions.
