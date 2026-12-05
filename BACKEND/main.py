from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from config.table import create_table
from contextlib import asynccontextmanager

from BACKEND import jwt_token, register, task


@asynccontextmanager
async def lifespan(app: FastAPI):
  print('Server Start')
  await create_table()
  yield
  print('Server Close')
  
  
app = FastAPI(lifespan=lifespan)

app.add_middleware(
CORSMiddleware,
  allow_origins=["*"],                
  allow_credentials=True,             
  allow_methods=["*"],  
  allow_headers=["*"] 
)

app.include_router(register.router)
app.include_router(jwt_token.router)
app.include_router(task.router)