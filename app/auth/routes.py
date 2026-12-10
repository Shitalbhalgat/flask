from flask import Blueprint, render_template, request
from flask import redirect, url_for, flash, session

from werkzeug.security import check_password_hash

from app.models import User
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
                return redirect(url_for("admin.dashboard"))

            elif user.role == "Technician":
                return redirect(url_for("technician.dashboard"))

            elif user.role == "Researcher":
                return redirect(url_for("researcher.dashboard"))

        flash("Invalid username or password", "error")

    return render_template("auth/login.html")


@auth_bp.route("/logout", methods=["POST"])
def logout():
    session.clear()
    return redirect(url_for("auth.login"))
