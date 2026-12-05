from fastapi import APIRouter, Depends, status
from fastapi.exceptions import HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from pydantic import BaseModel

from typing import Annotated

from config.database_config import get_database
from config.table import User, Task
from BACKEND.jwt_token import get_current_user



class NewTask(BaseModel):
    title: str
    description: str

router = APIRouter()

@router.post('/save')
async def save_task(task: NewTask, user: Annotated[User, Depends(get_current_user)], db: Annotated[AsyncSession, Depends(get_database)]):
    user_id = user.id
    new_task = Task(user_id = user_id, **task.model_dump())
    db.add(new_task)
    return {'messages': 'success'}
    
  