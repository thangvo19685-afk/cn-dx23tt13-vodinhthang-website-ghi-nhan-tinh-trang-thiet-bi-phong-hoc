
import os
from datetime import datetime
from functools import wraps

from flask import (

    Flask,
    abort,
    flash,
    redirect,
    render_template,
    request,
    url_for,
)
from flask_login import (
    LoginManager,
    current_user,
    login_required,
    login_user,
    logout_user,
)
from itsdangerous import BadSignature, SignatureExpired, URLSafeTimedSerializer
from sqlalchemy import or_
from sqlalchemy.exc import SQLAlchemyError
from werkzeug.security import check_password_hash, generate_password_hash

from models import (
    ACTIVE_STORAGE_STATUSES,
    EQUIPMENT_CATEGORIES,
    EQUIPMENT_STATUSES,
    REPAIR_PRIORITIES,
    REPAIR_STATUSES,
    STORAGE_STATUSES,
    Equipment,
    EquipmentStorage,
    RepairRequest,
    Room,
    User,
    db,
    ensure_equipment_in_storage,
)

# =========================================================
# 1. CẤU HÌNH ỨNG DỤNG VÀ CƠ SỞ DỮ LIỆU
# =========================================================

app = Flask(__name__)

app.config["SECRET_KEY"] = os.environ.get(
    "SECRET_KEY",
    "doi-chuoi-nay-thanh-khoa-bi-mat",
)

BASE_DIR = os.path.abspath(os.path.dirname(__file__))
INSTANCE_DIR = os.path.join(BASE_DIR, "instance")
os.makedirs(INSTANCE_DIR, exist_ok=True)

DATABASE_PATH = os.path.join(INSTANCE_DIR, "thietbi.db")

app.config["SQLALCHEMY_DATABASE_URI"] = (
    "sqlite:///" + DATABASE_PATH.replace("\\", "/")
)
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db.init_app(app)


# =========================================================
# 2. CẤU HÌNH ĐĂNG NHẬP
# =========================================================

login_manager = LoginManager()
login_manager.init_app(app)
login_manager.login_view = "login"
login_manager.login_message = "Vui lòng đăng nhập để tiếp tục."
login_manager.login_message_category = "warning"

@login_manager.unauthorized_handler
def unauthorized():
    from flask import session
    msg = login_manager.login_message
    cat = login_manager.login_message_category or "warning"
    if not any(c == cat and m == msg for c, m in session.get("_flashes", [])):
        flash(msg, cat)
    nxt = request.full_path if request.method == "GET" else None
    return redirect(url_for("login", next=nxt))



@login_manager.user_loader
def load_user(user_id):
    try:
        return db.session.get(User, int(user_id))
    except (ValueError, TypeError):
        return None


# =========================================================
# 3. PHÂN QUYỀN NGƯỜI DÙNG
# =========================================================

def roles_required(*allowed_roles):
    """Chỉ cho phép người dùng có vai trò nằm trong allowed_roles truy cập."""
    def decorator(view_function):
        @wraps(view_function)
        @login_required
        def wrapper(*args, **kwargs):
            if current_user.role not in allowed_roles:
                abort(403)
            return view_function(*args, **kwargs)

        return wrapper

    return decorator


admin_required = roles_required("admin")
staff_required = roles_required("admin", "staff")
user_required = roles_required("admin", "teacher", "staff")


def _append_note(existing, line):
    line = (line or "").strip()
    if not line:
        return existing or ""
    if line in (existing or ""):
        return existing or ""
    return f"{existing}\n{line}".strip() if existing else line


# =========================================================
# 4. TRANG CHỦ VÀ THỐNG KÊ
# =========================================================

