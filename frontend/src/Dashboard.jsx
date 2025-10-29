// src/Dashboard.jsx
import { useEffect, useState } from 'react';
import { getCurrentUser, logout, fetchUser } from './auth';
import { useNavigate } from 'react-router-dom';

export default function Dashboard() {
  const [user, setUser] = useState(null);
  const [loading, setLoading] = useState(true);
  const navigate = useNavigate();

  useEffect(() => {
    const loadUser = async () => {
      const u = getCurrentUser() || await fetchUser();
      setUser(u);
      setLoading(false);
    };
    loadUser();
  }, []);

  const handleLogout = async () => {
    await logout();
    navigate('/login'); // This will now work
  };

  if (loading) return <div>Loading...</div>;
  if (!user) {
    navigate('/login');
    return null;
  }

  return (
    <div style={{ padding: 30, textAlign: 'center' }}>
      <h1>Welcome, {user.email}!</h1>
      <p>You are logged in.</p>
      <button onClick={handleLogout} style={{ padding: '10px 20px', marginTop: 20 }}>
        Logout
      </button>
    </div>
  );
}