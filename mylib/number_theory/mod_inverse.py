"""Extended Euclidean algorithm and modular inverse."""


def extended_gcd(a: int, b: int) -> tuple[int, int, int]:
    """Return gcd(a, b) and coefficients x and y satisfying ax + by = gcd(a, b).

    Time complexity is O(log(min(abs(a), abs(b)))).
    """
    if b == 0:
        gcd = abs(a)
        return gcd, 1 if a >= 0 else -1, 0
    gcd, x1, y1 = extended_gcd(b, a % b)
    return gcd, y1, x1 - (a // b) * y1


def mod_inverse(value: int, modulus: int) -> int:
    """Return the multiplicative inverse of value modulo modulus.

    Raise ValueError if the inverse does not exist. Time complexity is O(log(modulus)).
    """
    if modulus <= 1:
        raise ValueError("modulus must be greater than 1")
    gcd, inverse, _ = extended_gcd(value % modulus, modulus)
    if gcd != 1:
        raise ValueError(f"inverse does not exist for {value} modulo {modulus}")
    return inverse % modulus
