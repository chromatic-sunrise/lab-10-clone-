<!--IMPORTANT NOTE TO SELF: Since week 9 is often Thanksgiving week during fall
    term, it's usually pushed back to week 10, in which case this lab never
    takes place.-->

# Lab 10: Generics and Recursion 

## (4 pts) Part 1: Generics

In this part of the lab, you’ll be implementing your own custom Pair
generic class, which represents an immutable (constant) pair of
heterogeneous values. Complete the following steps in the generics directory
(which comes with the starter code):

1. In `pair.py`, create a generic class named `Pair`.
   - It must have two generic type parameters, `T1` and `T2`. They should not
     have any upper bounds (i.e., no constraints on the generic type arguments
     that might be supplied to them).
     
     > **Tip:**
       If a generic class needs two or more generic type parameters, they can
       be separated by
       commas within the square brackets (e.g.,
       `class MyClass[T1, T2, T3, T4]:`).
       Same goes for the generic type arguments when actual types are specified
       later on (e.g., in `main.py`).
   - It must have an attribute named `_object1` of type `T1`
   - It must have an attribute named `_object2` of type `T2`
   - It must have a constructor with two parameters, one of type `T1` and the
     other of type `T2`. The constructor must initialize `_object1` and
     `_object2` to the values of the respective parameters.
   - It must have a method named `first` that simply returns the value of the
     `_object1` attribute.
   - It must have a method named `second` that simply returns the value of the
     `_object2` attribute.

2. Complete the remaining action items outlined by the `# TODO` comments in
   `main.py`.

When you're done, running `python main.py` should print a message stating
that no errors occurred, and the unit tests should pass.

## (5 pts) Part 2: Recursion

Context: A **bitstring** is simply a sequence of zeros and ones.
For example, `001011` is a bitstring.

In the recursion directory, open `bitstring.py` and complete the
`no_two_zeros_bitstrings` function. It has a single integer parameter `n`.
Its goal is to compute and return the number of possible bitstrings of
length `n` that do not have two consecutive zeros anywhere within them
(i.e., that do not have two zeros in a row, anywhere).
If `n` is less than or equal to zero, it should raise a `ValueError`.

Here are some examples to make sure you understand the objective:

**Example 1**: If `n` is 1, then the function should return 2 because there are
2 possible bitstrings of length 1 that have no two consecutive zeros:
`0`, and `1`.

**Example 2**: If `n` is 2, then the function should return 3 because there are
3 possible bitstrings of length 2 that have no two consecutive zeros:
1. `01`
2. `10`
3. `11`

Notice that `00` is not an option since it has two consecutive zeros.

**Example 3**: If `n` is 3, then the function should return 5 because there are
5 possible bitstrings of length 3 that have no two consecutive zeros:
1. `010`
2. `011`
3. `101`
4. `110`
5. `111`

**Example 4**: If `n` is 4, then the function should return 8 because there are
8 possible bitstrings of length 4 that have no two consecutive zeros:
1. `0101`
2. `0110`
3. `0111`
4. `1010`
5. `1011`
6. `1101`
7. `1110`
8. `1111`

Note that this function does not have to print out all the possible
bitstrings of length n with no two consecutive
zeros; it only has to compute and return the number of such bitstrings.

**Your implementation must be recursive.**

> [!TIP]
  Consider that the first bit in a bitstring must be either a 0 or a 1.
  If it's a 0, how many possibilities are there for the remaining `n-1` bits?
  If it's a 1, how many possibilities are there for the remaining `n-1` bits?
  How can you compute these values, and then put them together to compute
  the final answer?

When you’re done, running `mypy --strict .` (including the period) from within
the recursion directory should produce no errors, and the unit tests should
pass.

## Unit tests

Your program should pass
the unit tests that come with this repository. The TAs will run these
tests to compute a grade. You can run them yourself by running the following
shell command in your terminal within your project's directory:

`python -m pytest tests`

## Rubric
The rubric for this lab is as follows:

- (1 pt) Mypy reports no errors when run in strict mode.
- (1 pt) The `Pair` class is generic and has two generic type parameters.
- (1 pt) The `Pair` class has the appropriate attributes with the
  appropriate types, and they're initialized to the appropriate values by
  the constructor.
- (1 pt) The `Pair` class's `first()` and `second()` methods are implemented
  correctly.
- (1 pt) The action items in `generics/main.py` were completed, and running
  `main.py` displays a message stating that no errors were detected.
- (1 pt) The `no_two_zeros_bitstrings()` function has at least one recursive
  call
- (1 pt) The `no_two_zeros_bitstrings()` function has one or more if statements
  to handle base cases.
- (1 pt) The `no_two_zeros_bitstrings()` function returns the correct answers
  for small values of `n` (between 1 and 5).
- (1 pt) The `no_two_zeros_bitstrings()` function returns the correct answers
  for larger values of `n` (between 6 and 20).
- (1 pt) The `no_two_zeros_bitstrings()` function raises a `ValueError` for
  values of `n` less than or equal to 0.

Possible penalties:

- (-1 pt) for any violations of the course’s style and design guide. If there
  are multiple violations, you will only be penalized -1 pt total.

  As a reminder, here's a summary of the rules:

  - Single Responsibility Principle (SRP) proxy: A
    function shouldn't have more
    than 15 logical lines of code.
  - Don't Repeat Yourself (DRY) principle: Don't copy and paste the same block
    of code several times. Instead, move it into a function and just call the
    function several times.
  - Don't use global variables (global constants, which aren't modified during
    the program's runtime after initialization, are okay).
  - A line of code shouldn't be longer than 80 characters.
  - If your code is very hard to understand, explain it with adjacent comments.

## Submitting your work

Before you leave, save your work by running `save-assignment-work` from within
your repository's directory, then show your work to a TA to get checked off.

# Acknowledgements
author: Alexander Guyer (<guyera@oregonstate.edu>), CS 162
