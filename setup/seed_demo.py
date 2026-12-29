import sqlite3
from pathlib import Path
from werkzeug.security import generate_password_hash

DB_PATH = Path("instance/thietbi.db")


def cols_of(cur, table):
    return [r[1] for r in cur.execute(f"PRAGMA table_info({table})").fetchall()]


def insert_if_missing(cur, table, unique_col, unique_val, data: dict):
    cols = set(cols_of(cur, table))
    if not cols:
        return None
    if unique_col in cols:
        row = cur.execute(
            f"SELECT id FROM {table} WHERE {unique_col} = ?", (unique_val,)
        ).fetchone()
        if row:
            return row[0]

    filtered = {k: v for k, v in data.items() if k in cols and v is not None}
    if not filtered:
        return None
    keys = list(filtered.keys())
    vals = [filtered[k] for k in keys]
    placeholders = ",".join("?" * len(keys))
    cur.execute(
        f"INSERT INTO {table} ({','.join(keys)}) VALUES ({placeholders})", vals
    )
    return cur.lastrowid


def main():
    conn = sqlite3.connect(DB_PATH)
    conn.execute("PRAGMA foreign_keys = ON;")
    cur = conn.cursor()

    # 1. user (giữ 5 user hiện có, chỉ bổ sung nếu thiếu)
    sample_users = [
        ("admin", "Admin@123", "Quản trị viên", "admin@school.edu.vn", "admin"),
        ("tech01", "Tech@123", "Kỹ thuật viên 01", "tech01@school.edu.vn", "technician"),
        ("lec01", "Lec@123", "Giảng viên 01", "lec01@school.edu.vn", "lecturer"),
    ]
    for uname, pw, fname, email, role in sample_users:
        u_cols = set(cols_of(cur, "user"))
        payload = {"username": uname, "full_name": fname, "name": fname, "email": email, "role": role, "is_active": 1}
        for pw_col in ("password_hash", "password"):
            if pw_col in u_cols:
                payload[pw_col] = generate_password_hash(pw)
                break
        insert_if_missing(cur, "user", "username", uname, payload)

    # 2. room (bổ sung thêm cho đủ bộ demo)
    sample_rooms = [
        ("A101", "Phòng A101", "Dãy A", 60, "active"),
        ("A203", "Phòng A203", "Dãy A", 45, "active"),
        ("B102", "Hội trường B102", "Dãy B", 80, "maintenance"),
        ("C305", "Phòng C305", "Dãy C", 40, "active"),
    ]
    r_cols = set(cols_of(cur, "room"))
    r_key = "code" if "code" in r_cols else ("room_code" if "room_code" in r_cols else "name")
    for code, name, bld, cap, status in sample_rooms:
        insert_if_missing(
            cur, "room", r_key, code if r_key != "name" else name,
            {"code": code, "room_code": code, "name": name, "building": bld, "capacity": cap, "status": status},
        )

    room_ids = [r[0] for r in cur.execute("SELECT id FROM room").fetchall()]
    user_ids = [r[0] for r in cur.execute("SELECT id FROM user").fetchall()]

    # 3. equipment
    sample_eq = [
        ("EQ-PJ-001", "Máy chiếu Epson EB-X41", "Projector", "active", "2026-12-18 08:30:00"),
        ("EQ-AC-002", "Máy lạnh Daikin 2HP", "Air Conditioner", "active", "2026-12-19 09:00:00"),
        ("EQ-MC-003", "Micro không dây Shure", "Audio", "broken", "2026-12-20 10:15:00"),
        ("EQ-PC-004", "PC giảng viên Dell", "Computer", "repairing", "2026-12-21 14:00:00"),
        ("EQ-TV-005", "Màn hình LED 65 inch", "Display", "active", "2026-12-22 15:30:00"),
    ]
    e_cols = set(cols_of(cur, "equipment"))
    e_key = "asset_code" if "asset_code" in e_cols else ("code" if "code" in e_cols else "name")
    for idx, (code, name, cat, status, created) in enumerate(sample_eq):
        rid = room_ids[idx % len(room_ids)] if room_ids else None
        insert_if_missing(
            cur, "equipment", e_key, code if e_key != "name" else name,
            {
                "asset_code": code, "code": code, "name": name, "category": cat,
                "status": status, "room_id": rid, "created_at": created,
            },
        )

    eq_ids = [r[0] for r in cur.execute("SELECT id FROM equipment").fetchall()]

    # 4. repair_request
    sample_repairs = [
        ("Mất tín hiệu micro", "Không nhận sóng ở đầu thu", "in_progress", "high", "2026-12-18 08:30:00"),
        ("PC không lên nguồn", "Nghi hỏng bộ nguồn PSU", "pending", "urgent", "2026-12-22 14:10:00"),
        ("Vệ sinh định kỳ", "Vệ sinh lưới lọc và kiểm tra remote", "completed", "low", "2026-12-05 13:15:00"),
    ]
    for i, (title, desc, status, prio, created) in enumerate(sample_repairs):
        eid = eq_ids[i % len(eq_ids)] if eq_ids else None
        rid = room_ids[i % len(room_ids)] if room_ids else None
        uid = user_ids[i % len(user_ids)] if user_ids else None
        insert_if_missing(
            cur, "repair_request", "title", title,
            {
                "title": title, "description": desc, "status": status,
                "priority": prio, "equipment_id": eid, "room_id": rid,
                "user_id": uid, "reporter_id": uid, "created_at": created,
            },
        )
# 5. equipment_storage
    sample_storage = [
        ("Kho A - Kệ 1", "Nhập kho đầu kỳ", "Nhập kho thiết bị đầu kỳ", "import", "2026-12-01 09:00:00"),
        ("Kho B - Kệ 2", "Chờ bảo trì", "Lưu trữ thiết bị chờ bảo trì", "storage", "2026-12-15 11:00:00"),
        ("Kho A - Kệ 3", "Xuất cấp phát", "Xuất cấp phát về phòng học", "export", "2026-12-25 16:00:00"),
    ]
    s_cols = set(cols_of(cur, "equipment_storage"))
    s_key = "location" if "location" in s_cols else ("reason" if "reason" in s_cols else "note")
    for i, (loc, reason, note, action, created) in enumerate(sample_storage):
        eid = eq_ids[i % len(eq_ids)] if eq_ids else None
        uid = user_ids[0] if user_ids else None
        raw_payload = {
            "location": loc,
            "reason": reason,
            "note": note,
            "action": action,
            "equipment_id": eid,
            "user_id": uid,
            "created_at": created,
        }
        payload = auto_fill_required_cols(cur, "equipment_storage", raw_payload)
        insert_if_missing(
            cur,
            "equipment_storage",
            s_key,
            payload.get(s_key, reason),
            payload,
        )