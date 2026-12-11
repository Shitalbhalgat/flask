
from flask import Blueprint, render_template, request, redirect, url_for, flash, session
from app.extensions import db
from app.models import Department
department_bp = Blueprint("department",__name__,url_prefix="/department")

# Department List
@department_bp.route("/")
def department_list():

    departments = db.session.scalars(
        db.select(Department).order_by(
            Department.department_id.desc()
        )
    ).all()

    return render_template("department/department_list.html", departments=departments)


# Add Department
@department_bp.route("/add", methods=["GET", "POST"])
def add_department():

    if request.method == "POST":

        department_name = request.form.get("dname", "").strip()
        cost_center = request.form.get("costcenter", "").strip()
        head_pi = request.form.get("headpi", "").strip()

        if not department_name:
            flash("Department name is required.", "danger")
            return redirect(url_for("department.add_department"))

        existing_department = db.session.scalar(
            db.select(Department).where(
                Department.department_name == department_name
            )
        )

        if existing_department:
            flash("Department already exists.", "warning")
            return redirect(url_for("department.add_department"))

        department = Department(
            department_name=department_name,
            cost_center=cost_center or None,
            head_pi=head_pi or None
        )

        db.session.add(department)
        db.session.commit()

        flash("Department added successfully.", "success")

        return redirect(url_for("department.department_list"))

    return render_template("department/department.html")


# Update Department
@department_bp.route("/edit/<int:did>", methods=["GET", "POST"])
def edit_department(did):

    department = db.get_or_404(Department, did)

    if request.method == "POST":

        department_name = request.form.get("dname", "").strip()

        if not department_name:
            flash("Department name is required.", "danger")
            return redirect(
                url_for("department.edit_department", did=did)
            )

        duplicate = db.session.scalar(
            db.select(Department).where(
                Department.department_name == department_name,
                Department.department_id != did
            )
        )

        if duplicate:
            flash("Department name already exists.", "warning")
            return redirect(
                url_for("department.edit_department", did=did)
            )

        department.department_name = department_name
        department.cost_center = request.form.get("costcenter", "").strip() or None
        department.head_pi = request.form.get("headpi", "").strip() or None

        db.session.commit()

        flash("Department updated successfully.", "success")

        return redirect(url_for("department.department_list"))

    return render_template("department/department.html",department=department )


# Delete Department
@department_bp.route("/delete/<int:did>", methods=["POST"])
def delete_department(did):

    department = db.get_or_404(Department, did)

    db.session.delete(department)
    db.session.commit()

    flash("Department deleted successfully.", "success")

    return redirect(url_for("department.department_list"))
