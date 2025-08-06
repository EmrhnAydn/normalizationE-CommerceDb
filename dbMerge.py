import sqlite3
import os
import sys

# --- CONFIGURE THESE PATHS ---
MAIN_DB_PATH = # path to the main database file
SRC_DB_PATH  = # path to the source database file
# ------------------------------

for p in (MAIN_DB_PATH, SRC_DB_PATH):
    if not os.path.isfile(p):
        print(f"ERROR: File not found: {p}")
        sys.exit(1)

conn = sqlite3.connect(MAIN_DB_PATH)
conn.execute("PRAGMA foreign_keys = OFF;")

conn.execute("PRAGMA busy_timeout = 30000;")
cursor = conn.cursor()

# Attach the source database
cursor.execute("ATTACH DATABASE ? AS src_db;", (SRC_DB_PATH,))

# Get all user tables from src_db
cursor.execute("""
    SELECT name, sql
      FROM src_db.sqlite_master
     WHERE type='table'
       AND name NOT LIKE 'sqlite_%';
""")
tables = cursor.fetchall()

for table_name, create_sql in tables:

    cursor.execute("""
        SELECT COUNT(*) 
          FROM sqlite_master 
         WHERE type='table' AND name=?
    """, (table_name,))
    if cursor.fetchone()[0]:
        print(f"→ Skipping existing table: {table_name}")
        continue

    print(f"→ Importing table: {table_name} …")
    try:
        conn.execute("BEGIN;")

        cursor.execute(create_sql)

        cursor.execute(f"""
            INSERT INTO "{table_name}"
            SELECT * FROM src_db."{table_name}";
        """)
        conn.execute("COMMIT;")
    except sqlite3.OperationalError as e:
        print(f"ERROR importing {table_name}: {e}")
        conn.execute("ROLLBACK;")
try:
    cursor.execute("DETACH DATABASE src_db;")
    print("Detached src_db successfully.")
except sqlite3.OperationalError as e:
    print(f"WARNING: Could not detach src_db cleanly: {e}")

conn.close()
print("Done.")
