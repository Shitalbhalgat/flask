
from flask import Blueprint, render_template

from app.models import Equipment, Department, Vendor

main_bp = Blueprint("main", __name__)


@main_bp.route("/")
def index():

    total_equipment = Equipment.query.count()
    total_departments = Department.query.count()
    total_vendors = Vendor.query.count()
    return render_template("index.html", total_equipment=total_equipment,total_departments=total_departments,total_vendors=total_vendors)