@app.route("/")
@user_required
def index():
    room_count = Room.query.count()
    equipment_count = Equipment.query.count()

    if current_user.role == "teacher":
        repair_query = RepairRequest.query.filter_by(reporter_id=current_user.id)
    else:
        repair_query = RepairRequest.query

    repair_count = repair_query.count()
    storage_count = EquipmentStorage.query.filter(
        EquipmentStorage.status.in_(ACTIVE_STORAGE_STATUSES)
    ).count()

    in_use = Equipment.query.filter_by(status="Đang sử dụng").count()
    damaged = Equipment.query.filter_by(status="Hư hỏng").count()
    repairing = Equipment.query.filter_by(status="Đang sửa chữa").count()
    repaired_eq = Equipment.query.filter_by(status="Đã sửa xong").count()
    discontinued = Equipment.query.filter_by(status="Ngừng sử dụng").count()
    stored_equipment = Equipment.query.filter_by(status="Đã lưu kho").count()

    pending_requests = repair_query.filter_by(status="Chờ xử lý").count()
    processing_requests = repair_query.filter_by(status="Đang xử lý").count()
    repaired_requests = repair_query.filter_by(status="Đã sửa xong").count()
    completed_requests = repair_query.filter_by(status="Hoàn thành").count()
    cancelled_requests = repair_query.filter_by(status="Đã hủy").count()

    recent_requests = repair_query.order_by(RepairRequest.id.desc()).limit(5).all()

    return render_template(
        "dashboard.html",
        room_count=room_count,
        equipment_count=equipment_count,
        repair_count=repair_count,
        storage_count=storage_count,
        in_use=in_use,
        damaged=damaged,
        repairing=repairing,
        repaired_eq=repaired_eq,
        discontinued=discontinued,
        stored_equipment=stored_equipment,
        pending_requests=pending_requests,
        processing_requests=processing_requests,
        repaired_requests=repaired_requests,
        completed_requests=completed_requests,
        cancelled_requests=cancelled_requests,
        recent_requests=recent_requests,
    )


# =========================================================
# 5. ĐĂNG NHẬP / ĐĂNG XUẤT
# =========================================================

@app.route("/dang-nhap", methods=["GET", "POST"])
def login():
    if current_user.is_authenticated:
        return redirect(url_for("index"))

    if request.method == "POST":
        username = request.form.get("username", "").strip()
        password = request.form.get("password", "")

        user = User.query.filter_by(username=username).first()

        if user and check_password_hash(user.password_hash, password):
            login_user(user)
            flash("Đăng nhập thành công.", "success")

            next_page = request.args.get("next", "")
            if (
                next_page.startswith("/")
                and not next_page.startswith("//")
                and "\\" not in next_page
            ):
                return redirect(next_page)

            return redirect(url_for("index"))

        flash("Tên đăng nhập hoặc mật khẩu không đúng.", "danger")

    return render_template("login.html")


@app.route("/dang-xuat", methods=["POST"])
@login_required
def logout():
    logout_user()
    flash("Bạn đã đăng xuất.", "success")
    return redirect(url_for("login"))


# =========================================================
# 6. QUẢN LÝ PHÒNG HỌC
# =========================================================

@app.route("/phong-hoc", endpoint="room_list")
@user_required
def rooms():
    danh_sach_phong = Room.query.order_by(Room.name.asc()).all()
    return render_template(
        "rooms.html",
        rooms=danh_sach_phong,
        danh_sach_phong=danh_sach_phong,
    )


@app.route("/phong-hoc/them", methods=["GET", "POST"])
@admin_required
def room_add():
    if request.method == "POST":
        name = (request.form.get("name") or "").strip()
        location = (request.form.get("location") or "").strip()
        description = (request.form.get("description") or "").strip()
        if not name:
            flash("Vui lòng nhập tên phòng học.", "warning")
            return render_template("room_form.html", title="Thêm phòng học", room=None)
        if Room.query.filter_by(name=name).first():
            flash("Tên phòng học đã tồn tại.", "warning")
            return render_template("room_form.html", title="Thêm phòng học", room=None)
        room = Room(name=name, location=location, description=description)
        db.session.add(room)
        try:
            db.session.commit()
        except Exception:
            db.session.rollback()
            flash("Không thể lưu phòng học (có thể trùng tên hoặc lỗi cơ sở dữ liệu).", "danger")
            return render_template("room_form.html", title="Thêm phòng học", room=None)
        flash("Đã thêm phòng học.", "success")
        return redirect(url_for("room_list"))
    return render_template("room_form.html", title="Thêm phòng học", room=None)

