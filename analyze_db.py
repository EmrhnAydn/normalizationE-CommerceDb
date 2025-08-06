import sqlite3

print("=== ANA VERİTABANI (dbPath) ===")
conn = sqlite3.connect('dbPath')
cursor = conn.cursor()


cursor.execute("SELECT name FROM sqlite_master WHERE type='table'")
tables = cursor.fetchall()
print("Tablolar:", [t[0] for t in tables])


for table in tables:
    table_name = table[0]
    if table_name != 'sqlite_sequence':
        print(f"\n--- {table_name} tablosu şeması ---")
        cursor.execute(f"PRAGMA table_info({table_name})")
        columns = cursor.fetchall()
        for col in columns:
            print(f"  {col[1]} {col[2]} {'NOT NULL' if col[3] else ''} {'PRIMARY KEY' if col[5] else ''}")
        
        # Örnek veri
        cursor.execute(f"SELECT * FROM {table_name} LIMIT 3")
        sample_data = cursor.fetchall()
        print(f"  Örnek veriler (ilk 3 satır): {sample_data}")

conn.close()

print("\n\n=== KAYNAK VERİTABANI (prepared_all_products.sqlite) ===")
conn = sqlite3.connect('prepared_all_products.sqlite')
cursor = conn.cursor()


cursor.execute("SELECT name FROM sqlite_master WHERE type='table'")
tables = cursor.fetchall()
print("Tablolar:", [t[0] for t in tables])

for table in tables:
    table_name = table[0]
    print(f"\n--- {table_name} tablosu şeması ---")
    cursor.execute(f"PRAGMA table_info({table_name})")
    columns = cursor.fetchall()
    for col in columns:
        print(f"  {col[1]} {col[2]} {'NOT NULL' if col[3] else ''} {'PRIMARY KEY' if col[5] else ''}")
    
    # Örnek veri
    cursor.execute(f"SELECT * FROM {table_name} LIMIT 3")
    sample_data = cursor.fetchall()
    print(f"  Örnek veriler (ilk 3 satır): {sample_data}")

conn.close()
