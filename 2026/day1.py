"""Advent of Code 2026 Day 1."""

# Programmed by CoolCat467

from __future__ import annotations

# Advent of Code 2026 Day 1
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

__title__ = "Advent of Code 2026 Day 1"
__author__ = "CoolCat467"
__version__ = "0.0.0"
__license__ = "GNU General Public License Version 3"


from collections import Counter
from pathlib import Path


def run() -> None:
    """Run program."""
    # Load data
    data = """57
57
55
57
76
78
57
45
43
78
43
76
43
78
57
45
57
76
43
43
76"""
    data_file = Path(__file__).absolute().parent / "day1.txt"
    if data_file.exists():
        data = data_file.read_text()

    numbers = tuple(map(int, data.splitlines()))

    # Part 1
    counter = Counter(numbers)
    top_three = counter.most_common(3)
    value = 1
    for number, _count in top_three:
        value *= number
    print(f"{value = }")

    # Part 2
    min_buffer: dict[int, list[int]] = {}
    for number, count in counter.items():
        min_buffer.setdefault(count, []).append(number)
    count = 0
    value = 1
    for key in sorted(min_buffer):
        for number in min_buffer[key]:
            value *= number
            count += 1
            if count >= 3:
                break
        if count >= 3:
            break
    print(f"{value = }")


if __name__ == "__main__":
    print(f"{__title__} v{__version__}\nProgrammed by {__author__}.\n")
    run()
