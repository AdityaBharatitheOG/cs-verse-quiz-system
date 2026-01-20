import { createContext, useContext, useState, useEffect } from 'react';
import axios from 'axios';

const AuthContext = createContext();

export const useAuth = () => useContext(AuthContext);

export const AuthProvider = ({ children }) => {
    const [user, setUser] = useState(null);
    const [loading, setLoading] = useState(true);

    useEffect(() => {
        // Check local storage for persisted user (simple implementation)
        const storedUser = localStorage.getItem('cs_verse_user');
        if (storedUser) {
            setUser(JSON.parse(storedUser));
        }
        setLoading(false);
    }, []);

    const login = async (username, password) => {
        try {
            const res = await axios.post('/api/auth/login', { username, password });
            setUser(res.data.user);
            localStorage.setItem('cs_verse_user', JSON.stringify(res.data.user));
            return { success: true };
        } catch (error) {
            return { success: false, message: error.response?.data?.error || "Login failed" };
        }
    };

    const register = async (username, password, isAdmin) => {
        try {
            await axios.post('/api/auth/register', { username, password, is_admin: isAdmin });
            return { success: true };
        } catch (error) {
            return { success: false, message: error.response?.data?.error || "Registration failed" };
        }
    };

    const logout = () => {
        setUser(null);
        localStorage.removeItem('cs_verse_user');
        // Optional: call backend logout
        axios.post('/api/auth/logout').catch(() => { });
    };

    return (
        <AuthContext.Provider value={{ user, login, register, logout, loading }}>
            {children}
        </AuthContext.Provider>
    );
};
