from datetime import datetime

from flask_login import UserMixin
from flask_sqlalchemy import SQLAlchemy
from sqlalchemy import event
from werkzeug.security import check_password_hash, generate_password_hash

db = SQLAlchemy()

# ==================================================
# DANH MỤC VAI TRÒ NGƯỜI DÙNG
# ==================================================
USER_ROLES = {
    "admin": "Quản trị viên",
    "teacher": "Giáo viên",
    "staff": "Nhân viên thiết bị",
}

EQUIPMENT_CATEGORIES = [
    "Đèn",
    "Quạt",
    "Màn hình",
    "Máy tính",
    "Máy chiếu",
    "Bàn phím",
    "Chuột",
    "Máy in",
    "Loa",
    "Thiết bị khác",
]

EQUIPMENT_STATUSES = [
    "Đang sử dụng",
    "Hư hỏng",
    "Đang sửa chữa",
    "Đã sửa xong",
    "Ngừng sử dụng",
    "Đã lưu kho",
]

REPAIR_PRIORITIES = [
    "Thấp",
    "Bình thường",
    "Cao",
    "Khẩn cấp",
]

REPAIR_STATUSES = [
    "Chờ xử lý",
    "Đang xử lý",
    "Đã sửa xong",
    "Hoàn thành",
    "Đã hủy",
]

STORAGE_STATUSES = [
    "Chờ thanh lý",
    "Chờ sửa lại",
    "Đã thanh lý",
    "Đã thay thế",
]

ACTIVE_STORAGE_STATUSES = (
    "Chờ thanh lý",
    "Chờ sửa lại",
)


# ==================================================
# MODEL USER - QUẢN LÝ TÀI KHOẢN VÀ PHÂN QUYỀN
# ==================================================
class User(UserMixin, db.Model):
    __tablename__ = "user"

    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False)
    password_hash = db.Column(db.String(255), nullable=False)
    full_name = db.Column(db.String(120), nullable=False)
    role = db.Column(db.String(20), nullable=False, default="staff")

    def set_password(self, password):
        self.password_hash = generate_password_hash(password)

    def check_password(self, password):
        if not self.password_hash:
            return False
        return check_password_hash(self.password_hash, password)

    @property
    def role_name(self):
        return USER_ROLES.get(self.role, "Chưa xác định")

    @property
    def is_admin(self):
        return self.role == "admin"

    @property
    def is_teacher(self):
        return self.role == "teacher"

    @property
    def is_staff(self):
        return self.role == "staff"

    @property
    def can_manage_repairs(self):
        return self.role in ("admin", "staff")

    def has_role(self, *roles):
        return self.role in roles

    def __repr__(self):
        return f"<User {self.username} - {self.role}>"


# ==================================================
# MODEL ROOM - QUẢN LÝ PHÒNG HỌC
# ==================================================
class Room(db.Model):
    __tablename__ = "room"

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), unique=True, nullable=False)
    location = db.Column(db.String(200), default="")
    description = db.Column(db.Text, default="")

    equipment = db.relationship("Equipment", backref="room", lazy=True)

    def __repr__(self):
        return f"<Room {self.name}>"


# ==================================================
# MODEL EQUIPMENT - QUẢN LÝ THIẾT BỊ
# ==================================================
class Equipment(db.Model):
    __tablename__ = "equipment"

    id = db.Column(db.Integer, primary_key=True)
    code = db.Column(db.String(50), unique=True, nullable=False)
    name = db.Column(db.String(150), nullable=False)
    category = db.Column(db.String(100), nullable=False, default="Thiết bị khác")
    status = db.Column(db.String(30), nullable=False, default="Đang sử dụng")
    notes = db.Column(db.Text, default="")
    room_id = db.Column(db.Integer, db.ForeignKey("room.id"), nullable=False)

    repair_requests = db.relationship("RepairRequest", backref="equipment", lazy=True)
    storage_records = db.relationship(
        "EquipmentStorage",
        foreign_keys="EquipmentStorage.equipment_id",
        backref="equipment",
        lazy=True,
    )

    def __repr__(self):
        return f"<Equipment {self.code} - {self.name}>"


# ==================================================
# MODEL REPAIR REQUEST - YÊU CẦU SỬA CHỮA
# ==================================================
class RepairRequest(db.Model):
    __tablename__ = "repair_request"

    id = db.Column(db.Integer, primary_key=True)
    equipment_id = db.Column(db.Integer, db.ForeignKey("equipment.id"), nullable=False)
    reporter_id = db.Column(db.Integer, db.ForeignKey("user.id"), nullable=False)
    description = db.Column(db.Text, nullable=False)
    priority = db.Column(db.String(20), nullable=False, default="Bình thường")
    status = db.Column(db.String(30), nullable=False, default="Chờ xử lý")
    created_at = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)

    repair_summary = db.Column(db.Text, default="")
    repair_notes = db.Column(db.Text, default="")
    handler_id = db.Column(db.Integer, db.ForeignKey("user.id"), nullable=True)
    completed_at = db.Column(db.DateTime, nullable=True)
    is_replaced = db.Column(db.Boolean, default=False, nullable=False)

    reporter = db.relationship(
        "User", foreign_keys=[reporter_id], backref="repair_requests", lazy=True
    )
    handler = db.relationship(
        "User", foreign_keys=[handler_id], backref="handled_repairs", lazy=True
    )
    storage_record = db.relationship(
        "EquipmentStorage", backref="repair_request", uselist=False, lazy=True
    )

    def __repr__(self):
        return f"<RepairRequest {self.id} - {self.status}>"


