import { Routes, Route, Navigate } from 'react-router-dom';
import Navbar from './components/Navbar';
import { useAuth } from './context/AuthContext';

// Pages (to be created)
import Login from './pages/Login';
import Dashboard from './pages/Dashboard';
import Game from './pages/Game';
import TopicPage from './pages/TopicPage';

// Placeholder Pages
const Contact = () => <div className="container"><h1>Contact Us</h1><p>Email: support@csverse.edu</p></div>;
const Settings = () => <div className="container"><h1>Settings</h1><p>User preferences go here.</p></div>;
const Admin = () => <div className="container"><h1>Admin Panel</h1><p>Register new users here.</p></div>;

const ProtectedRoute = ({ children }) => {
    const { user, loading } = useAuth();
    if (loading) return <div>Loading...</div>;
    if (!user) return <Navigate to="/" />;
    return children;
};

function App() {
    return (
        <>
            <Navbar />
            <div style={{ paddingBottom: '50px' }}>
                <Routes>
                    <Route path="/" element={<Login />} />
                    <Route path="/contact" element={<Contact />} />
                    <Route path="/settings" element={<ProtectedRoute><Settings /></ProtectedRoute>} />
                    <Route path="/admin" element={<ProtectedRoute><Admin /></ProtectedRoute>} />

                    <Route path="/dashboard" element={
                        <ProtectedRoute>
                            <Dashboard />
                        </ProtectedRoute>
                    } />

                    <Route path="/game" element={
                        <ProtectedRoute>
                            <Game />
                        </ProtectedRoute>
                    } />

                    <Route path="/topic/:slug" element={
                        <ProtectedRoute>
                            <TopicPage />
                        </ProtectedRoute>
                    } />

                </Routes>
            </div>
        </>
    );
}

export default App;
