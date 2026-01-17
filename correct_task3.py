# Write your corrected implementation for Task 3 here.
# Do not modify `task3.py`.

from typing import List, Union, Optional

def average_valid_measurements(values: List[Optional[Union[float, int, str]]]) -> float:
    """
    Calc the average of valid measurements, ignoring None and non-numeric values.

    Args:
        values: A list of values, which can be float, int, str, or None.

    Returns:
        The average of valid measurements as a float. Returns 0 if no valid values are found.
    """
    total = 0.0
    count = 0

    for v in values:
        if v is not None:
            try:
                total += float(v)
                count += 1
            except (ValueError, TypeError):
                continue

    return total / count if count > 0 else 0.0
