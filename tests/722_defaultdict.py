from collections import defaultdict


def assert_missing(mapping, key):
    before = list(mapping.items())
    raised = False
    try:
        mapping[key]
    except KeyError as error:
        assert error.args == (key,)
        raised = True
    assert raised, 'missing key did not raise KeyError'
    assert list(mapping.items()) == before


# The default factory is optional, and None means ordinary dict lookups.
mapping = defaultdict()
assert mapping.default_factory is None
assert_missing(mapping, 'missing')

mapping = defaultdict(None, [('present', 7)])
assert mapping['present'] == 7
assert_missing(mapping, 'missing')
assert_missing(mapping, 42)
assert_missing(mapping, None)

# Reject invalid factories at construction, even before a missing-key lookup.
for invalid in (0, False, [], {}):
    raised = False
    try:
        defaultdict(invalid)
    except TypeError:
        raised = True
    assert raised, 'non-callable factory was accepted'


class Factory:
    def __init__(self):
        self.calls = 0

    def __call__(self):
        self.calls += 1
        return []


factory = Factory()
mapping = defaultdict(factory, [('present', 7)])
assert mapping['present'] == 7
assert mapping.get('missing') is None
assert factory.calls == 0
first = mapping['first']
assert first == []
assert mapping['first'] is first
assert factory.calls == 1
assert mapping['second'] == []
assert mapping['second'] is not first
assert factory.calls == 2

# Changing the factory to None disables insertion without losing old values.
mapping.default_factory = None
assert mapping['first'] is first
assert_missing(mapping, 'third')
assert factory.calls == 2
mapping.default_factory = int
assert mapping['third'] == 0


def failing_factory():
    raise ValueError('factory failed')


mapping = defaultdict(failing_factory)
raised = False
try:
    mapping['missing']
except ValueError as error:
    assert error.args == ('factory failed',)
    raised = True
assert raised, 'factory exception was swallowed'
assert mapping == {}
