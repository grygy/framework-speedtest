from pydantic import BaseModel, Field, EmailStr, field_validator
from datetime import datetime
from typing import Optional
import re

class CreateNameRequest(BaseModel):
    name: str = Field(..., min_length=1, max_length=100, description="Person's full name")
    birthdate: str = Field(..., pattern=r"^\d{4}-\d{2}-\d{2}$", description="Birth date in YYYY-MM-DD format")
    email: EmailStr = Field(..., max_length=255, description="Valid email address")
    age: int = Field(..., ge=0, le=150, description="Age in years")
    city: str = Field(..., min_length=1, max_length=50, description="City name")
    country: str = Field(..., min_length=1, max_length=50, description="Country name")
    occupation: str = Field(..., min_length=1, max_length=100, description="Job title or occupation")
    phone: str = Field(..., max_length=20, description="Phone number")
    is_active: bool = Field(default=True, description="Active status")

    @field_validator('phone')
    @classmethod
    def validate_phone(cls, v: str) -> str:
        if not re.match(r'^\+?[\d\s\-\(\)]+$', v):
            raise ValueError('Invalid phone number format')
        return v

    class Config:
        json_schema_extra = {
            "example": {
                "name": "John Doe",
                "birthdate": "1990-01-15",
                "email": "john.doe@example.com",
                "age": 34,
                "city": "New York",
                "country": "USA",
                "occupation": "Software Engineer",
                "phone": "+1-555-123-4567",
                "is_active": True
            }
        }

class NameResponse(BaseModel):
    id: int
    name: str
    birthdate: str
    email: str
    age: int
    city: str
    country: str
    occupation: str
    phone: str
    is_active: bool
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True

class CreateNameResponse(BaseModel):
    id: int

    class Config:
        json_schema_extra = {
            "example": {
                "id": 1
            }
        }
