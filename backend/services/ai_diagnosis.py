"""
AI Diagnosis Service
=====================
This module provides AI-powered medical diagnosis using machine learning models.
"""

from typing import List, Dict, Any, Optional
from datetime import datetime
import json
import os


class AIDiagnosisService:
    """Service for AI-powered medical diagnosis"""
    
    def __init__(self):
        self.model = None
        self.symptom_encoder = None
        self.diagnosis_decoder = None
        self.load_models()
    
    def load_models(self):
        """Load pre-trained ML models"""
        # In production, this would load actual trained models
        # For now, we'll use a rule-based system as a placeholder
        self.knowledge_base = self._load_knowledge_base()
    
    def _load_knowledge_base(self) -> Dict[str, Any]:
        """Load medical knowledge base with symptoms and diagnoses"""
        return {
            "fever": {
                "possible_diagnoses": [
                    {"name": "Influenza", "code": "J11.1", "weight": 0.7},
                    {"name": "Common Cold", "code": "J00", "weight": 0.5},
                    {"name": "COVID-19", "code": "U07.1", "weight": 0.6},
                    {"name": "Urinary Tract Infection", "code": "N39.0", "weight": 0.4},
                ]
            },
            "cough": {
                "possible_diagnoses": [
                    {"name": "Common Cold", "code": "J00", "weight": 0.6},
                    {"name": "Bronchitis", "code": "J40", "weight": 0.5},
                    {"name": "Pneumonia", "code": "J18.9", "weight": 0.4},
                    {"name": "Asthma", "code": "J45.9", "weight": 0.3},
                ]
            },
            "headache": {
                "possible_diagnoses": [
                    {"name": "Tension Headache", "code": "R51", "weight": 0.6},
                    {"name": "Migraine", "code": "G43.9", "weight": 0.5},
                    {"name": "Sinusitis", "code": "J32.9", "weight": 0.4},
                ]
            },
            "fatigue": {
                "possible_diagnoses": [
                    {"name": "Anemia", "code": "D64.9", "weight": 0.5},
                    {"name": "Hypothyroidism", "code": "E03.9", "weight": 0.4},
                    {"name": "Chronic Fatigue Syndrome", "code": "R53.82", "weight": 0.3},
                    {"name": "Depression", "code": "F32.9", "weight": 0.4},
                ]
            },
            "nausea": {
                "possible_diagnoses": [
                    {"name": "Gastroenteritis", "code": "K59.1", "weight": 0.6},
                    {"name": "Food Poisoning", "code": "A05.9", "weight": 0.5},
                    {"name": "Migraine", "code": "G43.9", "weight": 0.3},
                ]
            },
            "chest_pain": {
                "possible_diagnoses": [
                    {"name": "Angina", "code": "I20.9", "weight": 0.7},
                    {"name": "Myocardial Infarction", "code": "I21.9", "weight": 0.8},
                    {"name": "GERD", "code": "K21.9", "weight": 0.4},
                    {"name": "Anxiety", "code": "F41.9", "weight": 0.3},
                ]
            },
            "shortness_of_breath": {
                "possible_diagnoses": [
                    {"name": "Asthma", "code": "J45.9", "weight": 0.6},
                    {"name": "COPD", "code": "J44.9", "weight": 0.5},
                    {"name": "Heart Failure", "code": "I50.9", "weight": 0.7},
                    {"name": "Pneumonia", "code": "J18.9", "weight": 0.5},
                ]
            },
            "abdominal_pain": {
                "possible_diagnoses": [
                    {"name": "Gastritis", "code": "K29.7", "weight": 0.5},
                    {"name": "Appendicitis", "code": "K37", "weight": 0.7},
                    {"name": "IBS", "code": "K58.9", "weight": 0.4},
                    {"name": "Gallstones", "code": "K80.9", "weight": 0.5},
                ]
            }
        }
    
    def analyze_symptoms(
        self,
        symptoms: List[str],
        medical_history: Optional[Dict[str, Any]] = None,
        medications: Optional[Dict[str, Any]] = None,
        allergies: Optional[Dict[str, Any]] = None,
        lab_results: Optional[List[Dict[str, Any]]] = None
    ) -> Dict[str, Any]:
        """
        Analyze patient symptoms and provide possible diagnoses
        
        Args:
            symptoms: List of patient symptoms
            medical_history: Patient's medical history
            medications: Current medications
            allergies: Known allergies
            lab_results: Recent laboratory results
            
        Returns:
            Dictionary containing possible diagnoses, confidence scores, and recommendations
        """
        if not symptoms:
            return {
                "possible_diagnoses": [],
                "confidence_scores": [],
                "recommendations": ["Please provide symptoms for analysis"],
                "warning_flags": []
            }
        
        # Aggregate diagnoses from all symptoms
        diagnosis_scores = {}
        
        for symptom in symptoms:
            symptom_lower = symptom.lower().replace(" ", "_")
            if symptom_lower in self.knowledge_base:
                for diagnosis in self.knowledge_base[symptom_lower]["possible_diagnoses"]:
                    diag_name = diagnosis["name"]
                    weight = diagnosis["weight"]
                    
                    if diag_name not in diagnosis_scores:
                        diagnosis_scores[diag_name] = {
                            "score": 0,
                            "code": diagnosis["code"],
                            "symptom_count": 0
                        }
                    
                    diagnosis_scores[diag_name]["score"] += weight
                    diagnosis_scores[diag_name]["symptom_count"] += 1
        
        # Normalize scores and sort by confidence
        max_score = max((d["score"] for d in diagnosis_scores.values()), default=1)
        
        sorted_diagnoses = sorted(
            diagnosis_scores.items(),
            key=lambda x: x[1]["score"],
            reverse=True
        )
        
        possible_diagnoses = []
        confidence_scores = []
        
        for diag_name, diag_data in sorted_diagnoses[:5]:  # Top 5 diagnoses
            confidence = min(diag_data["score"] / max_score, 1.0)
            possible_diagnoses.append({
                "name": diag_name,
                "icd10_code": diag_data["code"],
                "matching_symptoms": diag_data["symptom_count"]
            })
            confidence_scores.append(round(confidence, 2))
        
        # Generate recommendations
        recommendations = self._generate_recommendations(
            possible_diagnoses, 
            medical_history, 
            medications,
            allergies,
            lab_results
        )
        
        # Generate warning flags
        warning_flags = self._generate_warning_flags(
            symptoms, 
            possible_diagnoses, 
            lab_results
        )
        
        return {
            "possible_diagnoses": possible_diagnoses,
            "confidence_scores": confidence_scores,
            "recommendations": recommendations,
            "warning_flags": warning_flags,
            "timestamp": datetime.utcnow()
        }
    
    def _generate_recommendations(
        self,
        diagnoses: List[Dict],
        medical_history: Optional[Dict],
        medications: Optional[Dict],
        allergies: Optional[Dict],
        lab_results: Optional[List[Dict]]
    ) -> List[str]:
        """Generate treatment recommendations based on diagnoses"""
        recommendations = []
        
        if not diagnoses:
            return ["Consult with a healthcare professional for proper evaluation"]
        
        top_diagnosis = diagnoses[0]["name"]
        
        # General recommendations based on top diagnosis
        general_recommendations = {
            "Influenza": [
                "Rest and stay hydrated",
                "Consider antiviral medication if within 48 hours of symptom onset",
                "Monitor temperature regularly"
            ],
            "Common Cold": [
                "Rest and increase fluid intake",
                "Use over-the-counter remedies for symptom relief",
                "Practice good hygiene to prevent spread"
            ],
            "COVID-19": [
                "Self-isolate immediately",
                "Get tested for confirmation",
                "Monitor oxygen saturation levels",
                "Seek emergency care if breathing becomes difficult"
            ],
            "Migraine": [
                "Rest in a quiet, dark room",
                "Consider pain relievers as prescribed",
                "Identify and avoid triggers"
            ],
            "Hypertension": [
                "Monitor blood pressure regularly",
                "Reduce sodium intake",
                "Engage in regular physical activity",
                "Take prescribed medications consistently"
            ],
            "Diabetes": [
                "Monitor blood glucose levels regularly",
                "Follow a balanced diet",
                "Maintain regular physical activity",
                "Take medications as prescribed"
            ]
        }
        
        recommendations.extend(general_recommendations.get(top_diagnosis, [
            "Consult with a healthcare professional for proper diagnosis and treatment",
            "Follow up with additional testing if symptoms persist"
        ]))
        
        # Add recommendations based on lab results
        if lab_results:
            for result in lab_results:
                if result.get("flag") == "High":
                    recommendations.append(f"Follow up on elevated {result.get('test_name', 'lab values')}")
                elif result.get("flag") == "Low":
                    recommendations.append(f"Address low {result.get('test_name', 'lab values')} levels")
        
        # Consider allergies
        if allergies:
            recommendations.append("Consider known allergies when prescribing medications")
        
        return recommendations
    
    def _generate_warning_flags(
        self,
        symptoms: List[str],
        diagnoses: List[Dict],
        lab_results: Optional[List[Dict]]
    ) -> List[str]:
        """Generate warning flags for critical conditions"""
        warnings = []
        
        critical_symptoms = ["chest_pain", "shortness_of_breath", "severe_headache", "loss_of_consciousness"]
        
        for symptom in symptoms:
            if symptom.lower().replace(" ", "_") in critical_symptoms:
                warnings.append(f"Critical symptom detected: {symptom} - Immediate evaluation recommended")
        
        # Check for critical diagnoses
        critical_diagnoses = ["Myocardial Infarction", "Stroke", "Sepsis", "Pulmonary Embolism"]
        for diagnosis in diagnoses:
            if diagnosis["name"] in critical_diagnoses:
                warnings.append(f"CRITICAL: {diagnosis['name']} requires immediate medical attention")
        
        # Check lab results for critical values
        if lab_results:
            for result in lab_results:
                if result.get("flag") == "Critical":
                    warnings.append(f"Critical lab value: {result.get('test_name')} - {result.get('result_value')}")
        
        return warnings


# Singleton instance
ai_diagnosis_service = AIDiagnosisService()
