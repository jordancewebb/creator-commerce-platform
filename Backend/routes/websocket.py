from fastapi import APIRouter, WebSocket, WebSocketDisconnect, HTTPException
from websocket_manager import ConnectionManager

router = APIRouter(prefix="/api/streams", tags=["streams"])
manager = ConnectionManager()


@router.websocket("/ws/{stream_id}/{user_id}/{username}/{user_type}")
async def websocket_endpoint(
    stream_id: str,
    user_id: str,
    username: str,
    user_type: str,
    websocket: WebSocket
):
    """WebSocket endpoint for stream connections."""
    try:
        await manager.connect(websocket, stream_id, user_id, username, user_type)
        
        while True:
            data = await websocket.receive_json()
            event_type = data.get("event_type")
            
            if event_type == "gift":
                await manager.broadcast_gift_event(stream_id, data)
            elif event_type == "superchat":
                await manager.broadcast_superchat_event(stream_id, data)
            elif event_type == "membership":
                await manager.broadcast_membership_event(stream_id, data)
            elif event_type == "comment":
                await manager.broadcast_to_stream(stream_id, {
                    "event_type": "comment_posted",
                    "username": username,
                    "message": data.get("message"),
                    "timestamp": data.get("timestamp")
                })
    
    except WebSocketDisconnect:
        await manager.disconnect(user_id, stream_id)


@router.get("/active")
async def get_active_streams():
    """Get list of all active streams."""
    streams = manager.get_active_streams()
    return {"streams": streams}


@router.get("/{stream_id}")
async def get_stream_info(stream_id: str):
    """Get information about a specific stream."""
    info = manager.get_stream_info(stream_id)
    if not info:
        raise HTTPException(status_code=404, detail="Stream not found")
    return info
