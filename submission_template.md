# AI Code Review Assignment (Python)

## Candidate
- Name:Damour Nsanzimfura
- Approximate time spent: 55

---

# Task 1 — Average Order Value

## 1) Code Review Findings
### Critical bugs
    1. Incorrect Denominator: The function uses len(orders) as the denominator, which includes cancelled orders. This skews the average, as cancelled orders should not be counted at all.
    2. Division by Zero Risk: If the input list is empty, the function will raise a ZeroDivisionError.


- 

### Edge cases & risks
    1. Empty List: No orders provided.
    2. All Orders Cancelled: All orders in the list are cancelled.
    3. Non-numeric Amounts: If order["amount"] is not a number, the function will fail.
    4. Missing Keys: If an order dictionary is missing "status" or "amount", the function will raise a KeyError.
- 

### Code quality / design issues
    1.No Input Validation: The function does not validate the structure or content of the input.
    2.No Docstring: The function lacks a docstring, making its purpose and usage unclear.
    3.No Type Hints: The function does not use type hints, which would improve readability and maintainability.

- 

## 2) Proposed Fixes / Improvements
### Summary of changes
    1.Fix Denominator: Only count non-cancelled orders.
    2.Handle Division by Zero: Return 0 if there are no valid orders.
    3.Add Input Validation: Check for required keys and numeric amounts.
    4.Add Docstring and Type Hints: Improve code clarity and maintainability

- 

### Corrected code
See `correct_task1.py`

> Note: The original AI-generated code is preserved in `task1.py`.

 ### Testing Considerations
If you were to test this function, what areas or scenarios would you focus on, and why?

    1.Normal Case: A mix of cancelled and non-cancelled orders.
    2.Empty List: No orders provided.
    3.All Cancelled: All orders are cancelled.
    4.Non-numeric Amounts: An order with a non-numeric amount.
    5.Missing Keys: An order missing "status" or "amount".




## 3) Explanation Review & Rewrite
### AI-generated explanation (original)
> This function calculates average order value by summing the amounts of all non-cancelled orders and dividing by the number of orders. It correctly excludes cancelled orders from the calculation.

### Issues in original explanation
Incorrect Denominator: The explanation implies the denominator is the number of non-cancelled orders, but the code uses the total number of orders and also no mention of edge cases; the explanation does not address what happens with empty lists or all-cancelled orders.

- 

### Rewritten explanation
This function calculates the average order value by summing the amounts of all non-cancelled orders and dividing by the number of non-cancelled orders. It excludes cancelled orders from both the sum and the count. If there are no valid orders, it returns 0 to avoid division by zero. The function also handles missing or invalid data gracefully.
- 

## 4) Final Judgment
- Decision: Request Changes
- Justification: The original code contains critical bugs and lacks robustness. The proposed fixes address these issues and improve code quality.
- Confidence & unknowns: High confidence in the fixes. Unknowns include the exact structure of the input data in production, but the proposed solution is flexible and handles common edge cases.

---

# Task 2 — Count Valid Emails

## 1) Code Review Findings
### Critical bugs
    1.The function only checks for the presence of "@", which is not enough to validate an email address. This will count many invalid emails as valid.
    2.No Handling of Empty Strings: Empty strings or None values in the list will be counted as valid if they contain "@".

- 

### Edge cases & risks
    1.Empty List: The function returns 0, which is correct.
    2.Non-string Entries: If the list contains non-string entries (e.g., None, integers), the function will raise a TypeError.
    3.Malformed Emails: Emails like "@example.com", "user@.com", or "user@domain" will be counted as valid.4.Whitespace: Emails with leading or trailing whitespace (e.g., " user@example.com ") will be counted as valid.


- 

### Code quality / design issues
    1.No Input Validation: The function does not validate the input type or structure.
    2.No Docstring or Type Hints: The function lacks documentation and type hints.
    3.No Use of Standard Libraries: Python's re module or a dedicated library (e.g., email-validator) would be more robust for email validation.


- 

## 2) Proposed Fixes / Improvements
### Summary of changes
1.Leveraged regex for validation: Implemented a basic regex pattern to validate email format.
2.Handled edge cases to skipped non-string entries and strip whitespace.
3.Added input validation to insure the input is a list.
4.Added docstring and type hint to mprove code clarity and maintainability.

- 

### Corrected code
See `correct_task2.py`

