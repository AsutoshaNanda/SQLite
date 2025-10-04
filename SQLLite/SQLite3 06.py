import sqlite3

conn = sqlite3.connect('customers.db')

c= conn.cursor()

#c.execute("DELETE FROM customers where rowid = 7")

c.execute("SELECT rowid , * FROM customers ORDER BY rowid DESC")

k = c.fetchall()

for ch in k:
    print(ch)

conn.commit()

conn.close()