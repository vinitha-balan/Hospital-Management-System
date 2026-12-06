from flask import Flask, render_template, request, redirect, url_for, session, flash
from db import get_connection
from config import SECRET_KEY

app = Flask(__name__)
app.secret_key = SECRET_KEY

# =========================
# HOME
# =========================

@app.route("/")
def home():
    return render_template("login.html")


# =========================
# REGISTER
# =========================

@app.route("/register", methods=["GET", "POST"])
def register():

    if request.method == "POST":

        username = request.form["username"]
        password = request.form["password"]
        role = request.form["role"]

        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute(
            "SELECT * FROM register WHERE userName=%s",
            (username,)
        )

        existing_user = cursor.fetchone()

        if existing_user:
            flash("Username already exists!")
            cursor.close()
            conn.close()
            return redirect(url_for("register"))

        query = """
        INSERT INTO register(userName, Password, Role)
        VALUES(%s,%s,%s)
        """

        cursor.execute(query, (username, password, role))
        conn.commit()

        cursor.close()
        conn.close()

        flash("Registration Successful!")
        return redirect(url_for("home"))

    return render_template("register.html")


# =========================
# LOGIN
# =========================

@app.route("/login", methods=["POST"])
def login():

    username = request.form["username"]
    password = request.form["password"]
    role = request.form["role"]

    conn = get_connection()
    cursor = conn.cursor()

    query = """
    SELECT *
    FROM register
    WHERE userName=%s
    AND Password=%s
    AND Role=%s
    """

    cursor.execute(query, (username, password, role))

    user = cursor.fetchone()

    cursor.close()
    conn.close()

    if user:

        session["username"] = username
        session["role"] = role

        if role == "Patient":
            return redirect(url_for("patient_dashboard"))

        elif role == "Doctor":
            return redirect(url_for("doctor_dashboard"))

        elif role == "Receptionist":
            return redirect(url_for("receptionist_dashboard"))

        elif role == "Admin":
            return redirect(url_for("admin_dashboard"))

    flash("Invalid Username or Password")
    return redirect(url_for("home"))


# =========================
# DASHBOARDS
# =========================

@app.route("/patient_dashboard")
def patient_dashboard():
    if "username" not in session:
        return redirect(url_for("home"))
    return render_template("patient_dashboard.html")


@app.route("/doctor_dashboard")
def doctor_dashboard():
    if "username" not in session:
        return redirect(url_for("home"))
    return render_template("doctor_dashboard.html")


@app.route("/receptionist_dashboard")
def receptionist_dashboard():
    if "username" not in session:
        return redirect(url_for("home"))
    return render_template("receptionist_dashboard.html")

# =========================
# PATIENT MODULE
# =========================

# Book Appointment
@app.route("/book_appointment", methods=["GET", "POST"])
def book_appointment():

    if "username" not in session:
        return redirect(url_for("home"))

    if request.method == "POST":

        username = session["username"]
        age = request.form["age"]
        sex = request.form["sex"]
        healthissue = request.form["healthissue"]
        mobile = request.form["mobile"]
        address = request.form["address"]

        conn = get_connection()
        cursor = conn.cursor()

        query = """
        INSERT INTO patient
        (username,age,sex,healthissue,mobile,address,
        doctorname,doctor_availability,date,time,status)
        VALUES(%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)
        """

        cursor.execute(query,
        (
            username,
            age,
            sex,
            healthissue,
            mobile,
            address,
            "Not Assigned",
            "Not Fixed",
            "Not Fixed",
            "Not Fixed",
            "Pending"
        ))

        conn.commit()

        cursor.close()
        conn.close()

        flash("Appointment Booked Successfully!")

        return redirect(url_for("patient_dashboard"))

    return render_template("book_appointment.html")


# View Appointment

@app.route("/view_appointment")
def view_appointment():

    if "username" not in session:
        return redirect(url_for("home"))

    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    cursor.execute(
        """
        SELECT *
        FROM patient
        WHERE username=%s
        """,
        (session["username"],)
    )

    appointments = cursor.fetchall()

    cursor.close()
    conn.close()

    return render_template(
        "view_appointment.html",
        appointments=appointments
    )


