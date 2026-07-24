import React, { useState } from 'react';

function App() {
  const [url, setUrl] = useState('');
  const [short, setShort] = useState(null);
  const [stats, setStats] = useState(null);
  const [error, setError] = useState('');

  const shorten = async () => {
    setError('');
    setStats(null);
    try {
      const res = await fetch('http://localhost:8000/urls/shorten', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ url })
      });
      const data = await res.json();
      if (res.ok) setShort(data);
      else setError(data.detail || 'Failed');
    } catch (e) {
      setError('Network error');
    }
  };

  const getStats = async (code) => {
    setError('');
    setShort(null);
    try {
      const res = await fetch(`http://localhost:8000/urls/stats/${code}`);
      const data = await res.json();
      if (res.ok) setStats(data);
      else setError(data.detail || 'Not found');
    } catch (e) {
      setError('Network error');
    }
  };

  return (
    <div style={{ fontFamily: 'sans-serif', maxWidth: '600px', margin: '0 auto', padding: '20px' }}>
      <h1>URL Shortener</h1>
      <div style={{ display: 'flex', gap: '8px', marginBottom: '16px' }}>
        <input value={url} onChange={(e) => setUrl(e.target.value)} placeholder="Paste a URL" style={{ flex: 1, padding: '8px' }} />
        <button onClick={shorten} style={{ padding: '8px 16px', background: '#0f3460', color: 'white', border: 'none', borderRadius: '6px', cursor: 'pointer' }}>Shorten</button>
      </div>
      {error && <p style={{ color: 'red' }}>{error}</p>}
      {short && (
        <div style={{ background: '#f0f0f0', padding: '12px', borderRadius: '8px', marginBottom: '12px' }}>
          <p><strong>Short URL:</strong> <a href={short.short_url}>{short.short_url}</a></p>
          <p><strong>Code:</strong> {short.short_code}</p>
          <button onClick={() => getStats(short.short_code)} style={{ marginTop: '8px', padding: '4px 12px', cursor: 'pointer' }}>View Stats</button>
        </div>
      )}
      {stats && (
        <div style={{ background: '#f0f0f0', padding: '12px', borderRadius: '8px' }}>
          <h3>Stats</h3>
          <p>Clicks: {stats.clicks}</p>
          <p>Original: {stats.short_url}</p>
        </div>
      )}
    </div>
  );
}

export default App;
