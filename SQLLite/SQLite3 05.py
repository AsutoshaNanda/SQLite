import sqlite3

conn = sqlite3.connect('customers.db')

c= conn.cursor()

c.execute("UPDATE customers SET first_name = 'Samz' WHERE rowid = 1")

c.execute("SELECT * FROM customers")

items = c.fetchall()

for item in items:
    print(item)

conn.commit()

conn.close()