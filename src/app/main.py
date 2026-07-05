import os
from pathlib import Path
from typing import Dict
from pydantic import BaseModel

import resend
from dotenv import load_dotenv
from fastapi import FastAPI

BASE_DIR = Path(__file__).resolve().parents[2]
ENV_PATH = BASE_DIR / ".env"
load_dotenv(ENV_PATH)

RESEND_API_KEY = os.getenv("RESEND_API_KEY")
if RESEND_API_KEY:
    resend.api_key = RESEND_API_KEY

app = FastAPI()

class ApiResponse(BaseModel):
    success: bool
    data: str

@app.post("/send-mail", response_model=ApiResponse)
def send_mail():

    response = resend.Emails.send({
        "from": "noreply@customer.bitspiretechify.com",
        "to": ["growwithus@bitspiretechify.com"],
        "subject": "Bitspire Techify - Integration test Email",
        "html": "<h1>Welcome to Bitspire Techify!</h1>"
    })

    return {
        "success": True,
        "data": response["id"]   # return only string
    }