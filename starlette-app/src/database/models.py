from sqlalchemy import Column, Integer, String, Boolean, DateTime
from sqlalchemy.sql import func
from .connection import Base

class Name(Base):
    __tablename__ = "names"
    
    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    name = Column(String(100), nullable=False)
    birthdate = Column(String(10), nullable=False)  # YYYY-MM-DD format
    email = Column(String(255), nullable=False)
    age = Column(Integer, nullable=False)
    city = Column(String(50), nullable=False)
    country = Column(String(50), nullable=False)
    occupation = Column(String(100), nullable=False)
    phone = Column(String(20), nullable=False)
    is_active = Column(Boolean, nullable=False, default=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now(), nullable=False)
    updated_at = Column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now(), nullable=False)
