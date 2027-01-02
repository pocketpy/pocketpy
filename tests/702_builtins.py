assert round(23.2) == 23
assert round(23.8) == 24
assert round(-23.2) == -23
assert round(-23.2, 0) == -23.0
assert round(-23.8) == -24
assert round(23.2, 0) == 23.0
assert round(23.8, 0) == 24.0
assert round(-23.2, 0) == -23.0
assert round(-23.8, 0) == -24.0
# round with precision
assert round(23.2, 1) == 23.2
assert round(23.8, 1) == 23.8
assert round(-23.2, 1) == -23.2
assert round(-23.8, 1) == -23.8
assert round(3.14159, 4) == 3.1416
assert round(3.14159, 3) == 3.142
assert round(3.14159, 2) == 3.14
assert round(3.14159, 1) == 3.1
assert round(3.14159, 0) == 3
assert round(-3.14159, 4) == -3.1416
assert round(-3.14159, 3) == -3.142
assert round(-3.14159, 2) == -3.14
assert round(-3.14159, 1) == -3.1
assert round(-3.14159, 0) == -3
assert round(11, 0) == 11
assert round(11, 1) == 11
assert round(11, 234567890) == 11

a = [1,2,3,-1]
assert sorted(a) == [-1,1,2,3]
assert sorted(a, reverse=True) == [3,2,1,-1]

assert abs(0) == 0
assert abs(1.0) == 1.0
assert abs(-1.0) == 1.0
assert abs(1) == 1
assert abs(-1) == 1

assert any([1])
assert any([1,False,True])
assert not any([])
assert not any([False])

assert all([])
assert all([True])
assert all([True, 1])
assert not all([False])
assert not all([True, False])
assert not all([False, False])

assert list(enumerate([1,2,3])) == [(0,1), (1,2), (2,3)]
assert list(enumerate([1,2,3], 1)) == [(1,1), (2,2), (3,3)]
# filter() with None keeps the truthy items
class _Empty:
    def __len__(self):
        return 0
_e = _Empty()
assert list(filter(None, [0, 1, '', 'a', [], [2], None, False, True, 0.0, _e])) == [1, 'a', [2], True]
assert list(filter(None, [])) == []
assert list(filter(None, iter([0, 3, 0]))) == [3]
assert list(filter(lambda x: x > 1, [1, 2, 3])) == [2, 3]

assert next(zip(), None) is None
assert list(zip([1, 2])) == [(1,), (2,)]
assert list(zip([1, 2], [3])) == [(1, 3)]


def add_map_values(a, b, c):
    return a + b + c


assert list(map(add_map_values, range(3), iter([10, 20]), (100, 200, 300))) == [110, 221]
assert list(map(lambda a, b: a + b, [], [1])) == []
assert list(map(lambda x: x * 2, [1, 2])) == [2, 4]