> Note: The original AI-generated code is preserved in `task2.py`. 


### Testing Considerations
If you were to test this function, what areas or scenarios would you focus on, and why?
Answer: 
    Valid emails: Standard emails (e.g., "user@example.com").
    Invalid emails: Missing "@", missing domain, or invalid characters.
    Empty Strings: "" or "   ".
    Non-string entries: None, 123, or {"key": "value"}.
    Whitespace: Emails with leading/trailing whitespace.


## 3) Explanation Review & Rewrite
### AI-generated explanation (original)
> This function counts the number of valid email addresses in the input list. It safely ignores invalid entries and handles empty input correctly.

### Issues in original explanation
- Overly simplistic: The explanation does not mention the insufficient validation logic and no deetail on edge cases - it does not explain how edge cases (e.g., non-string entries, whitespace) are handled.



### Rewritten explanation
- This function counts the number of valid email addresses in the input list using a basic regex pattern for validation. It skips non-string entries, strips whitespace, and only counts emails that match the expected format. The function handles empty lists and invalid entries gracefully, ensuring robustness and correctness.

## 4) Final Judgment
- Decision: Request Changes
- Justification: The original code is too simplistic and does not adequately validate email addresses. The proposed solution addresses these issues and improves robustness, clarity, and maintainability.
- Confidence & unknowns: High confidence in the fixes.Thr Unknowns include the exact requirements for email validation (e.g., whether internationalized emails or subdomains are allowed), but the proposed solution covers the most common cases.

---

# Task 3 — Aggregate Valid Measurements

## 1) Code Review Findings
### Critical bugs
- Incorrect Denominator - the function uses len(values) as the denominator, which includes None values. This skews the average, as only non-None values should be counted.
- Division by Zero Risk - if the input list is empty or contains only None values, the function will raise a ZeroDivisionError.
- No Type Validation - the function assumes all non-None values can be converted to float, which may not be true (e.g., strings like "abc").



### Edge cases & risks
- Empty List: No values provided.
- All None Values: All values in the list are None.
- Non-numeric Values: Values that cannot be converted to float (e.g., strings, lists).
- Mixed Types: Lists containing mixed types (e.g., int, str, None).



### Code quality / design issues
- No input validation: The function does not validate the input type or content.
- No docstring or type hints: The function lacks documentation and type hints.
- No error handling: The function does not handle potential ValueError or TypeError exceptions.

## 2) Proposed Fixes / Improvements
### Summary of changes
- Fixed denominator to only count non-None values.
- Handled division by zero to Return 0 if there are no valid values.
- Added type validation to ensure values can be converted to float.
- Added docstring and type hints to mprove code clarity and maintainability.
- Added error handling to Skip invalid values gracefully

### Corrected code
See `correct_task3.py`

> Note: The original AI-generated code is preserved in `task3.py`.

### Testing Considerations
If you were to test this function, what areas or scenarios would you focus on, and why?
Answer:
    Normal case: A mix of valid numbers and None values.
    Empty list: No values provided.
    All none values: All values are None.
    Non-numeric values: Strings that cannot be converted to float (e.g., "abc").
    Mixed types: Lists with int, float, str, and None.
    Large values: Very large numbers to check for precision or overflow issues.

## 3) Explanation Review & Rewrite
### AI-generated explanation (original)
> This function calculates the average of valid measurements by ignoring missing values (None) and averaging the remaining values. It safely handles mixed input types and ensures an accurate average

### Issues in original explanation
- Incorrect denominator - The explanation implies the denominator is the number of valid values, but the code uses the total number of values.
- No mention of edge cases and the explanation does not address what happens with empty lists, all-None values, or non-numeric values.

### Rewritten explanation
- This function calculates the average of valid measurements by summing all non-None values that can be converted to float and dividing by the count of such values. It skips None and non-numeric values, ensuring robustness. If no valid values are found, it returns 0 to avoid division by zero. The function handles mixed input types gracefully and is designed for real-world data scenarios.

## 4) Final Judgment
- Decision: Request Changes
- Justification: The original code contains critical bugs and lacks robustness. The proposed solution addresses these issues and improves code quality, clarity, and maintainability.
- Confidence & unknowns: High confidence in the fixes. Unknowns include the exact requirements for handling edge cases (e.g., whether to raise warnings for invalid values), but the proposed solution covers the most common scenarios.
