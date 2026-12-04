"""Prime number checker.

Usage:
    python prime.py
"""

import math


def is_prime(n: int) -> bool:
    """Return True if n is a prime number, otherwise False."""
    if n < 2:
        return False
    for i in range(2, math.isqrt(n) + 1):
        if n % i == 0:
            return False
    return True


if __name__ == "__main__":
    try:
        num = int(input("Enter a number: "))
    except ValueError:
        print("Please enter a whole number.")
    else:
        print(f"{num} is {'prime' if is_prime(num) else 'not prime'}")
