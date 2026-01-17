# Write your corrected implementation for Task 2 here.
# Do not modify `task2.py`.

import re
from typing import List, Union

def count_valid_emails(emails: List[Union[str, None]]) -> int:
    """
    Count the number of valid email addresses in the input list.

    Args:
        emails: A list of email addresses (strings or None).

    Returns:
        The count of valid email addresses.
    """
    if not isinstance(emails, list):
        return 0

    count = 0
    # Basic regex pattern for email validation
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'

    for email in emails:
        if isinstance(email, str):
            email = email.strip()
            if re.fullmatch(pattern, email):
                count += 1

    return count
