# test reduce

from functools import reduce, partial

# test reduce
assert reduce(lambda x, y: x + y, [1, 2, 3, 4, 5]) == 15
assert reduce(lambda x, y: x * y, [1, 2, 3, 4, 5]) == 120
assert reduce(lambda x, y: x * y, [1, 2, 3, 4, 5], 10) == 1200

# test partial
def add(a, b):
    return a + b

add_1 = partial(add, 1)

assert add_1(2) == 3
assert add_1(3) == 4

def sub(a, b=1):
    return a - b

sub_10 = partial(sub, b=10)
assert sub_10(20) == 10
assert sub_10(30) == 20

# test lru_cache
from functools import lru_cache
miss_keys = []

@lru_cache(maxsize=3)
def test_f(x: int):
    miss_keys.append(x)
    return x

assert test_f(1) == 1 and miss_keys == [1]
# [1]
assert test_f(2) == 2 and miss_keys == [1, 2]
# [1, 2]
assert test_f(3) == 3 and miss_keys == [1, 2, 3]
# [1, 2, 3]
assert test_f(1) == 1 and miss_keys == [1, 2, 3]
# [2, 3, 1]
assert test_f(2) == 2 and miss_keys == [1, 2, 3]
# [3, 1, 2]
assert test_f(4) == 4 and miss_keys == [1, 2, 3, 4]
# [1, 2, 4]
assert test_f(3) == 3 and miss_keys == [1, 2, 3, 4, 3]
# [2, 4, 3]
assert test_f(2) == 2 and miss_keys == [1, 2, 3, 4, 3]
# [4, 3, 2]
assert test_f(5) == 5 and miss_keys == [1, 2, 3, 4, 3, 5]
# [3, 2, 5]
assert test_f(3) == 3 and miss_keys == [1, 2, 3, 4, 3, 5]
# [2, 5, 3]
assert test_f(1) == 1 and miss_keys == [1, 2, 3, 4, 3, 5, 1]
# [5, 3, 1]

# Reusing a decorator keeps each function's cached results and eviction separate.
decorate = lru_cache(maxsize=1)
cache_calls = []

@decorate
def increment(n):
    cache_calls.append(('increment', n))
    return n + 1

@decorate
def double(n):
    cache_calls.append(('double', n))
    return n * 2

assert increment(3) == 4
assert double(3) == 6
assert double(5) == 10
assert increment(3) == 4
assert cache_calls == [('increment', 3), ('double', 3), ('double', 5)]

# A nonpositive capacity disables caching and does not require hashable arguments.
for capacity in (0, -1):
    uncached_calls = []

    @lru_cache(maxsize=capacity)
    def uncached(value):
        uncached_calls.append(value)
        return len(uncached_calls)

    assert uncached(42) == 1
    assert uncached(42) == 2
    assert uncached([]) == 3
