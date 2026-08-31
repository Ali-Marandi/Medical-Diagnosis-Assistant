const Dashboard = () => {
  const stats = [
    { label: 'Total Patients', value: '1,234', change: '+12%', icon: '👥' },
    { label: 'Diagnoses Today', value: '45', change: '+8%', icon: '📋' },
    { label: 'AI Accuracy', value: '94.5%', change: '+2.1%', icon: '🤖' },
    { label: 'Pending Reviews', value: '12', change: '-3%', icon: '⏳' },
  ]
  
  return (
    <div>
      <div className="mb-8">
        <h1 className="text-3xl font-bold text-gray-900">Dashboard</h1>
        <p className="text-gray-600 mt-2">Welcome back! Here's what's happening today.</p>
      </div>
      
      {/* Stats Grid */}
      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6 mb-8">
        {stats.map((stat) => (
          <div key={stat.label} className="bg-white rounded-xl shadow-sm p-6 hover:shadow-md transition-shadow">
            <div className="flex items-center justify-between">
              <div>
                <p className="text-sm text-gray-600">{stat.label}</p>
                <p className="text-2xl font-bold text-gray-900 mt-1">{stat.value}</p>
                <p className={`text-sm mt-2 ${stat.change.startsWith('+') ? 'text-green-600' : 'text-red-600'}`}>
                  {stat.change} from last week
                </p>
              </div>
              <div className="w-12 h-12 bg-primary-100 rounded-full flex items-center justify-center text-2xl">
                {stat.icon}
              </div>
            </div>
          </div>
        ))}
      </div>
      
      {/* Recent Activity & Quick Actions */}
      <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
        {/* Recent Patients */}
        <div className="bg-white rounded-xl shadow-sm p-6">
          <h2 className="text-lg font-semibold text-gray-900 mb-4">Recent Patients</h2>
          <div className="space-y-4">
            {[1, 2, 3].map((i) => (
              <div key={i} className="flex items-center justify-between p-3 bg-gray-50 rounded-lg">
                <div className="flex items-center gap-3">
                  <div className="w-10 h-10 bg-primary-100 rounded-full flex items-center justify-center text-primary-600 font-semibold">
                    {['JD', 'SM', 'RK'][i-1]}
                  </div>
                  <div>
                    <p className="font-medium text-gray-900">
                      {['John Doe', 'Sarah Miller', 'Robert Kim'][i-1]}
                    </p>
                    <p className="text-sm text-gray-600">Last visit: {i} days ago</p>
                  </div>
                </div>
                <button className="text-primary-600 hover:text-primary-700 text-sm font-medium">
                  View →
                </button>
              </div>
            ))}
          </div>
        </div>
        
        {/* Quick Actions */}
        <div className="bg-white rounded-xl shadow-sm p-6">
          <h2 className="text-lg font-semibold text-gray-900 mb-4">Quick Actions</h2>
          <div className="grid grid-cols-2 gap-4">
            <button className="p-4 bg-primary-50 hover:bg-primary-100 rounded-lg transition-colors text-left">
              <span className="text-2xl block mb-2">➕</span>
              <span className="font-medium text-gray-900">Add Patient</span>
            </button>
            <button className="p-4 bg-green-50 hover:bg-green-100 rounded-lg transition-colors text-left">
              <span className="text-2xl block mb-2">🤖</span>
              <span className="font-medium text-gray-900">AI Diagnosis</span>
            </button>
            <button className="p-4 bg-yellow-50 hover:bg-yellow-100 rounded-lg transition-colors text-left">
              <span className="text-2xl block mb-2">📊</span>
              <span className="font-medium text-gray-900">Lab Results</span>
            </button>
            <button className="p-4 bg-purple-50 hover:bg-purple-100 rounded-lg transition-colors text-left">
              <span className="text-2xl block mb-2">📋</span>
              <span className="font-medium text-gray-900">Reports</span>
            </button>
          </div>
        </div>
      </div>
    </div>
  )
}

export default Dashboard
