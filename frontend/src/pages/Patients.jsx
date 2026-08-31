const Patients = () => {
  // Placeholder for patients list page
  return (
    <div>
      <div className="mb-8">
        <h1 className="text-3xl font-bold text-gray-900">Patients</h1>
        <p className="text-gray-600 mt-2">Manage patient records</p>
      </div>
      
      <div className="bg-white rounded-xl shadow-sm p-6">
        <div className="flex items-center justify-between mb-6">
          <div className="flex gap-4">
            <input
              type="text"
              placeholder="Search patients..."
              className="px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-primary-500 focus:border-transparent"
            />
            <button className="px-4 py-2 bg-primary-600 text-white rounded-lg hover:bg-primary-700 transition-colors">
              Search
            </button>
          </div>
          <button className="px-4 py-2 bg-green-600 text-white rounded-lg hover:bg-green-700 transition-colors">
            + Add Patient
          </button>
        </div>
        
        <table className="w-full">
          <thead>
            <tr className="border-b">
              <th className="text-left py-3 px-4 font-medium text-gray-600">ID</th>
              <th className="text-left py-3 px-4 font-medium text-gray-600">Name</th>
              <th className="text-left py-3 px-4 font-medium text-gray-600">Age</th>
              <th className="text-left py-3 px-4 font-medium text-gray-600">Gender</th>
              <th className="text-left py-3 px-4 font-medium text-gray-600">Last Visit</th>
              <th className="text-left py-3 px-4 font-medium text-gray-600">Actions</th>
            </tr>
          </thead>
          <tbody>
            {[1, 2, 3, 4, 5].map((i) => (
              <tr key={i} className="border-b hover:bg-gray-50">
                <td className="py-3 px-4 text-gray-900">{i}</td>
                <td className="py-3 px-4">
                  <div className="flex items-center gap-3">
                    <div className="w-8 h-8 bg-primary-100 rounded-full flex items-center justify-center text-primary-600 text-sm font-semibold">
                      {['JD', 'SM', 'RK', 'AL', 'MW'][i-1]}
                    </div>
                    <span className="text-gray-900">{['John Doe', 'Sarah Miller', 'Robert Kim', 'Anna Lee', 'Michael Wong'][i-1]}</span>
                  </div>
                </td>
                <td className="py-3 px-4 text-gray-600">{[45, 32, 58, 29, 67][i-1]}</td>
                <td className="py-3 px-4 text-gray-600">{['Male', 'Female', 'Male', 'Female', 'Male'][i-1]}</td>
                <td className="py-3 px-4 text-gray-600">{i} days ago</td>
                <td className="py-3 px-4">
                  <button className="text-primary-600 hover:text-primary-700 font-medium text-sm">
                    View
                  </button>
                </td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>
    </div>
  )
}

export default Patients
