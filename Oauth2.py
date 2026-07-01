from jose import jwt, JWTError
from datetime import datetime, timedelta, timezone
import schemas
from fastapi.security import OAuth2PasswordBearer
from fastapi import Depends,HTTPException,status
from config import settings

import database
from sqlalchemy.orm import Session
import models as model


oauth2_schema=OAuth2PasswordBearer(tokenUrl="login")   #name of the route where you have taken inputs



def create_access_token(data:dict):
    payload=data.copy()
    expire=datetime.now(timezone.utc) + timedelta(minutes=settings.access_token_expiration_minute)
    payload.update({"exp":expire})
    token=jwt.encode(payload,settings.secret_key,algorithm=settings.algorithm)
    print("Generated token:",token)
    return token


def verify_Access_token(token:str,credential_exception):
    try:
        payload=jwt.decode(token,settings.secret_key,algorithms=[settings.algorithm])
        u_id:str=payload.get("user_id")
        u_email:str=payload.get("user_email")
        if u_id is None:
            raise credential_exception
        token_data=schemas.TokenData(id=u_id,email=u_email)
    except JWTError as e:
        print("JWT: ",e)
        raise credential_exception
    return token_data # object of TokenData , not an Integer
    



def get_current_user(token:str=Depends(oauth2_schema) , db:Session=Depends(database.get_db)):
    credentials_Exception=HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, 
                                        detail="Invalid Token",headers={"WWW-Authenticate":"Bearer"})
    
    token= verify_Access_token(token,credentials_Exception) #object of TokenData type

    print(f"decoded token info -> id:{token.id} email:{token.email}")

    user=db.query(model.User).filter(model.User.id==token.id).first()

    return user
