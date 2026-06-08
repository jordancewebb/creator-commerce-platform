from sqlalchemy import Column, String, DateTime, Integer, Enum, Float, ForeignKey
from sqlalchemy.orm import relationship
from datetime import datetime
from enum import Enum as PyEnum
from database import Base


class TransactionType(PyEnum):
    GIFT = "gift"
    SUPERCHAT = "superchat"
    MEMBERSHIP = "membership"
    REFUND = "refund"


class TransactionEventType(PyEnum):
    PAYMENT = "payment"
    REFUND = "refund"
    MEMBERSHIP_CREATED = "membership_created"


class Transaction(Base):
    __tablename__ = "transactions"
    
    transaction_id = Column(String, primary_key=True, index=True)
    viewer_id = Column(String, ForeignKey("users.user_id"), nullable=False)
    creator_id = Column(String, ForeignKey("users.user_id"), nullable=False)
    transaction_type = Column(Enum(TransactionType), nullable=False)
    amount = Column(Float, nullable=False)
    stripe_payment_intent_id = Column(String, unique=True, nullable=True)
    status = Column(String, default="pending", nullable=False)  # pending, completed, failed, refunded
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    def __repr__(self):
        return f"<Transaction(id={self.transaction_id}, type={self.transaction_type})>"


class TransactionEvent(Base):
    __tablename__ = "transaction_events"
    
    event_id = Column(String, primary_key=True, index=True)
    transaction_id = Column(String, ForeignKey("transactions.transaction_id"), nullable=False)
    event_type = Column(Enum(TransactionEventType), nullable=False)
    event_payload = Column(String, nullable=True)  # JSON string
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False)
    
    def __repr__(self):
        return f"<TransactionEvent(id={self.event_id}, type={self.event_type})>"
