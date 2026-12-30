"""Primality testing."""


def is_prime(value: int) -> bool:
    """Return True if value is prime.

    Time complexity is O(sqrt(value)).
    """
    if value < 2:
        return False
    if value % 2 == 0:
        return value == 2

    divisor = 3
    while divisor * divisor <= value:
        if value % divisor == 0:
            return False
        divisor += 2
    return True
