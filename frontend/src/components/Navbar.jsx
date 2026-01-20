import React from 'react';
import { Link, useNavigate } from 'react-router-dom';
import { useAuth } from '../context/AuthContext';

const Navbar = () => {
    const { user, logout } = useAuth();
    const navigate = useNavigate();

    const handleLogout = () => {
        logout();
        navigate('/');
    };

    return (
        <nav style={styles.nav}>
            <div className="container" style={styles.container}>
                <Link to="/dashboard" style={styles.logo}>CS Verse 🚀</Link>
                <div style={styles.links}>
                    {user ? (
                        <>
                            <span style={styles.welcome}>Hi, {user.username}</span>
                            <Link to="/dashboard" style={styles.link}>Dashboard</Link>
                            <Link to="/game" style={styles.link}>Game</Link>
                            {user.is_admin && <Link to="/admin" style={styles.link}>Admin</Link>}
                            <button onClick={handleLogout} style={styles.logoutBtn}>Logout</button>
                        </>
                    ) : (
                        <Link to="/" style={styles.link}>Login</Link>
                    )}
                </div>
            </div>
        </nav>
    );
};

const styles = {
    nav: {
        background: 'linear-gradient(to right, #4F46E5, #8b5cf6)',
        color: 'white',
        padding: '1rem 0',
        boxShadow: '0 2px 4px rgba(0,0,0,0.1)'
    },
    container: {
        display: 'flex',
        justifyContent: 'space-between',
        alignItems: 'center'
    },
    logo: {
        color: 'white',
        textDecoration: 'none',
        fontSize: '1.5rem',
        fontWeight: 'bold'
    },
    links: {
        display: 'flex',
        gap: '20px',
        alignItems: 'center'
    },
    link: {
        color: 'white',
        textDecoration: 'none',
        fontWeight: '500'
    },
    welcome: {
        marginRight: '10px',
        fontWeight: '300',
        opacity: 0.9
    },
    logoutBtn: {
        background: 'rgba(255,255,255,0.2)',
        border: 'none',
        color: 'white',
        padding: '5px 15px',
        borderRadius: '20px',
        cursor: 'pointer'
    }
};

export default Navbar;
