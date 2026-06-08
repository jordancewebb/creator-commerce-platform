from sqlalchemy import Column, String, DateTime, ForeignKey, Text
from datetime import datetime
from database import Base


class Comment(Base):
    __tablename__ = "comments"
    
    comment_id = Column(String, primary_key=True, index=True)
    stream_id = Column(String, nullable=False, index=True)
    viewer_id = Column(String, ForeignKey("users.user_id"), nullable=False)
    creator_id = Column(String, ForeignKey("users.user_id"), nullable=False)
    text = Column(Text, nullable=False)
    transaction_id = Column(String, ForeignKey("transactions.transaction_id"), nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False)
    
    def __repr__(self):
        return f"<Comment(id={self.comment_id}, stream={self.stream_id})>"
