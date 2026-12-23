# Pull Request: Refactor orders.py

## Summary

Refactored the original order processing script into a clean,
readable, and fully typed implementation.

## Changes

- Added orders_clean.py with clear function names and responsibilities.
- Added complete type annotations and TypedDict structures.
- Replaced magic numbers with named discount constants.
- Added CSV column validation.
- Added clear handling of missing files.
- Preserved the original program output.
- Added automated tests in test_orders_clean.py.
- Added review.md with code quality observations.

## Testing

- Mypy: passed.
- Black: passed.
- Pytest: 12 tests passed.
- Coverage: 98% (requirement: at least 90%).

## Output Verification

The refactored program produces exactly the same output as the original
script for the provided orders.csv file.

## Code Review

See [review.md](review.md) for the original code quality review.
