"""Matrix rotation."""

from collections.abc import Sequence
from typing import TypeVar

T = TypeVar("T")


def rotate_matrix_clockwise(matrix: Sequence[Sequence[T]]) -> list[list[T]]:
    """Return a new rectangular matrix rotated 90 degrees clockwise.

    Time and space complexity are O(N) for N elements.
    """
    if not matrix:
        return []
    width = len(matrix[0])
    if any(len(row) != width for row in matrix):
        raise ValueError("matrix must be rectangular")
    return [list(row) for row in zip(*matrix[::-1])]
