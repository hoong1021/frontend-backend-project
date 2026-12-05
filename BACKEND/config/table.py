from sqlalchemy.orm import DeclarativeBase, mapped_column, Mapped
from sqlalchemy import String, Integer, Float, DateTime, Enum, func, ForeignKey
from typing import Optional
from datetime import datetime
from pydantic import EmailStr

class Base(DeclarativeBase):
  pass

class User(Base):
  __tablename__ = 'user'
  
  id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True, comment="UserID")
  username: Mapped[str] = mapped_column(String(50), unique=True, nullable=False, comment="UserName")
  nickname: Mapped[Optional[str]] = mapped_column(String(50), comment="NickName")
  hashed_password: Mapped[str] = mapped_column(String(255), nullable=False, comment="HashPass")
  email: Mapped[EmailStr] = mapped_column(String(255), nullable=False, comment="Email")
  created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.now(), server_default=func.now(), comment="CreateTime")
  updated_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.now(), onupdate=datetime.now(),  server_default=func.now(), comment="UpdateTime")



class Task(Base):
  __tablename__ = 'task'
  
  id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True, comment='TaskID')
  user_id: Mapped[int] = mapped_column(Integer, ForeignKey(User.id), nullable=False, comment='UserID')
  title: Mapped[str] = mapped_column(String(255), nullable=False, comment='Title')
  description: Mapped[str] = mapped_column(String(255), nullable=False, comment='Description')
  created_at: Mapped[datetime] = mapped_column(String(255), nullable=False, default=datetime.now(), comment='CreateTime')
  
  
  
  
from config.database_config import async_engine
async def create_table():
  async with async_engine.begin() as conn:
    await conn.run_sync(Base.metadata.create_all)
  