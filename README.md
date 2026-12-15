# CampusEats

CampusEats is a small Python ordering app for a campus cafe. This repository is my CS3616 AI-Assisted Refactoring coursework. The starter code comes from the CS3616 CampusEats repository. My work is in `campuseats/receipt.py`.

## What I did

I refactored `campuseats/receipt.py` without changing its behaviour. The work was done with OpenCode and Google Gemini 3.5 Flash Lite under my direction. I reviewed the diffs and checked the final code against the original.

The four refactorings were:

1. Extracted the member discount, promo and footer logic from `format_receipt` into small helper functions.
2. Replaced magic numbers with named constants for the spend thresholds, column widths and discount values.
3. Removed duplicated money and total line formatting by adding shared `_format_money` and `_total_line` helpers.
4. Removed the unused `_unused_divider` function and simplified `receipt_width` and the menu lookup in `receipt_for`.

## Results

| Check | Before | After |
| --- | --- | --- |
| Ruff findings | 11 | 0 |
| Highest Radon complexity | C (11) | A (4) |
| Branch coverage for `receipt.py` | 43% | 59% |
| Test suite | 26 passed | 26 passed |

Package branch coverage moved from 58% to 61%. The full test suite passed after every refactoring. I also compared 1,266 sampled outputs between the original and final code, and they matched.

## What stayed the same

The refactoring did not change any output, threshold, discount rate or formatting. The following issues were left alone because they are outside the scope of a behaviour-preserving refactoring:

- `format_line` has a docstring that says 20 columns, but the code and tests use 12.
- `receipt_width` is not used by `format_line`.
- `format_receipt` still contains pricing rules as well as receipt formatting.

## Setup

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

## Run the tests and tools

```bash
pytest -q
ruff check campuseats/receipt.py
radon cc -s campuseats/receipt.py
pytest --cov=campuseats --cov-branch
```

## Project layout

```
campuseats/   application modules
tests/        pytest suite
```

## Evidence

The submission zip contains the completed report, the before and after tool output, the agent transcript and the local git history. This public repository contains only the code, tests and configuration needed to run the project.
