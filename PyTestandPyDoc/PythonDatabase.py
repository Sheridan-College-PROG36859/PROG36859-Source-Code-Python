# pip3 install mysql-connector-python
# import mysql.connector
import sqlite3

# def SetConnAndCursor(conn_, cursor_):
#     global conn
#     global my_cursor
#     conn = conn_
#     my_cursor = cursor_

def ConnectToDatabase(database_path) -> bool :
    global conn
    try:
        # conn = mysql.connector.connect(host="localhost", user="root", password="1234")
        conn = sqlite3.connect(database_path)
        pass
    except Exception as err:
        print(err)
        return False
    else:
        print("Connected to database")
    return True

def CreateCursor():
    global my_cursor
    my_cursor = conn.cursor() # creates a cursor from the connection
    pass

def CreateDatabase() -> bool :
    sql = 'create database if not exists prog36859'
    try:
        my_cursor.execute(sql)
        pass
    except Exception as err:
        print(err)
        return False
    else:
        print("Database is created or exists")
        pass
    return True

def UseDatabase() -> bool :
    try:
        sql = 'use prog36859'
        my_cursor.execute(sql)
    except Exception as err:
        return False
    return True

def CreateTable() -> bool :
    try:
        sql = 'create table if not exists Monsters (id int not null, name varchar(200), max_health int, scariness float(0))'
        my_cursor.execute(sql)
        pass
    except Exception as err:
        print(err)
        return False
    else:
        print("Table exists or was created")
        pass
    return True
 
def InsertOneMonster() -> bool :
    try:
        sql = 'insert into monsters values(101, "Bob", 100, 9.6)'
        my_cursor.execute(sql)
        conn.commit()
        pass
    except Exception as err:
        return False
    return True


def InsertMultipleMonsters() -> bool :
    records = [
        (202, "Fred", 90, 7.7),
        (303, "Mary", 95, 8.9),
        (202, "Bob", 70, 7.7)
    ]

    try:
        # sql = 'insert into monsters values (%s, %s, %s, %s)' #MySQL command
        sql = 'insert into monsters values (?, ?, ?, ?)'
        my_cursor.executemany(sql, records)
        conn.commit()
        pass
    except Exception as err:
        print(err)
        return False
    else:
        print("Many inserted")
    return True


def InsertManyUserEnteredMonsters() -> bool :
    try:
        pkey = 101
        sql = 'insert into monsters (id, name, max_health, scariness) values(?, ?, ?, ?)'
        count = int(input("How many monsters: "))
        for i in range(count):
            name = input("Monster Name: ")
            maxHealth = int(input("Max Health: "))
            scariness = float(input("Scariness: "))
            my_cursor.execute(sql, (pkey, name, maxHealth, scariness,))
            pkey = pkey + 1
            conn.commit()
            pass
        pass
    except Exception as err:
        return False
    return True

def UpdateScariness() -> bool :
    try:
        sql = 'update monsters set scariness = 1.0 where name = "Bob"'
        my_cursor.execute(sql)
        conn.commit()
        pass
    except Exception as err:
        return False
    return True

def UpdateParameterized() -> bool :
    try:
        print("--- Update a monster scariness by name ---")
        # sql = 'Update monsters set scariness = %s where name = %s' # MySQL
        sql = 'Update monsters set scariness = ? where name = ?'
        name = input("Enter name: ")
        scariness = float(input("Scariness: "))
        val = (name, scariness)
        my_cursor.execute(sql, val)
        conn.commit()
        pass
    except Exception as err:
        return False
    return True

def ReadRecords() -> bool :
    try:
        sql = 'Select * from Monsters'
        my_cursor.execute(sql)
        results = my_cursor.fetchall()
        for r in results:
            print(r)
            pass
        pass
    except Exception as err:
        return False
    return True

def ReadAField() -> bool :
    try:
        sql = 'Select * from Monsters'
        my_cursor.execute(sql)
        results = my_cursor.fetchall()
        for row in results:
            print(row[1])
        pass
    except Exception as err:
        return False
    return True

def DeleteByName() -> bool :
    try:
        sql = 'Delete from monsters where name = "Bob"'
        my_cursor.execute(sql)
        conn.commit()
        pass
    except Exception as err:
        return False
    return True

def DeleteByParameterized() -> bool :
    try:
        sql = 'Delete from monsters where name = ?'
        name = input("Monster to delete: ")
        my_cursor.execute(sql, (name,))
        conn.commit()
        pass
    except Exception as err:
        return False
    return True

def ClearTable() -> bool :
    try:
        sql = 'Delete from Monsters'
        my_cursor.execute(sql)
        conn.commit()
        pass
    except Exception as err:
        return False
    return True

def CreateUsersTable():
    my_cursor.execute("drop table if exists users")
    my_cursor.execute("create table if not exists users(id int primary key, username varchar(200), password text)")
    my_cursor.execute("insert into users (username, password) values ('admin', 'supersecret12345')")
    my_cursor.execute("insert into users (username, password) values ('Bob', 'password')")
    conn.commit()
    pass

def VulnerableLogin(username, password):
    try:
        sql = f"select * from users where username = '{username}' and password = '{password}'"
        my_cursor.execute(sql)
    except:
        return None
    return my_cursor.fetchone()

def SecureLogin(username, password):
    try:
        sql = "select * from users where username = ? and password = ?"
        my_cursor.execute(sql, (username, password,))
    except:
        return None
    return my_cursor.fetchone()


if __name__ == "__main__":

    ConnectToDatabase('./Databases/localdatabase.db')
    CreateCursor()

    CreateUsersTable()
    # user = VulnerableLogin("admin", "supersecret12345")
    # user = VulnerableLogin("admin' OR 1=1 --", "I don't care")
    # user = SecureLogin("admin' OR 1=1 --", "I don't care")
    user = SecureLogin("admin", "supersecret12345")

    if user :
        print(f"Success, logged in as {user}")
        pass
    else:
        print(f"Attack Failed")


    # Only use these when working with MySQL
    # CreateDatabase()
    # UseDatabase()

    CreateTable()
    InsertOneMonster()
    InsertMultipleMonsters()
    # # InsertManyUserEnteredMonsters()

    # # UpdateParameterized()
    # # UpdateScariness()
    # DeleteByParameterized()

    ReadRecords()
    # # ReadAField()

    # DeleteByName()
    ClearTable()

    my_cursor.close()
    conn.close()

    pass