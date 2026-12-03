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







# Using Classes!!
class MyMonster :
    def __init__(self, name, health):
        self.name = name
        self.health = health
        pass

    def getName(self) -> str:
        return self.name

    def isAlive(self) -> bool :
        if (self.health > 0):
            return True
        return False
    pass

@pytest.fixture
def my_monster():
    return MyMonster("Bob", 100)

def test_MonsterAlive(my_monster):
    assert my_monster.isAlive() == True

def test_MonsterName(my_monster):
    assert my_monster.getName() == "Bob"

def test_MonsterNameAndAlive(my_monster):
    assert my_monster.isAlive() == True
    assert my_monster.getName() == "Bob"