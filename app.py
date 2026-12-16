"""Solar-botDune: a small, offline solar yield calculator."""

import argparse
import json
import math


def estimate_kwh(capacity_kw, sun_hours, loss_percent=14.0):
    """Estimate daily energy from capacity and peak-sun-hours."""
    values = (capacity_kw, sun_hours, loss_percent)
    if not all(math.isfinite(value) for value in values):
        raise ValueError("inputs must be finite")
    if capacity_kw <= 0:
        raise ValueError("capacity must be greater than zero")
    if not 0 <= sun_hours <= 24:
        raise ValueError("sun hours must be between 0 and 24")
    if not 0 <= loss_percent <= 100:
        raise ValueError("loss percent must be between 0 and 100")
    # Subtract before dividing to retain precision near total losses.
    remaining_fraction = (100 - loss_percent) / 100
    energy = capacity_kw * (sun_hours * remaining_fraction)
    if not math.isfinite(energy):
        raise ValueError("estimated energy exceeds numeric limits")
    # Negative zero is valid input, but a zero yield should have no sign.
    return 0.0 if energy == 0 else energy


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__, allow_abbrev=False)
    parser.add_argument("--capacity-kw", type=float, required=True)
    parser.add_argument("--sun-hours", type=float, required=True)
    parser.add_argument("--loss-percent", type=float, default=14.0)
    args = parser.parse_args(argv)
    try:
        energy = estimate_kwh(
            args.capacity_kw, args.sun_hours, args.loss_percent
        )
    except ValueError as exc:
        parser.error(str(exc))
    print(json.dumps({"daily_kwh": round(energy, 3)}, allow_nan=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
