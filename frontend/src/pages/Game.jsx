import React, { useState, useEffect } from 'react';
import axios from 'axios';
import { useAuth } from '../context/AuthContext';

const QUESTIONS = [
    { q: "What does CPU stand for?", options: ["Central Process Unit", "Central Processing Unit", "Computer Personal Unit"], a: "Central Processing Unit" },
    { q: "Which of these is an Input device?", options: ["Monitor", "Printer", "Keyboard"], a: "Keyboard" },
    { q: "What is the binary for decimal 5?", options: ["101", "110", "111"], a: "101" },
    { q: "Which language is used for web structure?", options: ["CSS", "HTML", "Python"], a: "HTML" },
    { q: "RAM is volatile memory. True or False?", options: ["True", "False"], a: "True" }
];

const Game = () => {
    const { user } = useAuth();
    const [gameState, setGameState] = useState('start'); // start, playing, end
    const [currentQ, setCurrentQ] = useState(0);
    const [score, setScore] = useState(0);
    const [leaderboard, setLeaderboard] = useState([]);

    useEffect(() => {
        fetchLeaderboard();
    }, []);

    const fetchLeaderboard = async () => {
        try {
            const res = await axios.get('/node-api/leaderboard');
            setLeaderboard(res.data);
        } catch (error) {
            console.error("Error fetching leaderboard", error);
        }
    };

    const handleAnswer = (option) => {
        if (option === QUESTIONS[currentQ].a) {
            setScore(score + 10);
        }

        if (currentQ < QUESTIONS.length - 1) {
            setCurrentQ(currentQ + 1);
        } else {
            finishGame();
        }
    };

    const finishGame = async () => {
        setGameState('end');
        // Submit score to Node.js backend
        try {
            // Calculate final score logic if needed, here we just use state
            // Note: State might not be updated immediately in this render cycle if we used calculated score in handleAnswer
            // But for simplicity, we'll assume score is accurate enough or pass it.
            // Actually, better to pass the final score to avoid race condition.
            const finalScore = (QUESTIONS[currentQ].a === QUESTIONS[currentQ].options.find(o => o === QUESTIONS[currentQ].a)) ? score + 10 : score;
            // Wait, the handleAnswer logic above already updates it but finishGame runs after?
            // Let's simplify: Update state then check end condition. The logic above has a slight bug if called immediately.
            // Corrected logic:
            // The score state update is async.
        } catch (e) { }
    };

    // Correcting the flow
    const onOptionClick = (option) => {
        let newScore = score;
        if (option === QUESTIONS[currentQ].a) {
            newScore = score + 10;
            setScore(newScore);
        }

        if (currentQ < QUESTIONS.length - 1) {
            setCurrentQ(currentQ + 1);
        } else {
            setGameState('end');
            submitScore(newScore);
        }
    };

    const submitScore = async (finalScore) => {
        try {
            await axios.post('/node-api/leaderboard', {
                name: user ? user.username : 'Anonymous',
                score: finalScore
            });
            fetchLeaderboard();
        } catch (error) {
            console.error("Error submitting score", error);
        }
    };

    return (
        <div className="container" style={{ textAlign: 'center', maxWidth: '600px' }}>
            <h1 style={{ color: 'var(--accent)', marginBottom: '30px' }}>CS Verse Quiz 🕹️</h1>

            {gameState === 'start' && (
                <div className="card">
                    <p>Test your computer science knowledge!</p>
                    <p>5 Questions. 10 Points each.</p>
                    <button className="btn btn-primary" onClick={() => setGameState('playing')}>Start Game</button>
                </div>
            )}

            {gameState === 'playing' && (
                <div className="card">
                    <h3>Question {currentQ + 1} of {QUESTIONS.length}</h3>
                    <p style={{ fontSize: '1.2rem', margin: '20px 0' }}>{QUESTIONS[currentQ].q}</p>
                    <div style={{ display: 'flex', flexDirection: 'column', gap: '10px' }}>
                        {QUESTIONS[currentQ].options.map(opt => (
                            <button
                                key={opt}
                                className="btn"
                                style={{ border: '1px solid var(--primary)' }}
                                onClick={() => onOptionClick(opt)}
                            >
                                {opt}
                            </button>
                        ))}
                    </div>
                </div>
            )}

            {gameState === 'end' && (
                <div className="card" style={{ background: '#ecfdf5', borderColor: '#10b981' }}>
                    <h2 style={{ color: 'var(--success)' }}>Game Over!</h2>
                    <p style={{ fontSize: '1.5rem', fontWeight: 'bold' }}>Your Score: {score}</p>
                    <button className="btn btn-primary" onClick={() => {
                        setScore(0);
                        setCurrentQ(0);
                        setGameState('playing');
                    }}>Play Again</button>
                </div>
            )}

            <div style={{ marginTop: '50px' }}>
                <h3>🏆 Leaderboard 🏆</h3>
                <div className="card">
                    <table style={{ width: '100%', textAlign: 'left' }}>
                        <thead>
                            <tr>
                                <th>Rank</th>
                                <th>Player</th>
                                <th>Score</th>
                            </tr>
                        </thead>
                        <tbody>
                            {leaderboard.map((entry, idx) => (
                                <tr key={idx} style={{ borderBottom: '1px solid #eee' }}>
                                    <td>#{idx + 1}</td>
                                    <td>{entry.name}</td>
                                    <td>{entry.score}</td>
                                </tr>
                            ))}
                        </tbody>
                    </table>
                </div>
            </div>
        </div>
    );
};

export default Game;
