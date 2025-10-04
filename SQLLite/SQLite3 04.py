import sqlite3

conn = sqlite3.connect('customers.db')

c = conn.cursor()

c.execute('SELECT rowid, * FROM customers')
#c.execute("SELECT * FROM customers WHERE first_name = 'mary'")

print('The Data is printed below :\n')

#print(c.fetchone())
#print(c.fetchmany(4))

items = c.fetchall()

for item in items:
    print(item)


conn.commit()
conn.close()