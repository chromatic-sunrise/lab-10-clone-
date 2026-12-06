# mypy: ignore-errors

import conftest
import sys

sys.path.append('generics')

import inspect

def test_pair_class_has_generic_types_1_pt() -> None:
    """ (1 pt) The `Pair` class is generic and has two generic type parameters."""
    from pair import Pair
    generic_type_1 = None
    generic_type_2 = None
    if hasattr(Pair, '__type_params__'):
        if len(Pair.__type_params__) > 0:
            generic_type_1 = Pair.__type_params__[0]
        if len(Pair.__type_params__) > 1:
            generic_type_2 = Pair.__type_params__[1]

    assert generic_type_1, "Pair class does not have any generic type parameters"
    assert generic_type_2, "Pair class does not have two generic type parameters"

def test_pair_class_has_and_initializes_correct_attributes_1_pt() -> None:
    """ (1 pt) The `Pair` class has the appropriate attributes with the appropriate types, and they're initialized to the appropriate values by the constructor."""
    from pair import Pair
    annotations = inspect.get_annotations(Pair)
    assert '_object1' in annotations
    assert '_object2' in annotations
    assert str(annotations['_object1']) == 'T1', ("expected the attribute "
                                                      "_object1 to be of the "
                                                      f"generic type T1, but got {str(annotations['_object1'])}")
    assert str(annotations['_object2']) == 'T2', ("expected the attribute "
                                                      "_object2 to be of the "
                                                      f"generic type T2, but got {str(annotations['_object2'])}")

    p = Pair[int, str](1, 'Hello')
    assert hasattr(p, '_object1'), 'After initializing p = Pair[int, str](1, \'Hello\'), expected p to have initialized attribute _object1, but it doesn\'t.'
    assert p._object1 == 1, f'After initializing p = Pair[int, str](1, \'Hello\'), expected p._object1 to be 1, but got {p._object1}.'
    assert hasattr(p, '_object2'), 'After initializing p = Pair[int, str](1, \'Hello\'), expected p to have initialized attribute _object2, but it doesn\'t.'
    assert p._object2 == 'Hello', f'After initializing p = Pair[int, str](1, \'Hello\'), expected p._object2 to be \'Hello\', but got {p._object2}.'


def test_pair_class_first_and_second_methods_1_pt() -> None:
    """ (1 pt) The `Pair` class's `first()` and `second()` methods are implemented correctly."""
    from pair import Pair
    p = Pair[int, str](1, 'Hello')
    first = p.first()
    second = p.second()

    assert first == 1, f'After initializing p = Pair[int, str](1, \'Hello\'), expected p.first() to return 1, but got {first}.'
    assert second == 'Hello', f'After initializing p = Pair[int, str](1, \'Hello\'), expected p.second() to return \'Hello\', but got {second}.'


def test_main_implemented_correctly_1_pt() -> None:
    """ (1 pt) The action items in `generics/main.py` were completed, and running `main.py` displays a message stating that no errors were detected."""
    cmd = conftest.Console("python generics/main.py", timeout=30)
    assert "No errors occurred" in cmd, "Expected python generics/main.py to display 'No errors occurred', but it didn't."
