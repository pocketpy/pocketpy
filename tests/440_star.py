def f(a, b, *args):
    return a + b + sum(args)

assert f(1, 2, 3, 4) == 10

a = [5, 6, 7, 8]
assert f(*a) == 26

def g(*args):
    return f(*args)

assert g(1, 2, 3, 4) == 10
assert g(*a) == 26

def f(a, b, *args, c=16):
    return a + b + sum(args) + c

assert f(1, 2, 3, 4) == 26
assert f(1, 2, 3, 4, c=32) == 42

assert f(*a, c=-26) == 0


a, b = 1, 2
a, b = b, a
assert a == 2
assert b == 1

a, *b = 1, 2, 3, 4
assert a == 1
assert b == [2, 3, 4]

a, *b = [1]
assert a == 1
assert b == []

# test perfect forwarding
def f0(a, b, *args):
    return a + b + sum(args)

x = f0(1, 2, 3, 4)
assert x == 10

a = [1, 2, 3, 4]
x = f0(*a)
assert x == 10

def f1(a):
    return a

try:
    x = f1(*[1, 2, 3, 4])
    exit(1)
except TypeError:
    pass


def g(*args, **kwargs):
    return args, kwargs

def f(a, b, *args, c=1, **kwargs):
    return g(a, b, *args, c=c, **kwargs)

args, kwargs = f(1, 2, 3, 4, c=5, d=6, e=-6.0)
assert args == (1, 2, 3, 4)
assert kwargs == {'c': 5, 'd': 6, 'e': -6.0}
# test the order of assignment (from left to right)
a = [0, 0]
a[0], a[0] = 1, 2
assert a == [2, 0]

c, c = 5, 6
assert c == 6

x = [2, 0, 1]
i = 0
i, x[i] = x[i], i
assert i == 2
assert x == [2, 0, 0]

x = [0, 0, 0]
i, x[i] = [1, 5]
assert x == [0, 5, 0]

# starred target
x = [0, 0, 0]
i, x[i], *x[0] = 2, 7, 8, 9
assert i == 2
assert x == [[8, 9], 0, 7]

# nested targets
x = [0, 0, 0]
i, (i, x[i]), x[0] = 1, (2, 3), 4
assert i == 2
assert x == [4, 0, 3]

# for loop and comprehension
for i, i in [(1, 2), (3, 4)]:
    pass
assert i == 4
assert [i for i, i in [(1, 2), (3, 4)]] == [2, 4]

# local variables
def f():
    x = [0, 0]
    i, x[i] = 1, 2
    i, i = 3, 4
    return i, x
assert f() == (4, [0, 2])

# targets on the left are stored even if a later one fails
x = [0]
try:
    x[0], x[5], x[0] = 1, 2, 3
    exit(1)
except IndexError:
    pass
assert x == [1]

# unpack vectors
from vmath import vec2, vec3, vec2i, vec3i
a, b = vec2(1.0, 2.0)
assert (a, b) == (1.0, 2.0)
a, b, c = vec3(1.0, 2.0, 3.0)
assert (a, b, c) == (1.0, 2.0, 3.0)
a, b = vec2i(1, 2)
assert (a, b) == (1, 2)
a, b, c = vec3i(1, 2, 3)
assert (a, b, c) == (1, 2, 3)

# reverse a linked list in place
class Node:
    def __init__(self, val, next):
        self.val = val
        self.next = next

prev, cur = None, Node(1, Node(2, Node(3, None)))
while cur is not None:
    prev, cur.next, cur = cur, prev, cur.next

res = []
while prev is not None:
    res.append(prev.val)
    prev = prev.next
assert res == [3, 2, 1]
