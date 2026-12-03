from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.orm import declarative_base

# DATABASE_URL = "sqlite:///./employees.db"
DATABASE_URL = "postgresql+psycopg://postgres:password@localhost:5432/employees_db"

engine = create_engine(
    DATABASE_URL,
    # connect_args={"check_same_thread": False}
)


SessionLocal = sessionmaker(bind=engine,
                            autocommit=False,
                            autoflush=False)

Base = declarative_base()

def get_db():
    db = SessionLocal()
    
    try:
        yield db
    finally: 
        db.close()