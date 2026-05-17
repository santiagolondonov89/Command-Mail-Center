import requests
from config import WHATSAPP_API_KEY, WHATSAPP_PHONE_NUMBER

class WhatsAppService:
    BASE_URL = "https://api.whatsapp.com/send"

    @staticmethod
    def send_message(recipient_number: str, message: str):
        if not WHATSAPP_API_KEY or not WHATSAPP_PHONE_NUMBER:
            return {"success": False, "error": "WhatsApp API not configured"}

        try:
            payload = {
                "phone": recipient_number,
                "body": message
            }

            headers = {
                "Authorization": f"Bearer {WHATSAPP_API_KEY}",
                "Content-Type": "application/json"
            }

            response = requests.post(
                f"{WhatsAppService.BASE_URL}",
                json=payload,
                headers=headers,
                timeout=10
            )

            if response.status_code in [200, 201]:
                return {"success": True, "message_id": response.json().get("messages", [{}])[0].get("id")}
            else:
                return {"success": False, "error": response.text}

        except Exception as e:
            return {"success": False, "error": str(e)}

    @staticmethod
    def format_email_message(subject: str, from_addr: str, body: str, max_length: int = 1000):
        message = f"📧 New Email\n\n"
        message += f"From: {from_addr}\n"
        message += f"Subject: {subject}\n\n"
        message += f"Body:\n{body[:max_length]}"

        if len(body) > max_length:
            message += "...\n\n[Message truncated]"

        return message
