import React, { useEffect, useState } from 'react';
import { useParams, useNavigate } from 'react-router-dom';
import { topicsData } from '../data/topicsData';
import { useAuth } from '../context/AuthContext';
import axios from 'axios';

const TopicPage = () => {
    const { slug } = useParams();
    const navigate = useNavigate();
    const { user } = useAuth();
    const [topicData, setTopicData] = useState(null);
    const [isCompleted, setIsCompleted] = useState(false);
    const [loading, setLoading] = useState(true);

    useEffect(() => {
        // Find topic data from our local file based on slug
        const data = topicsData[slug];
        if (data) {
            setTopicData(data);
        } else {
            console.error("Topic not found for slug:", slug);
        }

        // Also fetch progress from backend to see if already completed
        // Note: The backend tracks by topic name, but we have slug here. 
        // We'll optimistically default to false, or fetch all progress and check.
        const checkProgress = async () => {
            if (!user || !data) return;
            try {
                const res = await axios.get(`/api/main/progress/${user.id}`);
                const progressList = res.data.progress;
                // We need to match by name since backend uses name.
                // In a perfect world, backend should use ID or Slug. 
                // We will assume data.title matches the name stored in backend
                const record = progressList.find(p => p.topic_name === data.title);
                if (record && record.is_completed) {
                    setIsCompleted(true);
                }
            } catch (err) {
                console.error("Error checking progress", err);
            }
        };

        checkProgress().finally(() => setLoading(false));

    }, [slug, user]);

    const handleMarkComplete = async () => {
        if (!topicData) return;
        try {
            await axios.post('/api/main/progress', {
                user_id: user.id,
                topic_name: topicData.title,
                is_completed: true
            });
            setIsCompleted(true);
            alert("Topic marked as completed! Good job! 🎉");
            navigate('/dashboard');
        } catch (error) {
            console.error("Error updating progress", error);
            alert("Failed to save progress.");
        }
    };

    if (loading) return <div className="container" style={{ textAlign: 'center', marginTop: '50px' }}>Loading content...</div>;

    if (!topicData) return (
        <div className="container" style={{ textAlign: 'center', marginTop: '50px' }}>
            <h2>Topic Not Found 😕</h2>
            <button className="btn" onClick={() => navigate('/dashboard')}>Back to Dashboard</button>
        </div>
    );

    return (
        <div className="container" style={{ maxWidth: '800px', margin: '40px auto' }}>
            <button
                onClick={() => navigate('/dashboard')}
                style={{ background: 'none', border: 'none', cursor: 'pointer', marginBottom: '20px', fontSize: '1rem', color: 'var(--primary)' }}
            >
                ← Back to Dashboard
            </button>

            <div className="card" style={{ padding: '40px' }}>
                <h1 style={{ color: 'var(--primary)', marginBottom: '20px' }}>{topicData.title}</h1>

                <div
                    dangerouslySetInnerHTML={{ __html: topicData.content }}
                    style={{ lineHeight: '1.6', fontSize: '1.1rem' }}
                />

                <hr style={{ margin: '30px 0', border: '1px solid #eee' }} />

                <div style={{ textAlign: 'center' }}>
                    {isCompleted ? (
                        <button className="btn" disabled style={{ backgroundColor: '#4CAF50', cursor: 'default' }}>
                            Completed ✅
                        </button>
                    ) : (
                        <button className="btn" onClick={handleMarkComplete}>
                            Mark as Completed
                        </button>
                    )}
                </div>
            </div>
        </div>
    );
};

export default TopicPage;
