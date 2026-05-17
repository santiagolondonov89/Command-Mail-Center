from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session
from database import get_db
from models import History, Email
from datetime import datetime, timedelta
from pydantic import BaseModel

router = APIRouter(prefix="/api/history", tags=["history"])

class HistoryResponse(BaseModel):
    id: int
    email_id: int
    category: str
    action_taken: str
    processed_date: datetime
    user_notes: str | None = None
    email_subject: str | None = None
    email_from: str | None = None

    class Config:
        from_attributes = True

@router.get("", response_model=list[HistoryResponse])
def get_history(days: int = Query(15, ge=1, le=90), db: Session = Depends(get_db)):
    cutoff_date = datetime.utcnow() - timedelta(days=days)
    history_records = db.query(History).filter(History.processed_date >= cutoff_date).all()

    result = []
    for record in history_records:
        email = db.query(Email).filter(Email.id == record.email_id).first()
        result.append(
            HistoryResponse(
                id=record.id,
                email_id=record.email_id,
                category=record.category,
                action_taken=record.action_taken,
                processed_date=record.processed_date,
                user_notes=record.user_notes,
                email_subject=email.subject if email else None,
                email_from=email.from_address if email else None
            )
        )

    return sorted(result, key=lambda x: x.processed_date, reverse=True)
