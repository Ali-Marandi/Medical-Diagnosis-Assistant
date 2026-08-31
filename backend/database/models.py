"""
Database Configuration and Models
==================================
This module handles database connections, ORM models, and migrations.
"""

from sqlalchemy import create_engine, Column, Integer, String, Float, DateTime, ForeignKey, Text, Boolean
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker, relationship
from datetime import datetime
import os

Base = declarative_base()

# Database configuration
DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///medical_diagnosis.db")

engine = create_engine(DATABASE_URL, echo=False)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)


class Patient(Base):
    """Patient model storing patient information"""
    __tablename__ = "patients"
    
    id = Column(Integer, primary_key=True, index=True)
    first_name = Column(String(100), nullable=False)
    last_name = Column(String(100), nullable=False)
    date_of_birth = Column(DateTime, nullable=False)
    gender = Column(String(20), nullable=False)
    blood_type = Column(String(5))
    contact_number = Column(String(20))
    email = Column(String(100))
    address = Column(Text)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Relationships
    medical_records = relationship("MedicalRecord", back_populates="patient", cascade="all, delete-orphan")
    lab_results = relationship("LabResult", back_populates="patient", cascade="all, delete-orphan")
    diagnoses = relationship("Diagnosis", back_populates="patient", cascade="all, delete-orphan")


class MedicalRecord(Base):
    """Medical record model storing patient visits and symptoms"""
    __tablename__ = "medical_records"
    
    id = Column(Integer, primary_key=True, index=True)
    patient_id = Column(Integer, ForeignKey("patients.id"), nullable=False)
    visit_date = Column(DateTime, default=datetime.utcnow)
    chief_complaint = Column(Text)
    symptoms = Column(Text)  # JSON string of symptoms
    medical_history = Column(Text)  # JSON string of medical history
    medications = Column(Text)  # JSON string of current medications
    allergies = Column(Text)  # JSON string of allergies
    notes = Column(Text)
    created_at = Column(DateTime, default=datetime.utcnow)
    
    # Relationships
    patient = relationship("Patient", back_populates="medical_records")
    diagnoses = relationship("Diagnosis", back_populates="medical_record", cascade="all, delete-orphan")


class LabResult(Base):
    """Lab result model storing laboratory test results"""
    __tablename__ = "lab_results"
    
    id = Column(Integer, primary_key=True, index=True)
    patient_id = Column(Integer, ForeignKey("patients.id"), nullable=False)
    test_name = Column(String(200), nullable=False)
    test_date = Column(DateTime, default=datetime.utcnow)
    result_value = Column(String(200))
    unit = Column(String(50))
    reference_range = Column(String(100))
    flag = Column(String(20))  # Normal, High, Low, Critical
    notes = Column(Text)
    created_at = Column(DateTime, default=datetime.utcnow)
    
    # Relationships
    patient = relationship("Patient", back_populates="lab_results")


class Diagnosis(Base):
    """Diagnosis model storing AI-generated and physician-confirmed diagnoses"""
    __tablename__ = "diagnoses"
    
    id = Column(Integer, primary_key=True, index=True)
    patient_id = Column(Integer, ForeignKey("patients.id"), nullable=False)
    medical_record_id = Column(Integer, ForeignKey("medical_records.id"))
    diagnosis_code = Column(String(20))  # ICD-10 code
    diagnosis_name = Column(String(200), nullable=False)
    confidence_score = Column(Float)  # AI confidence score (0-1)
    is_ai_generated = Column(Boolean, default=True)
    is_confirmed = Column(Boolean, default=False)
    confirmed_by = Column(String(100))  # Physician name
    confirmation_date = Column(DateTime)
    treatment_plan = Column(Text)
    notes = Column(Text)
    created_at = Column(DateTime, default=datetime.utcnow)
    
    # Relationships
    patient = relationship("Patient", back_populates="diagnoses")
    medical_record = relationship("MedicalRecord", back_populates="diagnoses")


class User(Base):
    """User model for healthcare professionals"""
    __tablename__ = "users"
    
    id = Column(Integer, primary_key=True, index=True)
    username = Column(String(50), unique=True, nullable=False, index=True)
    email = Column(String(100), unique=True, nullable=False, index=True)
    hashed_password = Column(String(255), nullable=False)
    full_name = Column(String(100))
    role = Column(String(50), default="physician")  # physician, admin, researcher
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    last_login = Column(DateTime)


def init_db():
    """Initialize the database by creating all tables"""
    Base.metadata.create_all(bind=engine)


def get_db():
    """Dependency to get database session"""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
