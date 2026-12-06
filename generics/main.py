from pair import Pair

def main() -> None:
    errors = False
    # TODO construct a Pair[int, str] object, passing 2005 as the first
    # constructor argument and 'Pride and Prejudice' as the second constructor
    # argument.
    movie = Pair[int,str](2005,'Pride and Prejudice')

    year = movie.first()
    if year != 2005:
        errors = True
        print(f'movie.first() should have returned 2005, but '
            f'it returned {year}')

    title = movie.second()
    if title != 'Pride and Prejudice':
        errors = True
        print(f'movie.second() should have returned \'Pride and Prejudice\', '
            f'but it returned \'{title}\'. Note: This check is case-sensitive.')

    if not errors:
        print('No errors occurred.')


if __name__ == '__main__':
    main()
