"""Depth-first search."""

from collections.abc import Sequence


def dfs_order(graph: Sequence[Sequence[int]], start: int) -> list[int]:
    """Return the vertices reachable from start in depth-first order.

    Follow adjacency list order. Time complexity is O(V + E).
    """
    if not 0 <= start < len(graph):
        raise IndexError("start is out of range")

    visited = [False] * len(graph)
    order: list[int] = []
    stack = [start]
    while stack:
        vertex = stack.pop()
        if visited[vertex]:
            continue
        visited[vertex] = True
        order.append(vertex)
        for neighbor in reversed(graph[vertex]):
            if not visited[neighbor]:
                stack.append(neighbor)
    return order
