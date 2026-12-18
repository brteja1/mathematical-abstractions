"""Catalog-guided implementation of spec.md; valid inputs only."""

from collections.abc import Iterable
from dataclasses import dataclass
from fractions import Fraction


@dataclass(frozen=True, slots=True)
class Summary:
    """Count and exact total; callers must preserve the S2 invariant."""

    count: int
    total: int


def empty() -> Summary:
    return Summary(count=0, total=0)


def summarize(readings: Iterable[int]) -> Summary:
    count = 0
    total = 0
    for reading in readings:
        count += 1
        total += reading
    return Summary(count=count, total=total)


def merge(left: Summary, right: Summary) -> Summary:
    return Summary(count=left.count + right.count, total=left.total + right.total)


def mean(summary: Summary) -> Fraction | None:
    return Fraction(summary.total, summary.count) if summary.count else None
