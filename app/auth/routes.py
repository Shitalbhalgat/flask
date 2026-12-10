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
@auth_bp.route("/users")
def users():

    if session.get("role") != "Admin":
        return "Access Denied", 403

    stmt = db.select(User).order_by(User.user_id)

    users = db.session.scalars(stmt).all()

    return render_template("auth/users.html", users=users)

# Edit user route
@auth_bp.route("/edit/<int:user_id>", methods=["GET", "POST"])
def edit_user(user_id):

    if session.get("role") != "Admin":
        return "Access Denied", 403

    user = db.session.get(User, user_id)

    if not user:
        return "User Not Found", 404

    if request.method == "POST":

        user.u_name = request.form.get("u_name")
        username = request.form.get("username")
        role = request.form.get("role")
        department_id = request.form.get("department_id")
        password = request.form.get("password")

        if not user.u_name or not username or not role:
            flash("Required fields cannot be empty.")
            return redirect(url_for("auth.edit_user", user_id=user_id))

        if role not in ["Admin", "Technician", "Researcher"]:
            flash("Invalid role.")
            return redirect(url_for("auth.edit_user", user_id=user_id))

        # Check duplicate username
        stmt = db.select(User).where(User.username == username, User.user_id != user_id)

        if db.session.scalars(stmt).first():
            flash("Username already exists.")
            return redirect(url_for("auth.edit_user", user_id=user_id))

        if department_id:
            try:
                department_id = int(department_id)
            except ValueError:
                flash("Invalid department.")
                return redirect(url_for("auth.edit_user", user_id=user_id))

            if not db.session.get(Department, department_id):
                flash("Department does not exist.")
                return redirect(url_for("auth.edit_user", user_id=user_id))
        else:
            department_id = None

        user.username = username
        user.role = role
        user.department_id = department_id

        # Change password only if entered
        if password:
            user.password_hash = generate_password_hash(password)

        db.session.commit()

        flash("User updated successfully!")

        return redirect(url_for("auth.users"))

    stmt = db.select(Department).order_by(Department.department_name)
    departments = db.session.scalars(stmt).all()

    return render_template( "auth/edit_user.html",user=user,departments=departments)

# delete user route
@auth_bp.route("/delete/<int:user_id>", methods=["POST"])
def delete_user(user_id):

    if session.get("role") != "Admin":
        return "Access Denied", 403

    user = db.session.get(User, user_id)

    if not user:
        return "User Not Found", 404

    # Prevent Admin from deleting their own account
    if user.user_id == session.get("user_id"):
        flash("You cannot delete your own account.")
        return redirect(url_for("auth.users"))

    db.session.delete(user)
    db.session.commit()

    flash("User deleted successfully!")

    return redirect(url_for("auth.users"))