@app.route("/phong-hoc/sua/<int:room_id>", methods=["GET", "POST"])
@admin_required
def room_edit(room_id):
    room = db.get_or_404(Room, room_id)

    if request.method == "POST":
        name = request.form.get("name", "").strip()
        location = request.form.get("location", "").strip()
        description = request.form.get("description", "").strip()

        if not name:
            flash("Tên phòng học không được để trống.", "warning")
        elif Room.query.filter(Room.name == name, Room.id != room.id).first():
            flash("Tên phòng học đã được sử dụng.", "danger")
        else:
            room.name = name
            room.location = location
            room.description = description
            try:
                db.session.commit()
                flash("Cập nhật phòng học thành công.", "success")
                return redirect(url_for("room_list"))
            except SQLAlchemyError:
                db.session.rollback()
                flash("Không thể cập nhật phòng học.", "danger")

    return render_template("room_form.html", title="Sửa phòng học", room=room)


@app.route("/phong-hoc/xoa/<int:room_id>", methods=["POST"])
@admin_required
def room_delete(room_id):
    room = db.get_or_404(Room, room_id)

    if Equipment.query.filter_by(room_id=room.id).first():
        flash("Không thể xóa phòng vì vẫn còn thiết bị thuộc phòng này.", "danger")
        return redirect(url_for("room_list"))

    try:
        db.session.delete(room)
        db.session.commit()
        flash("Đã xóa phòng học thành công.", "success")
    except SQLAlchemyError:
        db.session.rollback()
        flash("Không thể xóa phòng học.", "danger")

    return redirect(url_for("room_list"))


# =========================================================
# 7. QUẢN LÝ THIẾT BỊ
# =========================================================

@app.route("/thiet-bi")
@user_required
def equipment_list():
    keyword = request.args.get("keyword", "").strip()
    room_id = request.args.get("room_id", "").strip()
    category = request.args.get("category", "").strip()
    status = request.args.get("status", "").strip()

    query = Equipment.query

    if keyword:
        query = query.filter(
            or_(
                Equipment.code.ilike(f"%{keyword}%"),
                Equipment.name.ilike(f"%{keyword}%"),
            )
        )

    if room_id:
        try:
            query = query.filter(Equipment.room_id == int(room_id))
        except ValueError:
            flash("Mã phòng học không hợp lệ.", "warning")

    if category in EQUIPMENT_CATEGORIES:
        query = query.filter(Equipment.category == category)

    if status in EQUIPMENT_STATUSES:
        query = query.filter(Equipment.status == status)

    items = query.order_by(Equipment.name.asc()).all()
    room_list = Room.query.order_by(Room.name.asc()).all()

    return render_template(
        "equipment.html",
        equipment=items,
        danh_sach_thiet_bi=items,
        rooms=room_list,
        categories=EQUIPMENT_CATEGORIES,
        statuses=EQUIPMENT_STATUSES,
        keyword=keyword,
        selected_room=room_id,
        selected_category=category,
        selected_status=status,
    )


@app.route("/thiet-bi/danh-sach")
@user_required
def equipment():
    return redirect(url_for("equipment_list"))


