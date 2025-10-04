import sqlite3

conn = sqlite3.connect('customers.db')

c= conn.cursor()

c.execute('DROP TABLE customers')

conn.commit()
conn.close()