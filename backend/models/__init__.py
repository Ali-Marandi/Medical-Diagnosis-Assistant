"""Models module initialization"""
from .schemas import (
    PatientBase, PatientCreate, PatientUpdate, PatientResponse,
    MedicalRecordBase, MedicalRecordCreate, MedicalRecordResponse,
    LabResultBase, LabResultCreate, LabResultResponse,
    DiagnosisBase, DiagnosisCreate, DiagnosisUpdate, DiagnosisResponse,
    UserBase, UserCreate, UserLogin, UserResponse,
    AIDiagnosisRequest, AIDiagnosisResponse,
    Token, TokenData
)

__all__ = [
    "PatientBase", "PatientCreate", "PatientUpdate", "PatientResponse",
    "MedicalRecordBase", "MedicalRecordCreate", "MedicalRecordResponse",
    "LabResultBase", "LabResultCreate", "LabResultResponse",
    "DiagnosisBase", "DiagnosisCreate", "DiagnosisUpdate", "DiagnosisResponse",
    "UserBase", "UserCreate", "UserLogin", "UserResponse",
    "AIDiagnosisRequest", "AIDiagnosisResponse",
    "Token", "TokenData"
]
