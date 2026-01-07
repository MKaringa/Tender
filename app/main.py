from fastapi import FastAPI
from pydantic import BaseModel
import os
from dotenv import load_dotenv
import openai
from datetime import datetime

# Load OpenAI API key from .env
load_dotenv()
openai.api_key = os.getenv("OPENAI_API_KEY")

# Initialize FastAPI
app = FastAPI(
    title="Tender AI",
    description="Generate tenders using AI",
    version="1.0"
)

# Request model
class TenderRequest(BaseModel):
    title: str
    description: str
    requirements: str
    deadline: str

# Root endpoint
@app.get("/")
def read_root():
    return {"message": "Hello, Tender AI is running!"}

# Health check
@app.get("/ping")
def ping():
    return {"status": "alive"}

# Tender generation endpoint
@app.post("/generate-tender")
def generate_tender(tender: TenderRequest):
    # Build prompt for GPT
    prompt = f"""
You are a professional tender writer. Based on the following information, draft a formal tender document:

Title: {tender.title}
Description: {tender.description}
Requirements: {tender.requirements}
Deadline: {tender.deadline}

Provide a professional, clear, and structured tender.
"""

    try:
        # TEMP MOCK: Uncomment the next line to force mock mode for testing
        # raise Exception("Mock mode activated")
        
        # Call OpenAI GPT
        response = openai.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[
                {"role": "system", "content": "You are a professional tender writer."},
                {"role": "user", "content": prompt}
            ]
        )

        tender_text = response.choices[0].message.content

    except Exception as e:
        # If OpenAI fails (quota exceeded or testing), return a mock tender
        tender_text = f"""
MOCK TENDER
Title: {tender.title}
Description: {tender.description}
Requirements: {tender.requirements}
Deadline: {tender.deadline}

This is a simulated tender text because OpenAI API is unavailable.
"""

    # Save tender to a .txt file
    safe_title = "".join(c if c.isalnum() or c in " _-" else "_" for c in tender.title)
    timestamp = datetime.now().strftime("%Y%m%d%H%M%S")
    filename = f"generated_tenders/{safe_title}_{timestamp}.txt"

    with open(filename, "w", encoding="utf-8") as f:
        f.write(tender_text)

    return {
        "tender": tender_text,
        "saved_file": filename
    }