@app.route("/thiet-bi/them", methods=["GET", "POST"])
@admin_required
def equipment_add():
    room_list = Room.query.order_by(Room.name.asc()).all()

    if request.method == "POST":
        code = request.form.get("code", "").strip()
        name = request.form.get("name", "").strip()
        category = request.form.get("category", "").strip()
        status = request.form.get("status", "Đang sử dụng").strip()
        notes = request.form.get("notes", "").strip()
        room_id = request.form.get("room_id", "").strip()

        errors = []
        if not code or not name:
            errors.append("Mã và tên thiết bị không được để trống.")
        if Equipment.query.filter_by(code=code).first():
            errors.append("Mã thiết bị đã tồn tại.")
        if category not in EQUIPMENT_CATEGORIES:
            errors.append("Vui lòng chọn loại thiết bị hợp lệ.")
        if status not in EQUIPMENT_STATUSES:
            errors.append("Tình trạng thiết bị không hợp lệ.")

        room = None
        try:
            room = db.session.get(Room, int(room_id))
        except (ValueError, TypeError):
            pass

        if room is None:
            errors.append("Vui lòng chọn phòng học hợp lệ.")

        if errors:
            for message in errors:
                flash(message, "warning")
        else:
            item = Equipment(
                code=code,
                name=name,
                category=category,
                status=status,
                notes=notes,
                room_id=room.id,
            )
            try:
                db.session.add(item)
                db.session.flush()
                if status == "Đã lưu kho":
                    ensure_equipment_in_storage(
                        item,
                        reason=notes or f"Lưu kho thiết bị {code}",
                        from_room_id=room.id,
                        stored_by_id=current_user.id,
                    )
                db.session.commit()
                flash("Thêm thiết bị thành công.", "success")
                return redirect(url_for("equipment_list"))
            except SQLAlchemyError:
                db.session.rollback()
                flash("Không thể thêm thiết bị. Hãy kiểm tra dữ liệu.", "danger")

    return render_template(
        "equipment_form.html",
        title="Thêm thiết bị",
        item=None,
        rooms=room_list,
        categories=EQUIPMENT_CATEGORIES,
        statuses=EQUIPMENT_STATUSES,
    )


@app.route("/thiet-bi/sua/<int:equipment_id>", methods=["GET", "POST"])
@admin_required
def equipment_edit(equipment_id):
    item = db.get_or_404(Equipment, equipment_id)
    room_list = Room.query.order_by(Room.name.asc()).all()
    old_room_id = item.room_id

    if request.method == "POST":
        code = request.form.get("code", "").strip()
        name = request.form.get("name", "").strip()
        category = request.form.get("category", "").strip()
        status = request.form.get("status", "").strip()
        notes = request.form.get("notes", "").strip()
        room_id = request.form.get("room_id", "").strip()

        duplicate = (
            Equipment.query.filter(
                Equipment.code == code, Equipment.id != item.id
            ).first()
            if code
            else None
        )

        room = None
        try:
            room = db.session.get(Room, int(room_id))
        except (ValueError, TypeError):
            pass

        valid = True
        if not code or not name:
            flash("Mã và tên thiết bị không được để trống.", "warning")
            valid = False
        elif duplicate:
            flash("Mã thiết bị đã được sử dụng.", "danger")
            valid = False

        if category not in EQUIPMENT_CATEGORIES:
            flash("Loại thiết bị không hợp lệ.", "warning")
            valid = False
        if status not in EQUIPMENT_STATUSES:
            flash("Tình trạng thiết bị không hợp lệ.", "warning")
            valid = False
        if room is None:
            flash("Vui lòng chọn phòng học hợp lệ.", "warning")
            valid = False

        if valid:
            item.code = code
            item.name = name
            item.category = category
            item.status = status
            item.notes = notes
            item.room_id = room.id
            try:
                if status == "Đã lưu kho":
                    ensure_equipment_in_storage(
                        item,
                        reason=notes or f"Chuyển lưu kho thiết bị {code}",
                        from_room_id=old_room_id,
                        stored_by_id=current_user.id,
                    )
                db.session.commit()
                flash("Cập nhật thiết bị thành công.", "success")
                return redirect(url_for("equipment_list"))
            except SQLAlchemyError:
                db.session.rollback()
                flash("Không thể cập nhật thiết bị.", "danger")

    return render_template(
        "equipment_form.html",
        title="Sửa thiết bị",
        item=item,
        rooms=room_list,
        categories=EQUIPMENT_CATEGORIES,
        statuses=EQUIPMENT_STATUSES,
    )


