import { useState } from 'react'
import axios from 'axios'

const API_URL = import.meta.env.VITE_API_URL || 'http://localhost:8000'

const Diagnosis = () => {
  const [formData, setFormData] = useState({
    patient_id: '',
    symptoms: '',
    medical_history: '',
    medications: '',
    allergies: ''
  })
  const [result, setResult] = useState(null)
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState('')
  
  const handleSubmit = async (e) => {
    e.preventDefault()
    setError('')
    setLoading(true)
    
    try {
      const token = localStorage.getItem('token')
      const response = await axios.post(
        `${API_URL}/api/diagnosis/analyze`,
        {
          patient_id: parseInt(formData.patient_id),
          symptoms: formData.symptoms.split(',').map(s => s.trim()).filter(Boolean),
          medical_history: formData.medical_history ? JSON.parse(formData.medical_history) : null,
          medications: formData.medications ? JSON.parse(formData.medications) : null,
          allergies: formData.allergies ? JSON.parse(formData.allergies) : null
        },
        {
          headers: {
            'Authorization': `Bearer ${token}`,
            'Content-Type': 'application/json'
          }
        }
      )
      setResult(response.data)
    } catch (err) {
      setError(err.response?.data?.detail || 'Analysis failed. Please try again.')
    } finally {
      setLoading(false)
    }
  }
  
  return (
    <div>
      <div className="mb-8">
        <h1 className="text-3xl font-bold text-gray-900">AI Diagnosis</h1>
        <p className="text-gray-600 mt-2">Enter patient symptoms for AI-powered analysis</p>
      </div>
      
      <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
        {/* Input Form */}
        <div className="bg-white rounded-xl shadow-sm p-6">
          <h2 className="text-lg font-semibold text-gray-900 mb-4">Patient Information</h2>
          
          <form onSubmit={handleSubmit} className="space-y-4">
            <div>
              <label className="block text-sm font-medium text-gray-700 mb-2">
                Patient ID *
              </label>
              <input
                type="number"
                required
                value={formData.patient_id}
                onChange={(e) => setFormData({ ...formData, patient_id: e.target.value })}
                className="w-full px-4 py-3 border border-gray-300 rounded-lg focus:ring-2 focus:ring-primary-500 focus:border-transparent transition-all"
                placeholder="Enter patient ID"
              />
            </div>
            
            <div>
              <label className="block text-sm font-medium text-gray-700 mb-2">
                Symptoms * (comma-separated)
              </label>
              <textarea
                required
                rows={3}
                value={formData.symptoms}
                onChange={(e) => setFormData({ ...formData, symptoms: e.target.value })}
                className="w-full px-4 py-3 border border-gray-300 rounded-lg focus:ring-2 focus:ring-primary-500 focus:border-transparent transition-all"
                placeholder="fever, cough, headache, fatigue"
              />
            </div>
            
            <div>
              <label className="block text-sm font-medium text-gray-700 mb-2">
                Medical History (JSON)
              </label>
              <textarea
                rows={3}
                value={formData.medical_history}
                onChange={(e) => setFormData({ ...formData, medical_history: e.target.value })}
                className="w-full px-4 py-3 border border-gray-300 rounded-lg focus:ring-2 focus:ring-primary-500 focus:border-transparent transition-all font-mono text-sm"
                placeholder='{"conditions": ["hypertension"], "surgeries": []}'
              />
            </div>
            
            <div>
              <label className="block text-sm font-medium text-gray-700 mb-2">
                Current Medications (JSON)
              </label>
              <textarea
                rows={2}
                value={formData.medications}
                onChange={(e) => setFormData({ ...formData, medications: e.target.value })}
                className="w-full px-4 py-3 border border-gray-300 rounded-lg focus:ring-2 focus:ring-primary-500 focus:border-transparent transition-all font-mono text-sm"
                placeholder='{"medications": ["lisinopril 10mg"]}'
              />
            </div>
            
            <div>
              <label className="block text-sm font-medium text-gray-700 mb-2">
                Allergies (JSON)
              </label>
              <textarea
                rows={2}
                value={formData.allergies}
                onChange={(e) => setFormData({ ...formData, allergies: e.target.value })}
                className="w-full px-4 py-3 border border-gray-300 rounded-lg focus:ring-2 focus:ring-primary-500 focus:border-transparent transition-all font-mono text-sm"
                placeholder='{"allergies": ["penicillin"]}'
              />
            </div>
            
            {error && (
              <div className="p-3 bg-red-50 border border-red-200 text-red-700 rounded-lg text-sm">
                {error}
              </div>
            )}
            
            <button
              type="submit"
              disabled={loading}
              className="w-full bg-primary-600 text-white py-3 rounded-lg font-medium hover:bg-primary-700 focus:outline-none focus:ring-2 focus:ring-primary-500 focus:ring-offset-2 transition-all disabled:opacity-50 disabled:cursor-not-allowed"
            >
              {loading ? 'Analyzing...' : '🤖 Run AI Analysis'}
            </button>
          </form>
        </div>
        
        {/* Results */}
        <div className="bg-white rounded-xl shadow-sm p-6">
          <h2 className="text-lg font-semibold text-gray-900 mb-4">Analysis Results</h2>
          
          {!result && !loading && (
            <div className="text-center py-12 text-gray-500">
              <span className="text-4xl block mb-4">🔍</span>
              <p>Enter patient information and run analysis to see results</p>
            </div>
          )}
          
          {loading && (
            <div className="text-center py-12">
              <div className="animate-spin w-12 h-12 border-4 border-primary-200 border-t-primary-600 rounded-full mx-auto mb-4"></div>
              <p className="text-gray-600">AI is analyzing symptoms...</p>
            </div>
          )}
          
          {result && (
            <div className="space-y-6">
              {/* Possible Diagnoses */}
              <div>
                <h3 className="font-medium text-gray-900 mb-3">Possible Diagnoses</h3>
                <div className="space-y-3">
                  {result.possible_diagnoses.map((diagnosis, index) => (
                    <div key={index} className="p-4 bg-gray-50 rounded-lg">
                      <div className="flex items-center justify-between mb-2">
                        <span className="font-medium text-gray-900">{diagnosis.name}</span>
                        <span className={`px-2 py-1 rounded text-xs font-medium ${
                          result.confidence_scores[index] > 0.7 
                            ? 'bg-green-100 text-green-700' 
                            : result.confidence_scores[index] > 0.4
                            ? 'bg-yellow-100 text-yellow-700'
                            : 'bg-red-100 text-red-700'
                        }`}>
                          {(result.confidence_scores[index] * 100).toFixed(0)}% confidence
                        </span>
                      </div>
                      <p className="text-sm text-gray-600">ICD-10: {diagnosis.icd10_code}</p>
                      <p className="text-sm text-gray-600">Matching symptoms: {diagnosis.matching_symptoms}</p>
                    </div>
                  ))}
                </div>
              </div>
              
              {/* Recommendations */}
              <div>
                <h3 className="font-medium text-gray-900 mb-3">Recommendations</h3>
                <ul className="space-y-2">
                  {result.recommendations.map((rec, index) => (
                    <li key={index} className="flex items-start gap-2 text-sm text-gray-700">
                      <span className="text-green-500 mt-1">✓</span>
                      {rec}
                    </li>
                  ))}
                </ul>
              </div>
              
              {/* Warning Flags */}
              {result.warning_flags.length > 0 && (
                <div>
                  <h3 className="font-medium text-red-600 mb-3">⚠️ Warning Flags</h3>
                  <ul className="space-y-2">
                    {result.warning_flags.map((flag, index) => (
                      <li key={index} className="flex items-start gap-2 text-sm text-red-700 bg-red-50 p-2 rounded">
                        <span>!</span>
                        {flag}
                      </li>
                    ))}
                  </ul>
                </div>
              )}
            </div>
          )}
        </div>
      </div>
    </div>
  )
}

export default Diagnosis
