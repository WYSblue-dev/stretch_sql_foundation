import sqlite3

connection = sqlite3.connect("bookstore.db")
cursor = connection.cursor()

cursor.execute("""
    CREATE TABLE IF NOT EXISTS customers (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        email TEXT UNIQUE NOT NULL
    )
""")

customers = [
    ("Maria Santos", "maria@email.com"),
    ("James Chen", "james@email.com"),
    ("Aisha Johnson", "aisha@email.com"),
    ("David Kim", "david@email.com"),
]
cursor.executemany(
    "INSERT OR IGNORE INTO customers (name, email) VALUES (?, ?)", customers
)

connection.commit()

# trying to insert duplicate data
# cursor.execute("""
#     INSERT INTO customers (name, email) VALUES ("James Chen", "james@email.com")
# """)
# connection.commit()
# produced a integrity error because the UNIQUE constraint was violated

# trygin to insert a customer with the name NULL
# cursor.execute("""
#     INSERT INTO customers (name, email) VALUES (NULL, "jameshatfield@email.com")
# """)
# connection.commit()
# produced a IntegrityError because the NOT NULL constraint was violated
# It should be noted the difference between a NULL and a "NULL" value, If the
# str was used this would work. Those are different things!


cursor.execute("SELECT * FROM customers")
for row in cursor.fetchall():
    print(f"ID: {row[0]}, Name: {row[1]}, Email: {row[2]}")

connection.close()

"""
Experiment with what happens when you violate the constraints you set up:

Try inserting a customer with a duplicate email. What error do you get?
Try inserting a customer with NULL for the name. What happens?
Try inserting an album with an artist_id that doesn't exist in the artists 
table (make sure PRAGMA foreign_keys = ON is set). What error do you get?
Try inserting an album with a negative year. Does the database stop you?
(Hint: it won't - unless you add a CHECK constraint. Try adding one!)
"""
