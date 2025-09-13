from sqlalchemy import Column, Integer, String, DateTime, Date
from sqlalchemy.dialects.postgresql import JSONB
from sqlalchemy.sql import func
from db.db_utils import Base
from mcp_automation.utils import get_aus_time  
from datetime import date

class LoginInfo(Base):
    __tablename__ = "login_info"

    id = Column(Integer, primary_key=True, index=True)
    email = Column(String, unique=True, index=True, nullable=False)
    firstname = Column(String)
    lastname = Column(String)
    password = Column(String, nullable=False)
    registered_at = Column(DateTime(timezone=True), default=get_aus_time)

class ApplicationFormData(Base):
    __tablename__ = "application_form_data"

    id = Column(Integer, primary_key=True, autoincrement=True)
    email = Column(String, index=True, nullable=False)
    course_applied = Column(String)
    application_data = Column(JSONB)
    files = Column(JSONB)
    submitted_at = Column(DateTime(timezone=True), default=get_aus_time)

class Status(Base):
    __tablename__ = "status"

    submission_date = Column(Date, primary_key=True)
    submission_count = Column(Integer, default=0)

class Invite(Base):
    __tablename__ = "invites"

    id = Column(Integer, primary_key=True, index=True)
    email = Column(String, index=True, nullable=False)
    meeting_link = Column(String)
    scheduled_at = Column(DateTime(timezone=True))
    created_at = Column(DateTime(timezone=True), default=get_aus_time)
