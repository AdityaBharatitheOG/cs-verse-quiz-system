import React, { useEffect } from 'react'
import { useParams, useNavigate } from 'react-router-dom'
import { topicsContent } from '../data/topicsContent'
import axios from 'axios'

const TopicDetail = ({ user }) => {
  const { slug } = useParams()
  const navigate = useNavigate()
  const topic = topicsContent[slug]

  useEffect(() => {
    // Track that user viewed this topic
    if (user && topic) {
      trackTopicView()
    }
  }, [user, topic])

  const trackTopicView = async () => {
    try {
      await axios.post('/api/topic-view', {
        user_id: user.id,
        topic_slug: slug,
        topic_title: topic.title
      })
    } catch (error) {
      console.error('Error tracking topic view:', error)
    }
  }

  if (!topic) {
    return (
      <div className="card" style={{ textAlign: 'center' }}>
        <h2>Topic Not Found 😕</h2>
        <p>The requested topic could not be found.</p>
        <button onClick={() => navigate('/dashboard')} className="btn">
          Back to Dashboard
        </button>
      </div>
    )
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
        <div style={{ textAlign: 'center', marginBottom: '30px' }}>
          <div style={{ fontSize: '4rem', marginBottom: '15px' }}>
            {topic.icon}
          </div>
          <h1 style={{ color: '#667eea', marginBottom: '10px' }}>
            {topic.title}
          </h1>
          <p style={{ fontSize: '1.1rem', color: '#666', fontStyle: 'italic' }}>
            {topic.description}
          </p>
        </div>

        <div 
          dangerouslySetInnerHTML={{ __html: topic.content }}
          style={{ 
            lineHeight: '1.8', 
            fontSize: '1.1rem',
            maxWidth: '800px',
            margin: '0 auto'
          }}
        />

        <hr style={{ margin: '40px 0', border: '1px solid #eee' }} />

        <div style={{ textAlign: 'center' }}>
          <h3 style={{ color: '#667eea', marginBottom: '20px' }}>
            Ready to Test Your Knowledge?
          </h3>
          <p style={{ marginBottom: '25px', color: '#666' }}>
            Take our comprehensive quiz covering this topic and 9 others!
          </p>
          <button 
            onClick={() => navigate('/quiz')}
            className="btn"
            style={{ fontSize: '18px', padding: '15px 30px' }}
          >
            🚀 Take Quiz Now
          </button>
        </div>
      </div>
    </div>
  )
}

export default TopicDetail