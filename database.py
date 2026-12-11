import sqlite3
conexion=sqlite3.connect("database/user.db")
with open("database/user.sql", "r", encoding="utf-8") as archivo:
    sql=archivo.read()
conexion.execute(sql)
conexion.commit()