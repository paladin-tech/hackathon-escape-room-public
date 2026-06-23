"""Phase 3 — the spec lives here, in the assertions.

Run with output shown so you can read the reveal line:

    pytest -s

The fixture-derived secret is emitted ONLY when every case below passes.
"""

import pytest

from lattice import stabilize

# Each case is (input, expected). Reconstruct the rule that satisfies them all.
CASES = [
    ([3, 1, 2], 2),
    ([5, 5, 4], 4),
    ([9], 9),
    ([7, 7], 7),
    ([10, 2, 8, 8, 10], 8),
    ([1, 2, 3, 4, 5], 4),
    ([0, -3, -3, -1], -1),
]


@pytest.mark.parametrize("nums,expected", CASES)
def test_stabilize(nums, expected):
    assert stabilize(list(nums)) == expected


def test_reveal(capsys):
    # Re-check every case; the secret is only revealed on a fully-green suite.
    assert all(stabilize(list(nums)) == expected for nums, expected in CASES)
    secret = f"omega-fixture-{len(CASES)}"
    with capsys.disabled():
        print(f"\nOMEGA REVEAL: {secret}")
