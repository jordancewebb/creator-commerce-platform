import { useEffect, useState } from 'react';

export interface StreamMessage {
  event_type: string;
  [key: string]: any;
}

export const useWebSocket = (
  streamId: string,
  userId: string,
  username: string,
  userType: 'viewer' | 'creator'
) => {
  const [messages, setMessages] = useState<StreamMessage[]>([]);
  const [connected, setConnected] = useState(false);
  const [error, setError] = useState<string | null>(null);
  const [ws, setWs] = useState<WebSocket | null>(null);

  useEffect(() => {
    const ws_url = `${process.env.NEXT_PUBLIC_WS_URL}/api/streams/ws/${streamId}/${userId}/${username}/${userType}`;
    const websocket = new WebSocket(ws_url);

    websocket.onopen = () => {
      setConnected(true);
      setError(null);
      setWs(websocket);
    };

    websocket.onmessage = (event) => {
      try {
        const message = JSON.parse(event.data);
        setMessages((prev) => [...prev, message]);
      } catch (err) {
        console.error('Failed to parse WebSocket message:', err);
      }
    };

    websocket.onerror = () => {
      setError('WebSocket connection error');
      setConnected(false);
    };

    websocket.onclose = () => {
      setConnected(false);
    };

    return () => {
      if (websocket.readyState === WebSocket.OPEN) {
        websocket.close();
      }
    };
  }, [streamId, userId, username, userType]);

  const sendMessage = (message: StreamMessage) => {
    if (ws && ws.readyState === WebSocket.OPEN) {
      ws.send(JSON.stringify(message));
    }
  };

  return { messages, connected, error, sendMessage };
};
