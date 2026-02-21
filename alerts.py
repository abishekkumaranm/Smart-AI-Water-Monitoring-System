from twilio.rest import Client
from config import TWILIO_SID, TWILIO_TOKEN, TWILIO_NUMBER, USER_NUMBER
import random

TEMPLATES = [
    "⚠ Water Unsafe: {reason}. {recommendation}",
    "🚨 CRITICAL ALERT: {reason}. Immediate action required. {recommendation}",
    "Water Warning: {reason}. Prevent disease risk. {recommendation}"
]

def send_sms(reason, recommendation):
    if not TWILIO_SID:
        return

    try:
        client = Client(TWILIO_SID, TWILIO_TOKEN)
        template = random.choice(TEMPLATES)
        message = template.format(reason=reason, recommendation=recommendation)

        client.messages.create(
            body=message,
            from_=TWILIO_NUMBER,
            to=USER_NUMBER
        )
    except Exception:
        pass