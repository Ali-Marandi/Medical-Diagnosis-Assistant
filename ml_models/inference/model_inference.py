"""
ML Model Inference Module
==========================
This module provides inference capabilities using trained ML models.
"""

import os
import json
from typing import List, Dict, Any, Optional
from datetime import datetime
import joblib
import numpy as np


class MedicalDiagnosisInference:
    """Load and use trained ML models for medical diagnosis inference"""
    
    def __init__(self, model_path: str = "ml_models/inference/"):
        self.model_path = model_path
        self.model = None
        self.symptom_encoder = None
        self.diagnosis_decoder = None
        self.feature_names = []
        self.classes = []
        self.metadata = {}
        
        # Try to load model on initialization
        self.load_model()
    
    def load_model(self) -> bool:
        """Load trained model and encoders from disk"""
        try:
            model_file = os.path.join(self.model_path, "diagnosis_model.pkl")
            encoder_file = os.path.join(self.model_path, "symptom_encoder.pkl")
            decoder_file = os.path.join(self.model_path, "diagnosis_encoder.pkl")
            metadata_file = os.path.join(self.model_path, "model_metadata.json")
            
            if not all(os.path.exists(f) for f in [model_file, encoder_file, 
                                                    decoder_file, metadata_file]):
                print("Model files not found. Using rule-based system instead.")
                return False
            
            self.model = joblib.load(model_file)
            self.symptom_encoder = joblib.load(encoder_file)
            self.diagnosis_decoder = joblib.load(decoder_file)
            
            with open(metadata_file, 'r') as f:
                self.metadata = json.load(f)
                self.feature_names = self.metadata.get("feature_names", [])
                self.classes = self.metadata.get("classes", [])
            
            print(f"ML model loaded successfully from {self.model_path}")
            return True
            
        except Exception as e:
            print(f"Error loading model: {e}")
            return False
    
    def predict(
        self,
        symptoms: List[str],
        age: Optional[int] = None,
        gender: Optional[str] = None,
        medical_history: Optional[List[str]] = None,
        top_k: int = 5
    ) -> Dict[str, Any]:
        """
        Make predictions based on patient symptoms
        
        Args:
            symptoms: List of patient symptoms
            age: Patient age (optional)
            gender: Patient gender (optional)
            medical_history: List of medical conditions (optional)
            top_k: Number of top predictions to return
            
        Returns:
            Dictionary containing predictions with confidence scores
        """
        if self.model is None:
            # Fallback to rule-based system
            return self._rule_based_predict(symptoms, top_k)
        
        try:
            # Prepare input features
            X = self._prepare_features(symptoms, age, gender, medical_history)
            
            # Get predictions
            predictions = self.model.predict_proba(X)[0]
            
            # Get top-k predictions
            top_indices = np.argsort(predictions)[::-1][:top_k]
            
            results = []
            for idx in top_indices:
                if predictions[idx] > 0.01:  # Filter very low probabilities
                    results.append({
                        "name": self.diagnosis_decoder.inverse_transform([idx])[0],
                        "confidence": float(predictions[idx]),
                        "probability_percentage": float(predictions[idx] * 100)
                    })
            
            return {
                "possible_diagnoses": results,
                "confidence_scores": [r["confidence"] for r in results],
                "model_type": "ml_based",
                "timestamp": datetime.utcnow().isoformat()
            }
            
        except Exception as e:
            print(f"Prediction error: {e}")
            # Fallback to rule-based system
            return self._rule_based_predict(symptoms, top_k)
    
    def _prepare_features(
        self,
        symptoms: List[str],
        age: Optional[int] = None,
        gender: Optional[str] = None,
        medical_history: Optional[List[str]] = None
    ) -> np.ndarray:
        """Prepare feature vector for model input"""
        # Encode symptoms
        X_symptoms = self.symptom_encoder.transform([symptoms])
        
        additional_features = []
        
        # Add age group if available
        if age is not None and 'age_group' in self.feature_names:
            age_bins = [0, 18, 35, 50, 65, 100]
            age_group = np.digitize([age], bins=age_bins) - 1
            age_group = min(max(age_group[0], 0), 4)  # Clamp to valid range
            additional_features.append(np.array([[age_group]]))
        
        # Add gender if available
        if gender is not None and 'gender_male' in self.feature_names:
            gender_encoded = np.array([[1 if gender == 'Male' else 0]])
            additional_features.append(gender_encoded)
        
        # Combine features
        if additional_features:
            X_additional = np.hstack(additional_features)
            X = np.hstack([X_symptoms, X_additional])
        else:
            X = X_symptoms
        
        return X
    
    def _rule_based_predict(
        self,
        symptoms: List[str],
        top_k: int = 5
    ) -> Dict[str, Any]:
        """
        Rule-based prediction fallback when ML model is not available
        
        This uses a simple knowledge base of symptom-diagnosis associations
        """
        knowledge_base = {
            "fever": {
                "Influenza": 0.7,
                "Common Cold": 0.5,
                "COVID-19": 0.6,
                "Urinary Tract Infection": 0.4,
                "Pneumonia": 0.5
            },
            "cough": {
                "Common Cold": 0.6,
                "Bronchitis": 0.5,
                "Pneumonia": 0.4,
                "Asthma": 0.3,
                "COVID-19": 0.5
            },
            "headache": {
                "Tension Headache": 0.6,
                "Migraine": 0.5,
                "Sinusitis": 0.4,
                "Common Cold": 0.3
            },
            "fatigue": {
                "Anemia": 0.5,
                "Hypothyroidism": 0.4,
                "Chronic Fatigue Syndrome": 0.3,
                "Depression": 0.4,
                "Influenza": 0.5
            },
            "nausea": {
                "Gastroenteritis": 0.6,
                "Food Poisoning": 0.5,
                "Migraine": 0.3,
                "Pregnancy": 0.4
            },
            "chest_pain": {
                "Angina": 0.7,
                "Myocardial Infarction": 0.8,
                "GERD": 0.4,
                "Anxiety": 0.3,
                "Muscle Strain": 0.2
            },
            "shortness_of_breath": {
                "Asthma": 0.6,
                "COPD": 0.5,
                "Heart Failure": 0.7,
                "Pneumonia": 0.5,
                "Anxiety": 0.3
            },
            "abdominal_pain": {
                "Gastritis": 0.5,
                "Appendicitis": 0.7,
                "IBS": 0.4,
                "Gallstones": 0.5,
                "Kidney Stones": 0.6
            }
        }
        
        # Aggregate scores
        diagnosis_scores = {}
        
        for symptom in symptoms:
            symptom_lower = symptom.lower().replace(" ", "_")
            if symptom_lower in knowledge_base:
                for diagnosis, weight in knowledge_base[symptom_lower].items():
                    if diagnosis not in diagnosis_scores:
                        diagnosis_scores[diagnosis] = 0
                    diagnosis_scores[diagnosis] += weight
        
        # Normalize and sort
        if not diagnosis_scores:
            return {
                "possible_diagnoses": [],
                "confidence_scores": [],
                "model_type": "rule_based",
                "warning": "No matching diagnoses found",
                "timestamp": datetime.utcnow().isoformat()
            }
        
        max_score = max(diagnosis_scores.values())
        
        sorted_diagnoses = sorted(
            diagnosis_scores.items(),
            key=lambda x: x[1],
            reverse=True
        )[:top_k]
        
        results = []
        for diagnosis, score in sorted_diagnoses:
            confidence = min(score / max_score, 1.0)
            results.append({
                "name": diagnosis,
                "confidence": float(confidence),
                "probability_percentage": float(confidence * 100),
                "raw_score": float(score)
            })
        
        return {
            "possible_diagnoses": results,
            "confidence_scores": [r["confidence"] for r in results],
            "model_type": "rule_based",
            "timestamp": datetime.utcnow().isoformat()
        }
    
    def explain_prediction(
        self,
        symptoms: List[str],
        diagnosis: str
    ) -> Dict[str, Any]:
        """
        Provide explanation for a specific prediction
        
        Args:
            symptoms: List of symptoms that led to prediction
            diagnosis: The diagnosis to explain
            
        Returns:
            Explanation dictionary
        """
        # Simple explanation based on symptom contribution
        contributing_symptoms = []
        
        # This could be enhanced with SHAP or LIME for better interpretability
        knowledge_base = {
            "Influenza": ["fever", "cough", "headache", "fatigue", "muscle_pain"],
            "Common Cold": ["cough", "runny_nose", "sore_throat", "headache"],
            "COVID-19": ["fever", "cough", "shortness_of_breath", "fatigue"],
            "Migraine": ["headache", "nausea", "dizziness", "light_sensitivity"],
            "Pneumonia": ["fever", "cough", "shortness_of_breath", "chest_pain"],
        }
        
        if diagnosis in knowledge_base:
            typical_symptoms = knowledge_base[diagnosis]
            for symptom in symptoms:
                symptom_lower = symptom.lower().replace(" ", "_")
                if symptom_lower in typical_symptoms:
                    contributing_symptoms.append({
                        "symptom": symptom,
                        "relevance": "high"
                    })
                else:
                    contributing_symptoms.append({
                        "symptom": symptom,
                        "relevance": "low"
                    })
        
        return {
            "diagnosis": diagnosis,
            "contributing_symptoms": contributing_symptoms,
            "explanation": f"This prediction is based on {len(contributing_symptoms)} reported symptoms.",
            "disclaimer": "This is an AI-assisted diagnosis. Always consult with a healthcare professional."
        }


# Singleton instance
inference_engine = MedicalDiagnosisInference()


if __name__ == "__main__":
    # Test the inference engine
    print("Testing Medical Diagnosis Inference Engine")
    print("=" * 50)
    
    test_symptoms = ["fever", "cough", "headache", "fatigue"]
    
    result = inference_engine.predict(
        symptoms=test_symptoms,
        age=45,
        gender="Male",
        top_k=5
    )
    
    print(f"\nInput Symptoms: {test_symptoms}")
    print(f"\nTop Predictions:")
    for i, pred in enumerate(result["possible_diagnoses"], 1):
        print(f"  {i}. {pred['name']}: {pred['probability_percentage']:.1f}%")
    
    print(f"\nModel Type: {result['model_type']}")
