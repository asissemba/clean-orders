# Code Review: orders.py

## 1. Poor function names
The functions `do`, `calc`, and `show` have unclear names.
Their names do not describe their responsibilities.

## 2. Missing type annotations
The functions do not specify parameter types or return types.
This makes the code harder to understand and maintain.

## 3. No error handling for missing files
If the CSV file does not exist, the program raises an unhandled exception.
A clear FileNotFoundError message should be provided.

## 4. No CSV column validation
The program assumes that the CSV file contains all required columns.
Missing columns can cause unexpected errors.

## 5. Unnecessary use of list indexes
The `calc` function iterates over a list using `range(len(d))`.
Direct iteration over the records would be more readable.

## 6. Magic numbers
The discount thresholds (5 and 10) and rates (0.05 and 0.10)
are written directly in the calculation logic.
They should be named constants.

## 7. Manual file closing
The CSV file is opened and closed manually.
A `with` statement would close the file safely, even if an error occurs.

## 8. Mixed responsibilities
The script does not clearly separate loading data, calculating order totals,
and formatting output into well-defined functions.
