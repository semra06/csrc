# main.py
import pandas as pd
from dotenv import load_dotenv
from datetime import datetime
from sqlmodel import Session
import os

from models import CustomerRequest, RequestClassification
from db_operations import get_engine, create_tables, save_customer_request, save_request_classification

from pydantic import BaseModel
from typing import List, Literal

from langchain.chat_models import init_chat_model

# Load .env
load_dotenv(dotenv_path=os.path.join(os.path.dirname(__file__), ".env"))

# -----------------------------------
# Gemini Model Initialization
# -----------------------------------
base_model = init_chat_model(
    model="gemini-2.5-flash-lite",
    model_provider="google_genai",
    max_tokens=300,
)

# -----------------------------------
# Structured Output Pydantic Model
# -----------------------------------
class ClassificationResult(BaseModel):
    category: Literal["technical", "billing", "sales", "feedback"]
    priority: Literal["low", "medium", "high", "urgent"]
    tags: List[str]
    estimated_resolution_time: int
    confidence: float


# -----------------------------------
# Structured Output Model Wrapper
# -----------------------------------
model = base_model.with_structured_output(ClassificationResult)

# SYSTEM PROMPT
system_prompt = """
You are a customer service request classifier system.

Given the customer request text:
1. Determine the category: technical, billing, sales, feedback
2. Determine the priority: low, medium, high, urgent
3. Extract relevant tags
4. Estimate resolution time in hours
5. Return confidence score (0.0 - 1.0)

Return ONLY valid structured JSON.
"""


# -----------------------------------
# Main Processing Function
# -----------------------------------
def process_requests(csv_path: str):

    print("📥 Loading CSV:", csv_path)
    df = pd.read_csv(csv_path)

    print("🔌 Connecting to PostgreSQL...")
    engine = get_engine()
    create_tables(engine)

    print("🚀 Processing requests...\n")

    with Session(engine) as session:

        for _, row in df.iterrows():

            print(f"🔄 Processing {row['ticket_id']}...")

            request_text = row["request_text"]

            try:
                # ⭐⭐⭐ THE FIX: STRING INPUT ⭐⭐⭐
                full_prompt = system_prompt + "\n\nUser request:\n" + request_text
                classification: ClassificationResult = model.invoke(full_prompt)

            except Exception as e:
                print(f"❌ Error: {row['ticket_id']} → {str(e)}")
                continue

            # INSERT ORIGINAL REQUEST
            save_customer_request(
                session,
                {
                    "ticket_id": row["ticket_id"],
                    "customer_id": row["customer_id"],
                    "channel": row["channel"],
                    "request_text": row["request_text"],
                    "created_at": datetime.strptime(row["timestamp"], "%Y-%m-%d %H:%M:%S")
                }
            )

            # INSERT CLASSIFICATION
            save_request_classification(
                session,
                {
                    "ticket_id": row["ticket_id"],
                    "category": classification.category,
                    "priority": classification.priority,
                    "tags": classification.tags,
                    "estimated_resolution_time": classification.estimated_resolution_time,
                    "confidence": classification.confidence,
                    "processed_at": datetime.utcnow()
                }
            )

            print(f"✅ Completed {row['ticket_id']} → {classification.category}, {classification.priority}\n")


# -----------------------------------
# Entry Point
# -----------------------------------
if __name__ == "__main__":
    process_requests("sample_requests.csv")
    print("\n🎉 DONE — All requests processed!")
