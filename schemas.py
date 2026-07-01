from pydantic import BaseModel,EmailStr,ConfigDict,Field
from typing import Optional
from datetime import datetime


class PostCreate(BaseModel):
    title: str
    content: str
    published: bool = True

class UserResponse(BaseModel):
    id: int
    email: str
    model_config = {"from_attributes": True}


class PostResponse(BaseModel):
    id: int
    title: str
    content: str
    published: bool
    created_at: datetime
    owner: UserResponse
    model_config = {"from_attributes": True}


class updatedPost(BaseModel):
    title:str="Title here"
    content:str
    published:Optional[bool]=None

class PostVotes(BaseModel):
    post:PostResponse
    votes:int




class Login(BaseModel):#login
    email:EmailStr
    password:str

class Signup(BaseModel): #signup
    email:EmailStr
    password:str




class Token(BaseModel): #schema for token returning
    token:str
    token__type:str

class TokenData(BaseModel):
    id:Optional[int]=None
    email:Optional[str]=None



class vote(BaseModel):
    Post_id:int
    direction:int=Field(le=1,ge=0)