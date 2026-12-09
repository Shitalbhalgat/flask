--3. Execute your SQL file
--If using pgAdmin, open the Query Tool, paste the SQL code and click Execute.

--If using psql:
--\i 'C:/Users/YourName/Desktop/labtrack_schema.sql'
-- ==========================================
-- LABTRACK DATABASE SCHEMA
-- ==========================================

-- 1. DEPARTMENT TABLE
CREATE TABLE Department (
    Department_ID SERIAL PRIMARY KEY,
    Department_Name VARCHAR(100) NOT NULL UNIQUE,
    Cost_Center VARCHAR(50),
    Head_PI VARCHAR(100)
);


-- 2. VENDOR TABLE
CREATE TABLE Vendor (
    Vendor_ID SERIAL PRIMARY KEY,
    Company_Name VARCHAR(100) NOT NULL,
    Contact_No VARCHAR(15) UNIQUE,
    Email VARCHAR(100) UNIQUE,
    Service_Contract TEXT
);


-- 3. USERS TABLE
CREATE TABLE Users (
    User_ID SERIAL PRIMARY KEY,
    U_Name VARCHAR(100) NOT NULL,

    Role VARCHAR(50) NOT NULL
        CHECK (Role IN ('Admin', 'Technician', 'Researcher')),

    Username VARCHAR(50) NOT NULL UNIQUE,
    Password_Hash VARCHAR(255) NOT NULL,
    U_ContactNo VARCHAR(15) UNIQUE,

    Department_ID INT
        REFERENCES Department(Department_ID)
        ON DELETE SET NULL
);


-- 4. LOCATION TABLE
CREATE TABLE Location (
    Location_ID SERIAL PRIMARY KEY,
    Building VARCHAR(100) NOT NULL,
    Room_No VARCHAR(50),
    Shelf_Bench VARCHAR(50),

    Department_ID INT
        REFERENCES Department(Department_ID)
        ON DELETE SET NULL
);


-- 5. EQUIPMENT TABLE
CREATE TABLE Equipment (
    Equipment_ID SERIAL PRIMARY KEY,
    Name VARCHAR(100) NOT NULL,
    Category VARCHAR(50),
    Manufacturer VARCHAR(100),
    Model_No VARCHAR(50),
    Serial_No VARCHAR(50) UNIQUE,
    Asset_Tag VARCHAR(50) UNIQUE,
    Purchase_Date DATE,
    Purchase_Cost NUMERIC(10,2),
    Warranty_Expiry DATE,

    Department_ID INT
        REFERENCES Department(Department_ID)
        ON DELETE SET NULL,

    Location_ID INT
        REFERENCES Location(Location_ID)
        ON DELETE SET NULL,

    CHECK (Purchase_Cost IS NULL OR Purchase_Cost >= 0)
);


-- 6. RESERVATION TABLE
CREATE TABLE Reservation (
    Reservation_ID SERIAL PRIMARY KEY,

    Equipment_ID INT NOT NULL
        REFERENCES Equipment(Equipment_ID),

    User_ID INT NOT NULL
        REFERENCES Users(User_ID),

    Scheduled_Start TIMESTAMP NOT NULL,
    Scheduled_End TIMESTAMP NOT NULL,

    Purpose TEXT,

    Status VARCHAR(20) NOT NULL DEFAULT 'Pending'
        CHECK (
            Status IN (
                'Pending',
                'Approved',
                'Rejected',
                'Cancelled',
                'Completed'
            )
        ),

    CHECK (Scheduled_End > Scheduled_Start)
);


-- 7. MAINTENANCE RECORD TABLE
CREATE TABLE Maintenance_Record (
    Record_ID SERIAL PRIMARY KEY,

    Equipment_ID INT NOT NULL
        REFERENCES Equipment(Equipment_ID),

    Maintenance_Type VARCHAR(50) NOT NULL,
    Date_Performed DATE NOT NULL,

    Performed_By_User_ID INT
        REFERENCES Users(User_ID)
        ON DELETE SET NULL,

    Next_Due_Date DATE,
    Cost NUMERIC(10,2),

    Vendor_ID INT
        REFERENCES Vendor(Vendor_ID)
        ON DELETE SET NULL,

    CHECK (Cost IS NULL OR Cost >= 0),

    CHECK (
        Next_Due_Date IS NULL
        OR Next_Due_Date >= Date_Performed
    )
);


-- ==========================================
-- INDEXES
-- ==========================================

CREATE INDEX idx_users_department
ON Users(Department_ID);

CREATE INDEX idx_location_department
ON Location(Department_ID);

CREATE INDEX idx_equipment_department
ON Equipment(Department_ID);

CREATE INDEX idx_equipment_location
ON Equipment(Location_ID);

CREATE INDEX idx_reservation_equipment
ON Reservation(Equipment_ID);

CREATE INDEX idx_reservation_user
ON Reservation(User_ID);

CREATE INDEX idx_maintenance_equipment
ON Maintenance_Record(Equipment_ID);

CREATE INDEX idx_maintenance_vendor
ON Maintenance_Record(Vendor_ID);


-- ==========================================
-- VERIFY TABLES
-- ==========================================

SELECT table_name
FROM information_schema.tables
WHERE table_schema = 'public'
AND table_type = 'BASE TABLE'
ORDER BY table_name;


-- ==========================================
-- VERIFY TABLE STRUCTURES
-- ==========================================

\d Department
\d Vendor
\d Users
\d Location
\d Equipment
\d Reservation
\d Maintenance_Record
