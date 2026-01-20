import React, { useState, useEffect } from 'react'
import { useNavigate } from 'react-router-dom'
import axios from 'axios'

const Profile = ({ user, onUserUpdate }) => {
  const navigate = useNavigate()
  const [profileData, setProfileData] = useState(null)
  const [editMode, setEditMode] = useState(false)
  const [formData, setFormData] = useState({
    name: user.name,
    email: user.email
  })
  const [loading, setLoading] = useState(true)
  const [updating, setUpdating] = useState(false)
  const [message, setMessage] = useState('')

  useEffect(() => {
    fetchProfileData()
  }, [user])

  const fetchProfileData = async () => {
    try {
      const response = await axios.get(`/api/profile/${user.id}`)
      setProfileData(response.data)
    } catch (error) {
      console.error('Error fetching profile data:', error)
    } finally {
      setLoading(false)
    }
  }

  const handleChange = (e) => {
    setFormData({
      ...formData,
      [e.target.name]: e.target.value
    })
  }

  const handleSubmit = async (e) => {
    e.preventDefault()
    setUpdating(true)
    setMessage('')

    try {
      const response = await axios.put(`/api/profile/${user.id}`, formData)
      onUserUpdate(response.data.user)
      setEditMode(false)
      setMessage('Profile updated successfully!')
      
      // Update localStorage
      localStorage.setItem('quiz_user', JSON.stringify(response.data.user))
    } catch (error) {
      setMessage(error.response?.data?.error || 'Error updating profile')
    } finally {
      setUpdating(false)
    }
  }

  const cancelEdit = () => {
    setFormData({
      name: user.name,
      email: user.email
    })
    setEditMode(false)
    setMessage('')
  }

  if (loading) {
    return <div className="loading">Loading profile...</div>
  }

  return (
    <div>
      <button
        onClick={() => navigate('/dashboard')}
        style={{ 
          background: 'none', 
          border: 'none', 
          cursor: 'pointer', 
          marginBottom: '20px', 
          fontSize: '1rem', 
          color: '#667eea',
          display: 'flex',
          alignItems: 'center',
          gap: '8px'
        }}
      >
        ← Back to Dashboard
      </button>

      <div className="card">
        <h2 style={{ textAlign: 'center', marginBottom: '30px', color: '#667eea' }}>
          User Profile
        </h2>

        {message && (
          <div className={`alert ${message.includes('Error') ? 'alert-error' : 'alert-success'}`}>
            {message}
          </div>
        )}

        {editMode ? (
          <form onSubmit={handleSubmit}>
            <div className="form-group">
              <label>Full Name</label>
              <input
                type="text"
                name="name"
                value={formData.name}
                onChange={handleChange}
                required
              />
            </div>

            <div className="form-group">
              <label>Email</label>
              <input
                type="email"
                name="email"
                value={formData.email}
                onChange={handleChange}
                required
              />
            </div>

            <div style={{ display: 'flex', gap: '15px', justifyContent: 'center' }}>
              <button 
                type="submit" 
                className="btn"
                disabled={updating}
              >
                {updating ? 'Updating...' : 'Save Changes'}
              </button>
              <button 
                type="button" 
                onClick={cancelEdit}
                className="btn btn-secondary"
              >
                Cancel
              </button>
            </div>
          </form>
        ) : (
          <div>
            <div style={{ marginBottom: '30px' }}>
              <div style={{ marginBottom: '15px' }}>
                <strong>Name:</strong> {user.name}
              </div>
              <div style={{ marginBottom: '15px' }}>
                <strong>Email:</strong> {user.email}
              </div>
              <div style={{ marginBottom: '15px' }}>
                <strong>Member Since:</strong> {new Date(user.created_at).toLocaleDateString()}
              </div>
            </div>

            <div style={{ textAlign: 'center' }}>
              <button 
                onClick={() => setEditMode(true)}
                className="btn"
              >
                Edit Profile
              </button>
            </div>
          </div>
        )}
      </div>

      <div className="card">
        <h3 style={{ marginBottom: '20px', color: '#667eea' }}>Quiz Statistics</h3>
        
        <div className="stats-grid">
          <div className="stat-card">
            <div className="stat-number">{profileData?.stats.total_quizzes || 0}</div>
            <div className="stat-label">Total Quizzes</div>
          </div>
          <div className="stat-card">
            <div className="stat-number">{profileData?.stats.total_score || 0}</div>
            <div className="stat-label">Total Score</div>
          </div>
          <div className="stat-card">
            <div className="stat-number">{profileData?.stats.average_percentage || 0}%</div>
            <div className="stat-label">Average Score</div>
          </div>
        </div>

        {profileData?.stats.total_quizzes > 0 && (
          <div style={{ marginTop: '30px' }}>
            <div className="progress-bar">
              <div 
                className="progress-fill" 
                style={{ width: `${profileData.stats.average_percentage}%` }}
              ></div>
            </div>
            <p style={{ textAlign: 'center', marginTop: '10px', color: '#666' }}>
              Overall Performance: {profileData.stats.average_percentage}%
            </p>
          </div>
        )}
      </div>

      {profileData?.quiz_history && profileData.quiz_history.length > 0 && (
        <div className="card">
          <h3 style={{ marginBottom: '20px', color: '#667eea' }}>Complete Quiz History</h3>
          <div className="quiz-history">
            {profileData.quiz_history.map((attempt, index) => (
              <div key={attempt.id} className="history-item">
                <div>
                  <strong>Quiz #{profileData.quiz_history.length - index}</strong>
                  <div style={{ fontSize: '0.9rem', color: '#666' }}>
                    {new Date(attempt.completed_at).toLocaleString()}
                  </div>
                </div>
                <div style={{ textAlign: 'right' }}>
                  <div style={{ fontSize: '1.2rem', fontWeight: 'bold', color: '#667eea' }}>
                    {attempt.score}/{attempt.total_questions}
                  </div>
                  <div style={{ fontSize: '0.9rem', color: '#666' }}>
                    {attempt.percentage}%
                  </div>
                </div>
              </div>
            ))}
          </div>
        </div>
      )}
    </div>
  )
}

export default Profile