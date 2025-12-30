"""Advent of Code 2025 Day 8."""

# Programmed by CoolCat467

from __future__ import annotations

# Advent of Code 2025 Day 8
# Copyright (C) 2025  CoolCat467
#
# This program is free software: you can redistribute it and/or modify
# it under the terms of the GNU General Public License as published by
# the Free Software Foundation, either version 3 of the License, or
# (at your option) any later version.
#
# This program is distributed in the hope that it will be useful,
# but WITHOUT ANY WARRANTY; without even the implied warranty of
# MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
# GNU General Public License for more details.
#
# You should have received a copy of the GNU General Public License
# along with this program.  If not, see <https://www.gnu.org/licenses/>.

__title__ = "Advent of Code 2025 Day 8"
__author__ = "CoolCat467"
__version__ = "0.0.0"
__license__ = "GNU General Public License Version 3"


import math
from pathlib import Path
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from collections.abc import Sequence


def make_distance_matrix(
    vectors: Sequence[tuple[int, ...]],
) -> list[list[float]]:
    """Return distance matrix from vectors."""
    n = len(vectors)
    matrix = [[0.0] * n for _ in range(n)]
    for y, y_vector in enumerate(vectors):
        for x in range(y + 1, n):
            distance = math.dist(y_vector, vectors[x])
            matrix[y][x] = distance
            matrix[x][y] = distance
    return matrix


def run() -> None:
    """Run program."""
    # Load data
    data = """162,817,812
57,618,57
906,360,560
592,479,940
352,342,300
466,668,158
542,29,236
431,825,988
739,650,466
52,470,668
216,146,977
819,987,18
117,168,530
805,96,715
346,949,466
970,615,88
941,993,340
862,61,35
984,92,344
425,690,689"""
    data_file = Path(__file__).absolute().parent / "day8.txt"
    connection_count = 10
    if data_file.exists():
        connection_count = 1000
        data = data_file.read_text()

    # Parse data
    coordinates = tuple(
        tuple(map(int, line.split(",", 2))) for line in data.splitlines()
    )
    # print("\n".join(map(repr, coordinates)))

    # Part 1
    matrix = make_distance_matrix(coordinates)
    circuits: list[set[int]] = [{i} for i in range(len(coordinates))]
    tick = 1
    while len(circuits) > 1:
        # find shortest new connection between junctions
        shortest = math.inf
        pair = (0, 0)
        for y, row in enumerate(matrix):
            for x, matrix_value in enumerate(row):
                # skip already connected
                if matrix_value == 0.0:
                    continue
                if matrix_value < shortest:
                    shortest = matrix_value
                    pair = (x, y)
        x, y = pair

        # say they are connected now
        matrix[x][y] = 0.0
        matrix[y][x] = 0.0

        x_circuit_id: int | None = None
        y_circuit_id: int | None = None
        for circuit_id, circuit in enumerate(circuits):
            if x in circuit:
                x_circuit_id = circuit_id
            if y in circuit:
                y_circuit_id = circuit_id
        assert x_circuit_id is not None
        assert y_circuit_id is not None

        if x_circuit_id == y_circuit_id:
            # already in same circuit
            continue
        # join circuits
        smaller_id = min(x_circuit_id, y_circuit_id)
        larger_id = max(x_circuit_id, y_circuit_id)
        # print(f"join {smaller_id} and {larger_id}")
        circuits[smaller_id] |= circuits.pop(larger_id)
        # print("\n".join(map(repr, enumerate(circuits))))
        # print()

        print(f"{tick = } {len(circuits) = }")

        tick += 1
        if tick == connection_count:
            top_circuits = sorted(map(len, circuits), reverse=True)
            product = 1
            for value in top_circuits[:3]:
                product *= value
            print(f"{product = }")
    # closest = min(min(x for x in row if x != 0.0) for row in matrix)
    # print("\n".join(", ".join(f'{col:7.2f}' for col in row) for row in matrix))
    # print(f'{closest = }')

    if tick < connection_count:
        top_circuits = sorted(map(len, circuits), reverse=True)
        product = 1
        for value in top_circuits[:3]:
            product *= value
        print(f"{product = }")

    # Part 2
    print(f"{coordinates[x][0] * coordinates[y][0] = }")


if __name__ == "__main__":
    print(f"{__title__} v{__version__}\nProgrammed by {__author__}.\n")
    run()
