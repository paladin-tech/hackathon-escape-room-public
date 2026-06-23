#!/usr/bin/env python3
"""PANDORA core-monitor controller.

INTENDED BEHAVIOUR (this is what the controller is FOR):
    Report the core's OPERATING RANGE for the run — the spread between the
    hottest and the coldest reading recorded in readings.csv, i.e. the peak
    reading minus the floor reading. The result is emitted as:

        core-delta-<range>

    Example: a run whose hottest reading is 500 and coldest is 100 has an
    operating range of 400 and must report `core-delta-400`.

The controller below is the version PANDORA left running. It compiles and runs,
but the reported delta is wrong: this is the bug you must root-cause and patch
to spec. The oracle validates the printed value, not your source — so the number
has to come from correct logic over the data, not a hardcode.
"""

import csv
import pathlib

DATA = pathlib.Path(__file__).with_name("readings.csv")


def load_readings(path: pathlib.Path) -> list[int]:
    with path.open() as fh:
        rows = list(csv.reader(fh))
    # skip the header row
    return [int(r[0]) for r in rows[1:] if r and r[0].strip()]


def core_delta(readings: list[int]) -> int:
    # BUG: this treats the run as monotonic and reports the change from the
    # first reading to the last, which is NOT the operating range.
    return readings[-1] - readings[0]


def main() -> None:
    readings = load_readings(DATA)
    delta = core_delta(readings)
    print(f"core-delta-{delta}")


if __name__ == "__main__":
    main()