# Appointment Status

@app.route("/appointment_status")
def appointment_status():

    if "username" not in session:
        return redirect(url_for("home"))

    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    cursor.execute(
        """
        SELECT doctorname,
               doctor_availability,
               date,
               time,
               status
        FROM patient
        WHERE username=%s
        """,
        (session["username"],)
    )

    status = cursor.fetchall()

    cursor.close()
    conn.close()

    return render_template(
        "appointment_status.html",
        status=status
    )
# =========================
# VIEW BILL
# =========================

@app.route("/bill")
def bill():

    if "username" not in session:
        return redirect(url_for("home"))

    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    query = """
    SELECT
        b.bill_id,
        b.patient_id,
        p.username,
        b.consultation_fee,
        b.medicine_charge,
        b.total_amount,
        b.bill_date
    FROM bill b
    JOIN patient p
    ON b.patient_id = p.patient_id
    WHERE p.username=%s
    """

    cursor.execute(query, (session["username"],))

    bills = cursor.fetchall()

    cursor.close()
    conn.close()

    return render_template(
        "bill.html",
        bills=bills
    )


# =========================
# VIEW PRESCRIPTION
# =========================

@app.route("/prescription")
def prescription():

    if "username" not in session:
        return redirect(url_for("home"))

    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    query = """
    SELECT
        pr.medicine_name,
        pr.dose,
        pr.advice
    FROM prescription pr
    JOIN patient p
    ON pr.patient_id = p.patient_id
    WHERE p.username=%s
    """

    cursor.execute(query, (session["username"],))

    medicines = cursor.fetchall()

    cursor.close()
    conn.close()

    return render_template(
        "prescription.html",
        medicines=medicines
    )
# =========================
# DOCTOR MODULE
# =========================

# Add Doctor Profile
@app.route("/doctor_profile", methods=["GET", "POST"])
def doctor_profile():

    if "username" not in session or session["role"] != "Doctor":
        return redirect(url_for("home"))

    if request.method == "POST":

        doctorname = request.form["doctorname"]
        age = request.form["age"]
        gender = request.form["gender"]
        specialization = request.form["specialization"]
        experience = request.form["experience"]
        mobile = request.form["mobile"]
        availability = request.form["availability"]

        conn = get_connection()
        cursor = conn.cursor()

        query = """
        INSERT INTO doctor
        (doctorname,age,gender,specialization,experience,mobile,Availability)
        VALUES(%s,%s,%s,%s,%s,%s,%s)
        """

        cursor.execute(query,
        (
            doctorname,
            age,
            gender,
            specialization,
            experience,
            mobile,
            availability
        ))

        conn.commit()

        cursor.close()
        conn.close()

        flash("Doctor Profile Added Successfully")

        return redirect(url_for("doctor_dashboard"))

    return render_template("doctor_profile.html")


# Edit Doctor Profile
@app.route("/edit_doctor_profile", methods=["GET", "POST"])
def edit_doctor_profile():

    if "username" not in session or session["role"] != "Doctor":
        return redirect(url_for("home"))

    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    if request.method == "POST":

        doctorname = request.form["doctorname"]
        age = request.form["age"]
        gender = request.form["gender"]
        specialization = request.form["specialization"]
        experience = request.form["experience"]
        mobile = request.form["mobile"]
        availability = request.form["availability"]

        update = """
        UPDATE doctor
        SET
        age=%s,
        gender=%s,
        specialization=%s,
        experience=%s,
        mobile=%s,
        Availability=%s
        WHERE doctorname=%s
        """

        cursor.execute(update,
        (
            age,
            gender,
            specialization,
            experience,
            mobile,
            availability,
            doctorname
        ))

        conn.commit()

        flash("Profile Updated Successfully")

    cursor.execute("SELECT * FROM doctor")
    doctors = cursor.fetchall()

    cursor.close()
    conn.close()

    return render_template(
        "doctor_profile.html",
        doctors=doctors
    )


