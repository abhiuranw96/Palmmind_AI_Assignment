from sqlalchemy import Column, Integer, String, DateTime
from sqlalchemy.sql import func
from app.database.db import Base


class Document(Base):

    __tablename__ = "documents"

    id = Column(Integer, primary_key=True, index=True)

    document_name = Column(String, nullable=False)

    total_chunks = Column(Integer, nullable=False)

    chunking_strategy = Column(String, nullable=False)

    uploaded_at = Column(
        DateTime,
        server_default=func.now()
    )


class InterviewBooking(Base):

    __tablename__ = "interview_bookings"

    id = Column(Integer, primary_key=True, index=True)

    session_id = Column(String, nullable=False)

    name = Column(String, nullable=False)

    email = Column(String, nullable=False)

    interview_date = Column(String, nullable=False)

    interview_time = Column(String, nullable=False)

    created_at = Column(
        DateTime,
        server_default=func.now()
    )
