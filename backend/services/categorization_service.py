from sqlalchemy.orm import Session
from models import Rule, Email, History
from datetime import datetime, timedelta
from config import HISTORY_RETENTION_DAYS

class CategorizationService:
    @staticmethod
    def categorize_email(email, db: Session):
        rules = db.query(Rule).filter(Rule.is_active == True).all()

        for rule in rules:
            if rule.condition_type == "keyword":
                if rule.condition_value.lower() in email.subject.lower() or rule.condition_value.lower() in email.body.lower():
                    return rule.category
            elif rule.condition_type == "sender":
                if rule.condition_value.lower() in email.from_address.lower():
                    return rule.category

        return None

    @staticmethod
    def process_email(email_id: int, category: str, db: Session):
        email = db.query(Email).filter(Email.id == email_id).first()
        if not email:
            return None

        email.status = "processed"
        email.category = category

        history = History(
            email_id=email_id,
            category=category,
            action_taken=f"Categorized as {category}",
            processed_date=datetime.utcnow()
        )

        db.add(history)
        db.commit()
        db.refresh(email)
        return email

    @staticmethod
    def cleanup_old_history(db: Session):
        cutoff_date = datetime.utcnow() - timedelta(days=HISTORY_RETENTION_DAYS)
        old_history = db.query(History).filter(History.processed_date < cutoff_date).all()

        for record in old_history:
            email = db.query(Email).filter(Email.id == record.email_id).first()
            if email:
                db.delete(email)
            db.delete(record)

        db.commit()
