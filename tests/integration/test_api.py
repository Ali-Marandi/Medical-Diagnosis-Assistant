"""
Integration Tests for Medical Diagnosis API
=============================================
End-to-end tests for the FastAPI backend.
"""

import pytest
from fastapi.testclient import TestClient
from backend.main import app
from backend.database.models import init_db, engine, Base
import json


@pytest.fixture(scope="module")
def client():
    """Create a test client with fresh database"""
    # Initialize database
    Base.metadata.create_all(bind=engine)
    
    with TestClient(app) as test_client:
        yield test_client
    
    # Cleanup
    Base.metadata.drop_all(bind=engine)


@pytest.fixture
def auth_token(client):
    """Create a test user and return auth token"""
    # Register a test user
    register_data = {
        "username": "testdoctor",
        "email": "test@hospital.com",
        "password": "testpass123",
        "full_name": "Test Doctor",
        "role": "physician"
    }
    
    response = client.post("/api/auth/register", json=register_data)
    
    # Login to get token
    login_data = {
        "username": "testdoctor",
        "password": "testpass123"
    }
    
    login_response = client.post(
        "/api/auth/login",
        data=login_data,
        headers={"Content-Type": "application/x-www-form-urlencoded"}
    )
    
    if login_response.status_code == 200:
        return login_response.json()["access_token"]
    return None


class TestAuthEndpoints:
    """Test authentication endpoints"""
    
    def test_register_user(self, client):
        """Test user registration"""
        user_data = {
            "username": f"dr_unique_{id(self)}",
            "email": f"dr{id(self)}@hospital.com",
            "password": "securepass123",
            "full_name": "Test User",
            "role": "physician"
        }
        
        response = client.post("/api/auth/register", json=user_data)
        
        assert response.status_code == 201
        assert "username" in response.json()
        assert response.json()["username"] == user_data["username"]
    
    def test_login_success(self, client, auth_token):
        """Test successful login"""
        assert auth_token is not None
        assert len(auth_token) > 0
    
    def test_login_failure(self, client):
        """Test failed login with wrong credentials"""
        login_data = {
            "username": "nonexistent",
            "password": "wrongpass"
        }
        
        response = client.post(
            "/api/auth/login",
            data=login_data,
            headers={"Content-Type": "application/x-www-form-urlencoded"}
        )
        
        assert response.status_code == 401


class TestPatientEndpoints:
    """Test patient management endpoints"""
    
    def test_create_patient(self, client, auth_token):
        """Test creating a new patient"""
        patient_data = {
            "first_name": "John",
            "last_name": "Doe",
            "date_of_birth": "1985-03-15T00:00:00",
            "gender": "Male",
            "blood_type": "O+",
            "contact_number": "+1234567890",
            "email": "john.doe@email.com"
        }
        
        headers = {"Authorization": f"Bearer {auth_token}"}
        response = client.post("/api/patients/", json=patient_data, headers=headers)
        
        assert response.status_code == 201
        assert response.json()["first_name"] == "John"
        assert response.json()["last_name"] == "Doe"
        
        return response.json()["id"]
    
    def test_get_patients(self, client, auth_token):
        """Test getting list of patients"""
        headers = {"Authorization": f"Bearer {auth_token}"}
        response = client.get("/api/patients/", headers=headers)
        
        assert response.status_code == 200
        assert isinstance(response.json(), list)
    
    def test_get_patient_by_id(self, client, auth_token):
        """Test getting a specific patient"""
        # First create a patient
        patient_data = {
            "first_name": "Jane",
            "last_name": "Smith",
            "date_of_birth": "1990-05-20T00:00:00",
            "gender": "Female",
            "blood_type": "A+"
        }
        
        headers = {"Authorization": f"Bearer {auth_token}"}
        create_response = client.post("/api/patients/", json=patient_data, headers=headers)
        patient_id = create_response.json()["id"]
        
        # Get the patient
        get_response = client.get(f"/api/patients/{patient_id}", headers=headers)
        
        assert get_response.status_code == 200
        assert get_response.json()["id"] == patient_id


class TestDiagnosisEndpoints:
    """Test AI diagnosis endpoints"""
    
    def test_analyze_symptoms(self, client, auth_token):
        """Test AI symptom analysis"""
        # First create a patient
        patient_data = {
            "first_name": "Test",
            "last_name": "Patient",
            "date_of_birth": "1980-01-01T00:00:00",
            "gender": "Male"
        }
        
        headers = {"Authorization": f"Bearer {auth_token}"}
        create_response = client.post("/api/patients/", json=patient_data, headers=headers)
        patient_id = create_response.json()["id"]
        
        # Analyze symptoms
        analysis_data = {
            "patient_id": patient_id,
            "symptoms": ["fever", "cough", "headache"],
            "medical_history": {"conditions": ["hypertension"]},
            "medications": {"current": ["lisinopril"]},
            "allergies": {"known": ["penicillin"]}
        }
        
        response = client.post(
            "/api/diagnosis/analyze",
            json=analysis_data,
            headers=headers
        )
        
        assert response.status_code == 200
        result = response.json()
        
        assert "possible_diagnoses" in result
        assert "confidence_scores" in result
        assert "recommendations" in result
        assert len(result["possible_diagnoses"]) > 0
    
    def test_save_diagnosis(self, client, auth_token):
        """Test saving a diagnosis"""
        # Create a patient first
        patient_data = {
            "first_name": "Save",
            "last_name": "Test",
            "date_of_birth": "1975-06-15T00:00:00",
            "gender": "Female"
        }
        
        headers = {"Authorization": f"Bearer {auth_token}"}
        create_response = client.post("/api/patients/", json=patient_data, headers=headers)
        patient_id = create_response.json()["id"]
        
        # Save diagnosis
        diagnosis_data = {
            "patient_id": patient_id,
            "diagnosis_code": "J11.1",
            "diagnosis_name": "Influenza",
            "confidence_score": 0.85,
            "is_ai_generated": True,
            "treatment_plan": "Rest and fluids"
        }
        
        response = client.post(
            "/api/diagnosis/save",
            json=diagnosis_data,
            headers=headers
        )
        
        assert response.status_code == 201
        assert response.json()["diagnosis_name"] == "Influenza"


class TestHealthEndpoint:
    """Test health check endpoint"""
    
    def test_health_check(self, client):
        """Test health check endpoint"""
        response = client.get("/health")
        
        assert response.status_code == 200
        assert response.json()["status"] == "healthy"
    
    def test_root_endpoint(self, client):
        """Test root endpoint"""
        response = client.get("/")
        
        assert response.status_code == 200
        assert "Medical Diagnosis Assistant" in response.json()["message"]


if __name__ == "__main__":
    pytest.main([__file__, "-v", "-s"])
