#!/usr/bin/env python3
"""Check the Moser spindle certificate with the standard library only.

This script does not import the hn package.  It reads the JSON file,
rebuilds the exact field arithmetic from the written coefficients, and
checks every claim.  Run it from anywhere:

    python3 verify_certificate.py
    python3 verify_certificate.py output/certificate.json

The default is output/certificate.json in a source checkout. In the
published report it is certificate.json beside this script.
"""

from __future__ import annotations

import argparse
import itertools
import json
import os
import sys
from fractions import Fraction

FORMAT = "hadwiger-nelson-moser-v1"
BASIS = ["1", "sqrt3", "sqrt11", "sqrt33"]
COLORS = 4
VERTICES = 7
EDGES = 11

ZERO = (Fraction(0), Fraction(0), Fraction(0), Fraction(0))
ONE = (Fraction(1), Fraction(0), Fraction(0), Fraction(0))

Element = tuple[Fraction, Fraction, Fraction, Fraction]
Point = tuple[Element, Element]


def add(left: Element, right: Element) -> Element:
    return tuple(a + b for a, b in zip(left, right, strict=True))  # type: ignore[return-value]


def sub(left: Element, right: Element) -> Element:
    return tuple(a - b for a, b in zip(left, right, strict=True))  # type: ignore[return-value]


def mul(left: Element, right: Element) -> Element:
    """Multiply two elements of Q(sqrt3, sqrt11)."""
    a1, b1, c1, d1 = left
    a2, b2, c2, d2 = right

    # Split each element as p + q*sqrt(11), with p and q in Q(sqrt(3)).
    p1p2_a = a1 * a2 + 3 * b1 * b2
    p1p2_b = a1 * b2 + b1 * a2
    q1q2_a = c1 * c2 + 3 * d1 * d2
    q1q2_b = c1 * d2 + d1 * c2
    p1q2_a = a1 * c2 + 3 * b1 * d2
    p1q2_b = a1 * d2 + b1 * c2
    q1p2_a = c1 * a2 + 3 * d1 * b2
    q1p2_b = c1 * b2 + d1 * a2

    return (
        p1p2_a + 11 * q1q2_a,
        p1p2_b + 11 * q1q2_b,
        p1q2_a + q1p2_a,
        p1q2_b + q1p2_b,
    )


def square(value: Element) -> Element:
    return mul(value, value)


def distance_squared(left: Point, right: Point) -> Element:
    dx = sub(left[0], right[0])
    dy = sub(left[1], right[1])
    return add(square(dx), square(dy))


def is_unit_distance(left: Point, right: Point) -> bool:
    return distance_squared(left, right) == ONE


def read_coordinate(value: object) -> Element:
    if not isinstance(value, dict):
        raise ValueError("a coordinate must be an object")
    numbers = value.get("num")
    denominator = value.get("den")
    if not isinstance(numbers, list) or len(numbers) != 4:
        raise ValueError("a coordinate needs four integer coefficients")
    if any(isinstance(number, bool) or not isinstance(number, int) for number in numbers):
        raise ValueError("a coefficient must be an integer")
    if (
        isinstance(denominator, bool)
        or not isinstance(denominator, int)
        or denominator <= 0
    ):
        raise ValueError("a denominator must be a positive integer")
    return tuple(Fraction(number, denominator) for number in numbers)  # type: ignore[return-value]


def read_point(value: object) -> Point:
    if not isinstance(value, dict):
        raise ValueError("a vertex must be an object")
    return read_coordinate(value.get("x")), read_coordinate(value.get("y"))


def read_index(value: object, name: str) -> int:
    if isinstance(value, bool) or not isinstance(value, int):
        raise ValueError(f"{name} must be an integer")
    if not 0 <= value < VERTICES:
        raise ValueError(f"{name} is out of range")
    return value


def read_edges(value: object) -> list[tuple[int, int]]:
    if not isinstance(value, list) or len(value) != EDGES:
        raise ValueError(f"expected {EDGES} edges")
    edges: list[tuple[int, int]] = []
    for item in value:
        if not isinstance(item, list) or len(item) != 2:
            raise ValueError("an edge must be a pair")
        first = read_index(item[0], "edge endpoint")
        second = read_index(item[1], "edge endpoint")
        if first == second:
            raise ValueError("an edge cannot be a loop")
        edges.append((min(first, second), max(first, second)))
    if len(set(edges)) != len(edges):
        raise ValueError("the edge list has a duplicate")
    return edges


def has_coloring(edges: list[tuple[int, int]], colors: int) -> tuple[int, ...] | None:
    """Return the first proper coloring, or None.  Exhaustive by design."""
    for candidate in itertools.product(range(colors), repeat=VERTICES):
        if all(candidate[first] != candidate[second] for first, second in edges):
            return candidate
    return None


