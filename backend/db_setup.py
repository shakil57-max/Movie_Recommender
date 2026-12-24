import os
import pandas as pd
import sqlite3

# 1. Paths
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
ML_DIR = os.path.join(BASE_DIR, "..", "ml")
MOVIES_PATH = os.path.join(ML_DIR, "data", "ml-latest-small", "movies.csv")
DB_PATH = os.path.join(BASE_DIR, "movies.db")

print("Creating database...")

# 2. Connect to database (SQLite for now)
conn = sqlite3.connect(DB_PATH)
cursor = conn.cursor()

# 3. Create table
cursor.execute('''
    CREATE TABLE IF NOT EXISTS movies (
        movieId INTEGER PRIMARY KEY,
        title TEXT,
        genres TEXT
    )
''')

# 4. Load movies from CSV
movies_df = pd.read_csv(MOVIES_PATH)

# 5. Insert data into database
movies_df.to_sql('movies', conn, if_exists='replace', index=False)

print(f"Successfully inserted {len(movies_df)} movies into the database!")

conn.commit()
conn.close()
