
from flask import Flask
from config import Config
from app.extensions import db, migrate


def create_app():

    app = Flask(__name__)

    app.config.from_object(Config)

    db.init_app(app)
    migrate.init_app(app, db)

    # Import models
    from app import models

    # Register Blueprints
    from app.auth.routes import auth_bp
    from app.equipment.routes import equipment_bp
    from app.department.routes import department_bp
    from app.vendor.routes import vendor_bp
    from app.reservation.routes import reservation_bp
    from app.maintenance.routes import maintenance_bp

    app.register_blueprint(auth_bp)
    app.register_blueprint(equipment_bp)
    app.register_blueprint(department_bp)
    app.register_blueprint(vendor_bp)
    app.register_blueprint(reservation_bp)
    app.register_blueprint(maintenance_bp)

    return app
