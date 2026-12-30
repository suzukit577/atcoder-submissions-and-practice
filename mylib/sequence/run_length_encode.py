"""Run-length encoding."""

from collections.abc import Iterable
from itertools import groupby
from typing import TypeVar

T = TypeVar("T")


def run_length_encode(values: Iterable[T]) -> list[tuple[T, int]]:
    """Compress each run of equal elements into an (element, count) pair.

    Time complexity is O(N) for N elements.
    """
    return [(value, sum(1 for _ in group)) for value, group in groupby(values)]