@app.route("/thiet-bi/xoa/<int:equipment_id>", methods=["POST"])
@admin_required
def equipment_delete(equipment_id):
    item = db.get_or_404(Equipment, equipment_id)

    has_repairs = RepairRequest.query.filter_by(equipment_id=item.id).first()
    has_storage = EquipmentStorage.query.filter(
        or_(
            EquipmentStorage.equipment_id == item.id,
            EquipmentStorage.replacement_equipment_id == item.id,
        )
    ).first()

    if has_repairs or has_storage:
        flash(
            "Không thể xóa thiết bị đã có lịch sử sửa chữa hoặc lưu kho.",
            "warning",
        )
        return redirect(url_for("equipment_list"))

    try:
        db.session.delete(item)
        db.session.commit()
        flash("Đã xóa thiết bị thành công.", "success")
    except SQLAlchemyError:
        db.session.rollback()
        flash("Không thể xóa thiết bị.", "danger")

    return redirect(url_for("equipment_list"))


# =========================================================
# 8. YÊU CẦU SỬA CHỮA & CẬP NHẬT SAU SỬA CHỮA
# =========================================================

@app.route("/yeu-cau-sua-chua/them", methods=["GET", "POST"])
@user_required
def repair_request_add():
    equipment_list = Equipment.query.order_by(Equipment.name.asc()).all()

    if request.method == "POST":
        equipment_id = request.form.get("equipment_id", "").strip()
        priority = request.form.get("priority", "Bình thường").strip()
        description = request.form.get("description", "").strip()

        item = None
        try:
            item = db.session.get(Equipment, int(equipment_id))
        except (ValueError, TypeError):
            pass

        if item is None:
            flash("Vui lòng chọn thiết bị hợp lệ.", "warning")
        elif priority not in REPAIR_PRIORITIES:
            flash("Mức độ ưu tiên không hợp lệ.", "warning")
        elif not description:
            flash("Vui lòng mô tả sự cố.", "warning")
        else:
            repair = RepairRequest(
                equipment_id=item.id,
                reporter_id=current_user.id,
                description=description,
                priority=priority,
                status="Chờ xử lý",
            )
            try:
                if item.status not in ("Đã lưu kho", "Ngừng sử dụng"):
                    item.status = "Hư hỏng"
                db.session.add(repair)
                db.session.commit()
                flash("Gửi yêu cầu sửa chữa thành công.", "success")
                return redirect(url_for("requests"))
            except SQLAlchemyError:
                db.session.rollback()
                flash("Không thể gửi yêu cầu sửa chữa.", "danger")

    return render_template(
        "repair_request_form.html",
        equipment_list=equipment_list,
        priorities=REPAIR_PRIORITIES,
    )


@app.route("/yeu-cau-sua-chua")
@user_required
def requests():
    query = RepairRequest.query
    if current_user.role == "teacher":
        query = query.filter_by(reporter_id=current_user.id)

    repair_list = query.order_by(RepairRequest.id.desc()).all()
    replacement_candidates = Equipment.query.filter(
        Equipment.status != "Đã lưu kho"
    ).order_by(Equipment.code.asc()).all()

    return render_template(
        "requests.html",
        requests=repair_list,
        danh_sach_yeu_cau=repair_list,
        statuses=REPAIR_STATUSES,
        storage_statuses=STORAGE_STATUSES,
        replacement_candidates=replacement_candidates,
    )