# ==================================================
# MODEL EQUIPMENT STORAGE - QUẢN LÝ THIẾT BỊ LƯU KHO
# ==================================================
class EquipmentStorage(db.Model):
    __tablename__ = "equipment_storage"

    id = db.Column(db.Integer, primary_key=True)
    equipment_id = db.Column(db.Integer, db.ForeignKey("equipment.id"), nullable=False)
    replacement_equipment_id = db.Column(
        db.Integer, db.ForeignKey("equipment.id"), nullable=True
    )
    repair_request_id = db.Column(
        db.Integer, db.ForeignKey("repair_request.id"), nullable=True
    )
    from_room_id = db.Column(db.Integer, db.ForeignKey("room.id"), nullable=True)
    warehouse_location = db.Column(db.String(150), default="Kho thiết bị")
    reason = db.Column(db.Text, nullable=False)
    notes = db.Column(db.Text, default="")
    status = db.Column(db.String(30), nullable=False, default="Chờ thanh lý")
    stored_by_id = db.Column(db.Integer, db.ForeignKey("user.id"), nullable=True)
    stored_at = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)

    replacement_equipment = db.relationship(
        "Equipment", foreign_keys=[replacement_equipment_id], lazy=True
    )
    from_room = db.relationship("Room", foreign_keys=[from_room_id], lazy=True)
    stored_by = db.relationship("User", foreign_keys=[stored_by_id], lazy=True)

    def __repr__(self):
        return f"<EquipmentStorage {self.id} - {self.status}>"


# ==================================================
# ĐỒNG BỘ TỰ ĐỘNG THIẾT BỊ LƯU KHO
# ==================================================
def ensure_equipment_in_storage(
    equipment,
    *,
    reason=None,
    notes="",
    warehouse_location="Kho thiết bị",
    storage_status="Chờ thanh lý",
    repair_request_id=None,
    replacement_equipment_id=None,
    from_room_id=None,
    stored_by_id=None,
):
    if equipment is None or equipment.id is None:
        return None

    existing = (
        EquipmentStorage.query.filter(
            EquipmentStorage.equipment_id == equipment.id,
            EquipmentStorage.status.in_(ACTIVE_STORAGE_STATUSES),
        )
        .order_by(EquipmentStorage.id.desc())
        .first()
    )

    if existing:
        if repair_request_id and not existing.repair_request_id:
            existing.repair_request_id = repair_request_id
        if replacement_equipment_id and not existing.replacement_equipment_id:
            existing.replacement_equipment_id = replacement_equipment_id
        if from_room_id and not existing.from_room_id:
            existing.from_room_id = from_room_id
        if reason:
            existing.reason = reason
        if notes:
            existing.notes = notes
        return existing

    record = EquipmentStorage(
        equipment_id=equipment.id,
        replacement_equipment_id=replacement_equipment_id,
        repair_request_id=repair_request_id,
        from_room_id=from_room_id if from_room_id is not None else equipment.room_id,
        warehouse_location=warehouse_location or "Kho thiết bị",
        reason=reason or (equipment.notes or f"Chuyển lưu kho thiết bị {equipment.code}"),
        notes=notes or "",
        status=storage_status,
        stored_by_id=stored_by_id,
    )
    db.session.add(record)
    return record


@event.listens_for(db.Session, "before_flush")
def _auto_sync_storage_before_flush(session, flush_context, instances):
    pending = []
    for obj in list(session.dirty) + list(session.new):
        if not isinstance(obj, Equipment) or obj.status != "Đã lưu kho":
            continue

        already_queued = any(
            isinstance(item, EquipmentStorage) and item.equipment is obj
            for item in session.new
        )
        if already_queued:
            continue

        has_record = False
        if obj.id is not None:
            has_record = (
                session.query(EquipmentStorage.id)
                .filter(EquipmentStorage.equipment_id == obj.id)
                .first()
                is not None
            )

        if not has_record:
            pending.append(
                EquipmentStorage(
                    equipment=obj,
                    from_room_id=obj.room_id,
                    warehouse_location="Kho thiết bị",
                    reason=obj.notes or f"Tự động lưu kho thiết bị {obj.code}",
                    status="Chờ thanh lý",
                )
            )

    if pending:
        session.add_all(pending)
