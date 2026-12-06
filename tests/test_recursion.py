# mypy: ignore-errors

import sys
sys.path.append('recursion')

import pytest

'''
'''

EXPECTED_COUNTS = [2, 3, 5, 8, 13, 21, 34, 55, 89, 144, 233, 377, 610, 987, 1597, 2584, 4181, 6765, 10946, 17711]

def test_bitstrings_no_two_zeros_bitstrings_is_recursive_1_pt() -> None:
    """ (1 pt) The `no_two_zeros_bitstrings()` function has at least one recursive call"""
    import bitstrings

    function_calls = bitstrings.no_two_zeros_bitstrings.__code__.co_names
    assert 'no_two_zeros_bitstrings' in function_calls, "Expected no_two_zeros_bitstrings() to call itself, but it doesn't"


def test_bitstrings_no_two_zeros_bitstrings_handles_at_least_one_base_case_1_pt() -> None:
    """ (1 pt) The `no_two_zeros_bitstrings()` function has one or more if statements to handle base cases."""
    import bitstrings

    try:
        function_calls = bitstrings.no_two_zeros_bitstrings.__code__.co_names
        assert 'no_two_zeros_bitstrings' in function_calls, "Expected no_two_zeros_bitstrings() to call itself, but it doesn't"

        bitstrings.no_two_zeros_bitstrings(1)
    except RecursionError:
        pytest.fail("no_two_zeros_bitstrings(1) encountered infinite recursion")


def test_bitstrings_no_two_zeros_bitstrings_works_for_one_to_five_1_pt() -> None:
    """ (1 pt) The `no_two_zeros_bitstrings()` function returns the correct answers for small values of `n` (between 1 and 5)."""
    import bitstrings

    try:
        for i in range(1, 6):
            assert bitstrings.no_two_zeros_bitstrings(i) == EXPECTED_COUNTS[i-1], f'Expected no_two_zeros_bitstrings({i}) to return {EXPECTED_COUNTS[i-1]}, but it didn\'t'
    except RecursionError:
        pytest.fail("no_two_zeros_bitstrings() encountered infinite recursion")


def test_bitstrings_no_two_zeros_bitstrings_works_for_all_values_up_to_twenty_1_pt() -> None:
    """ (1 pt) The `no_two_zeros_bitstrings()` function returns the correct answers for larger values of `n` (between 6 and 20)."""
    import bitstrings

    try:
        for i in range(5, 21):
            assert bitstrings.no_two_zeros_bitstrings(i) == EXPECTED_COUNTS[i-1], f'Expected no_two_zeros_bitstrings({i}) to return {EXPECTED_COUNTS[i-1]}, but it didn\'t'
    except RecursionError:
        pytest.fail("no_two_zeros_bitstrings() encountered infinite recursion")


def test_bitstrings_raises_error_for_non_positive_values_1_pt() -> None:
    """ (1 pt) The `no_two_zeros_bitstrings()` function raises a `ValueError` for values of `n` less than or equal to 0."""
    import bitstrings

    with pytest.raises(ValueError):
        bitstrings.no_two_zeros_bitstrings(-1)
