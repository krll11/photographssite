from pydantic import BaseModel, EmailStr, Field, field_validator

class CreateUser(BaseModel):
    username: str = Field(..., min_length=3, max_length=20)
    email: EmailStr