from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker, AsyncSession 
from sqlalchemy.orm import declarative_base, DeclarativeBase

# DATABASE_URL = "sqlite+aiosqlite:///./employees.db"
DATABASE_URL = "postgresql+asyncpg://postgres:password@localhost:5432/employees_db"

engine = create_async_engine(
    DATABASE_URL,
    echo=True
    # connect_args={"check_same_thread": False}
)


AsyncSessionLocal = async_sessionmaker(bind=engine,
                            class_=AsyncSession,
                            expire_on_commit=False)

# Base = declarative_base()
class Base(DeclarativeBase):
    pass

# def get_db():
#     db = AsyncSessionLocal()
    
#     try:
#         yield db
#     finally: 
#         db.close()

async def get_db():
    async with AsyncSessionLocal() as session:
        yield session