import React, { useState, useEffect } from 'react'
import { Link, useParams, useNavigate } from 'react-router-dom'
import axios from 'axios'
import { topicsContent } from '../data/topicsContent'

const TopicQuiz = ({ user }) => {
  const { topicSlug } = useParams()
  const navigate = useNavigate()
  const [questions, setQuestions] = useState([])
  const [currentQuestion, setCurrentQuestion] = useState(0)
  const [answers, setAnswers] = useState({})
  const [showResults, setShowResults] = useState(false)
  const [results, setResults] = useState(null)
  const [loading, setLoading] = useState(true)
  const [submitting, setSubmitting] = useState(false)
  const [previouslyAnswered, setPreviouslyAnswered] = useState([])
  const [topicInfo, setTopicInfo] = useState(null)

  useEffect(() => {
    // Get topic info from slug
    const topic = Object.entries(topicsContent).find(([slug]) => slug === topicSlug)
    if (topic) {
      setTopicInfo({ slug: topic[0], ...topic[1] })
    }
    fetchQuestions()
  }, [topicSlug])

  const fetchQuestions = async () => {
    try {
      // Convert slug back to topic name
      const topicName = topicSlug.replace(/-/g, ' ').replace(/\b\w/g, l => l.toUpperCase())
        .replace('And', '&')
      
      const url = user?.id 
        ? `/api/quiz/topic/${encodeURIComponent(topicName)}?user_id=${user.id}`
        : `/api/quiz/topic/${encodeURIComponent(topicName)}`
      
      const response = await axios.get(url)
      setQuestions(response.data.questions)
      setPreviouslyAnswered(response.data.previously_answered || [])
    } catch (error) {
      console.error('Error fetching questions:', error)
    } finally {
      setLoading(false)
    }
  }

  const handleAnswerSelect = (questionId, answer) => {
    setAnswers({
      ...answers,
      [questionId]: answer
    })
  }

  const nextQuestion = () => {
    if (currentQuestion < questions.length - 1) {
      setCurrentQuestion(currentQuestion + 1)
    }
  }

  const prevQuestion = () => {
    if (currentQuestion > 0) {
      setCurrentQuestion(currentQuestion - 1)
    }
  }

  const submitQuiz = async () => {
    setSubmitting(true)
    try {
      const response = await axios.post('/api/quiz/submit', {
        user_id: user.id,
        answers: answers
      })
      setResults(response.data)
      setShowResults(true)
    } catch (error) {
      console.error('Error submitting quiz:', error)
      alert('Error submitting quiz. Please try again.')
    } finally {
      setSubmitting(false)
    }
  }

  const restartQuiz = () => {
    setCurrentQuestion(0)
    setAnswers({})
    setShowResults(false)
    setResults(null)
    fetchQuestions()
  }

  if (loading) {
    return <div className="loading">Loading quiz...</div>
  }

  if (questions.length === 0) {
    return (
      <div className="card">
        <h2 style={{ textAlign: 'center', color: '#667eea' }}>
          No questions available for this topic
        </h2>
        <div style={{ textAlign: 'center', marginTop: '20px' }}>
          <Link to="/dashboard" className="btn">
            Back to Dashboard
          </Link>
        </div>
      </div>
    )
  }

  if (showResults) {
    return (
      <div className="card">
        <h2 style={{ textAlign: 'center', marginBottom: '30px', color: '#667eea' }}>
          {topicInfo?.title} Quiz Results 🎉
        </h2>
        
        <div className="stats-grid" style={{ marginBottom: '30px' }}>
          <div className="stat-card">
            <div className="stat-number">{results.score}</div>
            <div className="stat-label">Correct Answers</div>
          </div>
          <div className="stat-card">
            <div className="stat-number">{results.total_questions}</div>
            <div className="stat-label">Total Questions</div>
          </div>
          <div className="stat-card">
            <div className="stat-number">{results.percentage}%</div>
            <div className="stat-label">Score Percentage</div>
          </div>
        </div>

        <div className="progress-bar" style={{ marginBottom: '30px' }}>
          <div 
            className="progress-fill" 
            style={{ width: `${results.percentage}%` }}
          ></div>
        </div>

        <h3 style={{ marginBottom: '20px', color: '#667eea' }}>Detailed Results:</h3>
        <div style={{ maxHeight: '400px', overflowY: 'auto', marginBottom: '30px' }}>
          {Object.entries(results.results).map(([questionId, result]) => (
            <div key={questionId} className="quiz-question">
              <h4 style={{ marginBottom: '10px' }}>{result.question}</h4>
              <p style={{ fontSize: '0.9rem', color: '#666', marginBottom: '10px' }}>
                Topic: {result.topic}
              </p>
              <div className="quiz-options">
                <div className={`quiz-option ${result.selected === 'a' ? (result.is_correct ? 'correct' : 'incorrect') : (result.correct === 'a' ? 'correct' : '')}`}>
                  A) {questions.find(q => q.id == questionId)?.option_a}
                  {result.selected === 'a' && ' ← Your Answer'}
                  {result.correct === 'a' && result.selected !== 'a' && ' ← Correct Answer'}
                </div>
                <div className={`quiz-option ${result.selected === 'b' ? (result.is_correct ? 'correct' : 'incorrect') : (result.correct === 'b' ? 'correct' : '')}`}>
                  B) {questions.find(q => q.id == questionId)?.option_b}
                  {result.selected === 'b' && ' ← Your Answer'}
                  {result.correct === 'b' && result.selected !== 'b' && ' ← Correct Answer'}
                </div>
                <div className={`quiz-option ${result.selected === 'c' ? (result.is_correct ? 'correct' : 'incorrect') : (result.correct === 'c' ? 'correct' : '')}`}>
                  C) {questions.find(q => q.id == questionId)?.option_c}
                  {result.selected === 'c' && ' ← Your Answer'}
                  {result.correct === 'c' && result.selected !== 'c' && ' ← Correct Answer'}
                </div>
                <div className={`quiz-option ${result.selected === 'd' ? (result.is_correct ? 'correct' : 'incorrect') : (result.correct === 'd' ? 'correct' : '')}`}>
                  D) {questions.find(q => q.id == questionId)?.option_d}
                  {result.selected === 'd' && ' ← Your Answer'}
                  {result.correct === 'd' && result.selected !== 'd' && ' ← Correct Answer'}
                </div>
              </div>
            </div>
          ))}
        </div>

        <div style={{ textAlign: 'center', display: 'flex', gap: '15px', justifyContent: 'center' }}>
          <button onClick={restartQuiz} className="btn">
            Retake Quiz
          </button>
          <Link to="/dashboard" className="btn btn-secondary">
            Back to Dashboard
          </Link>
          <Link to={`/topic/${topicSlug}`} className="btn btn-secondary">
            Read Topic
          </Link>
        </div>
      </div>
    )
  }

  const question = questions[currentQuestion]
  const progress = ((currentQuestion + 1) / questions.length) * 100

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
      <div style={{ marginBottom: '30px' }}>
        <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: '15px' }}>
          <h2 style={{ color: '#667eea', display: 'flex', alignItems: 'center', gap: '10px' }}>
            {topicInfo?.icon} {topicInfo?.title} Quiz
          </h2>
          <span style={{ color: '#666' }}>
            Question {currentQuestion + 1} of {questions.length}
          </span>
        </div>
        
        <div className="progress-bar">
          <div 
            className="progress-fill" 
            style={{ width: `${progress}%` }}
          ></div>
        </div>
      </div>

      {question && (
        <div className="quiz-question">
          <div style={{ display: 'flex', alignItems: 'center', marginBottom: '15px' }}>
            <h3 style={{ marginBottom: '0', marginRight: '10px' }}>{question.question_text}</h3>
            {previouslyAnswered.includes(question.id) && (
              <span style={{ 
                background: '#e3f2fd', 
                color: '#1976d2', 
                padding: '4px 8px', 
                borderRadius: '12px', 
                fontSize: '0.8rem',
                fontWeight: 'bold'
              }}>
                Previously Answered
              </span>
            )}
          </div>
          <p style={{ fontSize: '0.9rem', color: '#666', marginBottom: '20px' }}>
            Topic: {question.topic}
          </p>
          
          <div className="quiz-options">
            <div 
              className={`quiz-option ${answers[question.id] === 'a' ? 'selected' : ''}`}
              onClick={() => handleAnswerSelect(question.id, 'a')}
            >
              A) {question.option_a}
            </div>
            <div 
              className={`quiz-option ${answers[question.id] === 'b' ? 'selected' : ''}`}
              onClick={() => handleAnswerSelect(question.id, 'b')}
            >
              B) {question.option_b}
            </div>
            <div 
              className={`quiz-option ${answers[question.id] === 'c' ? 'selected' : ''}`}
              onClick={() => handleAnswerSelect(question.id, 'c')}
            >
              C) {question.option_c}
            </div>
            <div 
              className={`quiz-option ${answers[question.id] === 'd' ? 'selected' : ''}`}
              onClick={() => handleAnswerSelect(question.id, 'd')}
            >
              D) {question.option_d}
            </div>
          </div>
        </div>
      )}

      <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginTop: '30px' }}>
        <button 
          onClick={prevQuestion} 
          className="btn btn-secondary"
          disabled={currentQuestion === 0}
        >
          Previous
        </button>

        {currentQuestion === questions.length - 1 ? (
          <button 
            onClick={submitQuiz} 
            className="btn btn-success"
            disabled={submitting || Object.keys(answers).length !== questions.length}
          >
            {submitting ? 'Submitting...' : 'Submit Quiz'}
          </button>
        ) : (
          <button 
            onClick={nextQuestion} 
            className="btn"
            disabled={currentQuestion === questions.length - 1}
          >
            Next
          </button>
        )}
      </div>

      <div style={{ textAlign: 'center', marginTop: '20px', fontSize: '0.9rem', color: '#666' }}>
        Answered: {Object.keys(answers).length} / {questions.length} questions
      </div>
      </div>
    </div>
  )
}

export default TopicQuiz