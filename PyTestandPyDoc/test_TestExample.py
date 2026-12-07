import pytest
import PythonFile
from Calculator import Calculator

# Testing functions
def test_check_name():
    assert PythonFile.check_name("Bob") == "We found Bob!"


# Testing a static class (no need for an instance)
def test_add():
    a = 1
    b = 2
    assert Calculator.add(a, b) == 3
    pass

def test_sub():
    a = 1
    b = 2
    assert Calculator.sub(a, b) == -1
    pass

@pytest.mark.xfail(reason="Expected 12, and asserting on 4")
def test_multiply():
    a = 2
    b = 6
    assert Calculator.multiply(a, b) == 4
    pass

@pytest.mark.skip
def test_divide():
    a = 5
    b = 0
    assert Calculator.divide(a, b) == None
    pass
