"""Dijkstra's algorithm."""

from collections.abc import Sequence
from heapq import heappop, heappush


def dijkstra(
    graph: Sequence[Sequence[tuple[int, int]]],
    start: int,
    infinity: int = 10**30,
) -> list[int]:
    """Return shortest distances from start in a graph with nonnegative weights.

    Unreachable vertices have distance infinity. Time complexity is O((V + E) log V).
    """
    if not 0 <= start < len(graph):
        raise IndexError("start is out of range")

    distances = [infinity] * len(graph)
    distances[start] = 0
    queue = [(0, start)]
    while queue:
        distance, vertex = heappop(queue)
        if distance != distances[vertex]:
            continue
        for neighbor, weight in graph[vertex]:
            if weight < 0:
                raise ValueError("edge weights must be non-negative")
            candidate = distance + weight
            if candidate >= distances[neighbor]:
                continue
            distances[neighbor] = candidate
            heappush(queue, (candidate, neighbor))
    return distances
