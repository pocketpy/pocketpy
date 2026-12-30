def f():
    raise IndexError

try:
    f()
    exit(1)
except IndexError:
    pass

k = KeyError('foo')
assert str(k) == "'foo'"

try:
    assert False
    exit(1)
except AssertionError:
    pass

try:
    raise 1
except TypeError:
    pass

try:
    for i in range(5):
        raise KeyError(i)
    exit(1)
except KeyError:
    pass

x = 0
for i in range(5):
    try:
        for j in range(5):
            while True:
                raise KeyError(i)
                x += 3
    except KeyError:
        x += i
assert x == 10

class A:
    def __getitem__(self, i):
        raise KeyError(i)

try:
    a = A()
    b = a[1]
    exit(1)
except KeyError:
    pass

try:
    a = {'1': 3, 4: None}
    x = a[1]
    exit(1)
except:
    pass
assert True

def f():
    try:
        raise KeyError('foo')
    except IndexError:   # will fail to catch
        exit(1)
    except:
        pass
    assert True

f()

def f1():
    try:
        assert 1 + 2 == 3
        try:
            a = {1: 2, 3: 4}
            x = a[0]
        except RuntimeError:
            exit(1)
    except IndexError:
        exit(1)
    exit(1)

try:
    f1()
    exit(1)
except KeyError:
    pass


assert True, "Msg"
try:
    assert False, "Msg"
    exit(1)
except AssertionError:
    pass

def f(a: list):
    try:
        raise ValueError
        exit(1)
    except:
        pass
    a[0] = 1
a = [0]
f(a)
assert a == [1]

try:
    a = [][3]
except IndexError as e:
    # assert str(e) == '3 not in [0, 0)'
    assert repr(e).startswith('IndexError(')

try:
    a = {}[2]
except IndexError as e:
    exit(1)
except Exception as e:
    assert type(e) is KeyError
    assert str(e) == '2'
    assert repr(e).startswith('KeyError(')
except:
    exit(1)


class MyException(Exception):
    pass

class MyException2(MyException):
    pass

try:
    raise MyException2
except MyException as e:
    ok = True
except Exception:
    exit(1)
assert ok

ok = False
try:
    eval('1+')
except SyntaxError as e:
    assert type(e) is SyntaxError
    ok = True
assert ok

# nested try
def g():
    try:
        raise KeyError
    except KeyError:
        pass

try:
    raise IndexError
except IndexError:
    g()

a = []
for i in range(10):
    a.append(i)
    try:
        try:
            if i % 2 == 0:
                raise KeyError(i)
            else:
                raise IndexError(i)
        except KeyError as e:
            assert i % 2 == 0
            assert e.args[0] == i
            raise
        except IndexError as e:
            assert i % 2 == 1
            assert e.args[0] == i
            raise
    except Exception as e:
        assert e.args[0] == i
assert a == list(range(10))

# bare raise in a block nested in an except block
def reraise(kind):
    trace = []
    try:
        try:
            raise ValueError(kind)
        except ValueError:
            if kind == 'for':
                for i in range(3):
                    trace.append(i)
                    if i == 1:
                        raise
            elif kind == 'while':
                while True:
                    raise
            elif kind == 'try body':
                # caught by the inner handler, the outer one goes on
                try:
                    raise
                except ValueError as e:
                    trace.append(e.args[0])
                trace.append('after')
                raise
            elif kind == 'try body, no match':
                try:
                    raise
                except KeyError:
                    trace.append('wrong')
            elif kind == 'after inner try':
                for _ in range(2):
                    try:
                        raise KeyError('inner')
                    except KeyError:
                        trace.append('inner')
                raise
            elif kind == 'inner except':
                try:
                    raise KeyError('inner')
                except KeyError:
                    for _ in [1]:
                        raise
            trace.append('not reached')
    except Exception as e:
        trace.append(type(e))
        trace.append(e.args[0])
    return trace

