"""
API Routes for AI Diagnosis
============================
This module defines FastAPI routes for AI-powered diagnosis.
"""

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from datetime import datetime

from ..database.models import Patient, MedicalRecord, Diagnosis, get_db
from ..models.schemas import AIDiagnosisRequest, AIDiagnosisResponse, DiagnosisCreate, DiagnosisResponse
from ..services.ai_diagnosis import ai_diagnosis_service
from ..utils.auth import get_current_user

router = APIRouter(prefix="/api/diagnosis", tags=["AI Diagnosis"])


@router.post("/analyze", response_model=AIDiagnosisResponse)
async def analyze_symptoms(
    request: AIDiagnosisRequest,
    db: Session = Depends(get_db),
    current_user: dict = Depends(get_current_user)
):
    """
    Analyze patient symptoms using AI and return possible diagnoses
    
    This endpoint uses the AI diagnosis service to analyze patient symptoms
    and provide potential diagnoses with confidence scores.
    """
    # Verify patient exists
    patient = db.query(Patient).filter(Patient.id == request.patient_id).first()
    if not patient:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Patient not found"
        )
    
    # Perform AI analysis
    analysis_result = ai_diagnosis_service.analyze_symptoms(
        symptoms=request.symptoms,
        medical_history=request.medical_history,
        medications=request.medications,
        allergies=request.allergies,
        lab_results=request.lab_results
    )
    
    return AIDiagnosisResponse(
        patient_id=request.patient_id,
        **analysis_result
    )


@router.post("/save", response_model=DiagnosisResponse, status_code=status.HTTP_201_CREATED)
async def save_diagnosis(
    diagnosis_data: DiagnosisCreate,
    db: Session = Depends(get_db),
    current_user: dict = Depends(get_current_user)
):
    """
    Save an AI-generated or physician-created diagnosis to the database
    """
    # Verify patient exists
    patient = db.query(Patient).filter(Patient.id == diagnosis_data.patient_id).first()
    if not patient:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Patient not found"
        )
    
    # Create diagnosis record
    db_diagnosis = Diagnosis(
        **diagnosis_data.dict(),
        created_at=datetime.utcnow()
    )
    
    db.add(db_diagnosis)
    db.commit()
    db.refresh(db_diagnosis)
    
    return db_diagnosis


@router.get("/{diagnosis_id}", response_model=DiagnosisResponse)
async def get_diagnosis(
    diagnosis_id: int,
    db: Session = Depends(get_db),
    current_user: dict = Depends(get_current_user)
):
    """Get a specific diagnosis by ID"""
    diagnosis = db.query(Diagnosis).filter(Diagnosis.id == diagnosis_id).first()
    if not diagnosis:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Diagnosis not found"
        )
    return diagnosis


@router.put("/{diagnosis_id}/confirm", response_model=DiagnosisResponse)
async def confirm_diagnosis(
    diagnosis_id: int,
    db: Session = Depends(get_db),
    current_user: dict = Depends(get_current_user)
):
    """
    Confirm an AI-generated diagnosis by a physician
    """
    diagnosis = db.query(Diagnosis).filter(Diagnosis.id == diagnosis_id).first()
    if not diagnosis:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Diagnosis not found"
        )
    
    diagnosis.is_confirmed = True
    diagnosis.confirmed_by = current_user.get("username")
    diagnosis.confirmation_date = datetime.utcnow()
    
    db.commit()
    db.refresh(diagnosis)
    
    return diagnosis
