import React, { useState, useEffect } from 'react'
import { Routes, Route, Navigate } from 'react-router-dom'
import Navbar from './components/Navbar'
import Login from './pages/Login'
import Register from './pages/Register'
import Dashboard from './pages/Dashboard'
import Quiz from './pages/Quiz'
import Profile from './pages/Profile'
import TopicDetail from './pages/TopicDetail'
import TopicQuiz from './pages/TopicQuiz'

function App() {
  const [user, setUser] = useState(null)
  const [loading, setLoading] = useState(true)

  useEffect(() => {
    // Check if user is logged in (from localStorage)
    const savedUser = localStorage.getItem('quiz_user')
    if (savedUser) {
      setUser(JSON.parse(savedUser))
    }
    setLoading(false)
  }, [])

  const login = (userData) => {
    setUser(userData)
    localStorage.setItem('quiz_user', JSON.stringify(userData))
  }

  const logout = () => {
    setUser(null)
    localStorage.removeItem('quiz_user')
  }

  if (loading) {
    return <div className="loading">Loading...</div>
  }

  return (
    <>
      <Navbar user={user} onLogout={logout} />
      <div className="container">
        <Routes>
          <Route 
            path="/" 
            element={user ? <Navigate to="/dashboard" /> : <Login onLogin={login} />} 
          />
          <Route 
            path="/register" 
            element={user ? <Navigate to="/dashboard" /> : <Register onLogin={login} />} 
          />
          <Route 
            path="/dashboard" 
            element={user ? <Dashboard user={user} /> : <Navigate to="/" />} 
          />
          <Route 
            path="/quiz" 
            element={user ? <Quiz user={user} /> : <Navigate to="/" />} 
          />
          <Route 
            path="/profile" 
            element={user ? <Profile user={user} onUserUpdate={setUser} /> : <Navigate to="/" />} 
          />
          <Route 
            path="/topic/:slug" 
            element={user ? <TopicDetail user={user} /> : <Navigate to="/" />} 
          />
          <Route 
            path="/quiz/topic/:topicSlug" 
            element={user ? <TopicQuiz user={user} /> : <Navigate to="/" />} 
          />
        </Routes>
      </div>
    </>
  )
}

export default App