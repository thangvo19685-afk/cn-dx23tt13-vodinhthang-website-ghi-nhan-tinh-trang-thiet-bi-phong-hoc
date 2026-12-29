import sqlite3
from datetime import datetime
from pathlib import Path

db_path = Path("instance/thietbi.db")
conn = sqlite3.connect(db_path)
tables = ["user", "room", "equipment", "repair_request", "equipment_storage"]

lines = [
    "# Báo cáo dữ liệu chạy thử toàn đồ án",
    f"- Thời gian xuất: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}",
    f"- Database: `{db_path.as_posix()}`",
    "",
    "| Bảng | Số bản ghi | Trạng thái |",
    "|---|---:|---|",
]
for t in tables:
    cnt = conn.execute(f"SELECT COUNT(*) FROM {t}").fetchone()[0]
    lines.append(f"| `{t}` | {cnt} | Đã kiểm tra |")
conn.close()

Path("test_data_report.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
print("DONE")
