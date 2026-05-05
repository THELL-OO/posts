from pydantic import BaseModel, EmailStr
from typing import Optional

class PostBase(BaseModel):
   title: str
   content: str
   published: bool = True

class PostCreate(PostBase):
   pass

class UserCreate(BaseModel):
   email: EmailStr
   password: str

class UserLogin(UserCreate):
   pass 

class UserOut(BaseModel):
   id: int
   email: EmailStr

class PostResponse(PostBase):
   id: int
   owner_id: int
   owner: UserOut

   class Config:           
       from_attributes = True

class PostOut(BaseModel):
   post: PostResponse            
   vote: int

   class Config:
      from_attribute = True


class Token(BaseModel):
    access_token: str
    token_type: str

class TokenData(BaseModel):
   id: Optional[str] = None

class Vote(BaseModel):
   post_id: int
   dir: bool
