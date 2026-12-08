
import mysql.connector as m

c = m.connect(
    host="localhost",
    user="root",
    password="VK@1988"
)

q = c.cursor()

q.execute("CREATE DATABASE IF NOT EXISTS db")
q.execute("USE db")
q.execute("CREATE TABLE IF NOT EXISTS s(id INT PRIMARY KEY, name VARCHAR(20))")

while True:
    x = input("1.Insert 2.Show 3.Search 4.Update 5.Delete 6.Exit: ")

    if x == '1':
        i = int(input("ID: "))
        n = input("Name: ")
        q.execute("INSERT INTO s VALUES(%s,%s)", (i, n))
        c.commit()

    elif x == '2':
        q.execute("SELECT * FROM s")
        print(q.fetchall())

    elif x == '3':
        i = int(input("ID: "))
        q.execute("SELECT * FROM s WHERE id=%s", (i,))
        print(q.fetchone())

    elif x == '4':
        i = int(input("ID: "))
        n = input("New name: ")
        q.execute("UPDATE s SET name=%s WHERE id=%s", (n, i))
        c.commit()

    elif x == '5':
        i = int(input("ID: "))
        q.execute("DELETE FROM s WHERE id=%s", (i,))
        c.commit()

    elif x == '6':
        break

c.close()