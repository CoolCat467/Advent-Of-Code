"""Advent of Code 2026 Day 2."""

# Programmed by CoolCat467

from __future__ import annotations

# Advent of Code 2026 Day 2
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

__title__ = "Advent of Code 2026 Day 2"
__author__ = "CoolCat467"
__version__ = "0.0.0"
__license__ = "GNU General Public License Version 3"


from collections import Counter
from dataclasses import dataclass
from enum import IntEnum, auto
from functools import partial
from pathlib import Path
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from typing import Self


class Waypoint(IntEnum):
    """Waypoint."""

    RED = 0
    ORANGE = auto()
    YELLOW = auto()
    GREEN = auto()
    BLUE = auto()
    VIOLET = auto()

    @classmethod
    def from_code(cls, code: str) -> Self:
        """Return Waypoint from code."""
        # for color in cls:
        #     if color.name.lower()[0] == code:
        #         return color
        # raise ValueError(f"unknown color code {code!r}")
        return cls("roygbv".index(code))

    def as_code(self) -> str:
        """Return waypoint code name."""
        return self.name[0].lower()


# def yield_waypoints() -> Generator[Waypoint, None, None]:
#     """Yield Waypoints."""
#     while True:
#         yield from map(Waypoint, range(6))


@dataclass
class Robot:
    """Waypoint-following Robot."""

    @classmethod
    def distance_to_waypoint(
        cls,
        current_waypoint: Waypoint,
        target_waypoint: Waypoint,
    ) -> int:
        """Return the distance to the target waypoint."""
        distance = target_waypoint - current_waypoint
        if distance <= 0:
            distance += len(Waypoint)

        return distance

    def follow_program(self, program: str) -> int:
        """Return the distance traveled by following the given program."""
        distance = 0
        current_waypoint = Waypoint.RED
        for waypoint_code in program:
            target_waypoint = Waypoint.from_code(waypoint_code)
            distance += self.distance_to_waypoint(
                current_waypoint,
                target_waypoint,
            )
            current_waypoint = target_waypoint
        return distance

    def longest_distance_rearranged(self, program: str) -> int:
        """Return the longest distance possible by rearranging the given program."""
        possible_waypoints = Counter(map(Waypoint.from_code, program))

        distance = 0
        current_waypoint = Waypoint.RED

        while possible_waypoints:
            if possible_waypoints[current_waypoint]:
                distance += (
                    self.distance_to_waypoint(
                        current_waypoint,
                        current_waypoint,
                    )
                    * possible_waypoints[current_waypoint]
                )
                # print(current_waypoint.as_code() * possible_waypoints[current_waypoint], end='')
                del possible_waypoints[current_waypoint]
                continue
            # if possible_waypoints[current_waypoint] == 0:
            #     del possible_waypoints[current_waypoint]
            # if not possible_waypoints:
            #     break
            next_waypoint = max(
                possible_waypoints,
                key=partial(self.distance_to_waypoint, current_waypoint),
            )
            distance += self.distance_to_waypoint(
                current_waypoint,
                next_waypoint,
            )
            current_waypoint = next_waypoint
            # print(current_waypoint.as_code(), end='')
            possible_waypoints[current_waypoint] -= 1
        # print()
        return distance


def run() -> None:
    """Run program."""
    # Load data
    data = "obbvb"
    data = "roygbv"
    data = "vbgyor"
    data = "vvvvvv"
    data = "rybryb"
    data = "vrvbvg"
    data = "roygbvroygbvroygbv"
    data = "groovyyoyo"
    data_file = Path(__file__).absolute().parent / "day2.txt"
    if data_file.exists():
        data = data_file.read_text()

    program = data.strip()

    # Part 1
    robot = Robot()
    print(f"{robot.follow_program(program) = }")

    # Part 2
    print(f"{robot.longest_distance_rearranged(program) = }")


if __name__ == "__main__":
    print(f"{__title__} v{__version__}\nProgrammed by {__author__}.\n")
    run()
