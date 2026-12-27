
import sqlite3
from app import app, db

db_path = "instance/thietbi.db"
conn = sqlite3.connect(db_path)
cur = conn.cursor()

existing = {row[1] for row in cur.execute("PRAGMA table_info(repair_request)")}

columns = [
    ("repair_summary", "TEXT DEFAULT ''"),
    ("repair_notes", "TEXT DEFAULT ''"),
    ("handler_id", "INTEGER"),
    ("completed_at", "DATETIME"),
    ("is_replaced", "BOOLEAN NOT NULL DEFAULT 0"),
]

for col_name, col_def in columns:
    if col_name not in existing:
        cur.execute(f"ALTER TABLE repair_request ADD COLUMN {col_name} {col_def}")
        print(f"Đã thêm cột: {col_name}")

conn.commit()
conn.close()

with app.app_context():
    db.create_all()

print("Migration hoàn tất!")
