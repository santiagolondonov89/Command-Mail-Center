from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from database import get_db
from models import Email
from services.categorization_service import CategorizationService
from pydantic import BaseModel
from datetime import datetime

router = APIRouter(prefix="/api/emails", tags=["emails"])

class EmailCreate(BaseModel):
    gmail_id: str
    from_address: str
    subject: str
    body: str
    attachments: list = []

class EmailCategorize(BaseModel):
    category: str

class EmailResponse(BaseModel):
    id: int
    gmail_id: str
    from_address: str
    subject: str
    body: str
    attachments: list
    received_date: datetime
    status: str
    category: str | None = None

    class Config:
        from_attributes = True

@router.get("/pending", response_model=list[EmailResponse])
def get_pending_emails(db: Session = Depends(get_db)):
    emails = db.query(Email).filter(Email.status == "pending").all()
    return emails

@router.post("/create")
def create_email(email: EmailCreate, db: Session = Depends(get_db)):
    existing_email = db.query(Email).filter(Email.gmail_id == email.gmail_id).first()
    if existing_email:
        return {"message": "Email already exists"}

    db_email = Email(**email.dict())
    auto_category = CategorizationService.categorize_email(db_email, db)
    if auto_category:
        db_email.category = auto_category

    db.add(db_email)
    db.commit()
    db.refresh(db_email)
    return db_email

@router.post("/{email_id}/categorize")
def categorize_email(email_id: int, data: EmailCategorize, db: Session = Depends(get_db)):
    email = db.query(Email).filter(Email.id == email_id).first()
    if not email:
        raise HTTPException(status_code=404, detail="Email not found")

    processed_email = CategorizationService.process_email(email_id, data.category, db)
    return processed_email

@router.get("/{email_id}", response_model=EmailResponse)
def get_email(email_id: int, db: Session = Depends(get_db)):
    email = db.query(Email).filter(Email.id == email_id).first()
    if not email:
        raise HTTPException(status_code=404, detail="Email not found")
    return email
