"""Count set bits."""


def popcount(value: int) -> int:
    """Return the number of set bits in a nonnegative integer.

    Time complexity is O(B) for an integer of bit length B.
    """
    if value < 0:
        raise ValueError("value must be non-negative")
    return value.bit_count()
