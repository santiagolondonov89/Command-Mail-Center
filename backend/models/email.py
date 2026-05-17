from sqlalchemy import Column, Integer, String, Text, DateTime, Enum, JSON
from datetime import datetime
from database import Base

class Email(Base):
    __tablename__ = "emails"

    id = Column(Integer, primary_key=True, index=True)
    gmail_id = Column(String, unique=True, index=True)
    from_address = Column(String, index=True)
    subject = Column(String)
    body = Column(Text)
    attachments = Column(JSON, default=[])
    received_date = Column(DateTime, default=datetime.utcnow)
    created_at = Column(DateTime, default=datetime.utcnow)
    status = Column(Enum("pending", "processed", name="email_status"), default="pending")
    category = Column(Enum("whatsapp", "excel", "unknown", name="email_category"), nullable=True)
