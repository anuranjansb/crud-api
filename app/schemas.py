from pydantic import BaseModel, EmailStr, Field

class UserBase(BaseModel):
    name:str = Field(min_length=2, max_length=50)
    email:EmailStr

class UserCreate(UserBase):
    password:str

class UserLogin(BaseModel):
    email: EmailStr
    password: str

class UserResponse(UserBase):
    id:int

    class Config:
        from_attributes = True 

