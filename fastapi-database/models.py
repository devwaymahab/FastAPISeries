from database import Base
from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import Mapped,mapped_column

class Employee(Base):
    
    __tablename__ = "employees"
    
    id:Mapped[int]=mapped_column(primary_key=True, index=True)
    name:Mapped[str]=mapped_column(String(100))
    department:Mapped[str]=mapped_column(String(100))
    salary:Mapped[int]
    
    