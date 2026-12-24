import sqlite3

##connect = sqlite3.connect("my_db.db")
##cursor = connect.cursor()
##cursor.execute('''
##CREATE TABLE rashet(
##id INTEGER PRIMARY KEY,
##name VARCHAR(20) NOT NULL,
##price INTEGER NOT NULL,
##created_at DATE DEFAULT (date('now')),
##login_rashet VARCHAR(20) REFERENCES users(login)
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
def add_rashet(name, price,login_rashet):
           connect = sqlite3.connect("my_db.db")
           cursor = connect.cursor()
           cursor.execute("INSERT INTO rashet(name, price,login_rashet) VALUES (?,?,?)",(name,price,login_rashet))
           connect.commit()
def get_rashet(login):
           connect = sqlite3.connect("my_db.db")
           cursor = connect.cursor()
           cursor.execute("SELECT name, price, created_at FROM rashet WHERE login_rashet = ?", (login, ))
           users = cursor.fetchall()
           return users
