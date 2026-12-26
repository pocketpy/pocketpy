assert 'testing' == 'test' + 'ing'
assert 'testing' != 'test' + 'ing2'
assert 'testing' < 'test' + 'ing2'
assert 'testing' <= 'test' + 'ing2'
assert 'testing5' > 'test' + 'ing1'
assert 'testing5' >= 'test' + 'ing1'

# test string containment with embedded null bytes
assert 'b' in '\0b'
assert '\0' in 'a\0b'
assert 'ab' not in 'a\0b'
assert '' in '\0b'
assert 'c' not in '\0b'

# test + *=
assert 'abc' + 'def' == 'abcdef'
assert 'abc' * 3 == 'abcabcabc'

assert repr('\\\n\t\'\r\b\x48') in [
    r"'\\\n\t\'\r\bH'",
    '"\\\\\\n\\t\'\\r\\x08H"',
]

a = ''
b = 'test'
c ='test'
assert a == str()
assert len(a) == 0
assert len(b) == 4
assert b == c

# upper and lower does not work for utf-8
assert ''.lower() == '' and ''.upper() == ''
assert 'already+lower '.lower() == 'already+lower '
assert 'ALREADY+UPPER '.upper() == 'ALREADY+UPPER '
assert 'tEST+InG'.lower() == 'test+ing'
assert 'tEST+InG'.upper() == 'TEST+ING'

s = "football"
q = "abcd"
r = "zoo"
t = "this is string example....wow!!!"
assert s[0] == 'f'
assert s[1:4] == 'oot'
assert s[:-1] == 'footbal'
assert s[:10] == 'football'
assert s[-3] == 'a'
assert t[-5:] == 'ow!!!'
assert t[3:-3] == 's is string example....wow'
assert s > q;assert s < r
assert s.replace("o","") == "ftball"
assert s.replace("o","O") == "fOOtball"
assert s.replace("foo","ball") == "balltball"
assert s.startswith('f') == True;assert s.endswith('o') == False
assert t.startswith('this') == True;

assert t.split('w') == ['this is string example....', 'o', '!!!']
assert "a,b,c".split(',') == ['a', 'b', 'c']
assert 'a,'.split(',') == ['a', '']
assert 'foo!!bar!!baz'.split('!!') == ['foo', 'bar', 'baz']
assert ' 4 3 '.split() == ['4', '3']
assert '  4 3  '.split(' ') == ['', '', '4', '3', '', '']
assert 'aa bb cccc'.split('cc') == ['aa bb ', '', '']
assert '.a.b.'.split('.') == ['', 'a', 'b', '']
assert '.a...b.'.split('.') == ['', 'a', '', '', 'b', '']

# https://github.com/pocketpy/pocketpy/issues/378
assert "a b   \n   c\td".split() == ['a', 'b', 'c', 'd']

try:
    'a'.split('')
    exit(1)
except ValueError:
    pass

assert '111'.count('1') == 3
assert '111'.count('11') == 1
assert '1111'.count('11') == 2
assert '11'.count('') == 3
assert ''.count('1') == 0
assert ''.count('') == 1
assert 'é日'.count('') == 3
assert 'ab'.replace('', '-') == '-a-b-'
assert 'é日'.replace('', '|') == '|é|日|'
assert ''.replace('', 'x') == 'x'

t = "*****this is **string** example....wow!!!*****"
s = "123abcrunoob321"
assert t.strip( '*' ) == "this is **string** example....wow!!!"
assert s.strip( '12' ) == "3abcrunoob3"

assert t.strip( '*' ) == "this is **string** example....wow!!!"
assert s.strip( '12' ) == "3abcrunoob3"

assert '测试123'.strip('测试') == '123'
assert '测试123测试'.strip('测试') == '123'
assert '123测试'.strip('2') == '123测试'
assert '测试123'.strip('测') == '试123'
assert '测试123'.strip('试') == '测试123'

assert '测试123测试'.lstrip('测试') == '123测试'
assert '测试123测试'.rstrip('测试') == '测试123'

