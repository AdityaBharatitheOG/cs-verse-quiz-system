import React, { useEffect, useState } from 'react';
import axios from 'axios';
import { useAuth } from '../context/AuthContext';
import { useNavigate } from 'react-router-dom';

const Dashboard = () => {
    const { user } = useAuth();
    const [topics, setTopics] = useState([]);
    const [recents, setRecents] = useState([]);
    const [loading, setLoading] = useState(true);
    const navigate = useNavigate();

    useEffect(() => {
        const fetchData = async () => {
            try {
                // Parallel fetching
                const [topicsRes, recentsRes] = await Promise.all([
                    axios.get('/api/main/topics'),
                    axios.get(`/api/main/recent/${user.id}`)
                ]);
                setTopics(topicsRes.data.topics);
                setRecents(recentsRes.data.recent);
            } catch (error) {
                console.error("Error fetching data", error);
            } finally {
                setLoading(false);
            }
        };

        if (user) fetchData();
    }, [user]);

    const handleTopicClick = async (topic) => {
        // Update recently accessed
        try {
            await axios.post('/api/main/recent', {
                user_id: user.id,
                topic_name: topic.name
            });
            // Update local state potentially or re-fetch when returning
        } catch (error) {
            console.error(error);
        }

        // Navigate to the topic page using the slug
        navigate(`/topic/${topic.slug}`);

        // Refresh recents locally to show "Dynamism"
        const newRecents = recents.filter(r => r.topic_name !== topic.name);
        setRecents([{ topic_name: topic.name, accessed_at: new Date().toISOString() }, ...newRecents].slice(0, 5));
    };

    if (loading) return <div className="container" style={{ marginTop: '50px', textAlign: 'center' }}>Loading...</div>;

    return (
        <div className="container">
            {recents.length > 0 && (
                <div style={{ margin: '30px 0' }}>
                    <h2 style={{ marginBottom: '15px', borderBottom: '2px solid var(--secondary)', display: 'inline-block' }}>
                        Recently Accessed 🕒
                    </h2>
                    <div style={styles.recentGrid}>
                        {recents.map((recent, idx) => (
                            <div key={idx} style={styles.recentCard} className="card">
                                <h3>{recent.topic_name}</h3>
                                <p style={{ fontSize: '0.8rem', color: 'gray' }}>Last verified: just now</p>
                            </div>
                        ))}
                    </div>
                </div>
            )}

            <div style={{ margin: '40px 0' }}>
                <h1 style={{ textAlign: 'center', marginBottom: '40px', color: 'var(--primary)' }}>Explore Topics 🌟</h1>
                <div style={styles.grid}>
                    {topics.map(topic => (
                        <div
                            key={topic.id}
                            className="card topic-card"
                            style={styles.topicCard}
                            onClick={() => handleTopicClick(topic)}
                        >
                            <div style={styles.iconPlaceholder}>📚</div>
                            <h3 style={{ margin: '10px 0' }}>{topic.name}</h3>
                            <button className="btn" style={styles.startBtn}>Start Learning</button>
                        </div>
                    ))}
                </div>
            </div>
        </div>
    );
};

const styles = {
    grid: {
        display: 'grid',
        gridTemplateColumns: 'repeat(auto-fill, minmax(250px, 1fr))',
        gap: '20px'
    },
    recentGrid: {
        display: 'flex',
        gap: '15px',
        overflowX: 'auto',
        paddingBottom: '10px'
    },
    topicCard: {
        cursor: 'pointer',
        textAlign: 'center',
        transition: 'transform 0.2s, box-shadow 0.2s',
        border: '1px solid #f0f0f0'
    },
    recentCard: {
        minWidth: '200px',
        background: '#fff0f5', // light pinkish for contrast
        borderLeft: '4px solid var(--secondary)'
    },
    iconPlaceholder: {
        fontSize: '3rem',
        marginBottom: '10px'
    },
    startBtn: {
        background: 'transparent',
        border: '2px solid var(--primary)',
        color: 'var(--primary)',
        marginTop: '10px',
        width: '100%'
    }
};

// Add hover effect via global css or inline style wrapper
// In a real project use CSS modules or Styled Components.
// For now, assume global css handles .topic-card:hover { transform: translateY(-5px); }

export default Dashboard;
