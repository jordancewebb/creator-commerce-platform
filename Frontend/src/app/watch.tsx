// This is going to be the promise that is handled when we click on a livestream. It will fetch the livestream data and then navigate to the watch page.
// It occurs when the router navigates to the watch page, it will fetch the livestream data and then navigate to the watch page.
import { useRouter } from 'next/navigation';
import { useState } from 'react';
import FormPopup from '../components/FormPopup';

interface Stream {
  id: string;
  creator_id: string;
  username: string;
  room_id: string;
  title: string;
  status: string;
  started_at: string | null;
  ended_at: string | null;
  created_at: string;
}


const handleWatchStream = async (username: string) => {
    try {
      // Fetch livestream data for the given username
      const response = await fetch(`/api/streams/${username}`);
      const streamData = await response.json() as Stream;

      if (!response.ok) {
        throw new Error(streamData.error || 'Failed to fetch livestream data');
      }

      // Navigate to the watch page with the fetched data
    } catch (error) {
      console.error('Error fetching livestream data:', error);
    }
  };

  const handle = async (
    username: string,
    setOpen: (v: boolean) => void,
    selectedGift: string,
    setSubmitting: (v: boolean) => void,
    posturl: string,
    body: Record<string, any>
  ) => {
    try {
      setSubmitting(true);
      const res = await fetch(posturl, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(body),
      });
      if (!res.ok) throw new Error('Failed to send gift');
      setOpen(false);
    } catch (err) {
      console.error(err);
    } finally {
      setSubmitting(false);
    }};


  const handleGift = async (
    username: string,
    setOpen: (v: boolean) => void,
    selectedGift: string,
    setSubmitting: (v: boolean) => void
  ) => 
    {
        // submit the gift to the API
        handle(username, setOpen, selectedGift, setSubmitting,`/api/gifts`, { to: username, gift: selectedGift });
    };

  const handleMembership = async (
    username: string,
    setOpen: (v: boolean) => void,
    selectedTier: string,
    setSubmitting: (v: boolean) => void
  ) => {
    // Implement membership functionality here

        handle(username, setOpen, selectedTier, setSubmitting,`/api/memberships`, { to: username, tier: selectedTier });
    
};

    const handleSuperChat = (
    username: string,
    setOpen: (v: boolean) => void,
    selectedAmount: string,
    setSubmitting: (v: boolean) => void,
    message: string
    ) => {
    // Implement super chat functionality here

    handle(username, setOpen, selectedAmount, setSubmitting,`/api/superchats`, { to: username, amount: selectedAmount, message });
    };
  export default function Watch({ streamData }: { streamData: Stream }) {
    return (
      <div>
        <h1>{streamData.title}</h1>
        {/* Render the livestream video player and chat here */}
        <div style={{ height: '700px', backgroundColor: '#e0e0e0', borderRadius: '4px', marginBottom: '10px' }} />
            <h3>{streamData.username}</h3>
            <p style={{ margin: '5px 0', color: '#666' }}>@{streamData.username}</p>
            #A row of buttons for Gift, Membership, and Super Chat
            <div style={{ display: 'flex', gap: '10px', marginTop: '20px' }}>
                <button onClick={() => handleGift(streamData.username, )} style={{ padding: '10px 20px', backgroundColor: '#0070f3', color: '#fff', border: 'none', borderRadius: '4px', cursor: 'pointer' }}>
                    Gift
                </button>
                <button onClick={() => {}} style={{ padding: '10px 20px', backgroundColor: '#28a745', color: '#fff', border: 'none', borderRadius: '4px', cursor: 'pointer' }}>
                    Membership
                </button>
                <button onClick={() => {}} style={{ padding: '10px 20px', backgroundColor: '#ffc107', color: '#212529', border: 'none', borderRadius: '4px', cursor: 'pointer' }}>
                    Super Chat
                </button>
            </div>
      </div>
    );
  }