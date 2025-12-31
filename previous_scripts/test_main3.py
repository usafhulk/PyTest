# ...existing code...
"""Test module for main3.is_prime.

This module contains parametrized pytest cases that validate the correctness
of the `is_prime` function for a set of representative integers, including
edge cases (1, 2), small primes and composites, and a few larger values.

Assumptions and notes:
- The function under test (is_prime) accepts a single integer and returns a boolean indicating primality.
- Tests are pure and have no side effects.
"""
import pytest
from main3 import is_prime  # function under test

# Parametrized test cases:
# - num: integer input to is_prime
# - expected: boolean expected result (True if prime, False otherwise)
@pytest.mark.parametrize("num, expected", [
    (1, False),   # 1 is not prime
    (2, True),    # smallest prime
    (3, True),    # prime
    (4, False),   # composite (2*2)
    (17, True),   # prime
    (18, False),  # composite (2*9)
    (19, True),   # prime
    (25, False),  # composite (5*5)
])
def test_is_prime(num, expected):
    """Assert is_prime returns the expected boolean for given input.

    Parameters
    ----------
    num : int
        The integer to test for primality.
    expected : bool
        Expected result; True if num should be prime, False otherwise.

    This test relies on deterministic behavior from is_prime and exercises
    common edge cases (1 and 2), small primes/composites, and a few larger
    composites to provide reasonable coverage without changing behavior.
    """
    # Compare actual result from is_prime to the expected boolean.
    assert is_prime(num) == expected  # compare actual to expected
# ...existing code...