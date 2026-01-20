import React, { useState, useEffect } from 'react'
import { Link } from 'react-router-dom'
import axios from 'axios'
import { topicsContent } from '../data/topicsContent'

const Dashboard = ({ user }) => {
  const [profileData, setProfileData] = useState(null)
  const [recentTopics, setRecentTopics] = useState([])
  const [loading, setLoading] = useState(true)

  useEffect(() => {
    fetchProfileData()
    fetchRecentTopics()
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

  const fetchRecentTopics = async () => {
    try {
      const response = await axios.get(`/api/recent-topics/${user.id}`)
      setRecentTopics(response.data.recent_topics)
    } catch (error) {
      console.error('Error fetching recent topics:', error)
    }
  }

  if (loading) {
    return <div className="loading">Loading dashboard...</div>
  }

  // Get all topics for the cards
  const allTopics = Object.entries(topicsContent).map(([slug, data]) => ({
    slug,
    ...data
  }))

  return (
    <div>
      <div className="card">
        <h1 style={{ textAlign: 'center', marginBottom: '30px', color: '#667eea' }}>
          Welcome to Quiz Dashboard, {user.name}! 🎯
        </h1>
        
        <div className="stats-grid">
          <div className="stat-card">
            <div className="stat-number">{profileData?.stats.total_quizzes || 0}</div>
            <div className="stat-label">Quizzes Completed</div>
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

        <div style={{ textAlign: 'center', marginBottom: '30px' }}>
          <Link to="/quiz" className="btn" style={{ fontSize: '18px', padding: '15px 30px' }}>
            🚀 Start New Quiz (100 Questions)
          </Link>
        </div>
      </div>

      {/* Recently Viewed Topics Section */}
      {recentTopics.length > 0 && (
        <div className="card">
          <h3 style={{ marginBottom: '20px', color: '#667eea', display: 'flex', alignItems: 'center', gap: '10px' }}>
            🕒 Recently Viewed Topics
          </h3>
          <div style={{ 
            display: 'grid', 
            gridTemplateColumns: 'repeat(auto-fill, minmax(200px, 1fr))', 
            gap: '15px' 
          }}>
            {recentTopics.map((topic, index) => {
              const topicData = topicsContent[topic.topic_slug]
              return (
                <Link
                  key={index}
                  to={`/topic/${topic.topic_slug}`}
                  style={{ textDecoration: 'none' }}
                >
                  <div style={{
                    padding: '15px',
                    background: 'linear-gradient(135deg, #f8f9fa 0%, #e9ecef 100%)',
                    borderRadius: '8px',
                    border: '2px solid transparent',
                    transition: 'all 0.3s ease',
                    cursor: 'pointer',
                    textAlign: 'center'
                  }}
                  className="recent-topic-card"
                  >
                    <div style={{ fontSize: '2rem', marginBottom: '8px' }}>
                      {topicData?.icon || '📚'}
                    </div>
                    <h4 style={{ margin: '0 0 5px 0', color: '#667eea', fontSize: '0.9rem' }}>
                      {topic.topic_title}
                    </h4>
                    <p style={{ fontSize: '0.7rem', color: '#666', margin: 0 }}>
                      {new Date(topic.viewed_at).toLocaleDateString()}
                    </p>
                  </div>
                </Link>
              )
            })}
          </div>
        </div>
      )}

      {/* All Topics Section */}
      <div className="card">
        <h3 style={{ marginBottom: '20px', color: '#667eea', display: 'flex', alignItems: 'center', gap: '10px' }}>
          📚 Explore All Topics
        </h3>
        <div style={{ 
          display: 'grid', 
          gridTemplateColumns: 'repeat(auto-fill, minmax(280px, 1fr))', 
          gap: '20px' 
        }}>
          {allTopics.map((topic) => (
            <Link
              key={topic.slug}
              to={`/topic/${topic.slug}`}
              style={{ textDecoration: 'none' }}
            >
              <div style={{
                padding: '25px',
                background: 'white',
                borderRadius: '12px',
                border: '2px solid #f0f0f0',
                transition: 'all 0.3s ease',
                cursor: 'pointer',
                height: '100%',
                display: 'flex',
                flexDirection: 'column'
              }}
              className="topic-card"
              >
                <div style={{ textAlign: 'center', marginBottom: '15px' }}>
                  <div style={{ fontSize: '3rem', marginBottom: '10px' }}>
                    {topic.icon}
                  </div>
                  <h4 style={{ margin: '0 0 10px 0', color: '#667eea' }}>
                    {topic.title}
                  </h4>
                  <p style={{ fontSize: '0.9rem', color: '#666', lineHeight: '1.4', margin: 0 }}>
                    {topic.description}
                  </p>
                </div>
                <div style={{ marginTop: 'auto', textAlign: 'center' }}>
                  <div style={{ display: 'flex', gap: '10px', justifyContent: 'center' }}>
                    <Link
                      to={`/topic/${topic.slug}`}
                      style={{
                        display: 'inline-block',
                        padding: '8px 16px',
                        background: 'linear-gradient(135deg, #667eea 0%, #764ba2 100%)',
                        color: 'white',
                        borderRadius: '20px',
                        fontSize: '0.8rem',
                        fontWeight: '600',
                        textDecoration: 'none'
                      }}
                    >
                      Read More →
                    </Link>
                    <Link
                      to={`/quiz/topic/${topic.slug}`}
                      style={{
                        display: 'inline-block',
                        padding: '8px 16px',
                        background: 'linear-gradient(135deg, #28a745 0%, #20c997 100%)',
                        color: 'white',
                        borderRadius: '20px',
                        fontSize: '0.8rem',
                        fontWeight: '600',
                        textDecoration: 'none'
                      }}
                    >
                      📝 Quiz (10 Q)
                    </Link>
                  </div>
                </div>
              </div>
            </Link>
          ))}
        </div>
      </div>

      {profileData?.quiz_history && profileData.quiz_history.length > 0 && (
        <div className="card">
          <h3 style={{ marginBottom: '20px', color: '#667eea' }}>Recent Quiz History</h3>
          <div className="quiz-history">
            {profileData.quiz_history.slice(0, 5).map((attempt, index) => (
              <div key={attempt.id} className="history-item">
                <div>
                  <strong>Quiz #{profileData.quiz_history.length - index}</strong>
                  <div style={{ fontSize: '0.9rem', color: '#666' }}>
                    {new Date(attempt.completed_at).toLocaleDateString()}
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
          {profileData.quiz_history.length > 5 && (
            <div style={{ textAlign: 'center', marginTop: '20px' }}>
              <Link to="/profile" className="btn btn-secondary">
                View All History
              </Link>
            </div>
          )}
        </div>
      )}
    </div>
  )
}

export default Dashboard