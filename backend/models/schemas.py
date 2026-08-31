"""
Pydantic Schemas for Data Validation and Serialization
=======================================================
This module defines Pydantic models for request/response validation.
"""

from pydantic import BaseModel, EmailStr, Field, validator
from datetime import datetime
from typing import Optional, List, Dict, Any


# ============== Patient Schemas ==============

class PatientBase(BaseModel):
    """Base schema for Patient"""
    first_name: str = Field(..., min_length=1, max_length=100)
    last_name: str = Field(..., min_length=1, max_length=100)
    date_of_birth: datetime
    gender: str = Field(..., pattern="^(Male|Female|Other)$")
    blood_type: Optional[str] = Field(None, pattern="^(A|B|AB|O)[+-]$")
    contact_number: Optional[str] = Field(None, max_length=20)
    email: Optional[EmailStr] = None
    address: Optional[str] = None


class PatientCreate(PatientBase):
    """Schema for creating a patient"""
    pass


class PatientUpdate(BaseModel):
    """Schema for updating a patient"""
    first_name: Optional[str] = Field(None, min_length=1, max_length=100)
    last_name: Optional[str] = Field(None, min_length=1, max_length=100)
    date_of_birth: Optional[datetime] = None
    gender: Optional[str] = Field(None, pattern="^(Male|Female|Other)$")
    blood_type: Optional[str] = Field(None, pattern="^(A|B|AB|O)[+-]$")
    contact_number: Optional[str] = Field(None, max_length=20)
    email: Optional[EmailStr] = None
    address: Optional[str] = None


class PatientResponse(PatientBase):
    """Schema for patient response"""
    id: int
    created_at: datetime
    updated_at: datetime
    
    class Config:
        from_attributes = True


# ============== Medical Record Schemas ==============

class MedicalRecordBase(BaseModel):
    """Base schema for Medical Record"""
    chief_complaint: Optional[str] = None
    symptoms: Optional[Dict[str, Any]] = None
    medical_history: Optional[Dict[str, Any]] = None
    medications: Optional[Dict[str, Any]] = None
    allergies: Optional[Dict[str, Any]] = None
    notes: Optional[str] = None


class MedicalRecordCreate(MedicalRecordBase):
    """Schema for creating a medical record"""
    patient_id: int


class MedicalRecordResponse(MedicalRecordBase):
    """Schema for medical record response"""
    id: int
    patient_id: int
    visit_date: datetime
    created_at: datetime
    
    class Config:
        from_attributes = True


# ============== Lab Result Schemas ==============

class LabResultBase(BaseModel):
    """Base schema for Lab Result"""
    test_name: str = Field(..., min_length=1, max_length=200)
    result_value: Optional[str] = None
    unit: Optional[str] = Field(None, max_length=50)
    reference_range: Optional[str] = Field(None, max_length=100)
    flag: Optional[str] = Field(None, pattern="^(Normal|High|Low|Critical)$")
    notes: Optional[str] = None


class LabResultCreate(LabResultBase):
    """Schema for creating a lab result"""
    patient_id: int
    test_date: Optional[datetime] = None


class LabResultResponse(LabResultBase):
    """Schema for lab result response"""
    id: int
    patient_id: int
    test_date: datetime
    created_at: datetime
    
    class Config:
        from_attributes = True


# ============== Diagnosis Schemas ==============

class DiagnosisBase(BaseModel):
    """Base schema for Diagnosis"""
    diagnosis_code: Optional[str] = Field(None, max_length=20)
    diagnosis_name: str = Field(..., min_length=1, max_length=200)
    confidence_score: Optional[float] = Field(None, ge=0.0, le=1.0)
    is_ai_generated: bool = True
    treatment_plan: Optional[str] = None
    notes: Optional[str] = None


class DiagnosisCreate(DiagnosisBase):
    """Schema for creating a diagnosis"""
    patient_id: int
    medical_record_id: Optional[int] = None


class DiagnosisUpdate(BaseModel):
    """Schema for updating a diagnosis"""
    is_confirmed: Optional[bool] = None
    confirmed_by: Optional[str] = None
    treatment_plan: Optional[str] = None
    notes: Optional[str] = None


class DiagnosisResponse(DiagnosisBase):
    """Schema for diagnosis response"""
    id: int
    patient_id: int
    medical_record_id: Optional[int]
    is_confirmed: bool
    confirmed_by: Optional[str]
    confirmation_date: Optional[datetime]
    created_at: datetime
    
    class Config:
        from_attributes = True


# ============== User Schemas ==============

class UserBase(BaseModel):
    """Base schema for User"""
    username: str = Field(..., min_length=3, max_length=50)
    email: EmailStr
    full_name: Optional[str] = Field(None, max_length=100)
    role: str = Field(default="physician", pattern="^(physician|admin|researcher)$")


class UserCreate(UserBase):
    """Schema for creating a user"""
    password: str = Field(..., min_length=8)


class UserLogin(BaseModel):
    """Schema for user login"""
    username: str
    password: str


class UserResponse(UserBase):
    """Schema for user response"""
    id: int
    is_active: bool
    created_at: datetime
    last_login: Optional[datetime]
    
    class Config:
        from_attributes = True


# ============== AI Diagnosis Request/Response Schemas ==============

class AIDiagnosisRequest(BaseModel):
    """Schema for AI diagnosis request"""
    patient_id: int
    symptoms: List[str]
    medical_history: Optional[Dict[str, Any]] = None
    medications: Optional[Dict[str, Any]] = None
    allergies: Optional[Dict[str, Any]] = None
    lab_results: Optional[List[Dict[str, Any]]] = None


class AIDiagnosisResponse(BaseModel):
    """Schema for AI diagnosis response"""
    patient_id: int
    possible_diagnoses: List[Dict[str, Any]]
    confidence_scores: List[float]
    recommendations: List[str]
    warning_flags: List[str]
    timestamp: datetime


# ============== Token Schemas ==============

class Token(BaseModel):
    """Schema for authentication token"""
    access_token: str
    token_type: str = "bearer"


class TokenData(BaseModel):
    """Schema for token data"""
    username: Optional[str] = None
    role: Optional[str] = None
