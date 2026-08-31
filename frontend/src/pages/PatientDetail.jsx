const PatientDetail = () => {
  // Placeholder for patient detail page
  return (
    <div>
      <div className="mb-8">
        <h1 className="text-3xl font-bold text-gray-900">Patient Details</h1>
        <p className="text-gray-600 mt-2">View and manage patient information</p>
      </div>
      
      <div className="grid grid-cols-1 lg:grid-cols-3 gap-6">
        {/* Patient Info */}
        <div className="lg:col-span-1 bg-white rounded-xl shadow-sm p-6">
          <div className="text-center mb-6">
            <div className="w-24 h-24 bg-primary-100 rounded-full flex items-center justify-center mx-auto mb-4 text-3xl text-primary-600 font-bold">
              JD
            </div>
            <h2 className="text-xl font-semibold text-gray-900">John Doe</h2>
            <p className="text-gray-600">ID: #12345</p>
          </div>
          
          <div className="space-y-4">
            <div>
              <label className="text-sm text-gray-600">Date of Birth</label>
              <p className="font-medium">Jan 15, 1978</p>
            </div>
            <div>
              <label className="text-sm text-gray-600">Gender</label>
              <p className="font-medium">Male</p>
            </div>
            <div>
              <label className="text-sm text-gray-600">Blood Type</label>
              <p className="font-medium">A+</p>
            </div>
            <div>
              <label className="text-sm text-gray-600">Contact</label>
              <p className="font-medium">+1 (555) 123-4567</p>
            </div>
            <div>
              <label className="text-sm text-gray-600">Email</label>
              <p className="font-medium">john.doe@email.com</p>
            </div>
          </div>
        </div>
        
        {/* Medical Records */}
        <div className="lg:col-span-2 bg-white rounded-xl shadow-sm p-6">
          <h3 className="text-lg font-semibold text-gray-900 mb-4">Medical Records</h3>
          
          <div className="space-y-4">
            {[1, 2, 3].map((i) => (
              <div key={i} className="border rounded-lg p-4 hover:bg-gray-50 transition-colors">
                <div className="flex items-center justify-between mb-2">
                  <span className="font-medium text-gray-900">Visit #{i}</span>
                  <span className="text-sm text-gray-600">{i} weeks ago</span>
                </div>
                <p className="text-sm text-gray-700 mb-2">
                  Chief complaint: Fever and cough for 3 days
                </p>
                <div className="flex gap-2">
                  <span className="px-2 py-1 bg-blue-100 text-blue-700 text-xs rounded">Influenza</span>
                  <span className="px-2 py-1 bg-green-100 text-green-700 text-xs rounded">Confirmed</span>
                </div>
              </div>
            ))}
          </div>
        </div>
      </div>
    </div>
  )
}

export default PatientDetail
