"""Breadth-first search."""

from collections import deque
from collections.abc import Sequence


def bfs_distances(graph: Sequence[Sequence[int]], start: int) -> list[int]:
    """Return shortest distances from start in an unweighted graph.

    Unreachable vertices have distance -1. Time complexity is O(V + E).
    """
    if not 0 <= start < len(graph):
        raise IndexError("start is out of range")

    distances = [-1] * len(graph)
    distances[start] = 0
    queue = deque([start])
    while queue:
        vertex = queue.popleft()
        for neighbor in graph[vertex]:
            if distances[neighbor] != -1:
                continue
            distances[neighbor] = distances[vertex] + 1
            queue.append(neighbor)
    return distances
