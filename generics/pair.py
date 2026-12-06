# TODO Create the Pair generic class as described in the lab document
class Pair[T1,T2]:
    _object1: T1
    _object2: T2

    def __init__(self, obj1: T1, obj2: T2) -> None:
        self._object1 = obj1
        self._object2 = obj2

    def first(self) -> T1:
        return self._object1

    def second(self) -> T2:
        return self._object2
