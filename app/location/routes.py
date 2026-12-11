
from flask import Blueprint, render_template, request, redirect, url_for, flash
from app.extensions import db
from app.models import Location, Department

location_bp = Blueprint("location", __name__,url_prefix="/location")

# Location List
@location_bp.route("/")
def location_list():

    locations = db.session.scalars(
        db.select(Location).order_by(Location.location_id.desc())).all()

    return render_template("location/location_list.html", locations=locations)


# Add Location
@location_bp.route("/add", methods=["GET", "POST"])
def add_location():

    departments = db.session.scalars(
        db.select(Department).order_by(Department.department_name)
    ).all()

    if request.method == "POST":

        building = request.form.get("building", "").strip()
        room_no = request.form.get("room_no", "").strip()
        shelf_bench = request.form.get("shelf_bench", "").strip()
        department_id = request.form.get("department_id")

        if not building:
            flash("Building name is required.", "danger")
            return redirect(url_for("location.add_location"))

        location = Location(
            building=building,
            room_no=room_no or None,
            shelf_bench=shelf_bench or None,
            department_id=int(department_id) if department_id else None
        )

        db.session.add(location)
        db.session.commit()

        flash("Location added successfully.", "success")

        return redirect(url_for("location.location_list"))

    return render_template("location/location.html", departments=departments)


# Edit Location
@location_bp.route("/edit/<int:lid>", methods=["GET", "POST"])
def edit_location(lid):

    location = db.get_or_404(Location, lid)

    departments = db.session.scalars(
        db.select(Department).order_by(Department.department_name)
    ).all()

    if request.method == "POST":

        building = request.form.get("building", "").strip()
        department_id = request.form.get("department_id")

        if not building:
            flash("Building name is required.", "danger")
            return redirect(url_for("location.edit_location", lid=lid))

        location.building = building
        location.room_no = request.form.get("room_no", "").strip() or None
        location.shelf_bench = request.form.get("shelf_bench", "").strip() or None
        location.department_id = int(department_id) if department_id else None

        db.session.commit()

        flash("Location updated successfully.", "success")

        return redirect(url_for("location.location_list"))

    return render_template( "location/location.html",location=location,departments=departments)


# Delete Location
@location_bp.route("/delete/<int:lid>", methods=["POST"])
def delete_location(lid):

    location = db.get_or_404(Location, lid)

    db.session.delete(location)
    db.session.commit()

    flash("Location deleted successfully.", "success")

    return redirect(url_for("location.location_list"))