@app.route(
    "/yeu-cau-sua-chua/cap-nhat/<int:request_id>",
    methods=["GET", "POST"],
)
@staff_required
def repair_request_update(request_id):
    repair = db.get_or_404(RepairRequest, request_id)
    replacement_candidates = Equipment.query.filter(
        Equipment.id != repair.equipment_id,
        Equipment.status != "Đã lưu kho",
    ).order_by(Equipment.code.asc()).all()

    if request.method == "GET":
        return render_template(
            "repair_update_form.html",
            repair=repair,
            statuses=REPAIR_STATUSES,
            storage_statuses=STORAGE_STATUSES,
            replacement_candidates=replacement_candidates,
        )

    new_status = request.form.get("status", "").strip()
    repair_summary = request.form.get("repair_summary", "").strip()
    repair_notes = request.form.get("repair_notes", "").strip()
    is_replaced = request.form.get("is_replaced") == "1"

    replacement_id_raw = request.form.get("replacement_equipment_id", "").strip()
    warehouse_location = (
        request.form.get("warehouse_location", "Kho thiết bị").strip()
        or "Kho thiết bị"
    )
    storage_status = request.form.get("storage_status", "Chờ thanh lý").strip()
    storage_notes = request.form.get("storage_notes", "").strip()

    if new_status not in REPAIR_STATUSES:
        flash("Trạng thái yêu cầu không hợp lệ.", "warning")
        return redirect(url_for("requests"))

    if storage_status not in STORAGE_STATUSES:
        storage_status = "Chờ thanh lý"

    replacement_item = None
    if replacement_id_raw:
        try:
            replacement_item = db.session.get(Equipment, int(replacement_id_raw))
        except (ValueError, TypeError):
            replacement_item = None

    try:
        repair.status = new_status
        repair.repair_summary = repair_summary
        repair.repair_notes = repair_notes
        repair.handler_id = current_user.id
        repair.is_replaced = is_replaced

        old_equipment = repair.equipment
        from_room_id = old_equipment.room_id

        if new_status == "Đang xử lý":
            repair.completed_at = None
            if not is_replaced:
                old_equipment.status = "Đang sửa chữa"

        elif new_status == "Chờ xử lý":
            repair.completed_at = None
            if not is_replaced:
                old_equipment.status = "Hư hỏng"

        elif new_status == "Đã sửa xong":
            if repair.completed_at is None:
                repair.completed_at = datetime.utcnow()
            if is_replaced:
                old_equipment.status = "Đã lưu kho"
                old_equipment.notes = _append_note(
                    old_equipment.notes,
                    f"[Lưu kho] {repair_summary or repair.description}",
                )
                ensure_equipment_in_storage(
                    old_equipment,
                    reason=repair_summary or repair.description,
                    notes=storage_notes or repair_notes,
                    warehouse_location=warehouse_location,
                    storage_status=(
                        "Đã thay thế" if replacement_item else storage_status
                    ),
                    repair_request_id=repair.id,
                    replacement_equipment_id=(
                        replacement_item.id if replacement_item else None
                    ),
                    from_room_id=from_room_id,
                    stored_by_id=current_user.id,
                )
                if replacement_item and replacement_item.id != old_equipment.id:
                    replacement_item.room_id = from_room_id
                    replacement_item.status = "Đang sử dụng"
            else:
                old_equipment.status = "Đã sửa xong"

        elif new_status == "Hoàn thành":
            if repair.completed_at is None:
                repair.completed_at = datetime.utcnow()

            if is_replaced:
                old_equipment.status = "Đã lưu kho"
                old_equipment.notes = _append_note(
                    old_equipment.notes,
                    f"[Lưu kho] {repair_summary or repair.description}",
                )

                if replacement_item and replacement_item.id != old_equipment.id:
                    replacement_item.room_id = from_room_id
                    replacement_item.status = "Đang sử dụng"

                storage_record = repair.storage_record
                reason_text = repair_summary or repair.description

                if storage_record is None:
                    ensure_equipment_in_storage(
                        old_equipment,
                        reason=reason_text,
                        notes=storage_notes or repair_notes,
                        warehouse_location=warehouse_location,
                        storage_status=storage_status,
                        repair_request_id=repair.id,
                        replacement_equipment_id=(
                            replacement_item.id if replacement_item else None
                        ),
                        from_room_id=from_room_id,
                        stored_by_id=current_user.id,
                    )
                else:
                    storage_record.replacement_equipment_id = (
                        replacement_item.id if replacement_item else None
                    )
                    storage_record.from_room_id = from_room_id
                    storage_record.warehouse_location = warehouse_location
                    storage_record.reason = reason_text
                    storage_record.notes = storage_notes or repair_notes
                    storage_record.status = storage_status
                    storage_record.stored_by_id = current_user.id
            else:
                old_equipment.status = "Đang sử dụng"

        # Nếu "Đã hủy": giữ nguyên tình trạng thiết bị hiện tại.
        db.session.commit()
        flash("Cập nhật kết quả sửa chữa thành công.", "success")

    except SQLAlchemyError:
        db.session.rollback()
        flash("Không thể cập nhật tiến độ sửa chữa.", "danger")

    return redirect(url_for("requests"))


