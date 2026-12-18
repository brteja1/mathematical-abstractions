"""Straightforward tuple-based implementation of spec.md; valid inputs only."""

from collections.abc import Iterable
from fractions import Fraction

Summary = tuple[int, int]  # (count, total)


def empty() -> Summary:
    return (0, 0)


def summarize(readings: Iterable[int]) -> Summary:
    count = 0
    total = 0
    for reading in readings:
        count += 1
        total += reading
    return (count, total)


def merge(left: Summary, right: Summary) -> Summary:
    return (left[0] + right[0], left[1] + right[1])


def mean(summary: Summary) -> Fraction | None:
    count, total = summary
    return Fraction(total, count) if count else None
