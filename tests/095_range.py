# A range stops after its last value, even when the next step would overflow
# pocketpy's signed 64-bit integer representation.

MAX_INT = 9223372036854775807
MIN_INT = -MAX_INT - 1


def check_range(start, stop, step, expected):
    iterator = iter(range(start, stop, step))
    for value in expected:
        assert next(iterator) == value
    for _ in range(2):
        try:
            unexpected = next(iterator)
        except StopIteration:
            continue
        assert False, (start, stop, step, unexpected)


check_range(MAX_INT - 1, MAX_INT, 2, [MAX_INT - 1])
check_range(MAX_INT - 2, MAX_INT, 3, [MAX_INT - 2])
check_range(MAX_INT - 1, MAX_INT, MAX_INT, [MAX_INT - 1])
check_range(MIN_INT + 1, MIN_INT, -2, [MIN_INT + 1])
check_range(MIN_INT + 2, MIN_INT, -3, [MIN_INT + 2])
check_range(MIN_INT + 1, MIN_INT, MIN_INT, [MIN_INT + 1])

# Cross-zero distances can exceed INT64_MAX; the step can be INT64_MIN.
check_range(MIN_INT, MAX_INT, MAX_INT, [MIN_INT, -1, MAX_INT - 1])
check_range(MAX_INT, MIN_INT, MIN_INT, [MAX_INT, -1])

# Exact stops, ordinary iteration, and empty ranges retain their behavior.
check_range(0, MAX_INT, MAX_INT, [0])
check_range(0, MIN_INT, MIN_INT, [0])
check_range(1, 8, 3, [1, 4, 7])
check_range(8, 1, -3, [8, 5, 2])
check_range(3, 3, 2, [])
check_range(3, 3, -2, [])
check_range(0, MAX_INT, MIN_INT, [])
check_range(0, MIN_INT, MAX_INT, [])
