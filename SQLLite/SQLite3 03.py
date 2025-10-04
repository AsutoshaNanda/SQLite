import sqlite3

conn = sqlite3.connect('customers.db')

c = conn.cursor()

many_customers = [
   ('Wes', 'Brown', 'wes@brown.com'),
   ('Steph', 'Kuewa', 'steph@kuewa.com'),
   ('Dan', "Pas", 'dan@pas.com'),
]

c.executemany("INSERT INTO customers VALUES (?,?,?)", many_customers)

conn.commit()

conn.close()