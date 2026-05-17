from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from database import get_db
from models import Rule
from pydantic import BaseModel
from datetime import datetime

router = APIRouter(prefix="/api/rules", tags=["rules"])

class RuleCreate(BaseModel):
    name: str
    category: str
    condition_type: str
    condition_value: str

class RuleUpdate(BaseModel):
    name: str = None
    category: str = None
    condition_type: str = None
    condition_value: str = None
    is_active: bool = None

class RuleResponse(BaseModel):
    id: int
    name: str
    category: str
    condition_type: str
    condition_value: str
    is_active: bool
    created_at: datetime

    class Config:
        from_attributes = True

@router.get("", response_model=list[RuleResponse])
def get_rules(db: Session = Depends(get_db)):
    rules = db.query(Rule).all()
    return rules

@router.post("", response_model=RuleResponse)
def create_rule(rule: RuleCreate, db: Session = Depends(get_db)):
    db_rule = Rule(**rule.dict())
    db.add(db_rule)
    db.commit()
    db.refresh(db_rule)
    return db_rule

@router.get("/{rule_id}", response_model=RuleResponse)
def get_rule(rule_id: int, db: Session = Depends(get_db)):
    rule = db.query(Rule).filter(Rule.id == rule_id).first()
    if not rule:
        raise HTTPException(status_code=404, detail="Rule not found")
    return rule

@router.put("/{rule_id}", response_model=RuleResponse)
def update_rule(rule_id: int, rule_update: RuleUpdate, db: Session = Depends(get_db)):
    rule = db.query(Rule).filter(Rule.id == rule_id).first()
    if not rule:
        raise HTTPException(status_code=404, detail="Rule not found")

    for field, value in rule_update.dict(exclude_unset=True).items():
        setattr(rule, field, value)

    db.commit()
    db.refresh(rule)
    return rule

@router.delete("/{rule_id}")
def delete_rule(rule_id: int, db: Session = Depends(get_db)):
    rule = db.query(Rule).filter(Rule.id == rule_id).first()
    if not rule:
        raise HTTPException(status_code=404, detail="Rule not found")

    db.delete(rule)
    db.commit()
    return {"message": "Rule deleted successfully"}