# =========================================================
# 9. KHO LƯU TRỮ THIẾT BỊ THAY THẾ
# =========================================================

@app.route("/kho-thiet-bi")
@staff_required
def storage_list():
    status = request.args.get("status", "").strip()
    query = EquipmentStorage.query

    if status in STORAGE_STATUSES:
        query = query.filter(EquipmentStorage.status == status)

    records = query.order_by(EquipmentStorage.stored_at.desc()).all()
    return render_template(
        "storage.html",
        records=records,
        statuses=STORAGE_STATUSES,
        selected_status=status,
        all_equipment=Equipment.query.order_by(Equipment.code.asc()).all(),
        categories=EQUIPMENT_CATEGORIES,
    )




@app.route("/kho-thiet-bi/them", methods=["POST"])
@staff_required
def storage_add():
    mode = request.form.get("mode", "existing").strip()
    warehouse_location = (
        request.form.get("warehouse_location", "Kho thiết bị").strip()
        or "Kho thiết bị"
    )
    storage_status = request.form.get("storage_status", "Chờ thanh lý").strip()
    if storage_status not in STORAGE_STATUSES:
        storage_status = "Chờ thanh lý"

    reason = request.form.get("reason", "").strip()
    notes = request.form.get("notes", "").strip()
    old_room_id = None

    if mode == "new":
        code = request.form.get("code", "").strip()
        name = request.form.get("name", "").strip()
        category = request.form.get("category", "").strip()

        if not code or not name:
            flash("Mã và tên thiết bị không được để trống.", "warning")
            return redirect(url_for("storage_list"))
        if Equipment.query.filter_by(code=code).first():
            flash("Mã thiết bị đã tồn tại.", "danger")
            return redirect(url_for("storage_list"))
        if category not in EQUIPMENT_CATEGORIES:
            category = EQUIPMENT_CATEGORIES[0]

        item = Equipment(
            code=code,
            name=name,
            category=category,
            status="Đã lưu kho",
            notes=notes,
            room_id=None,
        )
        db.session.add(item)
        db.session.flush()
    else:
        equipment_id = request.form.get("equipment_id", "").strip()
        try:
            item = db.session.get(Equipment, int(equipment_id))
        except (ValueError, TypeError):
            item = None

        if item is None:
            flash("Vui lòng chọn thiết bị hợp lệ để đưa vào kho.", "warning")
            return redirect(url_for("storage_list"))

        old_room_id = item.room_id
        item.status = "Đã lưu kho"
        item.room_id = None
        if notes:
            item.notes = notes

    try:
        ensure_equipment_in_storage(
            item,
            reason=reason or f"Nhập kho thiết bị {item.code}",
            notes=notes,
            warehouse_location=warehouse_location,
            storage_status=storage_status,
            from_room_id=old_room_id,
            stored_by_id=current_user.id,
        )
        db.session.commit()
        flash(f"Đã đưa thiết bị {item.code} vào kho.", "success")
    except SQLAlchemyError:
        db.session.rollback()
        flash("Không thể thêm thiết bị vào kho.", "danger")

    return redirect(url_for("storage_list"))
@app.route("/kho-thiet-bi/cap-nhat/<int:storage_id>", methods=["POST"])
@staff_required
def storage_update(storage_id):
    record = db.get_or_404(EquipmentStorage, storage_id)
    new_status = request.form.get("status", "").strip()
    warehouse_location = request.form.get("warehouse_location", "").strip()
    notes = request.form.get("notes", "").strip()

    if new_status not in STORAGE_STATUSES:
        flash("Trạng thái lưu kho không hợp lệ.", "warning")
        return redirect(url_for("storage_list"))

    try:
        record.status = new_status
        if warehouse_location:
            record.warehouse_location = warehouse_location
        record.notes = notes
        record.stored_by_id = current_user.id

        if record.equipment:
            if new_status in ACTIVE_STORAGE_STATUSES:
                record.equipment.status = "Đã lưu kho"
            elif new_status == "Đã thanh lý":
                record.equipment.status = "Ngừng sử dụng"

        db.session.commit()
        flash("Cập nhật trạng thái lưu kho thành công.", "success")
    except SQLAlchemyError:
        db.session.rollback()
        flash("Không thể cập nhật trạng thái lưu kho.", "danger")

    return redirect(url_for("storage_list"))


