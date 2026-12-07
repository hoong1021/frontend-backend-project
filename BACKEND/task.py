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

router = APIRouter(prefix='/task', tags=['task'])

@router.get('/me')
async def get_user_task(user: Annotated[User, Depends(get_current_user)], db: Annotated[AsyncSession, Depends(get_database)]):
  result = await db.execute(select(Task).where(Task.user_id == user.id))
  task = result.scalars().all()
  return task

@router.post('/save')
async def save_task(task: NewTask, user: Annotated[User, Depends(get_current_user)], db: Annotated[AsyncSession, Depends(get_database)]):
    user_id = user.id
    new_task = Task(user_id = user_id, **task.model_dump())
    db.add(new_task)
    return {'messages': 'success'}
    
@router.put('/edit/{user_id}')
async def edit_user_task():
  pass

@router.post('/delete/{user_id}')
async def delete_user_task():
  pass
  