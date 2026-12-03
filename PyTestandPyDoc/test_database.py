import pytest
import PythonDatabase
import sqlite3

# conn = sqlite3.connect(":memory:")
# cursor = conn.cursor()
# Databases.SetConnAndCursor(conn, cursor)

PythonDatabase.ConnectToDatabase(":memory:")
PythonDatabase.CreateCursor()

def test_CreateTable():
    assert PythonDatabase.CreateTable() == True

def test_InsertManyUserEnteredMonsters(monkeypatch):
    # monkeypatch.setattr("builtins.input", lambda _:"Bob") # One
    inputs = iter(["1", "Bob", "100", "9.5"])
    monkeypatch.setattr("builtins.input", lambda _: next(inputs))
    assert PythonDatabase.InsertManyUserEnteredMonsters() == True   

def test_DeleteByParameterized(monkeypatch):
    monkeypatch.setattr("builtins.input", lambda _:"Bob") # One
    assert PythonDatabase.DeleteByParameterized() == True    

def test_ReadRecords():
    assert PythonDatabase.ReadRecords() == True    