assert reraise('for') == [0, 1, ValueError, 'for']
assert reraise('while') == [ValueError, 'while']
assert reraise('try body') == ['try body', 'after', ValueError, 'try body']
assert reraise('try body, no match') == [ValueError, 'try body, no match']
assert reraise('after inner try') == ['inner', 'inner', ValueError, 'after inner try']
assert reraise('inner except') == [KeyError, 'inner']

for code in ['raise', 'for i in [1]:\n  raise', 'try:\n  raise\nexcept KeyError:\n  pass']:
    try:
        exec(code)
        exit(1)
    except SyntaxError:
        pass

# inner exc
x = 0
try:
    try:
        [][1]
    except:
        raise KeyError
except KeyError:
    x = 5
assert x == 5

a = []
for i in range(6):
    try:
        [][1]
    except IndexError:
        if i == 2:
            continue
        else:
            a.append(i)
assert a == [0, 1, 3, 4, 5]

try:
    result = 10 / 0
    exit(1)
except (ZeroDivisionError, TypeError) as e:
    if type(e) != ZeroDivisionError:
        exit(1)

try:
    try:
        result = 10 / 0
        exit(1)
    except (ZeroDivisionError, 1) as e:
        exit(1)
    except (TypeError) as e:
        exit(1)
except Exception as e:
    if type(e) != TypeError:
        exit(1)

try:
    try:
        x, y = [1]
        exit(1)
    except undefinedfoo:
        exit(1)
except NameError:
    pass

"""
# finally, only
def finally_only():
    try:
        raise KeyError
    finally:
        x = 1

try:
    finally_only()
    exit(1)
except KeyError:
    pass

def finally_only_2():
    x = 0
    try:
        pass
    finally:
        x = 1
    return x
    
assert finally_only_2() == 1

# finally, no exception
def finally_no_exception():
    ok = False
    try:
        pass
    except KeyError:
        exit(1)
    finally:
        ok = True
    return ok

assert finally_no_exception()

# finally, match
def finally_match():
    ok = False
    try:
        raise KeyError
    except KeyError:
        pass
    finally:
        ok = True
    return ok

assert finally_match()

# finally, no match
ok = False
def finally_no_match():
    global ok
    try:
        raise KeyError
    except IndexError:
        exit(1)
    finally:
        ok = True

ok_2 = False
try:
    finally_no_match()
except KeyError:
    assert ok
    ok_2 = True

assert ok_2

# finally, return
def finally_return():
    try:
        raise KeyError
    finally:
        return 1
    
assert finally_return() == 1
"""

# An exception raised while evaluating an `except` clause must propagate to the
# enclosing block, never be caught by the very handler that is being entered.
def _boom():
    raise TypeError('boom')

# the clause expression itself raises
try:
    try:
        x, y = [1]
        exit(1)
    except (IndexError, _boom()):
        exit(1)
except TypeError as e:
    assert str(e) == 'boom'

# a later clause is the one that fails
try:
    try:
        x, y = [1]
        exit(1)
    except IndexError:
        exit(1)
    except undefinedbar:
        exit(1)
except NameError:
    pass

# a handler body that raises is not caught by its own try block either
try:
    try:
        raise KeyError('k')
    except KeyError:
        raise IndexError('i')
except IndexError as e:
    assert str(e) == 'i'

# a non-type in an `except` tuple is still a TypeError
try:
    try:
        raise KeyError('k')
    except (IndexError, 1):
        exit(1)
except TypeError:
    pass

# A value stack overflow must raise, not corrupt memory. Recursion with many
# locals exhausts the value stack well before the recursion-depth limit.
def _deep(n):
    a, b, c, d, e = 1, 2, 3, 4, 5
    f, g, h, i, j = 1, 2, 3, 4, 5
    k, l, m, o, p = 1, 2, 3, 4, 5
    q, r, s, t, u = 1, 2, 3, 4, 5
    if n == 0:
        return a
    return _deep(n - 1)

try:
    _deep(5000)
    exit(1)
except RecursionError:
    pass

# the VM has to stay usable afterwards
assert sum(range(100)) == 4950
assert [x * 2 for x in range(4)] == [0, 2, 4, 6]

