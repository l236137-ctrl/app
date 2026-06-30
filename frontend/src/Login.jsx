import { useState } from 'react';
import axios from 'axios';
import { GoogleLogin } from '@react-oauth/google';

export default function Login() {
  const [username, setUsername] = useState('');
  const [password, setPassword] = useState('');

  const handleLogin = async (e) => {
    e.preventDefault();
    try {
      const res = await axios.post('http://localhost:8000/api/auth/login/', { username, password });
      localStorage.setItem('access', res.data.access);
      alert('Logged in!');
    } catch (err) {
      alert('Login failed');
    }
  };

  const handleGoogleSuccess = async (credentialResponse) => {
    try {
      const res = await axios.post('http://localhost:8000/api/auth/google/', {
        token: credentialResponse.credential,
      });
      localStorage.setItem('access', res.data.access);
      alert('Logged in with Google!');
    } catch (err) {
      alert('Google login failed');
    }
  };

  return (
    <div>
      <form onSubmit={handleLogin}>
        <h2>Sign In</h2>
        <input placeholder="Username" value={username} onChange={(e) => setUsername(e.target.value)} />
        <input type="password" placeholder="Password" value={password} onChange={(e) => setPassword(e.target.value)} />
        <button type="submit">Sign In</button>
      </form>

      <p>or</p>

      <GoogleLogin onSuccess={handleGoogleSuccess} onError={() => alert('Google Login Failed')} />
    </div>
  );
}