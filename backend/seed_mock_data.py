import sys
import os
sys.path.insert(0, os.path.dirname(__file__))

from database import SessionLocal, init_db
from models import Email, Rule
from datetime import datetime, timedelta
import random

def seed_mock_data():
    init_db()
    db = SessionLocal()

    # Clear existing data
    db.query(Email).delete()
    db.query(Rule).delete()

    # Create mock emails
    mock_emails = [
        {
            "gmail_id": "msg_001",
            "from_address": "supplier@acme.com",
            "subject": "Invoice #2024-001 - Office Supplies",
            "body": "Hello,\n\nPlease find attached invoice #2024-001 for office supplies totaling $1,250.00.\n\nPayment terms: Net 30\n\nBest regards,\nACME Supplies",
            "attachments": [{"filename": "Invoice_2024-001.pdf", "mime_type": "application/pdf", "size": 250000}]
        },
        {
            "gmail_id": "msg_002",
            "from_address": "john.smith@example.com",
            "subject": "Meeting tomorrow at 2 PM",
            "body": "Hi,\n\nJust confirming our meeting tomorrow at 2 PM in the conference room.\n\nPlease let me know if you need anything.\n\nThanks,\nJohn",
            "attachments": []
        },
        {
            "gmail_id": "msg_003",
            "from_address": "sales@ecommerce.com",
            "subject": "Your order #ORD-2024-556 has been shipped",
            "body": "Order Details:\nOrder ID: ORD-2024-556\nTracking: TRACK123456\n\nYour order has been shipped and is on its way to you.\n\nThank you for your purchase!",
            "attachments": []
        },
        {
            "gmail_id": "msg_004",
            "from_address": "finance@vendor.com",
            "subject": "Excel spreadsheet - Quarterly Budget Review",
            "body": "Please review the attached Excel file with the quarterly budget projections.\n\nThe spreadsheet contains:\n- Revenue forecasts\n- Expense breakdowns\n- Department allocations\n\nPlease provide feedback by Friday.\n\nBest,\nFinance Team",
            "attachments": [{"filename": "Q1_2024_Budget.xlsx", "mime_type": "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet", "size": 450000}]
        },
        {
            "gmail_id": "msg_005",
            "from_address": "marketing@company.com",
            "subject": "Don't forget - Team lunch tomorrow!",
            "body": "Hi everyone,\n\nJust a reminder that we have team lunch tomorrow at 12:30 PM at the new restaurant downtown.\n\nPlease RSVP if you haven't already.\n\nLooking forward to it!",
            "attachments": []
        },
        {
            "gmail_id": "msg_006",
            "from_address": "client@bigcorp.com",
            "subject": "Invoice payment confirmation - INV-2024-789",
            "body": "We have received your invoice INV-2024-789 for $5,000.00.\n\nPayment will be processed within 5-7 business days.\n\nReference: PO-2024-456\n\nThank you for your business.",
            "attachments": [{"filename": "Invoice_2024_789.pdf", "mime_type": "application/pdf", "size": 180000}]
        },
        {
            "gmail_id": "msg_007",
            "from_address": "notifications@github.com",
            "subject": "You have a new follower",
            "body": "Congratulations!\n\nsomedev just followed you on GitHub.\n\nCheck out their profile: https://github.com/somedev",
            "attachments": []
        },
        {
            "gmail_id": "msg_008",
            "from_address": "support@service.com",
            "subject": "Action Required: Update your payment method",
            "body": "Your payment method on file has expired.\n\nPlease update your payment information to continue using our service.\n\nClick here: https://app.service.com/billing\n\nThank you",
            "attachments": []
        }
    ]

    # Add emails to database
    for email_data in mock_emails:
        email = Email(
            gmail_id=email_data["gmail_id"],
            from_address=email_data["from_address"],
            subject=email_data["subject"],
            body=email_data["body"],
            attachments=email_data["attachments"],
            received_date=datetime.utcnow() - timedelta(hours=random.randint(1, 24)),
            status="pending",
            category=None
        )
        db.add(email)

    # Create sample rules
    sample_rules = [
        {
            "name": "Invoices from Suppliers",
            "category": "excel",
            "condition_type": "keyword",
            "condition_value": "invoice"
        },
        {
            "name": "Excel Spreadsheets",
            "category": "excel",
            "condition_type": "keyword",
            "condition_value": "excel"
        },
        {
            "name": "Budget Reviews",
            "category": "excel",
            "condition_type": "keyword",
            "condition_value": "budget"
        },
        {
            "name": "Messages from Finance",
            "category": "excel",
            "condition_type": "sender",
            "condition_value": "finance@"
        }
    ]

    for rule_data in sample_rules:
        rule = Rule(
            name=rule_data["name"],
            category=rule_data["category"],
            condition_type=rule_data["condition_type"],
            condition_value=rule_data["condition_value"],
            is_active=True
        )
        db.add(rule)

    db.commit()
    print("✅ Mock data seeded successfully!")
    print(f"   - {len(mock_emails)} emails added")
    print(f"   - {len(sample_rules)} sample rules added")
    db.close()

if __name__ == "__main__":
    seed_mock_data()