assert 'abc'.lstrip('a') == 'bc'
assert 'abc'.lstrip('b') == 'abc'
assert 'abc'.lstrip('c') == 'abc'
assert 'abc'.rstrip('a') == 'abc'
assert 'abc'.rstrip('b') == 'abc'
assert 'abc'.rstrip('c') == 'ab'

assert 'abc'.lstrip('abc') == ''
assert 'abc'.rstrip('abc') == ''
assert 'abc'.strip('abc') == ''

s = ' asd\n  asd \n'
assert s.strip() == 'asd\n  asd'

s1 = "-"
s2 = ""
seq = ["r","u","n","o","o","b"]
assert s1.join( seq ) == "r-u-n-o-o-b"
assert s2.join( seq ) == "runoob"

assert 'x'.zfill(5) == '0000x'
assert '568'.zfill(1) == '568'
assert '-5'.zfill(4) == '-005'
assert '+5'.zfill(4) == '+005'
assert '-'.zfill(3) == '-00'

num = 6
assert str(num) == '6'

# test Lo group names
测试 = "test"
assert 测试 == "test"

a = 'abcd'
assert list(a) == ['a', 'b', 'c', 'd']
a = '测试'
assert list(a) == ['测', '试']
a = 'a测b试c'
assert list(a) == ['a', '测', 'b', '试', 'c']
a = 'a测b试'
assert list(a) == ['a', '测', 'b', '试']
a = '测b试c'
assert list(a) == ['测', 'b', '试', 'c']
a = '测b'
assert list(a) == ['测', 'b']
a = 'b'
assert list(a) == ['b']
a = '测'
assert list(a) == ['测']

# 3rd slice
a = "Hello, World!"
assert a[::-1] == "!dlroW ,olleH"
assert a[::2] == "Hlo ol!"
assert a[2:5:2] == "lo"
assert a[5:2:-1] == ",ol"
assert a[5:2:-2] == ",l"

a = '123'
assert a.rjust(5) == '  123'
assert a.rjust(5, '0') == '00123'
assert a.ljust(5) == '123  '
assert a.ljust(5, '0') == '12300'
assert 'é'.ljust(3) == 'é  '
assert 'é'.rjust(3, '*') == '**é'
assert '日本'.ljust(3, '-') == '日本-'
assert 'a'.rjust(3, 'é') == 'ééa'

assert '\x30\x31\x32' == '012'
assert '\b\b\b' == '\x08\x08\x08'
assert repr('\x1f\x1e\x1f') == '\'\\x1f\\x1e\\x1f\''

assert '\a' == '\x07'
assert '\b' == '\x08'
assert '\f' == '\x0c'
assert '\v' == '\x0b'
assert '\0' == '\x00'

a = '123'
assert a.index('2') == 1
assert a.index('1') == 0
assert a.index('3') == 2
assert a.index('23') == 1

assert a.index('2', 1) == 1
assert a.index('1', 0) == 0
assert a.index('2', -2) == 1

assert a.find('1') == 0
assert a.find('1', 1) == -1

# find and index return character indices, not byte offsets
s = 'aßa-é日'
assert s.find('é') == 4
assert s.find('日', -1) == 5
assert s.find('a', 1) == 2
assert s.index('é', 3) == 4
assert s[s.find('é'):] == 'é日'
assert 'ab'.find('', 2) == 2
assert 'ab'.find('', 3) == -1

b = list("Hello, World!")
assert b == ['H', 'e', 'l', 'l', 'o', ',', ' ', 'W', 'o', 'r', 'l', 'd', '!']
assert b[::-1] == ['!', 'd', 'l', 'r', 'o', 'W', ' ', ',', 'o', 'l', 'l', 'e', 'H']
assert b[::2] == ['H', 'l', 'o', ' ', 'o', 'l', '!']
assert b[2:5:2] == ['l', 'o']
assert b[5:2:-1] == [',', 'o', 'l']
assert b[5:2:-2] == [',', 'l']

assert hex(-42) == '-0x2a'
assert hex(42) == '0x2a'

assert hex(0) == '0x0'
assert hex(1) == '0x1'
assert hex(15) == '0xf'
assert hex(16) == '0x10'
assert hex(255) == '0xff'
assert hex(256) == '0x100'
assert hex(257) == '0x101'
assert hex(17) == '0x11'

