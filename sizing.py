"""Estimate continuous fin counts and compare the two archived HSPICE runs."""

import argparse
import csv
from dataclasses import dataclass
from decimal import Decimal
import math
from pathlib import Path


MEASUREMENTS = Path(__file__).resolve().parent / "data" / "measurements.csv"
G_INV, G_NAND3, G_NOR2 = 1.0, 2.0, 1.5
PARASITIC_DELAY = 1 + 3 + 2


@dataclass(frozen=True)
class Sizing:
    """Equal stage effort, normalized delay, and per-device fin targets."""

    effort: float
    delay_tau: float
    nand3_p: float
    nand3_n: float
    nor2_p: float
    nor2_n: float


def size_path(load: float, unit_fins: int = 8) -> Sizing:
    """Size a branch-free path for a load expressed in input inverter units."""
    if not math.isfinite(load) or load <= 0:
        raise ValueError("Load must be finite and positive.")
    if not isinstance(unit_fins, int) or unit_fins < 1:
        raise ValueError("Unit fins must be a positive integer.")

    path_effort = G_INV * G_NAND3 * G_NOR2 * load
    effort = path_effort ** (1 / 3)
    # Capacitances are per switching input, in unit inverter equivalents.
    nand_cap = effort / G_INV
    nor_cap = nand_cap * effort / G_NAND3
    nand_p = unit_fins * nand_cap / G_NAND3
    nor_n = unit_fins * nor_cap / G_NOR2
    return Sizing(effort, PARASITIC_DELAY + 3 * effort,
                  nand_p, 3 * nand_p, 2 * nor_n, nor_n)


def compare_runs() -> tuple[Decimal, Decimal]:
    """Return the measured B-to-A delay reduction in ps and percent."""
    with MEASUREMENTS.open(encoding="utf-8", newline="") as stream:
        delays = {row["case"]: Decimal(row["tphl_ps"])
                  for row in csv.DictReader(stream)}
    difference = delays["B"] - delays["A"]
    return difference, 100 * difference / delays["B"]


def main() -> None:
    """Print analytical predictions separately from archived measurements."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--load", type=float, nargs="+", default=[15, 25],
                        help="Load ratios to calculate (default 15 25)")
    parser.add_argument("--unit-fins", type=int, default=8,
                        help="Fins per input inverter device (default 8)")
    args = parser.parse_args()
    print("Continuous sizing | fins per device | delay in tau")
    print(" Load     Effort    Delay    NAND3 P/N       NOR2 P/N")
    for load in args.load:
        try:
            result = size_path(load, args.unit_fins)
        except ValueError as error:
            parser.error(str(error))
        print(f"{load:5g}x    {result.effort:6.4f}   {result.delay_tau:6.3f}"
              f"   {result.nand3_p:6.2f}/{result.nand3_n:5.2f}"
              f"    {result.nor2_p:6.2f}/{result.nor2_n:5.2f}")

    delta, percent = compare_runs()
    print("\nArchived measurements | independent of the load argument")
    print(f"Case A reduced delay by {delta:.3f} ps ({percent:.2f}%) vs. B.")


if __name__ == "__main__":
    main()
