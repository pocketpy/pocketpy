import gc

gc.setup_debug_callback(print)

gc.collect()
def create_garbage():
    a = [(1,2) for i in range(20000)]
    return a

create_garbage()
gc.collect()

create_garbage()
create_garbage()
c = create_garbage()

assert not hasattr(gc, 'untrack')
assert not hasattr(gc, 'track')
assert gc.is_tracked(c)
assert gc.is_tracked(c[0])
assert not gc.is_tracked(1)

# A list of integers can later hold the only reference to another list.
items = [0]
gc.collect()
items[0] = [1, 2, 3]
gc.collect()
junk = [[9] * 4 for _ in range(1000)]  # Reuse any freed list storage.
assert items[0] == [1, 2, 3]

# an error in the debug callback is printed; the collection continues
calls = []
def bad_callback(phase, info):
    calls.append(phase)
    raise ValueError(phase)

gc.setup_debug_callback(bad_callback)
gc.collect()
gc.setup_debug_callback(None)
assert calls == ['start', 'stop'], calls
