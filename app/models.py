
from app.extensions import db

# 1. DEPARTMENT MODEL
class Department(db.Model):
    __tablename__ = "department"
    department_id = db.Column(  db.Integer,primary_key=True)
    department_name = db.Column(db.String(100),nullable=False, unique=True )
    cost_center = db.Column(db.String(50))
    head_pi = db.Column(db.String(100))

    # Relationships
    users = db.relationship("User", back_populates="department")
    locations = db.relationship("Location", back_populates="department" )
    equipment = db.relationship("Equipment", back_populates="department" )

# 2. VENDOR MODEL
class Vendor(db.Model):

    __tablename__ = "vendor"
    vendor_id = db.Column( db.Integer, primary_key=True)
    company_name = db.Column( db.String(100), nullable=False)
    contact_no = db.Column( db.String(15), unique=True)
    email = db.Column(  db.String(100),  unique=True)
    service_contract = db.Column(db.Text)
    # Relationships
    maintenance_records = db.relationship(  "MaintenanceRecord",  back_populates="vendor")

# 3. USER MODEL
class User(db.Model):
    __tablename__ = "users"
    user_id = db.Column(  db.Integer,  primary_key=True)
    u_name = db.Column(  db.String(100),  nullable=False)
    role = db.Column(  db.String(50),  nullable=False)
    username = db.Column(  db.String(50),  nullable=False,  unique=True)
    password_hash = db.Column(  db.String(255),  nullable=False)
    u_contactno = db.Column(  db.String(15),  unique=True)
    department_id = db.Column(  db.Integer,  db.ForeignKey("department.department_id",ondelete="SET NULL"  ))
    # Relationships
    department = db.relationship(  "Department",  back_populates="users")
    reservations = db.relationship(  "Reservation",  back_populates="user")
    maintenance_records = db.relationship( "MaintenanceRecord", back_populates="performed_by")

    __table_args__ = (db.CheckConstraint( "role IN ('Admin', 'Technician', 'Researcher')", name="check_user_role"), )

# 4. LOCATION MODEL

class Location(db.Model):

    __tablename__ = "location"
    location_id = db.Column( db.Integer, primary_key=True)
    building = db.Column( db.String(100), nullable=False)
    room_no = db.Column(db.String(50))
    shelf_bench = db.Column(db.String(50))
    department_id = db.Column( db.Integer, db.ForeignKey(     "department.department_id",     ondelete="SET NULL" ))
    # Relationships
    department = db.relationship( "Department", back_populates="locations")
    equipment = db.relationship( "Equipment", back_populates="location")

# 5. EQUIPMENT MODEL

class Equipment(db.Model):

    __tablename__ = "equipment"
    equipment_id = db.Column( db.Integer, primary_key=True)
    name = db.Column( db.String(100), nullable=False)
    category = db.Column(db.String(50))
    manufacturer = db.Column(db.String(100))
    model_no = db.Column(db.String(50))
    serial_no = db.Column( db.String(50), unique=True)
    asset_tag = db.Column( db.String(50), unique=True)
    purchase_date = db.Column(db.Date)
    purchase_cost = db.Column(db.Numeric(10, 2))
    warranty_expiry = db.Column(db.Date)
    department_id = db.Column( db.Integer, db.ForeignKey(  "department.department_id",     ondelete="SET NULL" ))
    location_id = db.Column( db.Integer, db.ForeignKey(     "location.location_id",     ondelete="SET NULL" ))

    # Relationships
    department = db.relationship( "Department", back_populates="equipment")
    location = db.relationship( "Location", back_populates="equipment")
    reservations = db.relationship( "Reservation", back_populates="equipment")
    maintenance_records = db.relationship( "MaintenanceRecord", back_populates="equipment")
    __table_args__ = ( db.CheckConstraint(     "purchase_cost IS NULL OR purchase_cost >= 0",     name="check_equipment_purchase_cost" ),)

# 6. RESERVATION MODEL

class Reservation(db.Model):

    __tablename__ = "reservation"
    reservation_id = db.Column( db.Integer, primary_key=True)
    equipment_id = db.Column( db.Integer, db.ForeignKey("equipment.equipment_id"), nullable=False)
    user_id = db.Column( db.Integer, db.ForeignKey("users.user_id"), nullable=False)
    scheduled_start = db.Column( db.DateTime, nullable=False)
    scheduled_end = db.Column( db.DateTime, nullable=False)
    purpose = db.Column(db.Text)
    status = db.Column( db.String(20), nullable=False, default="Pending")

    # Relationships
    equipment = db.relationship( "Equipment", back_populates="reservations")
    user = db.relationship( "User", back_populates="reservations")

    __table_args__ = (
 db.CheckConstraint(     "scheduled_end > scheduled_start",     name="check_reservation_dates" ),
 db.CheckConstraint(     "status IN ('Pending', 'Approved', 'Rejected', "     "'Cancelled', 'Completed')",     name="check_reservation_status" ),)



# 7. MAINTENANCE RECORD MODEL

class MaintenanceRecord(db.Model):

    __tablename__ = "maintenance_record"
    record_id = db.Column( db.Integer, primary_key=True)
    equipment_id = db.Column( db.Integer, db.ForeignKey("equipment.equipment_id"), nullable=False)
    maintenance_type = db.Column( db.String(50), nullable=False )
    date_performed = db.Column( db.Date, nullable=False)
    performed_by_user_id = db.Column( db.Integer, db.ForeignKey(     "users.user_id",     ondelete="SET NULL" ))
    next_due_date = db.Column(db.Date)
    cost = db.Column(db.Numeric(10, 2))
    vendor_id = db.Column( db.Integer, db.ForeignKey(     "vendor.vendor_id",     ondelete="SET NULL" ))

    # Relationships
    equipment = db.relationship( "Equipment", back_populates="maintenance_records" )
    performed_by = db.relationship( "User", back_populates="maintenance_records")
    vendor = db.relationship( "Vendor", back_populates="maintenance_records")

    __table_args__ = (
 db.CheckConstraint(     "cost IS NULL OR cost >= 0",     name="check_maintenance_cost" ),
 db.CheckConstraint(     "next_due_date IS NULL OR next_due_date >= date_performed",     name="check_maintenance_due_date" ),
    )

