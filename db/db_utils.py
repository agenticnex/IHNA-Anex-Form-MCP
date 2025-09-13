import os
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, scoped_session, declarative_base
from dotenv import load_dotenv
import logging

load_dotenv()

POSTGRES_URL = os.getenv("POSTGRES_URL")

logging.getLogger("sqlalchemy.engine").setLevel(logging.WARNING)

engine = create_engine(POSTGRES_URL, echo=False, future=True)
SessionLocal = scoped_session(sessionmaker(bind=engine, autocommit=False, autoflush=False))
Base = declarative_base()

def get_session():
    return SessionLocal()
