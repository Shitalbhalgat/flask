from flask import Blueprint

department_bp = Blueprint(
    "department", __name__, url_prefix="/department"
)

@department_bp.route("/")
def departments():
    return "Department List"
