from fastapi import APIRouter, Depends, status
from  fastapi.exceptions import HTTPException
from pwdlib import PasswordHash
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select

from config.database_config import get_database
from config.table import User

from typing import Annotated
from pydantic import BaseModel, EmailStr
from datetime import datetime


class UserBase(BaseModel):
    username: str
    nickname: str
    email: EmailStr
    
class UserIn(UserBase):
    password: str

  
class UserOut(UserBase):
    pass
  
router = APIRouter(tags=['register'])


password_hash = PasswordHash.recommended()
def get_hash_password(password: str):
    return password_hash.hash(password)


@router.post('/register')
async def register(user_input: UserIn, db: Annotated[AsyncSession, Depends(get_database)]) -> UserOut:
    result = await db.execute(select(User).where(User.username == user_input.username))
    existing = result.scalar_one_or_none()
    if existing:
      raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Username already exists",
        ) 
  
    hash_password = get_hash_password(user_input.password)
    user = User(**user_input.model_dump(exclude={'password'}), hashed_password = hash_password)
    db.add(user)
    return user_input

