import sqlite3

connection = sqlite3.connect("musicians.db")

# create 2 artists(id, name(text, not null), genre)

cursor = connection.cursor()
# sqlite3 doesn't auto accept foreign_keys
cursor.execute("PRAGMA foreign_keys = ON")

cursor.execute("""
        CREATE TABLE IF NOT EXISTS artists (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                genre TEXT NOT NULL
               )
               """)

connection.commit()

cursor.execute("""
    CREATE TABLE IF NOT EXISTS albums (
               id INTEGER PRIMARY KEY AUTOINCREMENT,
               title TEXT NOT NULL,
               year INTEGER NOT NULL CHECK(year > 0),
               artist_id INTEGER,
               FOREIGN KEY (artist_id) REFERENCES artists(id)
               )
""")

connection.commit()

# add 3 artist here with insert
cursor.execute("""
    INSERT OR IGNORE INTO artists (name, genre)
    VALUES ('Tyler Childers', 'Appalachian Country')
""")
more_artists = ("Stevie Ray Vaughan", "Texas Blues"), ("B.B. King", "Electric Blues")
cursor.executemany(
    """
    INSERT OR IGNORE INTO artists (name, genre) VALUES (?, ?)
""",
    more_artists,
)
# commit the artist that we have inserted into the table
connection.commit()

albums = [
    ("Purgatory", 2017, 1),
    ("Country Squire", 2019, 1),
    ("Long Violent History", 2020, 1),
    ("Can I Take My Hounds to Heaven?", 2022, 1),
    ("Rustin' in the Rain", 2023, 1),
    ("Texas Flood", 1983, 2),
    ("Couldn't Stand the Weather", 1984, 2),
    ("In Step", 1989, 2),
    ("Live at the Regal", 1965, 3),
    ("Completely Well", 1969, 3),
    ("Indianola Mississippi Seeds", 1970, 3),
    # insert with improper id
    # ("Random Album", 2026, 8),
    # resulted in a IntegrityError assoiciated with the FOREIGN KEY contraint
    # trying to insert an album with a negative year in place
    ("Random Album", -2026, 2),
    # turns out it let us enter that album. Seems we need a better data
    # contraint for the field/attribute in the table to handle negs.
    # I added the CHECK constraint but no error was raised. That row wasn't
    # inserted into the table though. Is this because of the IGNORE?
    # Yes the IGNORE ignores errors that are raised associated with a
    # constraint for a particular row. That means that row isn't inserted into
    # the table. If we we're to remove the ignore the error would be thrown.
    # The error is a IntegrityError for the check constraint.
]

# changed this to a simpler version equivelant to the solution code.
cursor.executemany(
    "INSERT OR IGNOREOR IGNORE INTO albums (title, year, artist_id) VALUES (?, ?, ?)",
    albums,
)

connection.commit()
# previous solution I came up with. Not efficient however.
# cursor.execute("SELECT * FROM artist")
# artists = cursor.fetchall()
# cursor.execute("SELECT * FROM album")
# albums = cursor.fetchall()
# for artist in artists:
#     print(f"Name - {artist[1]}\nGenre - {artist[2]}\n{'Albums':^60}")
#     for album in albums:
#         if album[3] == artist[0]:
#             print(f"{album[1]:^60}")

print("All albums with their artist:\n")
# JOIN is more efficient
cursor.execute("""
    SELECT albums.title, albums.year, artists.name, artists.genre
    FROM albums
    JOIN artists ON albums.artist_id = artists.id
    ORDER BY artists.name, albums.year
""")

rows = cursor.fetchall()
print(f"{'Album':<35} {'Year':<6} {'Artist':<20} {'Genre'}")
print("-" * 75)
for title, year, artist, genre in rows:
    print(f"{title:<35} {year:<6} {artist:<20} {genre}")

# close the database connection. Make me think of correctly closing a file.
connection.close()

# albums(id(primarykey, autoincrement) title(text, not null), year(integer),
# artist_id(integer, foreign key refrencing(artist.id)))

# add 3 artist by execute(instert); then commit() to the database
# (makemigrations)
# query the data by using the cursor select * from table inside the fetchall()
# and interation with a f string through the rows of the selected
# close the connection.

# To create a foreign key in SQLite, add FOREIGN KEY (artist_id) REFERENCES
# artists(id) at the end of your CREATE TABLE statement for albums. Also, make
# sure to enable foreign key enforcement by running
# cursor.execute("PRAGMA foreign_keys = ON") right after connecting — SQLite
# doesn't enforce foreign keys by default.

# When working with this and thiking about it I thought a lot of the sqlite3
# database that django creates. I didn't relize that djanogo was handling this
# database on the backend the way it does. Means the commands are just working
# with a python standard library package and its classes/methods.


# Experiment with what happens when you violate the constraints you set up:


# Try inserting an album with an artist_id that doesn't exist in the artists
# table (make sure PRAGMA foreign_keys = ON is set). What error do you get?
# Try inserting an album with a negative year. Does the database stop you?
# (Hint: it won't - unless you add a CHECK constraint. Try adding one!)
