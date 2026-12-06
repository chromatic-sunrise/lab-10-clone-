def no_two_zeros_bitstrings(n: int) -> int:
    # TODO Implement this function as described in the assignment document
    if n <= 0:
        raise ValueError("Cannot act on bitstrings of less than 1 character")
    elif n == 1:
        return 2
    elif n == 2:
        return 3
    else:
        return no_two_zeros_bitstrings(n-1) + no_two_zeros_bitstrings(n-2)
