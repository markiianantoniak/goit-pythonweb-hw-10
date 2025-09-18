from pydantic import BaseModel, EmailStr, Field
from datetime import date

class ContactBase(BaseModel):
    first_name: str = Field(min_length=1, max_length=100)
    last_name: str = Field(min_length=1, max_length=100)
    email: EmailStr
    phone: str = Field(min_length=3, max_length=50)
    birthday: date
    notes: str | None = None

class ContactCreate(ContactBase):
    pass

class ContactUpdate(BaseModel):
    first_name: str | None = Field(default=None, min_length=1, max_length=100)
    last_name: str | None = Field(default=None, min_length=1, max_length=100)
    email: EmailStr | None = None
    phone: str | None = Field(default=None, min_length=3, max_length=50)
    birthday: date | None = None
    notes: str | None = None

class ContactOut(ContactBase):
    id: int

    class Config:
        from_attributes = True
