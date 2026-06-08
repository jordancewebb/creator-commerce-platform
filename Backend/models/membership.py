from sqlalchemy import Column, String, DateTime, Integer, ForeignKey, Boolean
from datetime import datetime, timedelta
from database import Base


class Membership(Base):
    __tablename__ = "memberships"
    
    membership_id = Column(String, primary_key=True, index=True)
    transaction_id = Column(String, ForeignKey("transactions.transaction_id"), nullable=False)
    viewer_id = Column(String, ForeignKey("users.user_id"), nullable=False)
    creator_id = Column(String, ForeignKey("users.user_id"), nullable=False)
    membership_length_days = Column(Integer, nullable=False)
    start_date = Column(DateTime, default=datetime.utcnow, nullable=False)
    end_date = Column(DateTime, nullable=False)
    is_active = Column(Boolean, default=True, nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    def __repr__(self):
        return f"<Membership(id={self.membership_id}, viewer={self.viewer_id}, creator={self.creator_id})>"
