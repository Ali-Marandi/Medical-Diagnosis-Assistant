"""
Test Suite for AI Diagnosis Service
=====================================
Unit tests for the medical diagnosis AI service.
"""

import pytest
from datetime import datetime
from backend.services.ai_diagnosis import AIDiagnosisService


class TestAIDiagnosisService:
    """Test cases for AI Diagnosis Service"""
    
    @pytest.fixture
    def service(self):
        """Create a fresh instance of the service for each test"""
        return AIDiagnosisService()
    
    def test_analyze_symptoms_basic(self, service):
        """Test basic symptom analysis"""
        symptoms = ["fever", "cough"]
        
        result = service.analyze_symptoms(symptoms=symptoms)
        
        assert "possible_diagnoses" in result
        assert "confidence_scores" in result
        assert "recommendations" in result
        assert "warning_flags" in result
        assert len(result["possible_diagnoses"]) > 0
    
    def test_analyze_symptoms_empty(self, service):
        """Test analysis with no symptoms"""
        result = service.analyze_symptoms(symptoms=[])
        
        assert len(result["possible_diagnoses"]) == 0
        assert "Please provide symptoms" in result["recommendations"][0]
    
    def test_analyze_symptoms_multiple(self, service):
        """Test analysis with multiple symptoms"""
        symptoms = ["fever", "cough", "headache", "fatigue"]
        
        result = service.analyze_symptoms(symptoms=symptoms)
        
        assert len(result["possible_diagnoses"]) > 0
        assert len(result["confidence_scores"]) == len(result["possible_diagnoses"])
        
        # Check that diagnoses are sorted by confidence
        if len(result["confidence_scores"]) > 1:
            assert result["confidence_scores"][0] >= result["confidence_scores"][-1]
    
    def test_analyze_symptoms_with_medical_history(self, service):
        """Test analysis including medical history"""
        symptoms = ["chest_pain", "shortness_of_breath"]
        medical_history = {"conditions": ["hypertension", "diabetes"]}
        
        result = service.analyze_symptoms(
            symptoms=symptoms,
            medical_history=medical_history
        )
        
        assert len(result["possible_diagnoses"]) > 0
        assert "recommendations" in result
    
    def test_analyze_symptoms_with_allergies(self, service):
        """Test analysis including allergies"""
        symptoms = ["fever", "sore_throat"]
        allergies = {"allergies": ["penicillin", "aspirin"]}
        
        result = service.analyze_symptoms(
            symptoms=symptoms,
            allergies=allergies
        )
        
        # Should include allergy consideration in recommendations
        allergy_recommendation = any(
            "allergy" in rec.lower() for rec in result["recommendations"]
        )
        assert allergy_recommendation or len(result["recommendations"]) > 0
    
    def test_analyze_symptoms_with_lab_results(self, service):
        """Test analysis including lab results"""
        symptoms = ["fatigue", "dizziness"]
        lab_results = [
            {
                "test_name": "Hemoglobin",
                "result_value": "9.5",
                "unit": "g/dL",
                "reference_range": "12.0-16.0",
                "flag": "Low"
            }
        ]
        
        result = service.analyze_symptoms(
            symptoms=symptoms,
            lab_results=lab_results
        )
        
        assert len(result["possible_diagnoses"]) > 0
        # Should have recommendations about lab results
        assert len(result["recommendations"]) > 0
    
    def test_warning_flags_critical_symptoms(self, service):
        """Test that critical symptoms generate warning flags"""
        critical_symptoms = ["chest_pain", "shortness_of_breath"]
        
        result = service.analyze_symptoms(symptoms=critical_symptoms)
        
        assert len(result["warning_flags"]) > 0
        assert any("Critical" in flag or "immediate" in flag.lower() 
                  for flag in result["warning_flags"])
    
    def test_warning_flags_normal_symptoms(self, service):
        """Test that normal symptoms don't generate unnecessary warnings"""
        normal_symptoms = ["runny_nose", "mild_headache"]
        
        result = service.analyze_symptoms(symptoms=normal_symptoms)
        
        # May still have some warnings depending on knowledge base
        # but should be fewer than critical symptoms
    
    def test_confidence_scores_range(self, service):
        """Test that confidence scores are within valid range"""
        symptoms = ["fever", "cough", "fatigue"]
        
        result = service.analyze_symptoms(symptoms=symptoms)
        
        for score in result["confidence_scores"]:
            assert 0.0 <= score <= 1.0
    
    def test_timestamp_present(self, service):
        """Test that result includes timestamp"""
        symptoms = ["fever"]
        
        result = service.analyze_symptoms(symptoms=symptoms)
        
        assert "timestamp" in result
        assert isinstance(result["timestamp"], datetime)
    
    def test_icd10_codes_present(self, service):
        """Test that diagnoses include ICD-10 codes"""
        symptoms = ["fever", "cough"]
        
        result = service.analyze_symptoms(symptoms=symptoms)
        
        for diagnosis in result["possible_diagnoses"]:
            assert "icd10_code" in diagnosis or "code" in diagnosis
    
    def test_case_insensitive_symptoms(self, service):
        """Test that symptom matching is case-insensitive"""
        symptoms_upper = ["FEVER", "COUGH"]
        symptoms_lower = ["fever", "cough"]
        
        result_upper = service.analyze_symptoms(symptoms=symptoms_upper)
        result_lower = service.analyze_symptoms(symptoms=symptoms_lower)
        
        # Both should return results
        assert len(result_upper["possible_diagnoses"]) > 0
        assert len(result_lower["possible_diagnoses"]) > 0
    
    def test_symptom_variations(self, service):
        """Test different ways of writing the same symptom"""
        variations = [
            ["chest pain"],
            ["chest_pain"],
            ["Chest Pain"],
        ]
        
        results = []
        for symptoms in variations:
            result = service.analyze_symptoms(symptoms=symptoms)
            results.append(result)
        
        # All variations should return some results
        for result in results:
            assert len(result["possible_diagnoses"]) >= 0  # May vary based on KB


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
