

from getpass import getpass
from app import app
from models import db, User

with app.app_context():
    username = input("Nhap ten dang nhap moi: ").strip()
    full_name = input("Nhap ho ten: ").strip()
    password = getpass("Nhap mat khau moi: ")
    confirm = getpass("Nhap lai mat khau: ")

    if not username or not full_name:
        print("Ten dang nhap va ho ten khong duoc de trong.")
    elif len(password) < 8:
        print("Mat khau phai co it nhat 8 ky tu.")
    elif password != confirm:
        print("Hai mat khau khong khop.")
    else:
        try:
            user = User.query.filter_by(username=username).first()

            if user:
                user.full_name = full_name
                user.set_password(password)
                user.role = "admin"
                print("Da cap nhat tai khoan quan tri.")
            else:
                user = User(
                    username=username,
                    full_name=full_name,
                    role="admin"
                )
                user.set_password(password)
                db.session.add(user)
                print("Da tao tai khoan quan tri.")

            db.session.commit()
            print("Co the dang nhap bang ten tai khoan moi.")

        except Exception as e:
            db.session.rollback()
            print("Khong the luu tai khoan:", e)
