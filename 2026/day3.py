"""Advent of Code 2026 Day 3."""

# Programmed by CoolCat467

from __future__ import annotations

# Advent of Code 2026 Day 3
# Copyright (C) 2026  CoolCat467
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

__title__ = "Advent of Code 2026 Day 3"
__author__ = "CoolCat467"
__version__ = "0.0.0"
__license__ = "GNU General Public License Version 3"


from collections.abc import Collection, Generator, Iterable
from dataclasses import dataclass, field
from pathlib import Path
from typing import TYPE_CHECKING, NamedTuple, override

if TYPE_CHECKING:
    from typing import Self


class Vector(NamedTuple):
    """Two-dimensional vector."""

    x: int
    y: int

    @classmethod
    def from_iter(cls, iterable: Iterable[int]) -> Self:
        """Return new vector from iterable."""
        return cls(*iterable)

    @override
    def __mul__(self, rhs: int) -> Self:  # type: ignore[override]
        """Return scalar multiply by rhs."""
        if isinstance(rhs, Iterable):
            return NotImplemented
        return self.from_iter(e * rhs for e in self)

    @override
    def __add__(self, rhs: Iterable[int] | Vector) -> Self:  # type: ignore[override]
        """Return scalar add by rhs."""
        return self.from_iter(x + y for x, y in zip(self, rhs, strict=True))

    def __sub__(self, rhs: Iterable[int] | Vector) -> Self:
        """Return scalar subtract by rhs."""
        return self.from_iter(x - y for x, y in zip(self, rhs, strict=True))

    def __neg__(self: Self) -> Self:
        """Return result of negating self components."""
        return self.from_iter(-c for c in self)

    def rotate_90_cw(self) -> Self:
        """Rotate self 90 degrees clockwise."""
        return self.__class__(-self.y, self.x)

    def rotate_90_ccw(self) -> Self:
        """Rotate self 90 degrees counter-clockwise."""
        return self.__class__(self.y, -self.x)

    @classmethod
    def from_points(
        cls: type[Self],
        from_point: Iterable[int],
        to_point: Iterable[int],
    ) -> Self:
        """Return a vector with the direction of frompoint to topoint."""
        return cls.from_iter(to_point) - from_point

    def rotate_90_cw_about(self, origin: Vector | tuple[int, int]) -> Vector:
        """Return self rotated 90 degrees clockwise about a given origin."""
        origin = self.from_iter(origin)
        origin_offset = origin - self
        return origin + origin_offset.rotate_90_cw()

    def rotate_90_ccw_about(self, origin: Vector | tuple[int, int]) -> Vector:
        """Return self rotated 90 degrees counter-clockwise about a given origin."""
        origin = self.from_iter(origin)
        origin_offset = origin - self
        return origin + origin_offset.rotate_90_ccw()


