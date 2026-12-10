from flask import Blueprint, render_template, request
from flask import redirect, url_for, flash, session
from werkzeug.security import check_password_hash
from app.models import User, Department
from app.extensions import db

auth_bp = Blueprint("auth", __name__, url_prefix="/auth")

@auth_bp.route("/login", methods=["GET", "POST"])
def login():

    if request.method == "POST":

        username = request.form.get("username")
        password = request.form.get("password")

        stmt = db.select(User).where(User.username == username)

        user = db.session.scalars(stmt).first()

        if user and check_password_hash(user.password_hash, password):

            session["user_id"] = user.user_id
            session["username"] = user.username
            session["role"] = user.role

            if user.role == "Admin":
                return redirect(url_for("main.index"))

            elif user.role == "Technician":
                return redirect(url_for("technician.dashboard"))

            elif user.role == "Researcher":
                return redirect(url_for("researcher.dashboard"))

        flash("Invalid username or password", "error")

    return render_template("auth/login.html")
    
@auth_bp.route("/register", methods=["GET", "POST"])
def register():

    if session.get("role") != "Admin":
        return "Access Denied", 403

    if request.method == "POST":

        name = request.form.get("u_name")
        username = request.form.get("username")
        password = request.form.get("password")
        role = request.form.get("role")
        department_id = request.form.get("department_id")

        if not name or not username or not password or not role:
            flash("All fields are required.")
            return redirect(url_for("auth.register"))

        stmt = db.select(User).where(User.username == username)

        if db.session.scalars(stmt).first():
            flash("Username already exists.")
            return redirect(url_for("auth.register"))

        if department_id:
            department_id = int(department_id)

            if not db.session.get(Department, department_id):
                flash("Invalid department.")
                return redirect(url_for("auth.register"))
        else:
            department_id = None

        new_user = User(u_name=name,username=username, password_hash=generate_password_hash(password),role=role,department_id=department_id)

        db.session.add(new_user)
        db.session.commit()

        flash("User created successfully!")

        return redirect(url_for("auth.register"))

    stmt = db.select(Department).order_by(Department.department_name)
    departments = db.session.scalars(stmt).all()

    return render_template( "auth/register.html", departments=departments)

@auth_bp.route("/logout", methods=["POST"])
def logout():
    session.clear()
    return redirect(url_for("auth.login"))
