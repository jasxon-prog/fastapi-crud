from typing import Optional

from pydantic import BaseModel, EmailStr

class UserBase(BaseModel):
    email: EmailStr

class UserCreate(UserBase):
    password: str

class UserUpdate(UserBase):
    password: Optional[str] = None # Password can be optional for update

class UserInDBBase(UserBase):
    id: int

    model_config =  {
        "from_attributes" : True
    }

class User(UserInDBBase):
    pass
