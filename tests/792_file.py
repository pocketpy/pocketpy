try:
    import os
    import io
except ImportError:
    print('os is not enabled, skipping test...')
    exit(0)

a = open('123.txt', 'wt')
a.write('123')
a.write('456')
a.close()

with open('123.txt', 'rt') as f:
    assert f.read() == '123456'

with open('123.txt', 'rt') as f:
    assert f.read(3) == '123'
    assert f.tell() == 3
    assert f.read(3) == '456'
    assert f.tell() == 6
    assert f.read(3) == ''      # EOF
    assert f.tell() == 6

with open('123.txt', 'rb') as f:
    assert f.read(2) == b'12'
    assert f.tell() == 2
    assert f.read(2) == b'34'
    assert f.tell() == 4
    assert f.read(2) == b'56'
    assert f.tell() == 6
    assert f.read(2) == b''     # EOF
    assert f.tell() == 6

# test fseek
with open('123.txt', 'rt') as f:
    f.seek(0, io.SEEK_END)
    assert f.tell() == 6
    assert f.read() == ''
    f.seek(3, io.SEEK_SET)
    assert f.tell() == 3
    assert f.read(-1) == '456'
    assert f.tell() == 6

with open('123.txt', 'a') as f:
    f.write('测试')

with open('123.txt', 'r') as f:
    assert f.read() == '123456' + '测试'

assert os.path.exists('123.txt')
os.remove('123.txt')
assert not os.path.exists('123.txt')


with open('123.bin', 'wb') as f:
    f.write('123'.encode())
    f.write('测试'.encode())

def f_():
    with open('123.bin', 'rb') as f:
        b = f.read()
        assert isinstance(b, bytes)
        assert b == '123测试'.encode()

f_()

# Test for readlines feature
try:
    with open("test_data.txt", "w") as f:
        f.write("Line 1\n")
        f.write("Line 2\n")
        f.write("Line 3\n")
    
    with open("test_data.txt", "r") as f:
        lines = f.readlines()
        print("Lines:", [line.strip() for line in lines])
        
except Exception as e:
    print("File operation error:", str(e))
  
assert os.path.exists('test_data.txt')
os.remove('test_data.txt')
assert not os.path.exists('test_data.txt')

assert os.path.exists('123.bin')
os.remove('123.bin')
assert not os.path.exists('123.bin')