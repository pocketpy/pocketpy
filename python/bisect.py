"""Bisection algorithms."""

def insort_right(a, x, lo=0, hi=None, key=None):
    """Insert item x in list a, and keep it sorted assuming a is sorted.

    If x is already in a, insert it to the right of the rightmost x.

    Optional args lo (default 0) and hi (default len(a)) bound the
    slice of a to be searched.

    If supplied, key is used for comparisons; x itself is inserted.
    """

    probe = x if key is None else key(x)
    lo = bisect_right(a, probe, lo, hi, key=key)
    a.insert(lo, x)

def bisect_right(a, x, lo=0, hi=None, key=None):
    """Return the index where to insert item x in list a, assuming a is sorted.

    The return value i is such that all e in a[:i] have e <= x, and all e in
    a[i:] have e > x.  So if x already appears in the list, a.insert(x) will
    insert just after the rightmost x already there.

    Optional args lo (default 0) and hi (default len(a)) bound the
    slice of a to be searched.

    If supplied, key is applied to the list elements. x is already a key.
    """

    if lo < 0:
        raise ValueError('lo must be non-negative')
    if hi is None:
        hi = len(a)
    while lo < hi:
        mid = (lo+hi)//2
        middle = a[mid] if key is None else key(a[mid])
        if x < middle: hi = mid
        else: lo = mid+1
    return lo

def insort_left(a, x, lo=0, hi=None, key=None):
    """Insert item x in list a, and keep it sorted assuming a is sorted.

    If x is already in a, insert it to the left of the leftmost x.

    Optional args lo (default 0) and hi (default len(a)) bound the
    slice of a to be searched.

    If supplied, key is used for comparisons; x itself is inserted.
    """

    probe = x if key is None else key(x)
    lo = bisect_left(a, probe, lo, hi, key=key)
    a.insert(lo, x)


def bisect_left(a, x, lo=0, hi=None, key=None):
    """Return the index where to insert item x in list a, assuming a is sorted.

    The return value i is such that all e in a[:i] have e < x, and all e in
    a[i:] have e >= x.  So if x already appears in the list, a.insert(x) will
    insert just before the leftmost x already there.

    Optional args lo (default 0) and hi (default len(a)) bound the
    slice of a to be searched.

    If supplied, key is applied to the list elements. x is already a key.
    """

    if lo < 0:
        raise ValueError('lo must be non-negative')
    if hi is None:
        hi = len(a)
    while lo < hi:
        mid = (lo+hi)//2
        middle = a[mid] if key is None else key(a[mid])
        if middle < x: lo = mid+1
        else: hi = mid
    return lo

# Create aliases
bisect = bisect_right
insort = insort_right
