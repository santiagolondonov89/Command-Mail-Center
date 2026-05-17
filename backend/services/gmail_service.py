from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import Flow
from googleapiclient.discovery import build
from config import GOOGLE_CLIENT_ID, GOOGLE_CLIENT_SECRET, GOOGLE_REDIRECT_URI
import base64
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from email.mime.base import MIMEBase
from email import encoders
import os

SCOPES = ["https://www.googleapis.com/auth/gmail.readonly"]

class GmailService:
    def __init__(self):
        self.flow = Flow.from_client_config(
            {
                "installed": {
                    "client_id": GOOGLE_CLIENT_ID,
                    "client_secret": GOOGLE_CLIENT_SECRET,
                    "auth_uri": "https://accounts.google.com/o/oauth2/auth",
                    "token_uri": "https://oauth2.googleapis.com/token",
                    "redirect_uris": [GOOGLE_REDIRECT_URI],
                }
            },
            scopes=SCOPES
        )
        self.flow.redirect_uri = GOOGLE_REDIRECT_URI

    def get_auth_url(self):
        auth_url, state = self.flow.authorization_url(
            access_type="offline",
            prompt="consent"
        )
        return auth_url, state

    def get_credentials_from_code(self, code):
        self.flow.fetch_token(code=code)
        return self.flow.credentials

    def get_emails(self, credentials, max_results=10):
        service = build("gmail", "v1", credentials=credentials)

        results = service.users().messages().list(
            userId="me",
            q="is:unread",
            maxResults=max_results
        ).execute()

        messages = results.get("messages", [])
        emails = []

        for message in messages:
            msg = service.users().messages().get(userId="me", id=message["id"], format="full").execute()
            headers = msg["payload"]["headers"]

            subject = next((h["value"] for h in headers if h["name"] == "Subject"), "No Subject")
            from_addr = next((h["value"] for h in headers if h["name"] == "From"), "Unknown")

            body = self._extract_body(msg["payload"])
            attachments = self._extract_attachments(service, message["id"], msg["payload"])

            emails.append({
                "gmail_id": message["id"],
                "from_address": from_addr,
                "subject": subject,
                "body": body,
                "attachments": attachments
            })

        return emails

    def _extract_body(self, payload):
        if "parts" in payload:
            for part in payload["parts"]:
                if part["mimeType"] == "text/plain":
                    if "data" in part["body"]:
                        return base64.urlsafe_b64decode(part["body"]["data"]).decode("utf-8")
        elif "body" in payload and "data" in payload["body"]:
            return base64.urlsafe_b64decode(payload["body"]["data"]).decode("utf-8")
        return ""

    def _extract_attachments(self, service, message_id, payload):
        attachments = []
        if "parts" in payload:
            for part in payload["parts"]:
                if part.get("filename"):
                    attachments.append({
                        "filename": part["filename"],
                        "mime_type": part.get("mimeType"),
                        "size": part.get("size")
                    })
        return attachments

    def mark_as_read(self, credentials, message_id):
        service = build("gmail", "v1", credentials=credentials)
        service.users().messages().modify(
            userId="me",
            id=message_id,
            body={"addLabelIds": ["CATEGORY_PERSONAL"], "removeLabelIds": ["UNREAD"]}
        ).execute()
