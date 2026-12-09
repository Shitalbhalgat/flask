from flask import Blueprint

maintenance_bp = Blueprint(
    "maintenance", __name__, url_prefix="/maintenance"
)

@maintenance_bp.route("/")
def maintenance():
    return "Maintenance Records"
