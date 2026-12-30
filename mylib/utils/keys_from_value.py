"""Dictionary key lookup by value."""

from collections.abc import Mapping
from typing import TypeVar

K = TypeVar("K")
V = TypeVar("V")


def keys_from_value(mapping: Mapping[K, V], value: V) -> list[K]:
    """Return matching keys in insertion order for the given value.

    Time complexity is O(N) for N elements.
    """
    return [key for key, candidate in mapping.items() if candidate == value]
