from typing import Optional
from pydantic import BaseModel, ConfigDict


class UserBase(BaseModel):
    name: Optional[str] = None
    email: Optional[str] = None
    role: Optional[str] = None


class UserCreate(UserBase):
    password: Optional[str] = None
    company_idcompany: int


class UserUpdate(UserBase):
    password: Optional[str] = None


class User(UserBase):
    iduser: int
    company_idcompany: int
    model_config = ConfigDict(from_attributes=True)
