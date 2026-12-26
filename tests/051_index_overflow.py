def expect_index_error(fn):
    try:
        fn()
    except IndexError:
        return
    raise AssertionError("expected IndexError")


INT64_MAX = 9223372036854775807
INT64_MIN = -9223372036854775807 - 1

# Indices outside the C int range must not be truncated.
big_indices = [2**31, 2**32, 2**32 + 1, -2**31 - 1, -2**32, -2**32 - 1, INT64_MAX, INT64_MIN]

for seq in [[0, 1, 2], (0, 1, 2), 'abc', b'abc']:
    for i in big_indices:
        expect_index_error(lambda: seq[i])

a = [0, 1, 2]
for i in big_indices:
    def setitem():
        a[i] = 9
    def delitem():
        del a[i]
    expect_index_error(setitem)
    expect_index_error(delitem)
    expect_index_error(lambda: a.pop(i))
assert a == [0, 1, 2]

a = [0, 1, 2]
a.insert(2**32, 'x')
assert a == [0, 1, 2, 'x']
a.insert(INT64_MAX, 'y')
assert a == [0, 1, 2, 'x', 'y']
a.insert(-2**32, 'z')
assert a == ['z', 0, 1, 2, 'x', 'y']
a.insert(INT64_MIN, 'w')
assert a == ['w', 'z', 0, 1, 2, 'x', 'y']

# Slice bounds outside the C int range are clamped, not truncated.
assert 'abcd'[1:INT64_MAX] == 'bcd'
assert 'abcd'[1:2**32] == 'bcd'
assert 'abcd'[INT64_MIN:2] == 'ab'
assert 'abcd'[-2**32:2] == 'ab'
assert 'abcd'[2**32:] == ''
assert 'abcd'[:-2**32] == ''
assert 'abcd'[INT64_MAX::-1] == 'dcba'
assert 'abcd'[2::INT64_MIN] == 'c'
assert 'abcd'[:INT64_MIN:-1] == 'dcba'

for seq, conv in [([0, 1, 2, 3], list), ((0, 1, 2, 3), tuple), ('0123', str), (b'\x00\x01\x02\x03', bytes)]:
    assert seq[1:INT64_MAX] == seq[1:]
    assert seq[INT64_MIN:2] == seq[:2]
    assert seq[2**32:] == seq[4:]
    assert seq[:-2**32] == seq[:0]
    assert seq[::2**32 + 1] == seq[:1]
    assert seq[::INT64_MAX] == seq[:1]
    assert seq[::-2**32 - 1] == seq[3:]
    assert seq[::INT64_MIN] == seq[3:]
    assert seq[1::2**32] == seq[1:2]
    assert seq[INT64_MAX:INT64_MIN:-1] == seq[::-1]

a = [0, 1, 2, 3]
del a[1:2**32]
assert a == [0]
a = [0, 1, 2, 3]
del a[INT64_MIN:2]
assert a == [2, 3]

# Small indices and slices are unaffected.
a = [0, 1, 2, 3]
assert a[0] == 0 and a[3] == 3 and a[-1] == 3 and a[-4] == 0
expect_index_error(lambda: a[4])
expect_index_error(lambda: a[-5])
assert a[1:3] == [1, 2]
assert a[::2] == [0, 2]
assert a[::-1] == [3, 2, 1, 0]
assert a[::-3] == [3, 0]
assert a[-3:-1] == [1, 2]
assert 'abcd'[-1] == 'd'
assert b'abcd'[-1] == 100
assert (0, 1, 2)[-3] == 0
