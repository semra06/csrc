# db_operations.py
from sqlmodel import SQLModel, Session, create_engine
from models import CustomerRequest, RequestClassification
from dotenv import load_dotenv
import os


def get_engine():
    load_dotenv(dotenv_path=os.path.join(os.path.dirname(__file__), ".env"))
    db_url = os.getenv("DATABASE_URL")

    if not db_url:
        raise ValueError("DATABASE_URL is missing in .env")

    return create_engine(db_url, echo=False)


def create_tables(engine):
    SQLModel.metadata.create_all(engine)


def save_customer_request(session: Session, data: dict):
    obj = CustomerRequest(**data)
    session.add(obj)
    session.commit()


def save_request_classification(session: Session, data: dict):
    obj = RequestClassification(**data)
    session.add(obj)
    session.commit()