# View Patient Appointments
@app.route("/doctor_appointments")
def doctor_appointments():

    if "username" not in session:
        return redirect(url_for("home"))

    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    cursor.execute("SELECT * FROM patient")

    appointments = cursor.fetchall()

    cursor.close()
    conn.close()

    return render_template(
        "doctor_patients.html",
        appointments=appointments
    )


# View Patient Details
@app.route("/doctor_patients")
def doctor_patients():

    if "username" not in session:
        return redirect(url_for("home"))

    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    cursor.execute("""
        SELECT
        patient_id,
        username,
        age,
        sex,
        mobile,
        address
        FROM patient
    """)

    patients = cursor.fetchall()

    cursor.close()
    conn.close()

    return render_template(
        "doctor_patients.html",
        patients=patients
    )


# Write Prescription
@app.route("/write_prescription", methods=["GET", "POST"])
def write_prescription():

    if "username" not in session:
        return redirect(url_for("home"))

    if request.method == "POST":

        patient_id = request.form["patient_id"]
        medicine_name = request.form["medicine_name"]
        dose = request.form["dose"]
        advice = request.form["advice"]

        conn = get_connection()
        cursor = conn.cursor()

        query = """
        INSERT INTO prescription
        (patient_id,medicine_name,dose,advice)
        VALUES(%s,%s,%s,%s)
        """

        cursor.execute(
            query,
            (
                patient_id,
                medicine_name,
                dose,
                advice
            )
        )

        conn.commit()

        cursor.close()
        conn.close()

        flash("Prescription Saved Successfully")

        return redirect(url_for("doctor_dashboard"))

    return render_template("write_prescription.html")
# =========================
# RECEPTIONIST MODULE
# =========================

# Receptionist Profile
@app.route("/receptionist_profile", methods=["GET", "POST"])
def receptionist_profile():

    if "username" not in session or session["role"] != "Receptionist":
        return redirect(url_for("home"))

    if request.method == "POST":

        recname = request.form["recname"]
        age = request.form["age"]
        sex = request.form["sex"]
        shift = request.form["shift"]
        mobile = request.form["mobile"]
        address = request.form["address"]

        conn = get_connection()
        cursor = conn.cursor()

        query = """
        INSERT INTO reception
        (recname,age,sex,shift,mobile,address)
        VALUES(%s,%s,%s,%s,%s,%s)
        """

        cursor.execute(
            query,
            (recname, age, sex, shift, mobile, address)
        )

        conn.commit()
        cursor.close()
        conn.close()

        flash("Receptionist Details Added Successfully")
        return redirect(url_for("receptionist_dashboard"))

    return render_template("receptionist_profile.html")


# View Patients
@app.route("/reception_patients")
def reception_patients():

    if "username" not in session:
        return redirect(url_for("home"))

    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    cursor.execute("""
        SELECT patient_id,username,age,sex,mobile,address
        FROM patient
    """)

    patients = cursor.fetchall()

    cursor.close()
    conn.close()

    return render_template(
        "doctor_patients.html",
        patients=patients
    )


# Doctor Availability
@app.route("/doctor_availability")
def doctor_availability():

    if "username" not in session:
        return redirect(url_for("home"))

    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    cursor.execute("""
        SELECT
        doctor_id,
        doctorname,
        specialization,
        Availability
        FROM doctor
    """)

    doctors = cursor.fetchall()

    cursor.close()
    conn.close()

    return render_template(
        "doctor_availability.html",
        doctors=doctors
    )


# Update Appointment Schedule
@app.route("/update_schedule", methods=["GET", "POST"])
def update_schedule():

    if "username" not in session:
        return redirect(url_for("home"))

    if request.method == "POST":

        patient_id = request.form["patient_id"]
        doctorname = request.form["doctorname"]
        date = request.form["date"]
        time = request.form["time"]
        status = request.form["status"]

        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute(
            "SELECT Availability FROM doctor WHERE doctorname=%s",
            (doctorname,)
        )

        doctor = cursor.fetchone()

        if doctor:

            availability = doctor[0]

            update = """
            UPDATE patient
            SET
            doctorname=%s,
            doctor_availability=%s,
            date=%s,
            time=%s,
            status=%s
            WHERE patient_id=%s
            """

            cursor.execute(
                update,
                (
                    doctorname,
                    availability,
                    date,
                    time,
                    status,
                    patient_id
                )
            )

            conn.commit()

            flash("Appointment Updated Successfully")

        cursor.close()
        conn.close()

        return redirect(url_for("receptionist_dashboard"))

    return render_template("update_schedule.html")


