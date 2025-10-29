import React, { useState, useEffect } from 'react';
import axios from 'axios';

function App() {
  const [health, setHealth] = useState(null);
  const [error, setError] = useState(null);

  useEffect(() => {
    axios.get('http://localhost:3001/health')
      .then(response => setHealth(response.data))
      .catch(error => setError(error.message));
  }, []);

  return (
    <div style={{ display: 'flex', flexDirection: 'column', minHeight: '100vh' }}>
      <header style={{ padding: '1rem', backgroundColor: '#f0f0f0' }}>
        <h1>My App</h1>
      </header>
      <main style={{ flex: 1, padding: '1rem' }}>
        {error && <p>Error: {error}</p>}
        {health ? <pre>{JSON.stringify(health, null, 2)}</pre> : <p>Loading...</p>}
      </main>
      <footer style={{ padding: '1rem', backgroundColor: '#f0f0f0', textAlign: 'center' }}>
        <p>&copy; 2024 My App</p>
      </footer>
    </div>
  );
}

export default App;
