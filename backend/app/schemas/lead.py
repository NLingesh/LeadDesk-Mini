from datetime import datetime

from pydantic import BaseModel, EmailStr, Field, field_validator

from app.models.lead import LeadStatus


class LeadCreate(BaseModel):
    name: str = Field(min_length=2, max_length=120)
    email: EmailStr
    budget: str = Field(min_length=1, max_length=60)
    message: str = Field(min_length=10, max_length=3000)

    @field_validator("name", "budget", "message")
    @classmethod
    def normalize(cls, value: str) -> str:
        value = value.strip()
        if not value:
            raise ValueError("This field cannot be empty")
        return value


class LeadUpdate(BaseModel):
    status: LeadStatus


class LeadResponse(LeadCreate):
    id: int
    status: LeadStatus
    created_at: datetime

    model_config = {"from_attributes": True}


class LeadListResponse(BaseModel):
    items: list[LeadResponse]
    total: int
