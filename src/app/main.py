import os
from pathlib import Path
from typing import Dict
from pydantic import BaseModel

import resend
from dotenv import load_dotenv

BASE_DIR = Path(__file__).resolve().parents[2]
ENV_PATH = BASE_DIR / ".env"
load_dotenv(ENV_PATH)

RESEND_API_KEY = os.getenv("RESEND_API_KEY")
if RESEND_API_KEY:
    resend.api_key = RESEND_API_KEY


def send_mail():
    try:
        response = resend.Emails.send({
            "from": "noreply@customer.bitspiretechify.com",
            "to": ["growwithus@bitspiretechify.com"],
            "subject": "Bitspire Techify - Integration test Email",
            "html": "<h1>Welcome to Bitspire Techify!</h1>"
        })
        print("Email sent successfully:", response)
    except Exception as e:
        print("Error sending email:", str(e))

if __name__ == "__main__":
    send_mail()        