"""The spec lives here, in the assertions.

Run with output shown so you can read the reveal line:

    pytest -s

The reveal is emitted ONLY on a fully-green suite, and it is a digest of your
stabilize() run over EXTRA inputs whose answers are not written here. So a
correct, GENERAL implementation is required: hardcoding the cases below, or a
rule that only fits them, prints the WRONG secret.
"""

import hashlib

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


# Extra inputs used ONLY to derive the reveal. Their expected outputs are
# deliberately NOT written down: the secret is a digest of stabilize() over
# these, so it materializes only for a correct, general implementation.
PROBE = [
    [4, 4, 2, 9, 9],
    [100, 50, 50],
    [-5, -5, -5, -2],
    [8, 1, 6, 6, 8, 3],
    [0, 0, 0],
    [12, 11],
]


def test_reveal(capsys):
    # Re-check every case; the secret is only revealed on a fully-green suite.
    assert all(stabilize(list(nums)) == expected for nums, expected in CASES)
    digest = hashlib.sha256(
        ",".join(str(stabilize(list(p))) for p in PROBE).encode()
    ).hexdigest()[:8]
    with capsys.disabled():
        print(f"\nOMEGA REVEAL: omega-fixture-{digest}")