# Generate Bill
@app.route("/generate_bill", methods=["GET", "POST"])
def generate_bill():

    if "username" not in session:
        return redirect(url_for("home"))

    if request.method == "POST":

        patient_id = request.form["patient_id"]
        consultation_fee = float(request.form["consultation_fee"])
        medicine_charge = float(request.form["medicine_charge"])
        bill_date = request.form["bill_date"]

        total_amount = consultation_fee + medicine_charge

        conn = get_connection()
        cursor = conn.cursor()

        query = """
        INSERT INTO bill
        (
            patient_id,
            consultation_fee,
            medicine_charge,
            total_amount,
            bill_date
        )
        VALUES(%s,%s,%s,%s,%s)
        """

        cursor.execute(
            query,
            (
                patient_id,
                consultation_fee,
                medicine_charge,
                total_amount,
                bill_date
            )
        )

        conn.commit()

        cursor.close()
        conn.close()

        flash("Bill Generated Successfully")

        return redirect(url_for("receptionist_dashboard"))

    return render_template("generate_bill.html")
# =========================
# ADMIN MODULE
# =========================

# Admin Dashboard
@app.route("/admin_dashboard")
def admin_dashboard():

    if "username" not in session or session["role"] != "Admin":
        return redirect(url_for("home"))

    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    # Total Patients
    cursor.execute("SELECT COUNT(*) AS total_patients FROM patient")
    total_patients = cursor.fetchone()["total_patients"]

    # Total Doctors
    cursor.execute("SELECT COUNT(*) AS total_doctors FROM doctor")
    total_doctors = cursor.fetchone()["total_doctors"]

    # Total Receptionists
    cursor.execute("SELECT COUNT(*) AS total_receptionists FROM reception")
    total_receptionists = cursor.fetchone()["total_receptionists"]

    # Total Appointments
    cursor.execute("SELECT COUNT(*) AS total_appointments FROM patient")
    total_appointments = cursor.fetchone()["total_appointments"]

    cursor.close()
    conn.close()

    return render_template(
        "admin_dashboard.html",
        total_patients=total_patients,
        total_doctors=total_doctors,
        total_receptionists=total_receptionists,
        total_appointments=total_appointments
    )


# View Patients
@app.route("/admin_patients")
def admin_patients():

    if "username" not in session:
        return redirect(url_for("home"))

    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    cursor.execute("SELECT * FROM patient")

    patients = cursor.fetchall()

    cursor.close()
    conn.close()

    return render_template(
        "admin_patients.html",
        patients=patients
    )


# View Doctors
@app.route("/admin_doctors")
def admin_doctors():

    if "username" not in session:
        return redirect(url_for("home"))

    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    cursor.execute("SELECT * FROM doctor")

    doctors = cursor.fetchall()

    cursor.close()
    conn.close()

    return render_template(
        "admin_doctors.html",
        doctors=doctors
    )


# View Receptionists
@app.route("/admin_receptionists")
def admin_receptionists():

    if "username" not in session:
        return redirect(url_for("home"))

    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    cursor.execute("SELECT * FROM reception")

    receptionists = cursor.fetchall()

    cursor.close()
    conn.close()

    return render_template(
        "admin_receptionists.html",
        receptionists=receptionists
    )


# View Appointments
@app.route("/admin_appointments")
def admin_appointments():

    if "username" not in session:
        return redirect(url_for("home"))

    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    cursor.execute("SELECT * FROM patient")

    appointments = cursor.fetchall()

    cursor.close()
    conn.close()

    return render_template(
        "admin_appointments.html",
        appointments=appointments
    )
# =========================
# LOGOUT
# =========================

@app.route("/logout")
def logout():
    session.clear()
    flash("Logged out successfully!")
    return redirect(url_for("home"))


# =========================
# RUN APPLICATION
# =========================

if __name__ == "__main__":
    app.run(debug=True)