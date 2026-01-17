# Write your corrected implementation for Task 1 here.
# Do not modify `task1.py`.

from typing import List, Dict, Union

def calculate_average_order_value(orders: List[Dict[str, Union[str, float]]]) -> float:
    """
    compute the average order value, excluding cancelled orders.

    Args:
        orders: A list of order dictionaries, each containing "status" and "amount" keys.

    Returns:
        The average order value as a float. Returns 0 if there are no valid orders.
    """
    total = 0.0
    count = 0

    for order in orders:
        try:
            if order["status"] != "cancelled":
                total += float(order["amount"])
                count += 1
        except (KeyError, ValueError):
            continue

    return total / count if count > 0 else 0.0