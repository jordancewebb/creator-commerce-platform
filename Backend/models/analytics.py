from sqlalchemy import Column, String, DateTime, Float, Integer
from datetime import datetime
from database import Base


class CreatorAnalytics(Base):
    __tablename__ = "creator_analytics"
    
    analytics_id = Column(String, primary_key=True, index=True)
    creator_id = Column(String, unique=True, index=True, nullable=False)
    total_revenue = Column(Float, default=0.0, nullable=False)
    subscriber_count = Column(Integer, default=0, nullable=False)
    total_gifts_received = Column(Float, default=0.0, nullable=False)
    total_superchat_revenue = Column(Float, default=0.0, nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    def __repr__(self):
        return f"<CreatorAnalytics(creator={self.creator_id})>"
