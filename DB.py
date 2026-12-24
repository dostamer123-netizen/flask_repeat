import sqlite3


##cursor.execute('''
##CREATE TABLE users(
##login VARCHAR(20) PRIMARY KEY,
##password VARCHAR(20) NOT NULL
##)
##''')
##connect.commit()
def check(login, password):
           connect = sqlite3.connect("my_db.db")
           cursor = connect.cursor()
           cursor.execute("SELECT login, password FROM users WHERE login = ? and password=?", (login, password))
           users = cursor.fetchall()
           return users
def check_register(login):
           connect = sqlite3.connect("my_db.db")
           cursor = connect.cursor()
           cursor.execute("SELECT login FROM users WHERE login = ?", (login,))
           users = cursor.fetchall()
           return users
def add(login, password):
           connect = sqlite3.connect("my_db.db")
           cursor = connect.cursor()
           cursor.execute("INSERT INTO users(login, password) VALUES (?,?)",(login,password))
           connect.commit()
           
