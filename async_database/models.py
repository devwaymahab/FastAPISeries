from database import Base
from sqlalchemy import Column, Integer, String,ForeignKey, Table
from sqlalchemy.orm import Mapped,mapped_column, relationship



employee_projects = Table(
    'employee_projects',
    Base.metadata,
    Column(
        "employee_id",
        ForeignKey(
            "employees.id",
            ondelete="CASCADE",
            primary_key=True
        )
    ),
    Column(
        "project_id",
        ForeignKey(
            "projects.id",
            ondelete="CASCADE",
            primary_key=True
        )
    )
) 
class Employee(Base):
    
    __tablename__ = "employees"
    
    id:Mapped[int]=mapped_column(primary_key=True, index=True)
    name:Mapped[str]=mapped_column(String(100))
    salary:Mapped[int]
    department_id:Mapped[int|None] = mapped_column(
        ForeignKey("departments.id"),
        nullable=True
    )
    
    department:Mapped["Department"]=relationship(
        back_populates="employees"
    )
    profile:Mapped["EmployeeProfile"]=relationship(
        back_populates="employee",
        uselist=False,
        cascade="all, delete-orphan"
    )
    projects:Mapped[list["Project"]] = relationship(
        secondary=employee_projects,
        back_populates="employees"
    )
    
    

class Department(Base):
    __tablename__ = "departments"
    
    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    name:Mapped[str]=mapped_column(String(100))
    location:Mapped[str]=mapped_column(String(100))
    
    
    employees: Mapped[list["Employee"]] = relationship(
        back_populates = "department"
    )
    
    
    
class EmployeeProfile(Base):
    __tablename__="employee_profiles"
    
    id:Mapped[int] = mapped_column(primary_key=True)
    
    phone:Mapped[str] = mapped_column(String(15))
    
    address:Mapped[str] = mapped_column(String(200))
    
    employee_id:Mapped[int] = mapped_column(
        ForeignKey("employees.id",ondelete="CASCADE"),
        unique=True
    )
    
    employee:Mapped["Employee"] = relationship(
        back_populates="profile"
    )
    

   
class Project(Base):
    __tablename__="projects"
    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(100))
    
    employees:Mapped[list["Employee"]] = relationship(
        secondary=employee_projects,
        back_populates="projects"
    )
    
    
class Test(Base):
    __tablename__="testtable"
    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(100))
   
class Test1(Base):
    __tablename__="testtable1"
    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(100))
 