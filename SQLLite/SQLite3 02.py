import sqlite3

conn = sqlite3.connect('customers.db')

c = conn.cursor()

c.execute("INSERT INTO customers VALUES ('John','Larry','johnlarry268@gmail.com')")
c.execute("INSERT INTO customers VALUES ('mary','sammy','marry234@gmail.com')")
c.execute("INSERT INTO customers VALUES ('ron','smitz','ronwork167@gmail.com')")

print('Executed Succesfully...')

conn.commit()
conn.close()