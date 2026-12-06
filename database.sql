CREATE DATABASE hospital_management;
USE hospital_management;

CREATE TABLE register(
    user_Id INT AUTO_INCREMENT PRIMARY KEY,
    userName VARCHAR(80) NOT NULL,
    Password VARCHAR(80) NOT NULL,
    Role ENUM('Admin','Doctor','Patient','Receptionist') NOT NULL
);

CREATE TABLE patient(
    patient_id INT AUTO_INCREMENT PRIMARY KEY,
    username VARCHAR(30) NOT NULL,
    age INT,
    sex VARCHAR(20),
    healthissue VARCHAR(50) NOT NULL,
    mobile VARCHAR(20) NOT NULL,
    address VARCHAR(100),
    doctorname VARCHAR(30),
    doctor_availability VARCHAR(80),
    date VARCHAR(30),
    time VARCHAR(30),
    status VARCHAR(30)
);

CREATE TABLE doctor(
    doctor_id INT AUTO_INCREMENT PRIMARY KEY,
    doctorname VARCHAR(50),
    age INT,
    gender VARCHAR(10),
    specialization VARCHAR(50),
    experience INT,
    mobile VARCHAR(15),
    Availability VARCHAR(80)
);

CREATE TABLE prescription(
    prescription_Id INT AUTO_INCREMENT PRIMARY KEY,
    patient_id INT,
    medicine_name VARCHAR(100),
    dose VARCHAR(90),
    advice VARCHAR(100),
    FOREIGN KEY(patient_id)
    REFERENCES patient(patient_id)
);

CREATE TABLE bill(
    bill_id INT AUTO_INCREMENT PRIMARY KEY,
    patient_id INT,
    consultation_fee DECIMAL(10,2),
    medicine_charge DECIMAL(10,2),
    total_amount DECIMAL(10,2),
    bill_date DATE,
    FOREIGN KEY(patient_id)
    REFERENCES patient(patient_id)
);

CREATE TABLE reception(
    recid INT AUTO_INCREMENT PRIMARY KEY,
    recname VARCHAR(30),
    age INT,
    sex VARCHAR(20),
    shift VARCHAR(20),
    mobile VARCHAR(20),
    address VARCHAR(50)
);