class Report:
    def __init__(self) -> None:
        self.failures = 0

    def check(self, name: str, passed: bool, detail: str = "") -> None:
        if passed:
            print(f"PASS: {name}")
        else:
            self.failures += 1
            suffix = f" -- {detail}" if detail else ""
            print(f"FAIL: {name}{suffix}")


def default_path() -> str:
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "output", "certificate.json")
    if os.path.exists(source):
        return source
    return os.path.join(here, "certificate.json")


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description=(
            "Check a Hadwiger-Nelson Moser spindle certificate. "
            "The script uses only the Python standard library."
        )
    )
    parser.add_argument(
        "path",
        nargs="?",
        default=default_path(),
        help=(
            "JSON certificate (default: output/certificate.json in a source "
            "checkout, certificate.json beside this script in the published report)"
        ),
    )
    args = parser.parse_args(argv)

    print(f"Certificate: {os.path.abspath(args.path)}")
    try:
        with open(args.path, encoding="utf-8") as handle:
            data = json.load(handle)
    except OSError as exc:
        print(f"FAIL: cannot read the certificate: {exc}")
        print("VERDICT: FAILED")
        return 1
    except json.JSONDecodeError as exc:
        print(f"FAIL: the certificate is not valid JSON: {exc}")
        print("VERDICT: FAILED")
        return 1

    report = Report()
    if not isinstance(data, dict):
        print("FAIL: the certificate must be a JSON object")
        print("VERDICT: FAILED")
        return 1

    report.check("format name", data.get("format") == FORMAT, repr(data.get("format")))
    report.check("basis", data.get("basis") == BASIS, repr(data.get("basis")))
    report.check("four colors", data.get("colors") == COLORS, repr(data.get("colors")))

    vertices = data.get("vertices")
    if not isinstance(vertices, list) or len(vertices) != VERTICES:
        print(f"FAIL: expected {VERTICES} vertices")
        print("VERDICT: FAILED")
        return 1

    try:
        labels: list[str] = []
        points: list[Point] = []
        for vertex in vertices:
            if not isinstance(vertex, dict):
                raise ValueError("a vertex must be an object")
            label = vertex.get("label")
            if not isinstance(label, str):
                raise ValueError("a vertex label must be a string")
            labels.append(label)
            points.append(read_point(vertex))
        edges = read_edges(data.get("edges"))
        coloring = data.get("coloring")
        if (
            not isinstance(coloring, list)
            or len(coloring) != VERTICES
            or any(
                isinstance(color, bool)
                or not isinstance(color, int)
                or not 0 <= color < COLORS
                for color in coloring
            )
        ):
            raise ValueError("the coloring must have 7 entries, each a color in 0..3")
        tips = data.get("tips")
        if not isinstance(tips, list) or len(tips) != 2:
            raise ValueError("tips must be a pair of vertex indices")
        tip_a = read_index(tips[0], "tip")
        tip_b = read_index(tips[1], "tip")
        if tip_a == tip_b:
            raise ValueError("the two tips must be different vertices")
    except (KeyError, TypeError, ValueError) as exc:
        print(f"FAIL: invalid certificate: {exc}")
        print("VERDICT: FAILED")
        return 1

    report.check("7 distinct vertex labels", len(set(labels)) == VERTICES)
    report.check("7 distinct exact points", len(set(points)) == VERTICES)
    report.check("11 distinct edges", len(set(edges)) == EDGES)

    unit_flags = [is_unit_distance(points[first], points[second]) for first, second in edges]
    bad_edges = [edge for edge, good in zip(edges, unit_flags, strict=True) if not good]
    report.check(
        "all 11 edges have exact unit length",
        not bad_edges,
        f"bad edges: {bad_edges[:3]}",
    )

    all_unit_pairs = {
        (first, second)
        for first in range(VERTICES)
        for second in range(first + 1, VERTICES)
        if is_unit_distance(points[first], points[second])
    }
    report.check(
        "the 11 edges are the full unit-pair set",
        all_unit_pairs == set(edges),
        f"found {len(all_unit_pairs)} unit pairs",
    )

    report.check(
        "the 4-coloring is proper",
        all(coloring[first] != coloring[second] for first, second in edges),
    )

    three = has_coloring(edges, 3)
    report.check(
        "no proper 3-coloring exists",
        three is None,
        f"found a 3-coloring: {three}",
    )

    report.check(
        "the tips are labeled R and R'",
        {labels[tip_a], labels[tip_b]} == {"R", "R'"},
        f"{labels[tip_a]!r}, {labels[tip_b]!r}",
    )
    report.check(
        "the tips are exactly unit distance",
        is_unit_distance(points[tip_a], points[tip_b]),
    )

    print()
    if report.failures:
        print(f"VERDICT: FAILED ({report.failures} failed checks)")
        return 1
    print(f"Certificate: {VERTICES} points, {EDGES} unit edges, chromatic number 4.")
    print("This proves the plane needs at least 4 colors.")
    print("VERDICT: ALL CHECKS PASSED")
    return 0


if __name__ == "__main__":
    sys.exit(main())
