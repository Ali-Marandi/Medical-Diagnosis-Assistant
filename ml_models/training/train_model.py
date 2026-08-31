"""
Machine Learning Model Training Script
========================================
This module trains ML models for medical diagnosis using symptom data.
"""

import os
import json
import numpy as np
import pandas as pd
from datetime import datetime
from typing import Dict, List, Tuple, Any
import joblib

from sklearn.model_selection import train_test_split, cross_val_score, GridSearchCV
from sklearn.preprocessing import MultiLabelBinarizer, LabelEncoder
from sklearn.ensemble import RandomForestClassifier, GradientBoostingClassifier
from sklearn.metrics import classification_report, accuracy_score, f1_score, roc_auc_score
from sklearn.multiclass import OneVsRestClassifier


class MedicalDiagnosisModelTrainer:
    """Train and evaluate ML models for medical diagnosis"""
    
    def __init__(self, data_path: str = "ml_models/data/"):
        self.data_path = data_path
        self.model = None
        self.symptom_encoder = MultiLabelBinarizer()
        self.diagnosis_encoder = LabelEncoder()
        self.feature_names = []
        self.training_history = {}
        
    def load_training_data(self) -> pd.DataFrame:
        """
        Load training data from CSV or JSON files
        
        Expected format:
        {
            "symptoms": ["fever", "cough", "headache"],
            "diagnosis": "Influenza",
            "age": 45,
            "gender": "Male",
            "medical_history": ["hypertension"]
        }
        """
        data_files = []
        
        # Look for training data files
        if os.path.exists(os.path.join(self.data_path, "symptoms_diagnosis.csv")):
            df = pd.read_csv(os.path.join(self.data_path, "symptoms_diagnosis.csv"))
            data_files.append(df)
        
        if os.path.exists(os.path.join(self.data_path, "training_data.json")):
            with open(os.path.join(self.data_path, "training_data.json"), 'r') as f:
                json_data = json.load(f)
                df_json = pd.DataFrame(json_data)
                data_files.append(df_json)
        
        if not data_files:
            print("No training data found. Generating synthetic data...")
            return self._generate_synthetic_data()
        
        # Combine all dataframes
        combined_df = pd.concat(data_files, ignore_index=True)
        return combined_df
    
    def _generate_synthetic_data(self, n_samples: int = 1000) -> pd.DataFrame:
        """Generate synthetic training data for demonstration"""
        
        # Define symptoms and diagnoses mapping
        symptom_pool = [
            "fever", "cough", "headache", "fatigue", "nausea",
            "chest_pain", "shortness_of_breath", "abdominal_pain",
            "dizziness", "joint_pain", "muscle_pain", "sore_throat",
            "runny_nose", "vomiting", "diarrhea", "loss_of_appetite",
            "night_sweats", "weight_loss", "skin_rash", "swelling"
        ]
        
        diagnosis_pool = [
            "Influenza", "Common Cold", "COVID-19", "Bronchitis",
            "Pneumonia", "Migraine", "Tension Headache", "Gastroenteritis",
            "Food Poisoning", "Angina", "Myocardial Infarction", "GERD",
            "Anxiety", "Asthma", "COPD", "Heart Failure", "Gastritis",
            "Appendicitis", "IBS", "Gallstones", "Anemia", "Hypothyroidism",
            "Chronic Fatigue Syndrome", "Depression", "Urinary Tract Infection",
            "Sinusitis", "Allergic Reaction", "Dehydration", "Heat Stroke",
            "Hypoglycemia", "Hyperglycemia", "Kidney Stones", "Pancreatitis"
        ]
        
        # Symptom patterns for different diagnoses (simplified)
        diagnosis_symptom_patterns = {
            "Influenza": ["fever", "cough", "headache", "fatigue", "muscle_pain"],
            "Common Cold": ["cough", "runny_nose", "sore_throat", "headache"],
            "COVID-19": ["fever", "cough", "shortness_of_breath", "fatigue", "loss_of_appetite"],
            "Bronchitis": ["cough", "chest_pain", "shortness_of_breath", "fatigue"],
            "Pneumonia": ["fever", "cough", "shortness_of_breath", "chest_pain"],
            "Migraine": ["headache", "nausea", "dizziness", "loss_of_appetite"],
            "Gastroenteritis": ["nausea", "vomiting", "diarrhea", "abdominal_pain"],
            "Food Poisoning": ["nausea", "vomiting", "diarrhea", "abdominal_pain", "fever"],
            "Angina": ["chest_pain", "shortness_of_breath", "fatigue"],
            "Asthma": ["shortness_of_breath", "cough", "chest_pain"],
            "Anemia": ["fatigue", "dizziness", "shortness_of_breath", "pale_skin"],
            "Hypothyroidism": ["fatigue", "weight_gain", "cold_intolerance", "dry_skin"],
            "Depression": ["fatigue", "loss_of_appetite", "sleep_disturbance", "sadness"],
            "UTI": ["abdominal_pain", "burning_urination", "frequent_urination"],
            "Sinusitis": ["headache", "facial_pain", "runny_nose", "fever"],
        }
        
        data = []
        for i in range(n_samples):
            # Randomly select a diagnosis
            diagnosis = np.random.choice(diagnosis_pool)
            
            # Get associated symptoms
            base_symptoms = diagnosis_symptom_patterns.get(diagnosis, [])
            
            # Add some random noise (extra symptoms or missing symptoms)
            if base_symptoms:
                num_symptoms = np.random.randint(max(2, len(base_symptoms) - 1), 
                                                  min(len(base_symptoms) + 3, 8))
                selected_symptoms = base_symptoms.copy()
                
                # Add random symptoms
                while len(selected_symptoms) < num_symptoms:
                    random_symptom = np.random.choice(symptom_pool)
                    if random_symptom not in selected_symptoms:
                        selected_symptoms.append(random_symptom)
                
                # Remove some symptoms randomly
                if len(selected_symptoms) > 2:
                    num_to_remove = np.random.randint(0, min(2, len(selected_symptoms) - 1))
                    for _ in range(num_to_remove):
                        if len(selected_symptoms) > 2:
                            selected_symptoms.pop(np.random.randint(len(selected_symptoms)))
            else:
                # Random symptoms for diagnoses without patterns
                num_symptoms = np.random.randint(2, 6)
                selected_symptoms = list(np.random.choice(symptom_pool, num_symptoms, replace=False))
            
            # Generate patient demographics
            age = np.random.randint(18, 90)
            gender = np.random.choice(["Male", "Female"])
            
            # Generate medical history
            history_conditions = ["hypertension", "diabetes", "heart_disease", 
                                 "asthma", "allergies", "none"]
            num_conditions = np.random.randint(0, 3)
            medical_history = list(np.random.choice(history_conditions, num_conditions, replace=False))
            
            data.append({
                "symptoms": selected_symptoms,
                "diagnosis": diagnosis,
                "age": age,
                "gender": gender,
                "medical_history": medical_history if medical_history else ["none"]
            })
        
        return pd.DataFrame(data)
    
    def preprocess_data(self, df: pd.DataFrame) -> Tuple[np.ndarray, np.ndarray]:
        """
        Preprocess data for model training
        
        Returns:
            X: Feature matrix (symptoms encoded)
            y: Target vector (diagnosis encoded)
        """
        # Encode symptoms (multi-label binarization)
        symptoms_list = df['symptoms'].tolist()
        X_symptoms = self.symptom_encoder.fit_transform(symptoms_list)
        
        # Add demographic features if available
        additional_features = []
        
        if 'age' in df.columns:
            # Age groups
            age_bins = [0, 18, 35, 50, 65, 100]
            age_groups = pd.cut(df['age'], bins=age_bins, labels=[0, 1, 2, 3, 4])
            additional_features.append(age_groups.astype(int).values.reshape(-1, 1))
        
        if 'gender' in df.columns:
            gender_encoded = (df['gender'] == 'Male').astype(int).values.reshape(-1, 1)
            additional_features.append(gender_encoded)
        
        # Combine all features
        if additional_features:
            X_additional = np.hstack(additional_features)
            X = np.hstack([X_symptoms, X_additional])
            self.feature_names = (
                list(self.symptom_encoder.classes_) + 
                ['age_group', 'gender_male']
            )
        else:
            X = X_symptoms
            self.feature_names = list(self.symptom_encoder.classes_)
        
        # Encode diagnoses
        y = self.diagnosis_encoder.fit_transform(df['diagnosis'])
        
        return X, y
    
    def train_model(self, X: np.ndarray, y: np.ndarray, 
                   model_type: str = "random_forest") -> Dict[str, Any]:
        """
        Train a classification model
        
        Args:
            X: Feature matrix
            y: Target vector
            model_type: Type of model to train
            
        Returns:
            Dictionary containing training results and metrics
        """
        # Split data
        X_train, X_test, y_train, y_test = train_test_split(
            X, y, test_size=0.2, random_state=42, stratify=y
        )
        
        # Initialize model
        if model_type == "random_forest":
            base_model = RandomForestClassifier(
                n_estimators=100,
                max_depth=10,
                min_samples_split=5,
                min_samples_leaf=2,
                random_state=42,
                class_weight='balanced',
                n_jobs=-1
            )
        elif model_type == "gradient_boosting":
            base_model = GradientBoostingClassifier(
                n_estimators=100,
                max_depth=5,
                learning_rate=0.1,
                random_state=42
            )
        else:
            raise ValueError(f"Unknown model type: {model_type}")
        
        # For multi-class classification
        model = OneVsRestClassifier(base_model, n_jobs=-1)
        
        # Train model
        print(f"Training {model_type} model...")
        model.fit(X_train, y_train)
        
        # Evaluate model
        y_pred = model.predict(X_test)
        y_pred_proba = model.predict_proba(X_test)
        
        # Calculate metrics
        accuracy = accuracy_score(y_test, y_pred)
        f1 = f1_score(y_test, y_pred, average='weighted')
        
        # Cross-validation
        cv_scores = cross_val_score(model, X_train, y_train, cv=5, scoring='accuracy')
        
        # Store results
        results = {
            "model": model,
            "accuracy": accuracy,
            "f1_score": f1,
            "cv_mean_accuracy": cv_scores.mean(),
            "cv_std_accuracy": cv_scores.std(),
            "classification_report": classification_report(
                y_test, y_pred, 
                target_names=self.diagnosis_encoder.classes_,
                output_dict=True
            ),
            "feature_importance": self._get_feature_importance(model),
            "confusion_matrix": None,  # Can be added if needed
            "training_samples": len(X_train),
            "test_samples": len(X_test),
            "timestamp": datetime.now().isoformat()
        }
        
        self.model = model
        self.training_history = results
        
        print(f"\nTraining Complete!")
        print(f"Accuracy: {accuracy:.4f}")
        print(f"F1 Score: {f1:.4f}")
        print(f"CV Accuracy: {cv_scores.mean():.4f} (+/- {cv_scores.std() * 2:.4f})")
        
        return results
    
    def _get_feature_importance(self, model) -> Dict[str, float]:
        """Extract feature importance from the model"""
        try:
            # Get feature importance from base estimators
            importances = []
            for estimator in model.estimators_:
                if hasattr(estimator, 'feature_importances_'):
                    importances.append(estimator.feature_importances_)
            
            if importances:
                avg_importance = np.mean(importances, axis=0)
                
                # Create feature importance dictionary
                feature_importance = {}
                for i, importance in enumerate(avg_importance):
                    if i < len(self.feature_names):
                        feature_name = self.feature_names[i]
                        feature_importance[feature_name] = float(importance)
                
                # Sort by importance
                sorted_importance = dict(
                    sorted(feature_importance.items(), 
                          key=lambda x: x[1], 
                          reverse=True)
                )
                
                return sorted_importance
        except Exception as e:
            print(f"Could not extract feature importance: {e}")
        
        return {}
    
    def save_model(self, output_path: str = "ml_models/inference/"):
        """Save trained model and encoders"""
        if self.model is None:
            raise ValueError("No model to save. Train a model first.")
        
        os.makedirs(output_path, exist_ok=True)
        
        # Save model
        model_path = os.path.join(output_path, "diagnosis_model.pkl")
        joblib.dump(self.model, model_path)
        
        # Save encoders
        encoder_path = os.path.join(output_path, "symptom_encoder.pkl")
        joblib.dump(self.symptom_encoder, encoder_path)
        
        diagnosis_encoder_path = os.path.join(output_path, "diagnosis_encoder.pkl")
        joblib.dump(self.diagnosis_encoder, diagnosis_encoder_path)
        
        # Save metadata
        metadata = {
            "feature_names": self.feature_names,
            "classes": list(self.diagnosis_encoder.classes_),
            "training_history": self.training_history,
            "model_type": "OneVsRestClassifier",
            "version": "1.0.0"
        }
        
        metadata_path = os.path.join(output_path, "model_metadata.json")
        with open(metadata_path, 'w') as f:
            json.dump(metadata, f, indent=2)
        
        print(f"\nModel saved successfully!")
        print(f"  - Model: {model_path}")
        print(f"  - Symptom Encoder: {encoder_path}")
        print(f"  - Diagnosis Encoder: {diagnosis_encoder_path}")
        print(f"  - Metadata: {metadata_path}")
    
    def load_model(self, model_path: str = "ml_models/inference/"):
        """Load trained model and encoders"""
        model_file = os.path.join(model_path, "diagnosis_model.pkl")
        encoder_file = os.path.join(model_path, "symptom_encoder.pkl")
        diagnosis_encoder_file = os.path.join(model_path, "diagnosis_encoder.pkl")
        metadata_file = os.path.join(model_path, "model_metadata.json")
        
        if not all(os.path.exists(f) for f in [model_file, encoder_file, 
                                                diagnosis_encoder_file, metadata_file]):
            raise FileNotFoundError("Model files not found. Please train a model first.")
        
        self.model = joblib.load(model_file)
        self.symptom_encoder = joblib.load(encoder_file)
        self.diagnosis_encoder = joblib.load(diagnosis_encoder_file)
        
        with open(metadata_file, 'r') as f:
            metadata = json.load(f)
            self.feature_names = metadata.get("feature_names", [])
        
        print("Model loaded successfully!")
        return self


