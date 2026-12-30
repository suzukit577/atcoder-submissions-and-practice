"""Sieve of Eratosthenes."""


def sieve(upper: int) -> list[bool]:
    """Return a primality table for integers from 0 through upper.

    Time complexity is O(upper log log upper) and space complexity is O(upper).
    """
    if upper < 0:
        raise ValueError("upper must be non-negative")

    is_prime = [True] * (upper + 1)
    if upper >= 0:
        is_prime[0] = False
    if upper >= 1:
        is_prime[1] = False

    prime = 2
    while prime * prime <= upper:
        if is_prime[prime]:
            for composite in range(prime * prime, upper + 1, prime):
                is_prime[composite] = False
        prime += 1
    return is_prime
