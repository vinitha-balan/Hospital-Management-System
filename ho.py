print(" ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
print("      HOSPITAL  MANAGEMENT  SYSTEM     ")
print(" ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
print();
import mysql.connector
conn=mysql.connector.connect(
    host="localhost",
    user="root",
    password="Vinitha@2007",
    database="hospital_management"
    )
cursor=conn.cursor()
def home():
    print("1)Register Before Login")
    print("2)Login ")
    print("3)Exit")
    choice=int(input("Enter your Choice:"))
    if choice==1:
        register()
    elif choice==2:
        login()
    elif choice==3:
        conn.close()
        print("Thank You")
        exit()    
    else:
        print("Invalid Option")
        home()
def register():
    print("   Registration   Form   ");
    print("^^^^^^^^^^^^^^^^^^^^^^^^^");
    userName=input("Enter UserName : ");
    Password=input("Enter Password : ");
    Role=input("Enter Role (Admin,Doctor,Patient,Receptionist): ");
    query="""insert into register(userName,Password,Role)values(%s,%s,%s)"""
    cursor.execute(query,(userName,Password,Role))
    conn.commit()
    print("Registerd Succuessfully!  continue to login");
    print("")
    login()
def login():
    print("   Login  Form   ");
    print("^^^^^^^^^^^^^^^^^^^^^^^^^");
    userName=input("Enter UserName : ");
    Password=input("Enter Password : ");
    Role=input("Enter Role (Admin,Doctor,Patient,Receptionist): ");
    query="""select * from register where userName=%s and Password=%s and Role=%s"""
    cursor.execute(query,(userName,Password,Role))
    result=cursor.fetchone()
    if result:
        print("Login Success")
        print("")
        if Role=="patient":
            patient_dashboard(userName)
        elif Role=="doctor":
            doctor_dashboard(userName)
        elif Role=="admin":
            admin_dashboard(userName)
        elif Role=="receptionist":
            receptionist_dashboard(userName)
        else:
            print("Invalid Credentials")
    else:
      print("Login failed")
    home()
def patient_dashboard(userName):
    while True:
        print("-------------------------")
        print("   Patient Dashboard")
        print("-------------------------")
        print("1.Book Appointment")
        print("2.view appoinment")
        print("3.Appointment status")
        print("4.View Bill")
        print("5.View Prescription")
        print("6.Logout")
        print("*******************")
        choice=int(input("Enter the above options in numbers:"))
        if choice==1:
            print("---Book Your Appointment---")
            userName=input("Enter your Name:")
            age=int(input("Enter your age:"))
            sex=input("Enter your sex:")
            healthissue=input("Enter your health issues:")
            mobile=input("Enter the mobile number:")
            address=input("Enter your address:")
            doctorname="Not Assigned"
            date="Not Fixed"
            time="Not Fixed"
            status="Pending"
            doctor_availability ="Not fixed"
            query="""insert into patient(username,age,sex,healthissue,mobile,address,doctorname,date,time,status,doctor_availability )values(%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)"""
            cursor.execute(query,(userName,age,sex,healthissue,mobile,address,doctorname,date,time,status,doctor_availability ))
            conn.commit()
            print(" your Appoinment was Booked")
            print("")     
        elif choice==2:
             print("---Your Appoinment details---")
             query = """select patient_id, username, age, sex, healthissue, mobile, address  from patient where username=%s"""
             cursor.execute(query,(userName,))
             result = cursor.fetchone()
             if result:
                print("Patient ID:", result[0])   
                print("Username:", result[1])
                print("Age:", result[2])
                print("Sex:", result[3])
                print("Health Issue:", result[4])
                print("Mobile:", result[5])
                print("Address:", result[6])
             else:
                print("No Appointment Found")
        elif choice==3:
            print("--- Appointment Status ---")
            query = """SELECT doctorname,doctor_availability,date,time,status FROM patient WHERE username=%s"""
            cursor.execute(query, (userName,))
            result = cursor.fetchone()
            if result:
                print("Doctor Name :", result[0])
                print("Doctor Availability :", result[1])
                print("Date :", result[2])
                print("Time :", result[3])
                print("Appointment Status :", result[4])
            else:
                print("No Appointment Found")
        elif choice==4:
            print("--- View Bill ---")
            query = """SELECT
            b.patient_id,
            p.username,
            b.consultation_fee,
            b.medicine_charge,
            b.total_amount,
            b.bill_date
            FROM bill b
            JOIN patient p
            ON b.patient_id = p.patient_id
            WHERE p.username = %s
            """
            cursor.execute(query, (userName,))
            bills = cursor.fetchall()
            if bills:
                for bill in bills:
                    print("-------------------")
                    print("Patient ID :", bill[0])
                    print("Patient Name :", bill[1])
                    print("Consultation Fee :", bill[2])
                    print("Medicine Charge :", bill[3])
                    print("Total Amount :", bill[4])
                    print("Bill Date :", bill[5])
                    print("-------------------")
            else:
                print("No Bill Found")
        elif choice==5:
            print("--- View Prescription ---")
            patient_id = int(input("Enter Patient ID: "))
            query = """SELECT medicine_name, dose, advice FROM prescription WHERE patient_id = %s"""
            cursor.execute(query, (patient_id,))
            results = cursor.fetchall()
            if results:
                for row in results:
                    print("-------------------")
                    print("Medicine Name :", row[0])
                    print("Dose :", row[1])
                    print("Advice :", row[2])
                    print("-------------------")
            else:
                print("No Prescription Found")
        elif choice==6:
            print("--- Log Out ---")
            home()
            break;
        else:
             print("Invalid option")
def doctor_dashboard(userName):
    while True:
        print("------------------------")
        print("   Doctor Dashboard")
        print("------------------------")
        print("1.Add New Profile")
        print("2.Edit Profile")
        print("3.View Appointments")
        print("4.View Patient Details")
        print("5.Write Prescription")
        print("6.Logout")
        print("*******************")
        choice=int(input("Enter the above options in numbers:"))
        if choice==1:
            print("--- Doctor Profile ---")
            doctorname=input("Enter your name:")
            age=int(input("enter your age:"))
            gender=input("Enter your Gender:")
            specialization =input("Enter your Specialization:")
            experience=input("Enter Your Experience:")
            mobile=input("Enter the mobile number:")
            Availability=input("Enter yur Available timing:")
            query="""insert into doctor(doctorname,age,gender,specialization,experience,mobile,Availability)values(%s,%s,%s,%s,%s,%s,%s)"""
            cursor.execute(query,(doctorname,age,gender,specialization,experience,mobile,Availability))
            conn.commit()
            print("profile is Ready!")
            print("")
            doctor_dashboard(userName)
        elif choice==2:
            print("--- Edit Doctor Profile ---")
            doctorname = input("Enter Doctor Name: ")
            age=int(input("Enter your age:"))
            gender=input("Enter your Gender:")
            specialization =input("Enter your Specialization:")
            experience=input("Enter Your Experience:")
            mobile=input("Enter the mobile number:")
            Availability=input("Enter yur Available timing:")
            query = """UPDATE doctor SET age=%s,gender=%s,specialization=%s,experience=%s,mobile=%s, Availability=%s WHERE doctorname=%s"""
            cursor.execute(query, (age, gender, specialization, experience, mobile,Availability, doctorname,))
            conn.commit()
            print("Profile Updated Successfully!")
            print("")
        elif choice==3:
            print("--- View Appointments ---")
            query = "SELECT * FROM patient"
            cursor.execute(query)
            results = cursor.fetchall()
            if results:
                for row in results:
                    print("ID:", row[0])
                    print("Patient Name:", row[1])
                    print("Age:", row[2])
                    print("Sex:", row[3])
                    print("Health Issue:", row[4])
                    print("Mobile:", row[5])
                    print("Address:", row[6])
                    print("Doctor Name:", row[7])
                    print("Date:", row[8])
                    print("Time:", row[9])
                    print("Status:", row[10])
                    print("")
            else:
                print("No Appointments Found")
        elif choice==4:
            print("--- View Patients ---")
            query = "SELECT DISTINCT patient_id ,username, age, sex, mobile, address FROM patient"
            cursor.execute(query)
            results = cursor.fetchall()
            if results:
                for row in results:
                    print("ID:",row[0])
                    print("Patient Name:", row[1])
                    print("Age:", row[2])
                    print("Sex:", row[3])
                    print("Mobile:", row[4])
                    print("Address:", row[5])
                    print("")
            else:
                print("No Patients Found")
        elif choice == 5:
            patient_id = int(input("Enter Patient ID: "))
            medicine_name = input("Enter Medicine Name: ")
            dose = input("Enter Dose: ")
            advice = input("Enter Advice: ")
            query = """INSERT INTO prescription(patient_id, medicine_name, dose, advice)VALUES(%s,%s,%s,%s)"""
            cursor.execute(query, (patient_id, medicine_name, dose, advice))
            conn.commit()
            print("Prescription Saved Successfully!")
        elif choice==6:
            print("--- Log Out ---")
            home()
            break;
        else:
             print("Invalid option")
def receptionist_dashboard(userName):
    while True:
        print("-----------------------------")
        print("   Receptionist Dashboard")
        print("-----------------------------")
        print("1.add personal info")
        print("2.View Patient Details")
        print("3.Doctor Availability")
        print("4.Update Patient Schedulue")
        print("5.Generate Bill")
        print("6.Logout")
        print("*******************")
        choice=int(input("Enter the above options in numbers:"))
        if choice==1:
            print("---Your Details---")
            username=input("Enter your name:")
            age=int(input("enter your age:"))
            sex=input("Enter your sex:")
            shift=input("Enter your shift:")
            mobile=input("Enter the mobile number:")
            address=input("Enter your address:")
            query="""insert into reception(recname,age,sex,shift,mobile,address)values(%s,%s,%s,%s,%s,%s)"""
            cursor.execute(query,(username,age,sex,shift,mobile,address))
            conn.commit()
            print("---Your details added!---")
        elif choice==2:
            print("--- View Patients ---")
            query = "SELECT DISTINCT patient_id ,username, age, sex, mobile, address FROM patient"
            cursor.execute(query)
            results = cursor.fetchall()
            if results:
                for row in results:
                    print("ID:",row[0])
                    print("Patient Name:",row[1])
                    print("Age:", row[2])
                    print("Sex:", row[3])
                    print("Mobile:", row[4])
                    print("Address:", row[5])
            else:
                print("No Patients Found")
        elif choice==3:
            print("--- Doctor Availability ---")
            query = """ SELECT doctorname,specialization,Availability FROM doctor """
            cursor.execute(query)
            results = cursor.fetchall()
            if results:
                for row in results:
                    print("Doctor Name :", row[0])
                    print("Specialization :", row[1])
                    print("Availability :", row[2])
                    print("----------------------")
            else:
                print("No Doctors Found")
        elif choice==4:
            print("--- Update Patient Schedule ---")
            patient_id = int(input("Enter Patient ID: "))
            doctorname = input("Enter Doctor Name: ")
            date = input("Enter Date (DD-MM-YYYY): ")
            time = input("Enter Time: ")
            status = input("Enter Appointment Status: ")
            query = "SELECT Availability FROM doctor WHERE doctorname=%s"
            cursor.execute(query, (doctorname,))
            doctor_data = cursor.fetchone()
            if doctor_data:
                doctor_availability = doctor_data[0]
                update_query = """UPDATE patient SET doctorname=%s,doctor_availability=%s,date=%s,time=%s,status=%s WHERE patient_id=%s"""
                cursor.execute(update_query,(doctorname,doctor_availability,date,time,status,patient_id))
                conn.commit()
                if cursor.rowcount > 0:
                    print("Appointment Updated Successfully!")
                else:
                    print("Patient ID Not Found!")
            else:
                print("Doctor Not Found!")
        elif choice==5:
            print("--- Generate Bill ---")
            cursor.execute("SELECT patient_id, username FROM patient")
            patients = cursor.fetchall()
            if not patients:
                print("No Patients Found")
                continue
            print("\n--- Patient List ---")
            for p in patients:
                print(f"ID: {p[0]} | Name: {p[1]}")
            patient_id = int(input("\nEnter Patient ID: "))
            cursor.execute(
                "SELECT username FROM patient WHERE patient_id=%s",
                (patient_id,))
            patient = cursor.fetchone()
            if not patient:
                print("Patient Not Found")
                continue
            consultation_fee = float(
                input("Enter Consultation Fee: "))
            medicine_charge = float(
                input("Enter Medicine Charge: "))
            total_amount = consultation_fee + medicine_charge
            bill_date = input("Enter Bill Date (DD-MM-YYYY): ")
            query = """
            INSERT INTO bill
            (patient_id,
             consultation_fee,
             medicine_charge,
             total_amount,
             bill_date)
            VALUES(%s,%s,%s,%s,%s)"""
            cursor.execute(query,(patient_id,consultation_fee,medicine_charge,total_amount,bill_date))
            conn.commit()
            print("Bill Generated Successfully")
        elif choice==6:
            print("--- Log Out ---")
            home()
            break;        
        else:
             print("Invalid option")         
def  admin_dashboard(userName):
     while True:
        print("-------------------------")
        print("    Admin Dashboard")
        print("-------------------------")
        print("1.View Patient Details")
        print("2.View Doctor Details")
        print("3.View Receptionist")
        print("4.Appointment Details")
        print("5.Logout")
        print("*******************")
        choice=int(input("Enter the above options in numbers:"))
        if choice==1:
            print("--- View Patients ---")
            query = "SELECT DISTINCT patient_id ,username, age, sex, mobile, address FROM patient"
            cursor.execute(query)
            results = cursor.fetchall()
            if results:
                for row in results:
                    print("ID:",row[0])
                    print("Patient Name:", row[1])
                    print("Age:", row[2])
                    print("Sex:", row[3])
                    print("Mobile:", row[4])
                    print("Address:", row[5])
                    print("")
            else:
                print("No Patients Found")
        elif choice==2:
            print("--- View Doctor ---")
            query = """ SELECT *FROM doctor """
            cursor.execute(query)
            results = cursor.fetchall()
            if results:
                for row in results:
                    print("Doctor Id:",row[0])
                    print("Doctor Name :", row[1])
                    print("Age:",row[2])
                    print("Gender:",row[3])
                    print("Specialization :", row[4])
                    print("Experience:",row[5])
                    print("Mobile Number:",row[6])
                    print("Availability :", row[7])
                    print("----------------------")
            else:
                print("No Doctors Found")
        elif choice==3:
            print("--- View Receptionist ---")
            query = """ SELECT*FROM reception """
            cursor.execute(query)
            results = cursor.fetchall()
            if results:
                for row in results:
                    print("Receptionist Id:",row[0])
                    print("Receptionist  Name :", row[1])
                    print("Age:",row[2])
                    print("Gender:",row[3])
                    print("Shift :", row[4])
                    print("Mobile Number:",row[5])
                    print("Address:", row[6])
                    print("----------------------")
            else:
                print("No Receptionist Found")
        elif choice==4:
            print("--- View Appointments ---")
            query = "SELECT * FROM patient"
            cursor.execute(query)
            results = cursor.fetchall()
            if results:
                for row in results:
                    print("ID:", row[0])
                    print("Patient Name:", row[1])
                    print("Age:", row[2])
                    print("Sex:", row[3])
                    print("Health Issue:", row[4])
                    print("Mobile:", row[5])
                    print("Address:", row[6])
                    print("Doctor Name:", row[7])
                    print("Date:", row[8])
                    print("Time:", row[9])
                    print("Status:", row[10])
                    print("")
            else:
                print("No Appointments Found")
        elif choice==5:
            print("--- Log Out ---")
            home()
            break;        
        else:
             print("Invalid option")             
home()            
