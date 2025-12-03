from Index import hello

def testDefault():
    assert hello("Peter") == "hello Peter"

def testArgument():
    for name in ["saka", "Fatiu", "Nelli"]:
        assert hello(name) == f"hello, {name}"