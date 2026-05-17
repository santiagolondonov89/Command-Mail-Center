from sqlalchemy import Column, Integer, String, DateTime, ForeignKey, Enum
from datetime import datetime
from database import Base

class History(Base):
    __tablename__ = "history"

    id = Column(Integer, primary_key=True, index=True)
    email_id = Column(Integer, ForeignKey("emails.id"))
    category = Column(Enum("whatsapp", "excel", "unknown", name="history_category"))
    action_taken = Column(String)
    processed_date = Column(DateTime, default=datetime.utcnow)
    user_notes = Column(String, nullable=True)
