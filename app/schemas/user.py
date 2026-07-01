from pydantic import BaseModel, EmailStr

class UserBase(BaseModel):
    username: str
    email: str

class UserRegister(UserBase):
    password: str

class UserLogin(BaseModel):
    email: str
    password: str

class UserRead(UserBase):
    id: int

    class Config:
        from_attributes = True
