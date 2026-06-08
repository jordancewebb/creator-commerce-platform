import json
import uuid
from typing import Set, Dict, List
from fastapi import WebSocket
from datetime import datetime


class ConnectionManager:
    """Manages WebSocket connections for stream rooms and clients."""
    
    def __init__(self):
        # Stream room connections: {stream_id: {user_id: WebSocket}}
        self.stream_rooms: Dict[str, Dict[str, WebSocket]] = {}
        # User metadata: {user_id: {"username": str, "user_type": str, "stream_id": str}}
        self.user_metadata: Dict[str, Dict] = {}
        # Viewer and creator counts per stream
        self.stream_stats: Dict[str, {"viewer_count": int, "creator_id": str}] = {}
    
    async def connect(
        self,
        websocket: WebSocket,
        stream_id: str,
        user_id: str,
        username: str,
        user_type: str  # "viewer" or "creator"
    ) -> None:
        """Register a new WebSocket connection to a stream room."""
        await websocket.accept()
        
        # Create stream room if it doesn't exist
        if stream_id not in self.stream_rooms:
            self.stream_rooms[stream_id] = {}
            self.stream_stats[stream_id] = {"viewer_count": 0, "creator_id": None}
        
        # Add connection to room
        self.stream_rooms[stream_id][user_id] = websocket
        
        # Store user metadata
        self.user_metadata[user_id] = {
            "username": username,
            "user_type": user_type,
            "stream_id": stream_id,
            "connected_at": datetime.utcnow().isoformat()
        }
        
        # Update stats
        if user_type == "viewer":
            self.stream_stats[stream_id]["viewer_count"] += 1
        elif user_type == "creator":
            self.stream_stats[stream_id]["creator_id"] = user_id
        
        # Notify others about new connection
        await self.broadcast_to_stream(
            stream_id,
            {
                "event_type": "user_connected",
                "user_id": user_id,
                "username": username,
                "user_type": user_type,
                "stream_stats": self.stream_stats[stream_id],
                "timestamp": datetime.utcnow().isoformat()
            }
        )
    
    async def disconnect(self, user_id: str, stream_id: str) -> None:
        """Remove a WebSocket connection from a stream room."""
        if stream_id in self.stream_rooms and user_id in self.stream_rooms[stream_id]:
            del self.stream_rooms[stream_id][user_id]
            
            # Update stats
            user_info = self.user_metadata.get(user_id, {})
            if user_info.get("user_type") == "viewer":
                self.stream_stats[stream_id]["viewer_count"] -= 1
            
            # Clean up stream if empty
            if not self.stream_rooms[stream_id]:
                del self.stream_rooms[stream_id]
                del self.stream_stats[stream_id]
            else:
                # Notify others about disconnection
                await self.broadcast_to_stream(
                    stream_id,
                    {
                        "event_type": "user_disconnected",
                        "user_id": user_id,
                        "username": user_info.get("username"),
                        "stream_stats": self.stream_stats.get(stream_id),
                        "timestamp": datetime.utcnow().isoformat()
                    }
                )
        
        # Remove user metadata
        if user_id in self.user_metadata:
            del self.user_metadata[user_id]
    
    async def broadcast_to_stream(self, stream_id: str, message: dict) -> None:
        """Send message to all connections in a stream room."""
        if stream_id not in self.stream_rooms:
            return
        
        connections = list(self.stream_rooms[stream_id].values())
        disconnected_users = []
        
        for connection in connections:
            try:
                await connection.send_json(message)
            except Exception as e:
                # Track failed connections for cleanup
                for user_id, ws in self.stream_rooms[stream_id].items():
                    if ws == connection:
                        disconnected_users.append(user_id)
                        break
        
        # Clean up disconnected connections
        for user_id in disconnected_users:
            await self.disconnect(user_id, stream_id)
    
    async def send_to_user(self, user_id: str, message: dict) -> bool:
        """Send message to a specific user."""
        user_info = self.user_metadata.get(user_id)
        if not user_info:
            return False
        
        stream_id = user_info.get("stream_id")
        if stream_id not in self.stream_rooms or user_id not in self.stream_rooms[stream_id]:
            return False
        
        try:
            websocket = self.stream_rooms[stream_id][user_id]
            await websocket.send_json(message)
            return True
        except Exception as e:
            await self.disconnect(user_id, stream_id)
            return False
    
    async def broadcast_gift_event(self, stream_id: str, gift_data: dict) -> None:
        """Broadcast a gift event to all viewers and creator in a stream."""
        event_message = {
            "event_type": "gift_created",
            "stream_id": stream_id,
            "gift_id": str(uuid.uuid4()),
            "username": gift_data.get("username"),
            "gift_type": gift_data.get("gift_type"),
            "amount": gift_data.get("amount"),
            "timestamp": datetime.utcnow().isoformat()
        }
        await self.broadcast_to_stream(stream_id, event_message)
    
    async def broadcast_superchat_event(self, stream_id: str, superchat_data: dict) -> None:
        """Broadcast a superchat event to all connections in a stream."""
        event_message = {
            "event_type": "superchat_created",
            "stream_id": stream_id,
            "superchat_id": str(uuid.uuid4()),
            "username": superchat_data.get("username"),
            "message": superchat_data.get("message"),
            "amount": superchat_data.get("amount"),
            "display_duration_seconds": superchat_data.get("display_duration_seconds"),
            "timestamp": datetime.utcnow().isoformat()
        }
        await self.broadcast_to_stream(stream_id, event_message)
    
    async def broadcast_membership_event(self, stream_id: str, membership_data: dict) -> None:
        """Broadcast a membership event to all connections in a stream."""
        event_message = {
            "event_type": "membership_purchased",
            "stream_id": stream_id,
            "username": membership_data.get("username"),
            "membership_type": membership_data.get("membership_type"),
            "timestamp": datetime.utcnow().isoformat()
        }
        await self.broadcast_to_stream(stream_id, event_message)
    
    def get_stream_info(self, stream_id: str) -> dict:
        """Get information about a stream."""
        if stream_id not in self.stream_rooms:
            return None
        
        return {
            "stream_id": stream_id,
            "viewer_count": self.stream_stats[stream_id].get("viewer_count", 0),
            "creator_id": self.stream_stats[stream_id].get("creator_id"),
            "is_active": True
        }
    
    def get_active_streams(self) -> List[dict]:
        """Get all active streams."""
        return [
            {
                "stream_id": stream_id,
                "viewer_count": self.stream_stats[stream_id].get("viewer_count", 0),
                "creator_id": self.stream_stats[stream_id].get("creator_id")
            }
            for stream_id in self.stream_rooms.keys()
        ]
