from pydantic import BaseModel
from typing import Optional
from datetime import datetime
from models.transaction import TransactionType, TransactionEventType


class TransactionCreate(BaseModel):
    viewer_id: str
    creator_id: str
    transaction_type: TransactionType
    amount: float


class TransactionResponse(BaseModel):
    transaction_id: str
    viewer_id: str
    creator_id: str
    transaction_type: TransactionType
    amount: float
    status: str
    created_at: datetime
    
    class Config:
        from_attributes = True


class TransactionEventPayload(BaseModel):
    event_type: str
    stream_id: str
    transaction_id: str
    username: str
    transaction_type: str
    amount: float
    timestamp: datetime


class TransactionEventCreate(BaseModel):
    transaction_id: str
    event_type: TransactionEventType
    event_payload: Optional[str] = None


class TransactionEventResponse(BaseModel):
    event_id: str
    transaction_id: str
    event_type: TransactionEventType
    created_at: datetime
    
    class Config:
        from_attributes = True
