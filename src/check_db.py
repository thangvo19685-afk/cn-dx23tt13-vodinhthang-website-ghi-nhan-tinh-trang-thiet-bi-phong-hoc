import sqlite3

conn = sqlite3.connect("instance/thietbi.db")
cur = conn.cursor()

tables = [r[0] for r in cur.execute("SELECT name FROM sqlite_master WHERE type='table'")]
print("TABLES:", tables)

for t in ["equipment", "repair_request", "equipment_storage"]:
    if t in tables:
        cols = [r[1] for r in cur.execute(f"PRAGMA table_info({t})")]
        print(f"{t} COLS:", cols)
    else:
        print(f"{t}: CHƯA TỒN TẠI")

conn.close()
