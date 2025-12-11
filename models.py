# models.py
from typing import Optional, List
from sqlmodel import SQLModel, Field
from sqlalchemy import Column
from sqlalchemy.dialects.postgresql import JSON
from datetime import datetime


class CustomerRequest(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    ticket_id: str
    customer_id: str
    channel: str
    request_text: str
    created_at: datetime


class RequestClassification(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    ticket_id: str
    category: str
    priority: str

    # FIX: JSON type for tags
    tags: List[str] = Field(
        sa_column=Column(JSON)
    )

    estimated_resolution_time: int
    confidence: float
    processed_at: datetime
