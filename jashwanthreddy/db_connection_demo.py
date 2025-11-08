import sqlite3

try:
    # connect to the datatype
    connection=sqlite3.connect('jashwanthreddy.db')
    cursor=connection.cursor()
    # select and print data
    cursor.execute("select * from students")
    for row in cursor.fetchall():
        print(row)
except sqlite3.Error as e:
    print(f"sql error: {e}")
finally:
    if connection:
        connection.close()