# Command Mail Center

A Gmail categorization agent with a web-based UI for organizing emails into three categories: "Send to WhatsApp", "Update Excel", or "Don't Know". Features a 3-panel interface for managing pending emails, previewing messages, and viewing processing history.

## Features

- **Gmail Integration**: Fetches unread emails from your Gmail inbox
- **Rule-based Categorization**: Automatically categorize emails based on keywords or sender addresses
- **3-Panel UI**: 
  - Left: Pending emails list
  - Center: Email preview with action buttons
  - Right: Processing history (last 15 days)
- **WhatsApp Integration**: Send categorized emails to WhatsApp
- **Excel Support**: Process Excel-related emails with preview
- **Configuration UI**: Manage categorization rules from the web interface
- **15-Day History**: All processed emails stored for 15 days

## Tech Stack

- **Backend**: Python 3.8+, FastAPI
- **Frontend**: React 18, Vite
- **Database**: SQLite (upgradeable to PostgreSQL)
- **APIs**: Gmail API v1, WhatsApp Business API

## Setup Instructions

### Prerequisites

- Python 3.8 or higher
- Node.js 16 or higher
- Google account with Gmail enabled
- Google Cloud project with Gmail API credentials
- WhatsApp Business API account (optional)

### Backend Setup

1. Navigate to the backend directory:
```bash
cd backend
```

2. Create a virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Create `.env` file (copy from `.env.example`):
```bash
cp .env.example .env
```

5. Configure your Google OAuth2 credentials in `.env`:
   - Get credentials from [Google Cloud Console](https://console.cloud.google.com/)
   - Set `GOOGLE_CLIENT_ID` and `GOOGLE_CLIENT_SECRET`

6. Start the backend server:
```bash
python main.py
```

The backend will run on `http://localhost:8000`

### Frontend Setup

1. Navigate to the frontend directory:
```bash
cd frontend
```

2. Install dependencies:
```bash
npm install
```

3. Start the development server:
```bash
npm run dev
```

The frontend will run on `http://localhost:3000`

## API Documentation

### Emails
- `GET /api/emails/pending` - Get all pending emails
- `POST /api/emails/create` - Create a new email record
- `POST /api/emails/{id}/categorize` - Categorize an email
- `GET /api/emails/{id}` - Get a specific email

### Rules
- `GET /api/rules` - Get all categorization rules
- `POST /api/rules` - Create a new rule
- `GET /api/rules/{id}` - Get a specific rule
- `PUT /api/rules/{id}` - Update a rule
- `DELETE /api/rules/{id}` - Delete a rule

### History
- `GET /api/history` - Get processed emails (default: 15 days)
- `GET /api/history?days=30` - Get processed emails for custom period

### Configuration
- `GET /api/config` - Get configuration
- `POST /api/config` - Update configuration

## Usage

1. Open the application at `http://localhost:3000`
2. Grant Gmail access when prompted
3. Add categorization rules using the "Configure Rules" button
4. Review pending emails and click category buttons to categorize them
5. Processed emails appear in the history panel

## Rules Configuration

Rules can be based on:
- **Keywords**: Search in email subject and body
- **Sender Email**: Match sender email addresses

Each rule auto-categorizes matching emails to:
- **Send to WhatsApp 💬**: Forward content to WhatsApp
- **Update Excel 📊**: Process Excel-related documents
- **Don't Know ❓**: Manual review required

## Database

SQLite database file is created at `backend/command_mail_center.db` on first run.

Schema:
- `emails`: Pending and processed emails
- `rules`: Categorization rules
- `history`: Processing history with 15-day retention

## Environment Variables

```
DATABASE_URL=sqlite:///./command_mail_center.db
GOOGLE_CLIENT_ID=your_client_id
GOOGLE_CLIENT_SECRET=your_client_secret
GOOGLE_REDIRECT_URI=http://localhost:8000/auth/callback
WHATSAPP_API_KEY=your_whatsapp_key
WHATSAPP_PHONE_NUMBER=your_number
SECRET_KEY=your_secret_key
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
```

## License

MIT License - feel free to use this project for personal or commercial purposes.
