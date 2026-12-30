"""Count integers with a given bit set."""


def count_numbers_with_i_th_bit_set(bit: int, upper: int) -> int:
    """Return the count of integers from 0 through upper with the given bit set.

    Bit positions are zero-based. Time complexity is O(1).
    """
    if bit < 0:
        raise ValueError("bit must be non-negative")
    if upper < 0:
        raise ValueError("upper must be non-negative")

    bit_value = 1 << bit
    cycle = bit_value << 1
    full_cycles, remainder = divmod(upper + 1, cycle)
    return full_cycles * bit_value + max(0, remainder - bit_value)
