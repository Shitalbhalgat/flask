from flask import Blueprint, render_template, session
from datetime import date, timedelta

from app.extensions import db
from app.models import Equipment, MaintenanceRecord

technician_bp = Blueprint("technician", __name__,url_prefix="/technician")

@technician_bp.route("/dashboard")
def dashboard():

    if session.get("role") != "Technician":
        return "Access Denied", 403

    total_equipment = db.session.scalar(db.select(db.func.count(Equipment.equipment_id)))

    total_maintenance = db.session.scalar( db.select(db.func.count(MaintenanceRecord.record_id)))

    today = date.today()
    next_month = today + timedelta(days=30)

    upcoming_maintenance = db.session.scalar(
        db.select(db.func.count(MaintenanceRecord.record_id))
        .where(
            MaintenanceRecord.next_due_date >= today,
            MaintenanceRecord.next_due_date <= next_month
        )
    )

    return render_template( "technician/dashboard.html", total_equipment=total_equipment, total_maintenance=total_maintenance, upcoming_maintenance=upcoming_maintenance)
