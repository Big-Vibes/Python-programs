'''
from Calculator import square

def main():
    testSquare()

def testSquare():
    try:
        assert square (2) == 4
    except AssertionError:
        print("2 square is not 4")
    try:
        assert square(3) == 9
    except AssertionError:
        print("3 square is not 9")
    try:
        assert square(-2) == 4
    except AssertionError:
        print("-2 square is not 4")
    try:
        assert square(-3) == 9
    except AssertionError:
        print("-3 square is not 9")
    try:
        assert square(0) == 0
    except AssertionError:
        print("0 square is not 0")

if __name__ == "__main__":
    main() 
    '''

import pytest
from Calculator import square

def testPositive():
    assert square(2)==4
    assert square(3)==9
    
def testNegative():
    assert square(-2)==4
    assert square(-3)==9

def testZero():
    assert square(0)==0

def testStrings():
    with pytest.raises(TypeError):
        square("cat")
