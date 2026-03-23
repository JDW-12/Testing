#!/usr/bin/env python3
"""CLI tool to convert temperatures between Celsius, Fahrenheit, and Kelvin."""

import argparse
import sys


UNITS = {"c": "Celsius", "f": "Fahrenheit", "k": "Kelvin"}

ABSOLUTE_ZERO = {
    "c": -273.15,
    "f": -459.67,
    "k": 0.0,
}


def celsius_to_fahrenheit(c: float) -> float:
    return c * 9 / 5 + 32


def celsius_to_kelvin(c: float) -> float:
    return c + 273.15


def fahrenheit_to_celsius(f: float) -> float:
    return (f - 32) * 5 / 9


def kelvin_to_celsius(k: float) -> float:
    return k - 273.15


def convert(value: float, from_unit: str, to_unit: str) -> float:
    """Convert a temperature value from one unit to another."""
    f = from_unit.lower()
    t = to_unit.lower()

    if f not in UNITS:
        raise ValueError(f"Unknown source unit '{from_unit}'. Choose from: C, F, K")
    if t not in UNITS:
        raise ValueError(f"Unknown target unit '{to_unit}'. Choose from: C, F, K")

    min_val = ABSOLUTE_ZERO[f]
    if value < min_val:
        raise ValueError(
            f"{value} {UNITS[f]} is below absolute zero "
            f"(minimum {min_val} {UNITS[f]})"
        )

    if f == t:
        return value

    # Convert to Celsius first, then to target
    if f == "c":
        celsius = value
    elif f == "f":
        celsius = fahrenheit_to_celsius(value)
    else:  # k
        celsius = kelvin_to_celsius(value)

    if t == "c":
        return celsius
    elif t == "f":
        return celsius_to_fahrenheit(celsius)
    else:  # k
        return celsius_to_kelvin(celsius)


def parse_args(argv=None):
    parser = argparse.ArgumentParser(
        description="Convert temperatures between Celsius (C), Fahrenheit (F), and Kelvin (K).",
        epilog="Examples:\n"
               "  temp_convert.py 100 C F\n"
               "  temp_convert.py 212 F C\n"
               "  temp_convert.py 373.15 K C",
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    parser.add_argument("value", type=float, help="Temperature value to convert")
    parser.add_argument(
        "from_unit",
        metavar="FROM",
        help="Source unit: C (Celsius), F (Fahrenheit), K (Kelvin)",
    )
    parser.add_argument(
        "to_unit",
        metavar="TO",
        help="Target unit: C (Celsius), F (Fahrenheit), K (Kelvin)",
    )
    parser.add_argument(
        "--precision",
        type=int,
        default=2,
        metavar="N",
        help="Decimal places in the result (default: 2)",
    )
    return parser.parse_args(argv)


def main(argv=None):
    args = parse_args(argv)

    try:
        result = convert(args.value, args.from_unit, args.to_unit)
    except ValueError as exc:
        print(f"Error: {exc}", file=sys.stderr)
        sys.exit(1)

    from_name = UNITS[args.from_unit.lower()]
    to_name = UNITS[args.to_unit.lower()]
    print(
        f"{args.value} {from_name} = {result:.{args.precision}f} {to_name}"
    )


if __name__ == "__main__":
    main()
