from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession, async_sessionmaker
ASYNC_DATABASES_URL = 'mysql+aiomysql://root:522071@localhost:3306/fastapi?charset=utf8mb4'

async_engine = create_async_engine(
  ASYNC_DATABASES_URL,
  echo = True,
  pool_size = 10,
  max_overflow = 20
)

async_session = async_sessionmaker(
  bind = async_engine,
  class_= AsyncSession,
  expire_on_commit=True
)

async def get_database():
  async with async_session() as session:
    try:
      yield session
      await session.commit()
    except Exception:
      await session.rollback()
      raise
    finally:
      await session.close()
