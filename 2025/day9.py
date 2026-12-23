"""Advent of Code 2025 Day 9."""

# Programmed by CoolCat467

from __future__ import annotations

# Advent of Code 2025 Day 9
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

__title__ = "Advent of Code 2025 Day 9"
__author__ = "CoolCat467"
__version__ = "0.0.0"
__license__ = "GNU General Public License Version 3"


from pathlib import Path
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from collections.abc import Collection, Generator, Sequence


def make_rect_matrix(
    vectors: Sequence[tuple[int, ...]],
) -> list[list[int]]:
    """Return distance matrix from vectors."""
    n = len(vectors)
    matrix = [[0] * n for _ in range(n)]
    for y, y_vector in enumerate(vectors):
        for x in range(y + 1, n):
            x1, y1 = y_vector
            x2, y2 = vectors[x]
            area = (abs(x1 - x2) + 1) * (abs(y1 - y2) + 1)
            # print(f'{y_vector} {vectors[x]} {area = }')
            matrix[y][x] = area
            matrix[x][y] = area
    return matrix


def yield_line_points_between(
    p1: tuple[int, int],
    p2: tuple[int, int],
) -> Generator[tuple[int, int], None, None]:
    """Yield points along line between p1 and p2.

    Bresenham's line algorithm implementation.
    """
    x1, y1 = p1
    x2, y2 = p2

    # Calculate differences and absolute differences
    dx = abs(x2 - x1)
    dy = abs(y2 - y1)

    # Determine direction of movement
    x_step = 1 if x1 < x2 else -1
    y_step = 1 if y1 < y2 else -1

    # Determine which axis is the primary axis
    if dx > dy:
        # x is the primary axis
        error = dx / 2
        y = y1

        for x in range(x1, x2 + x_step, x_step):
            yield (x, y)
            error -= dy
            if error < 0:
                y += y_step
                error += dx
    else:
        # y is the primary axis
        error = dy / 2
        x = x1

        for y in range(y1, y2 + y_step, y_step):
            yield (x, y)
            error -= dx
            if error < 0:
                x += x_step
                error += dy


def render_map(
    red_tiles: Sequence[tuple[int, int]],
    green_tiles: Collection[tuple[int, int]],
) -> str:
    """Return rendered map."""
    start_x, end_x = red_tiles[0]
    start_y, end_y = red_tiles[0]

    for tiles in (red_tiles, green_tiles):
        for x, y in tiles:
            start_x = min(start_x, x)
            end_x = max(end_x, x)
            start_y = min(start_y, y)
            end_y = max(end_y, y)

    ##print(f"{start_x, end_x = } {start_y, end_y = }")
    ##render_width = (end_x - start_x)
    ##render_height = (end_y - start_y)
    ##render_area = render_width * render_height
    ##print(f'{render_width = } {render_height = } {render_area = }')

    lines = []
    for y in range(start_y, end_y + 1):
        line = []
        for x in range(start_x, end_x + 1):
            point = (x, y)
            if point in red_tiles:
                line.append("#")
            elif point in green_tiles:
                line.append("X")
            else:
                line.append(".")
        lines.append("".join(line))
    return "\n".join(lines)


def run() -> None:
    """Run program."""
    # Load data
    data = """7,1
11,1
11,7
9,7
9,5
2,5
2,3
7,3"""
    data_file = Path(__file__).absolute().parent / "day9.txt"
    if data_file.exists():
        data = data_file.read_text()

    # Parse data
    red_tiles = tuple(
        tuple(map(int, line.split(",", 1))) for line in data.splitlines()
    )
    # print("\n".join(map(repr, coordinates)))

    # Part 1
    matrix = make_rect_matrix(red_tiles)

    # print("\n".join(", ".join(f'{col:2}' for col in row) for row in matrix))

    largest_area = 0
    for row in matrix:
        largest_area = max(largest_area, max(row))
    print(f"{largest_area = }")

    # Part 2
    green_tiles: set[tuple[int, int]] = set()
    for index, start_tile in enumerate(red_tiles):
        end_tile = red_tiles[(index + 1) % len(red_tiles)]
        assert len(start_tile) == 2
        assert len(end_tile) == 2
        green_tiles.update(yield_line_points_between(start_tile, end_tile))
    print(render_map(red_tiles, green_tiles))


if __name__ == "__main__":
    print(f"{__title__} v{__version__}\nProgrammed by {__author__}.\n")
    run()