@dataclass(frozen=True, slots=True)
class Grid:
    """Grid."""

    points: Collection[tuple[int, int]]
    """Set of columns with points by row."""
    row_points: dict[int, set[int]] = field(default_factory=dict, init=False)
    """Set of row_points with points by column."""
    col_points: dict[int, set[int]] = field(default_factory=dict, init=False)

    def __post_init__(self) -> None:
        """Initialize row and column points."""
        for x, y in self.points:
            self.row_points.setdefault(y, set()).add(x)
            self.col_points.setdefault(x, set()).add(y)

    @classmethod
    def from_lines(cls, lines: Iterable[str]) -> Self:
        """Return new class instance from iterable of lines."""
        points = []
        for row, line in enumerate(lines):
            for col, char in enumerate(line):
                if char == "#":
                    points.append((col, row))
        return cls(set(points))

    def get_dimensions(self) -> tuple[int, int]:
        """Return max column and max row as a tuple."""
        max_col = max(p[0] for p in self.points)
        max_row = max(p[1] for p in self.points)
        return max_col, max_row

    def render(self) -> str:
        """Return rendered characters for grid."""
        max_col, max_row = self.get_dimensions()
        lines = []
        for y in range(max_row + 1):
            line = ""
            for x in range(max_col + 1):
                if (x, y) in self.points:
                    line += "#"
                    continue
                line += "."
            lines.append(line)
        return "\n".join(lines)

    def yield_points_in_same_row(
        self,
        row: int,
    ) -> Generator[tuple[int, int], None, None]:
        """Yield all the points in a given row."""
        for col in self.row_points[row]:
            yield (col, row)

    def mirror_row_diagonal(
        self,
        origin: tuple[int, int],
        point: tuple[int, int],
    ) -> tuple[int, int]:
        r"""Return a given point mirrored diagonally across an origin.

        O  P
         \
          \
        R  \

        where O is origin, P is point, and R is the returned point.
        """
        origin_x, origin_y = origin
        point_x, _point_y = point

        x_offset = point_x - origin_x
        return (
            origin_x,
            origin_y + x_offset,
        )

    def diagonal_intersection(
        self,
        origin: tuple[int, int],
        point: tuple[int, int],
    ) -> tuple[int, int]:
        r"""Return the diagonal intersection of origin with given point on the y axis.

        O  P
         \ |
          \|
           R

        where O is origin, P is point, and R is the returned point.
        """
        origin_x, _origin_y = origin
        point_x, point_y = point

        x_offset = point_x - origin_x
        return (
            point_x,
            point_y + x_offset,
        )

    def yield_involved_grid_squares(
        self,
        point: tuple[int, int],
    ) -> Generator[frozenset[tuple[int, int]], None, None]:
        """Yield frozensets of all points involved in forming a grid-aligned square."""
        _point_col, point_row = point
        for same_row_point in self.yield_points_in_same_row(point_row):
            if same_row_point == point:
                continue
            assert same_row_point in self.points
            mirrored_diagonal_point = self.mirror_row_diagonal(
                point,
                same_row_point,
            )
            if mirrored_diagonal_point not in self.points:
                continue
            diagonal_intersection_point = self.diagonal_intersection(
                point,
                same_row_point,
            )
            if diagonal_intersection_point not in self.points:
                continue
            square = frozenset(
                (
                    point,
                    same_row_point,
                    mirrored_diagonal_point,
                    diagonal_intersection_point,
                ),
            )
            # print(f'{square = }')
            yield square

    def find_all_grid_squares(self) -> set[frozenset[tuple[int, int]]]:
        """Return a set of all frozenset square points for on a grid."""
        squares = set()
        for point in self.points:
            squares |= set(self.yield_involved_grid_squares(point))
        return squares

    def find_lattice_squares(
        self,
        start: tuple[int, int],
    ) -> Generator[frozenset[tuple[int, int]], None, None]:
        """Yield frozensets of all points involved in forming a square on a lattice."""
        for origin in self.points:
            if origin == start:
                continue
            # S__
            #    ---O
            #     (/
            #     /
            #    /
            #   R
            # S = start, O = origin, R = rotated
            rotated = Vector.from_iter(start).rotate_90_ccw_about(origin)
            if rotated not in self.points:
                continue
            #            O
            #           /
            # RR___    /
            #      -- /
            #        R
            # O = origin, R = rotated, RR = rotated_two
            rotated_two = Vector.from_iter(origin).rotate_90_ccw_about(rotated)
            if rotated_two not in self.points:
                continue
            square = frozenset(
                (
                    start,
                    origin,
                    rotated,
                    rotated_two,
                ),
            )
            # print(f'{square = }')
            yield square

    def find_all_lattice_squares(self) -> set[frozenset[tuple[int, int]]]:
        """Return a set of all frozenset square points on a lattice."""
        squares = set()
        for point in self.points:
            squares |= set(self.find_lattice_squares(point))
        return squares


def run() -> None:
    """Run program."""
    # Load data
    data = """.#..#
.....
.....
.#..#
....."""
    data = """#.###
.##.#
##.##
.#.#.
.##.#"""
    data = """#..#
.##.
.##.
#..#"""
    data = """#...#
.....
..#.#
.....
#.#.#"""
    data = """#.#.#
.....
#.#.#
.....
#.#.#"""
    data = """#####
#####
#####
#####
#####"""
    data_file = Path(__file__).absolute().parent / "day3.txt"
    if data_file.exists():
        data = data_file.read_text()

    grid = Grid.from_lines(data.splitlines())

    # Part 1
    # print(f"{grid = }")
    # print(grid.render())
    # assert grid.render() == data
    # print()
    squares = grid.find_all_grid_squares()
    # for square in lattice_squares:
    #     print(Grid(square).render())
    #     print()
    print(f"{len(squares) = }")

    # Part 2
    lattice_squares = grid.find_all_lattice_squares()
    # for square in lattice_squares:
    #     print(Grid(square).render())
    #     print()
    print(f"{len(lattice_squares) = }")


if __name__ == "__main__":
    print(f"{__title__} v{__version__}\nProgrammed by {__author__}.\n")
    run()