def main():
    """Main function to train and save the model"""
    print("=" * 60)
    print("Medical Diagnosis Model Training")
    print("=" * 60)
    
    # Initialize trainer
    trainer = MedicalDiagnosisModelTrainer(data_path="ml_models/data/")
    
    # Load or generate data
    print("\nLoading training data...")
    df = trainer.load_training_data()
    print(f"Loaded {len(df)} samples")
    
    # Preprocess data
    print("\nPreprocessing data...")
    X, y = trainer.preprocess_data(df)
    print(f"Feature matrix shape: {X.shape}")
    print(f"Number of classes: {len(trainer.diagnosis_encoder.classes_)}")
    
    # Train model
    print("\nTraining model...")
    results = trainer.train_model(X, y, model_type="random_forest")
    
    # Save model
    print("\nSaving model...")
    trainer.save_model(output_path="ml_models/inference/")
    
    # Display top symptoms
    print("\nTop 10 Most Important Symptoms:")
    feature_importance = results.get("feature_importance", {})
    for i, (symptom, importance) in enumerate(list(feature_importance.items())[:10]):
        print(f"  {i+1}. {symptom}: {importance:.4f}")
    
    print("\n" + "=" * 60)
    print("Training completed successfully!")
    print("=" * 60)
    
    return trainer


if __name__ == "__main__":
    trainer = main()
