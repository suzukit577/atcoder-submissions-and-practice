"""Coordinate compression."""

from collections.abc import Sequence


def coordinate_compression(values: Sequence[int]) -> list[int]:
    """Convert values to zero-based ranks.

    Time complexity is O(N log N) for N elements.
    """
    rank = {value: index for index, value in enumerate(sorted(set(values)))}
    return [rank[value] for value in values]