# =========================================================
# 10. QUẢN LÝ TÀI KHOẢN
# =========================================================

@app.route("/tai-khoan")
@admin_required
def users():
    account_list = User.query.order_by(User.id.desc()).all()
    return render_template(
        "users.html",
        users=account_list,
        danh_sach_tai_khoan=account_list,
    )


# =========================================================
# 11. XỬ LÝ LỖI
# =========================================================

@app.errorhandler(403)
def forbidden(error):
    return "Bạn không có quyền truy cập chức năng này.", 403


@app.errorhandler(404)
def not_found(error):
    return "Không tìm thấy trang bạn yêu cầu.", 404


# =========================================================
# 12. KHỞI TẠO VÀ CHẠY ỨNG DỤNG
# =========================================================

if __name__ == "__main__":
    with app.app_context():
        db.create_all()
        print("Đường dẫn cơ sở dữ liệu:", DATABASE_PATH)
        print("Đã kiểm tra và tạo các bảng còn thiếu.")

    app.run(debug=True)

def _reset_serializer():
    return URLSafeTimedSerializer(app.config["SECRET_KEY"], salt="reset-password-salt")


def _apply_new_password(user, new_password):
    if hasattr(user, "set_password") and callable(user.set_password):
        user.set_password(new_password)
    else:
        user.password_hash = generate_password_hash(new_password)


@app.route("/quen-mat-khau", methods=["GET", "POST"])
def forgot_password():
    reset_url = None
    if request.method == "POST":
        username = request.form.get("username", "").strip().lower()
        user = User.query.filter(User.username.ilike(username)).first() if username else None

        if not user:
            flash("Không tìm thấy tài khoản phù hợp.", "warning")
            return render_template("forgot_password.html", reset_url=None)

        token = _reset_serializer().dumps({"user_id": user.id, "username": user.username})
        reset_url = url_for("reset_password", token=token, _external=True)
        flash(
            f"Đã tạo liên kết đặt lại mật khẩu cho {user.username} (hiệu lực 15 phút).",
            "success",
        )

    return render_template("forgot_password.html", reset_url=reset_url)


@app.route("/dat-lai-mat-khau/<token>", methods=["GET", "POST"])
def reset_password(token):
    try:
        payload = _reset_serializer().loads(token, max_age=900)
    except SignatureExpired:
        flash("Liên kết đặt lại mật khẩu đã hết hạn.", "danger")
        return redirect(url_for("forgot_password"))
    except BadSignature:
        flash("Liên kết đặt lại mật khẩu không hợp lệ.", "danger")
        return redirect(url_for("forgot_password"))

    user = db.session.get(User, payload.get("user_id"))
    if not user:
        flash("Tài khoản không còn tồn tại.", "danger")
        return redirect(url_for("forgot_password"))

    if request.method == "POST":
        password = request.form.get("password", "")
        confirm = request.form.get("confirm_password", "")

        if len(password) < 6:
            flash("Mật khẩu mới phải có ít nhất 6 ký tự.", "warning")
            return render_template("reset_password.html", user=user, token=token)

        if password != confirm:
            flash("Xác nhận mật khẩu không khớp.", "warning")
            return render_template("reset_password.html", user=user, token=token)

        try:
            _apply_new_password(user, password)
            db.session.commit()
            flash(f"Đã đặt lại mật khẩu cho {user.username}.", "success")
            return redirect(url_for("login"))
        except SQLAlchemyError:
            db.session.rollback()
            flash("Không thể cập nhật mật khẩu.", "danger")

    return render_template("reset_password.html", user=user, token=token)
