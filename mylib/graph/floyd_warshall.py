"""Floyd-Warshall algorithm."""

from collections.abc import Sequence


def floyd_warshall(distances: Sequence[Sequence[int]]) -> list[list[int]]:
    """Return a new matrix of shortest distances between all pairs of vertices.

    Leave the input matrix unchanged. Time complexity is O(V^3) for V vertices.
    """
    vertex_count = len(distances)
    if any(len(row) != vertex_count for row in distances):
        raise ValueError("distances must be a square matrix")

    result = [list(row) for row in distances]
    for middle in range(vertex_count):
        for source in range(vertex_count):
            for destination in range(vertex_count):
                result[source][destination] = min(
                    result[source][destination],
                    result[source][middle] + result[middle][destination],
                )
    return result
