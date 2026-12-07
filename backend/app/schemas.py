from pydantic import BaseModel, EmailStr, Field
class RegisterIn(BaseModel):
    full_name:str=Field(min_length=2,max_length=150); email:EmailStr
    password:str=Field(min_length=8,max_length=128); grade:int=Field(ge=5,le=11)
class LoginIn(BaseModel): email:EmailStr; password:str
class AskIn(BaseModel):
    question:str=Field(min_length=1,max_length=4000); subject:str=Field(min_length=1,max_length=100)
    grade:int=Field(ge=5,le=11); conversation_id:str|None=None
