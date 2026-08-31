# Medical Diagnosis Assistant - Complete Documentation

## 📋 Table of Contents

1. [Overview](#overview)
2. [Project Structure](#project-structure)
3. [Technologies Used](#technologies-used)
4. [Installation & Setup](#installation--setup)
5. [API Documentation](#api-documentation)
6. [Frontend Guide](#frontend-guide)
7. [ML Model Integration](#ml-model-integration)
8. [Testing](#testing)
9. [Deployment](#deployment)
10. [Security Considerations](#security-considerations)

---

## Overview

The **Medical Diagnosis Assistant** is an AI-powered healthcare platform designed to assist medical professionals in diagnosing patient conditions. The system combines machine learning algorithms with comprehensive patient data management to provide accurate, evidence-based diagnostic suggestions.

### Key Features

- **AI-Powered Diagnosis**: Advanced symptom analysis using ML models
- **Patient Management**: Complete CRUD operations for patient records
- **Medical Records**: Track visits, symptoms, and treatment history
- **Lab Results Integration**: Store and analyze laboratory test results
- **Secure Authentication**: JWT-based authentication with role-based access control
- **Real-time Analysis**: Instant AI diagnosis with confidence scores
- **Warning System**: Critical condition alerts and flagging

---

## Project Structure

```
/workspace/
├── backend/                    # FastAPI Backend
│   ├── __init__.py
│   ├── main.py                # Application entry point
│   ├── api/                   # API Routes
│   │   ├── __init__.py
│   │   ├── auth.py           # Authentication endpoints
│   │   ├── patients.py       # Patient management endpoints
│   │   └── diagnosis.py      # AI diagnosis endpoints
│   ├── database/             # Database layer
│   │   ├── __init__.py
│   │   └── models.py         # SQLAlchemy ORM models
│   ├── models/               # Pydantic schemas
│   │   ├── __init__.py
│   │   └── schemas.py        # Request/Response validation
│   ├── services/             # Business logic
│   │   ├── __init__.py
│   │   └── ai_diagnosis.py   # AI diagnosis service
│   └── utils/                # Utilities
│       ├── __init__.py
│       └── auth.py          # Authentication utilities
│
├── frontend/                  # React Frontend
│   ├── package.json
│   ├── index.html
│   ├── vite.config.js
│   ├── tailwind.config.js
│   └── src/
│       ├── main.jsx          # Entry point
│       ├── App.jsx           # Main app component
│       ├── index.css         # Global styles
│       ├── components/       # Reusable components
│       │   └── layout/
│       │       └── MainLayout.jsx
│       └── pages/            # Page components
│           ├── Dashboard.jsx
│           ├── Patients.jsx
│           ├── PatientDetail.jsx
│           ├── Diagnosis.jsx
│           ├── Login.jsx
│           └── Register.jsx
│
├── ml_models/                # Machine Learning Models
│   ├── training/            # Training scripts
│   ├── inference/           # Inference code
│   └── data/                # Training datasets
│
├── tests/                    # Test suites
│   ├── unit/
│   └── integration/
│
├── docs/                     # Documentation
├── config/                   # Configuration files
├── README.md
└── requirements.txt
```

---

## Technologies Used

### Backend
- **FastAPI** - Modern Python web framework
- **SQLAlchemy** - ORM for database operations
- **Pydantic** - Data validation
- **JWT** - Authentication tokens
- **Passlib/Bcrypt** - Password hashing

### Frontend
- **React 18** - UI library
- **Vite** - Build tool
- **React Router** - Navigation
- **TanStack Query** - Data fetching
- **TailwindCSS** - Styling
- **Axios** - HTTP client

### Machine Learning
- **TensorFlow/PyTorch** - Deep learning frameworks
- **Scikit-learn** - Traditional ML algorithms
- **Pandas/NumPy** - Data manipulation

### Database
- **SQLite** (development)
- **PostgreSQL** (production ready)

---

## Installation & Setup

### Prerequisites
- Python 3.9+
- Node.js 18+
- npm or yarn

### Backend Setup

```bash
# Navigate to workspace
cd /workspace

# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Initialize database
python -c "from backend.database.models import init_db; init_db()"

# Start the server
uvicorn backend.main:app --reload --host 0.0.0.0 --port 8000
```

### Frontend Setup

```bash
cd /workspace/frontend

# Install dependencies
npm install

# Start development server
npm run dev
```

### Environment Variables

Create a `.env` file in the root directory:

```env
# Database
DATABASE_URL=sqlite:///medical_diagnosis.db

# Security
SECRET_KEY=your-secret-key-change-in-production
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30

# API
API_URL=http://localhost:8000
```

---

## API Documentation

### Base URL
```
http://localhost:8000
```

### Interactive Documentation
- Swagger UI: `/docs`
- ReDoc: `/redoc`

### Authentication Endpoints

#### Register User
```http
POST /api/auth/register
Content-Type: application/json

{
  "username": "drsmith",
  "email": "dr.smith@hospital.com",
  "password": "securepass123",
  "full_name": "Dr. John Smith",
  "role": "physician"
}
```

#### Login
```http
POST /api/auth/login
Content-Type: application/x-www-form-urlencoded

username=drsmith&password=securepass123

Response:
{
  "access_token": "eyJhbGciOiJIUzI1NiIs...",
  "token_type": "bearer"
}
```

### Patient Endpoints

#### Create Patient
```http
POST /api/patients/
Authorization: Bearer {token}
Content-Type: application/json

{
  "first_name": "Jane",
  "last_name": "Doe",
  "date_of_birth": "1985-03-15T00:00:00",
  "gender": "Female",
  "blood_type": "O+",
  "contact_number": "+1234567890",
  "email": "jane.doe@email.com"
}
```

#### Get All Patients
```http
GET /api/patients/?skip=0&limit=100&search=john
Authorization: Bearer {token}
```

#### Get Patient by ID
```http
GET /api/patients/{patient_id}
Authorization: Bearer {token}
```

### AI Diagnosis Endpoints

#### Analyze Symptoms
```http
POST /api/diagnosis/analyze
Authorization: Bearer {token}
Content-Type: application/json

{
  "patient_id": 1,
  "symptoms": ["fever", "cough", "headache", "fatigue"],
  "medical_history": {
    "conditions": ["hypertension"],
    "surgeries": []
  },
  "medications": {
    "current": ["lisinopril 10mg"]
  },
  "allergies": {
    "known": ["penicillin"]
  },
  "lab_results": [
    {
      "test_name": "White Blood Cell Count",
      "result_value": "12.5",
      "unit": "K/uL",
      "reference_range": "4.5-11.0",
      "flag": "High"
    }
  ]
}

Response:
{
  "patient_id": 1,
  "possible_diagnoses": [
    {
      "name": "Influenza",
      "icd10_code": "J11.1",
      "matching_symptoms": 3
    },
    {
      "name": "Common Cold",
      "icd10_code": "J00",
      "matching_symptoms": 2
    }
  ],
  "confidence_scores": [0.85, 0.72],
  "recommendations": [
    "Rest and stay hydrated",
    "Consider antiviral medication if within 48 hours"
  ],
  "warning_flags": [],
  "timestamp": "2024-01-15T10:30:00Z"
}
```

#### Save Diagnosis
```http
POST /api/diagnosis/save
Authorization: Bearer {token}
Content-Type: application/json

{
  "patient_id": 1,
  "medical_record_id": 5,
  "diagnosis_code": "J11.1",
  "diagnosis_name": "Influenza",
  "confidence_score": 0.85,
  "is_ai_generated": true,
  "treatment_plan": "Prescribe oseltamivir 75mg twice daily for 5 days"
}
```

#### Confirm Diagnosis
```http
PUT /api/diagnosis/{diagnosis_id}/confirm
Authorization: Bearer {token}
```

---

## Frontend Guide

### Available Pages

1. **Dashboard** (`/`) - Overview and statistics
2. **Patients** (`/patients`) - Patient list and management
3. **Patient Detail** (`/patients/:id`) - Individual patient records
4. **AI Diagnosis** (`/diagnosis`) - Symptom analysis interface
5. **Login** (`/login`) - Authentication
6. **Register** (`/register`) - User registration

### Component Structure

```jsx
// Example: Using the AI Diagnosis API
import axios from 'axios'

const analyzeSymptoms = async (symptoms, patientId) => {
  const token = localStorage.getItem('token')
  const response = await axios.post(
    'http://localhost:8000/api/diagnosis/analyze',
    { patient_id: patientId, symptoms },
    { headers: { Authorization: `Bearer ${token}` } }
  )
  return response.data
}
```

### State Management

The app uses:
- **React Context** for auth state
- **TanStack Query** for server state
- **Local State** for form inputs

---

## ML Model Integration

### Current Implementation

The system includes a rule-based expert system as a placeholder. For production:

1. **Train ML Models** in `/ml_models/training/`
2. **Save models** in `/ml_models/inference/`
3. **Update** `backend/services/ai_diagnosis.py` to load trained models

### Example Model Integration

```python
import joblib
from sklearn.ensemble import RandomForestClassifier

class AIDiagnosisService:
    def load_models(self):
        self.model = joblib.load('ml_models/inference/diagnosis_model.pkl')
        self.encoder = joblib.load('ml_models/inference/symptom_encoder.pkl')
    
    def predict(self, symptoms):
        encoded = self.encoder.transform([symptoms])
        prediction = self.model.predict_proba(encoded)[0]
        return prediction
```

---

## Testing

### Run Tests

```bash
# Backend tests
pytest tests/ -v --cov=backend

# Frontend tests
npm run test
npm run test:coverage
```

### Example Test

```python
# tests/unit/test_ai_diagnosis.py
def test_analyze_symptoms():
    from backend.services.ai_diagnosis import ai_diagnosis_service
    
    result = ai_diagnosis_service.analyze_symptoms(
        symptoms=["fever", "cough"]
    )
    
    assert "possible_diagnoses" in result
    assert len(result["possible_diagnoses"]) > 0
```

---

## Deployment

### Docker Deployment

```dockerfile
# Dockerfile.backend
FROM python:3.9-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY . .
CMD ["uvicorn", "backend.main:app", "--host", "0.0.0.0", "--port", "8000"]
```

### Production Checklist

- [ ] Set strong SECRET_KEY
- [ ] Configure production database (PostgreSQL)
- [ ] Enable HTTPS
- [ ] Set up proper CORS origins
- [ ] Configure logging
- [ ] Set up monitoring
- [ ] Enable rate limiting
- [ ] Configure backup strategy

---

## Security Considerations

### Implemented Security Measures

1. **Password Hashing**: bcrypt algorithm
2. **JWT Authentication**: Secure token-based auth
3. **Role-Based Access Control**: physician, admin, researcher roles
4. **Input Validation**: Pydantic schemas
5. **CORS Protection**: Configured origins
6. **SQL Injection Prevention**: SQLAlchemy ORM

### HIPAA Compliance Notes

⚠️ **Important**: This system handles protected health information (PHI). For production use:

- Implement audit logging
- Enable data encryption at rest
- Use secure transmission (TLS 1.3)
- Implement automatic session timeout
- Regular security audits
- Business Associate Agreement (BAA) with cloud providers

---

## Contributing

1. Fork the repository
2. Create feature branch (`git checkout -b feature/amazing-feature`)
3. Commit changes (`git commit -m 'Add amazing feature'`)
4. Push to branch (`git push origin feature/amazing-feature`)
5. Open Pull Request

---

## License

This project is licensed under the MIT License.

---

## Support

For issues and questions:
- GitHub Issues: [Create an issue]
- Email: support@mediai.com
- Documentation: `/docs`

---

**Version**: 1.0.0  
**Last Updated**: January 2024
