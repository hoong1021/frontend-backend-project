from fastapi import FastAPI, Depends, status, APIRouter
from fastapi.security import OAuth2PasswordRequestForm, OAuth2PasswordBearer
from fastapi.exceptions import HTTPException
from pydantic import BaseModel, EmailStr
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from pwdlib import PasswordHash
import jwt
from jwt.exceptions import InvalidTokenError
from typing import Annotated
from datetime import UTC, timedelta, datetime

from config.database_config import get_database
from config.table import User

import os
from dotenv import load_dotenv
load_dotenv()

class user_data(BaseModel):
  id: int
  username: str
  email: EmailStr
  
  
router = APIRouter(tags=['token'])

SECRET_KEY = os.environ.get('SECRET_KEY')
ALGORITHM = 'HS256'
ACCESS_TOKEN_EXPIRE = timedelta(minutes=30)


oauth2_schema = OAuth2PasswordBearer(tokenUrl='token')

password_hash = PasswordHash.recommended()
DUMMY_HASHED = password_hash.hash('dummypassword')

def verify_password(plain_password: str, hashed_password: str):
    return password_hash.verify(plain_password, hashed_password) 


def create_access_token(data: dict, expires: timedelta):
    to_encode = data.copy()
    to_encode.update({'exp': datetime.now(UTC) + expires})
    access_token = jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)
    return access_token


@router.post('/token')
async def token(form_data: Annotated[OAuth2PasswordRequestForm, Depends(OAuth2PasswordRequestForm)], db: Annotated[AsyncSession, Depends(get_database)]):
    result = await db.execute(select(User).where(User.username == form_data.username))

    user = result.scalar_one_or_none()
    if not user:
        verify_password(form_data.password, DUMMY_HASHED)
        raise HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail='Incorrect username or password',
        headers={'WWW-Authenticate': 'Bearer'}
        )
        
    password = verify_password(form_data.password, user.hashed_password)
    if not password:
        raise HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail='Incorrect username or password',
        headers={'WWW-Authenticate': 'Bearer'}
        )

    access_token = create_access_token({'sub': str(user.id)}, ACCESS_TOKEN_EXPIRE)
    return {'access_token': access_token, 'token_type': 'bearer'}
    
    
    
@router.get('/user/me')
async def get_current_user(token: Annotated[str, Depends(oauth2_schema)], db: Annotated[AsyncSession, Depends(get_database)]) -> user_data:
    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Could not validate credentials",
        headers={"WWW-Authenticate": "Bearer"},
    )
    
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        user_id = int(payload.get('sub'))
        if user_id is None:
            raise credentials_exception
        
    except InvalidTokenError:
        raise credentials_exception
        
    result = await db.execute(select(User).where(User.id == user_id))
    current_user = result.scalar_one_or_none()
    if current_user is None:
        raise credentials_exception
    return current_user
        
        

        
        
        
    
    
  
  

