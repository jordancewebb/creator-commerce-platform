'use client';

import { useRouter } from 'next/navigation';
import Link from 'next/link';

export default function Router() {
  const router = useRouter();

  return (
    <>
      {/* Route: / - Landing Page */}
      <LandingPage />
    </>
  );
}

function LandingPage() {
  const router = useRouter();
  
  // Sample livestream data for testing
  const livestreams = [
    { username: 'streamer1', title: 'Gaming Session' },
    { username: 'streamer2', title: 'Creative Stream' },
    { username: 'streamer3', title: 'Music Performance' },
    { username: 'streamer4', title: 'Coding Live' },
  ];

  return (
    <div style={{ padding: '20px' }}>
      <h1>Livestreams</h1>
      <div style={{ display: 'grid', gridTemplateColumns: 'repeat(auto-fill, minmax(250px, 1fr))', gap: '20px' }}>
        {livestreams.map((stream) => (
          <div
            key={stream.username}
            onClick={() => router.push(`/watch/${stream.username}`)}
            style={{
              border: '1px solid #ccc',
              padding: '15px',
              borderRadius: '8px',
              cursor: 'pointer',
              backgroundColor: '#f5f5f5',
              transition: 'transform 0.2s',
            }}
            onMouseEnter={(e) => (e.currentTarget.style.transform = 'scale(1.05)')}
            onMouseLeave={(e) => (e.currentTarget.style.transform = 'scale(1)')}
          >
            <div style={{ height: '150px', backgroundColor: '#e0e0e0', borderRadius: '4px', marginBottom: '10px' }} />
            <h3>{stream.title}</h3>
            <p style={{ margin: '5px 0', color: '#666' }}>@{stream.username}</p>
            <Link href={`/profile/${stream.username}`} style={{ color: '#0070f3', textDecoration: 'none' }}>
              View Profile
            </Link>
          </div>
        ))}
      </div>
    </div>
  );
}