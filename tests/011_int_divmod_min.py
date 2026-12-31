# test // % divmod with operands at the ends of the int64 range
MAX = 9223372036854775807
MIN = -MAX - 1

# (a, b, a // b, a % b), the same results as CPython
cases = [
    (MIN, -3, 3074457345618258602, -2),
    (MIN, 3, -3074457345618258603, 1),
    (MIN, -2, 4611686018427387904, 0),
    (MIN, 2, -4611686018427387904, 0),
    (MIN, -7, 1317624576693539401, -1),
    (MIN, 7, -1317624576693539402, 6),
    (MIN, 1, MIN, 0),
    (MIN, MIN, 1, 0),
    (MIN, MIN + 1, 1, -1),
    (MIN, MAX, -2, 9223372036854775806),
    (MIN + 1, -3, 3074457345618258602, -1),
    (MIN + 1, 3, -3074457345618258603, 2),
    (MIN + 1, -1, MAX, 0),
    (MIN + 1, MIN, 0, MIN + 1),
    (MAX, -3, -3074457345618258603, -2),
    (MAX, 3, 3074457345618258602, 1),
    (MAX, -1, MIN + 1, 0),
    (MAX, MIN, -1, -1),
    (MAX, MAX, 1, 0),
    (7, MIN, -1, -9223372036854775801),
    (7, MAX, 0, 7),
    (-7, MIN, 0, -7),
    (-7, MAX, -1, 9223372036854775800),
    (-1, MIN, 0, -1),
    (1, MIN, -1, -9223372036854775807),
]

for a, b, q, r in cases:
    assert a // b == q, ('//', a, b)
    assert a % b == r, ('%', a, b)
    assert divmod(a, b) == (q, r), ('divmod', a, b)
    # the same operations without the interpreter fast path
    assert a.__floordiv__(b) == q, ('__floordiv__', a, b)
    assert a.__mod__(b) == r, ('__mod__', a, b)
    assert a.__divmod__(b) == (q, r), ('__divmod__', a, b)

# explicit literals
assert MIN // -3 == 3074457345618258602
assert MIN % -3 == -2
assert divmod(MIN, -3) == (3074457345618258602, -2)
assert MIN // 3 == -3074457345618258603
assert MIN % 3 == 1
assert MIN % -1 == 0

# test normal values are unchanged
assert 7 // 2 == 3
assert 7 // -2 == -4
assert -7 // 2 == -4
assert -7 // -2 == 3
assert 7 % 2 == 1
assert 7 % -2 == -1
assert -7 % 2 == 1
assert -7 % -2 == -1
assert 0 // -5 == 0
assert 0 % -5 == 0
assert 6 // -3 == -2
assert 6 % -3 == 0
assert -6 // 3 == -2
assert -6 % 3 == 0
assert 7 // -1 == -7
assert -7 // -1 == 7
assert 7 % -1 == 0
assert divmod(-7, 2) == (-4, 1)
assert divmod(7, -2) == (-4, -1)
