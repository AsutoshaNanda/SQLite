import sqlite3

conn = sqlite3.connect('customers.db')

c = conn.cursor()

c.execute("SELECT rowid,* FROM customers LIMIT 3")

numbers = c.fetchall()

for number in numbers:
    print(number)

conn.commit()
conn.close()