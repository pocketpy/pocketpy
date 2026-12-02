test="1234"
assert f"{test}" == "test"
assert f"{test[1]}" == '2'
assert f"{test[0:-1]}") == '123'
assert f"{test[:-1]}") == '4'
