from flask import Blueprint, render_template, session

from app.extensions import db
from app.models import Equipment, Reservation

researcher_bp = Blueprint("researcher", __name__,url_prefix="/researcher")

@researcher_bp.route("/dashboard")
def dashboard():

    if session.get("role") != "Researcher":
        return "Access Denied", 403

    user_id = session.get("user_id")

    # Total equipment
    total_equipment = db.session.scalar( db.select(db.func.count(Equipment.equipment_id)))

    # Total reservations made by this researcher
    total_reservations = db.session.scalar(
        db.select(db.func.count(Reservation.reservation_id))
        .where(Reservation.user_id == user_id)
    )

    # Pending reservation requests
    pending_reservations = db.session.scalar(
        db.select(db.func.count(Reservation.reservation_id))
        .where(
            Reservation.user_id == user_id,
            Reservation.status == "Pending"
        )
    )

    # Recent reservations
    stmt = (
        db.select(Reservation)
        .where(Reservation.user_id == user_id)
        .order_by(Reservation.reservation_id.desc())
        .limit(5)
    )

    recent_reservations = db.session.scalars(stmt).all()

    return render_template("researcher/dashboard.html",
        total_equipment=total_equipment,
        total_reservations=total_reservations,
        pending_reservations=pending_reservations,
        recent_reservations=recent_reservations
    )
