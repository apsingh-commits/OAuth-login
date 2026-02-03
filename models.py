from pydantic import BaseModel, EmailStr, Field

class User(BaseModel):
    user_id:int
    name:str
    age:int
    email:EmailStr
    password: str = Field(
         min_length=3,
         max_length=8
    )
    status: int = 1
   

