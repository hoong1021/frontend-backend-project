from fastapi import APIRouter, Depends, status
from fastapi.exceptions import HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from pydantic import BaseModel

from typing import Annotated

from config.database_config import get_database
from config.table import User, Task



class NewTask(BaseModel):
  username: str
  title: str
  description: str

router = APIRouter()

@router.post('/save')
async def save_task(task: NewTask, db: Annotated[AsyncSession, Depends(get_database)]):
  result = await db.execute(select(User).where(User.username == task.username))
  user = result.scalar_one_or_none()
  if user is None:
    raise HTTPException(
      status_code=status.HTTP_400_BAD_REQUEST,
      detail = 'User Not Found'
    )
    
  user_id = user.id
  new_task = Task(user_id = user_id, **task.model_dump(exclude={'username'}))
  db.add(new_task)
  
  return {'messages': 'success'}
    
  