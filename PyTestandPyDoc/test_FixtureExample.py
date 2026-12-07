import pytest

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


if __name__ == "__main__":
    print('Hello')
    pass