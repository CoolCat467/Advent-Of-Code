"""Advent of Code 2026 Day 4."""

# Programmed by CoolCat467

from __future__ import annotations

# Advent of Code 2026 Day 4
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

__title__ = "Advent of Code 2026 Day 4"
__author__ = "CoolCat467"
__version__ = "0.0.0"
__license__ = "GNU General Public License Version 3"


from pathlib import Path
from typing import TYPE_CHECKING, TypeVar

if TYPE_CHECKING:
    from collections.abc import Iterable, Sequence

T = TypeVar("T")


def find_non_blank(code: str, start: int = 0) -> tuple[int, str]:
    """Return the first non-'?' (index, char) tuple from code starting at given start."""
    for idx, char in enumerate(code[start:], start):
        if char != "?":
            return idx, char
    raise IndexError("could not find non-blank")


def check_step(
    code: Sequence[T],
    length: int,
    start: int,
    step: int,
    char: T,
) -> bool:
    """Return if every step of code starting with given start up to length matches given character or '?'."""
    ##    print("  check_step")
    for idx in range(start, length, step):
        ##        print(f"  {idx = }")
        ##        print(f"  {code[idx] = }")
        ##        print(f"  {char = }")
        if code[idx] == "?":
            continue
        if code[idx] != char:
            return False
    return True


def check_instructions(
    code: str,
    length: int,
    instructions: list[str | None],
) -> bool:
    """Return True if instruction pattern matches given code."""
    ##    print("check_instructions")
    for idx, char in enumerate(instructions):
        ##        print(f"{(idx, char) = }")
        if not check_step(code, length, idx, len(instructions), char):
            return False
    return True


def find_non_blank_instruction(
    instructions: list[str | None],
    start: int = 0,
) -> tuple[int, str]:
    """Return (index, character) tuple from the first non-None instruction."""
    for idx, char in enumerate(instructions[start:], start):
        if char is not None:
            return idx, char
    raise IndexError("could not find non-blank")


def find_best_instructions(code: str) -> int:
    """Return the number of instructions to reprint the given barcode."""
    length = len(code)

    if len(set(code)) == 1:
        print("len(set(code))")
        # if entire thing is one character, instruction is that character.
        print(f"instructions = [{code[0] if code[0] != '?' else 'r'!r}]")
        print(f"{code = }")
        return 1

    last_index, char = find_non_blank(code)

    instructions: list[str | None] = [None] * (last_index)
    instructions.append(char)

    while not check_instructions(code, length, instructions):
        try:
            next_real, char = find_non_blank(code, last_index + 1)
        except IndexError:
            break

        ##print(f'{char = }')
        ##print(f'{next_real = }')

        instructions.extend([None] * (next_real - last_index - 1))
        last_index = next_real
        instructions.append(char)

    if len(set(instructions) - {None}) == 1:
        # if all instructions except one are unknown, entire thing is
        # just that one instruction.
        print("len(set(instructions) - {None})")
        print(f"instructions = [{next(iter(set(instructions) - {None}))!r}]")
        print(f"{code = }")
        return 1

    try:
        next_blank = instructions.index(None)
    except ValueError:
        pass
    else:
        if None not in instructions[next_blank + 1 :]:
            instructions = [
                instructions[-1],
                *instructions[next_blank + 1 : -1],
            ]

    last_index = 0
    while not check_instructions(code, length, instructions):
        try:
            next_blank = instructions.index(None, last_index)
        except ValueError:
            break

        print(f"{next_blank = }")
        next_real, char = find_non_blank_instruction(instructions, next_blank)
        print(f"{char = }")
        print(f"{next_real = }")

        break

    print(f"{instructions = }")
    print(f"{code = }")
    print(f"{check_instructions(code, length, instructions) = }")

    return len(instructions)


def reprint_instruction_charge(barcodes: Iterable[str]) -> int:
    """Return the total number of instructions required to reprint each barcode."""
    instructions = 0
    for barcode in barcodes:
        ##        code = [char if char is not "?" else None for char in barcode]
        instructions += find_best_instructions(barcode)
        print()

    return instructions


def run() -> None:
    """Run program."""
    # Load data
    data = """rgbrgbrgbr
?rv
o??v???y
??bg?v??
??b?????
???"""
    data_file = Path(__file__).absolute().parent / "day4.txt"
    if data_file.exists():
        data = data_file.read_text()

    barcodes = tuple(data.strip().splitlines())

    # Part 1
    print(f"{reprint_instruction_charge(barcodes) = }")

    # Part 2


if __name__ == "__main__":
    print(f"{__title__} v{__version__}\nProgrammed by {__author__}.\n")
    run()