assert bin(-42) == '-0b101010'
assert bin(42) == '0b101010'

assert bin(0) == '0b0'
assert bin(1) == '0b1'
assert bin(15) == '0b1111'
assert bin(16) == '0b10000'
assert bin(255) == '0b11111111'
assert bin(256) == '0b100000000'
assert bin(257) == '0b100000001'
assert bin(17) == '0b10001'

assert '-'.join(['r', 'u', 'n', 'o', 'o', 'b']) == 'r-u-n-o-o-b'

assert (1 != '1') is True
assert (1 == '1') is False
assert 1 == 1.0

assert chr(97) == 'a'
assert ord('a') == 97

assert ord('🥕') == 0x1f955
assert chr(0x1f955) == '🥕'

assert ord('测') == 27979
assert chr(27979) == '测'

assert '测试'[0] == '测'
assert '测试'[1] == '试'
assert '测试'[-1] == '试'
assert '测试'[-2] == '测'

# test format()
assert "Hello, {}!".format("World") == "Hello, World!"
assert "{} {} {}".format("I", "love", "Python") == "I love Python"
assert "{0} {1} {2}".format("I", "love", "Python") == "I love Python"
assert "{2} {1} {0}".format("I", "love", "Python") == "Python love I"
assert "{0}{1}{0}".format("abra", "cad") == "abracadabra"

# assert "{k}={v}".format(k="key", v="value") == "key=value"
# assert "{k}={k}".format(k="key") == "key=key"
assert "{0}={1}".format('{0}', '{1}') == "{0}={1}"
assert "{{{0}}}".format(1) == "{1}"
assert "{0}{1}{1}".format(1, 2, 3) == "122"

try:
    "{0}={1}}".format(1, 2)
    exit(1)
except ValueError:
    pass

assert "{{{}xxx{}x}}".format(1, 2) == "{1xxx2x}"
assert "{{abc}}".format() == "{abc}"

# test f-string
assert f"{1+2}" == "3"
# assert f"{1, 2, 3}" == "(1, 2, 3)"
assert f"{(1, 2, 3)}" == "(1, 2, 3)"

# stack=[1,2,3,4]
# assert f"{stack[2:]}" == '[3, 4]'


assert id('1' * 16) is not None
assert id('1' * 15) is None

# repeat count that does not fit the string size raises instead of crashing
def assert_repeat_too_long(s, n):
    try:
        s * n
    except ValueError:
        return
    exit(1)

assert_repeat_too_long('A', 0x2000000000)
assert_repeat_too_long('A', 2 ** 32 + 3)
# fits in `int` by itself, but not with the object header
assert_repeat_too_long('A', 0x7fffffff)
assert_repeat_too_long('A', 0x7fffffff - 12)
assert_repeat_too_long('AB', 0x3fffffff)
assert_repeat_too_long(0x7fffffff, 'A')
assert '' * 0x2000000000 == ''

# test substring search
assert 'aaab'.find('aab') == 1
assert 'aaaa'.find('ab') == -1
assert ('ab' * 100 + 'abc').find('abc') == 200
assert 'abcabc'.find('abc', 1) == 3
assert 'abc'.find('c') == 2
assert 'abc'.find('abcd') == -1
assert 'a\0ba\0b'.find('\0b', 2) == 4
assert 'a\0ba\0b'.count('\0b') == 2
assert 'a\0ba\0b'.replace('\0', '-') == 'a-ba-b'
assert '\0' not in 'ab'
assert 'a\0c' not in 'xa\0by'

# strings that differ only after a null byte are different
a = 'a\0b'
b = 'a\0c'
assert ord(b[2]) == ord('c')
assert a != b
assert a < b and a <= b
assert b > a and b >= a
assert not (b < a) and not (a > b)
assert sorted([b, a]) == [a, b]
assert [a] != [b]
assert [a, b].index(b) == 1
assert [a, b].count(b) == 1
assert len({a: 1, b: 2}) == 2

# a long string is never identical to a short one
for size in [16, 24, 40, 56, 72, 100, 200]:
    items = ['x' * size + str(i) for i in range(5000)]
    assert items.count('') == 0
    assert '' not in items
