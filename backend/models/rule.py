from sqlalchemy import Column, Integer, String, Boolean, DateTime, Enum
from datetime import datetime
from database import Base

class Rule(Base):
    __tablename__ = "rules"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, index=True)
    category = Column(Enum("whatsapp", "excel", "unknown", name="rule_category"))
    condition_type = Column(Enum("keyword", "sender", name="condition_type"))
    condition_value = Column(String)
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime, default=datetime.utcnow)
