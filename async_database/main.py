from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from sqlalchemy.orm import selectinload,joinedload
from contextlib import asynccontextmanager

from database import get_db, Base,engine
from models import Employee
from schemas import EmployeeCreate,EmployeeResponse

# Base.metadata.create_all(bind=engine)
# await conn.run_sync(Base.metadata.create_all(bind=engine))

async def create_tables():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)


# app = FastAPI()  


# @app.on_event("startup")    
# async def startup():
#     await create_tables()
    
async def lifespan(app:FastAPI):
    await create_tables()
    yield
    
app = FastAPI(lifespan=lifespan)
    

      
@app.get("/employees",response_model=list[EmployeeResponse])
async def get_employees(db:AsyncSession=Depends(get_db)):
    statement = select(Employee)
    result = await db.execute(statement)
    
    employees = result.scalars().all()
    return employees

@app.get("/employees/{employee_id}")
async def get_employee(employee_id:int,db:AsyncSession=Depends(get_db)):
    statement = select(Employee).where(Employee.id==employee_id)
    
    result = await db.execute(statement)
    employee = result.scalars().one_or_none()
    
    if employee is None:
        raise HTTPException(
            status_code=404,
            detail="Employee Not Found"
        )
    return employee

@app.post("/employees",response_model = EmployeeResponse)
async def create_employee(employee:EmployeeCreate,db:AsyncSession=Depends(get_db)):
    new_employee = Employee(
        name=employee.name,
        salary=employee.salary,
        department_id=employee.department_id
    )
    db.add(new_employee)
    await db.commit()
    await db.refresh(new_employee)
    return new_employee

@app.put("/employees/{employee_id}")
async def update_employee(employee_id:int,salary:int,db:AsyncSession=Depends(get_db)):
    statement = select(Employee).where(Employee.id==employee_id)
    
    result = await db.execute(statement)
    
    employee = result.scalars().one_or_none()
    
    if employee is None:
        raise HTTPException(
            status_code=404,
            detail="Employee Not Found"
        )
    
    employee.salary=salary
    await db.commit()
    await db.refresh(employee)
    
    return employee
    
    
@app.delete("/employees/{employee_id}")   
async def delete_employee(employee_id:int,db:AsyncSession=Depends(get_db)):
    statement = select(Employee).where(Employee.id==employee_id)
    result = await db.execute(statement)
    employee = result.scalars().one_or_none()
    
    if employee is None:
        raise HTTPException(
            status_code=404,
            detail="Employee Not Found"
        )
    
    await db.delete(employee)
    await db.commit()
    
    return {
        "message":"Employee Deleted successfully"
    }
    
@app.get("/employees-with-departments")   
async def get_employees_with_departments(db:AsyncSession=Depends(get_db)):
    statement = select(Employee).options(joinedload(Employee.department))
    result = await db.execute(statement)
    
    employees = result.scalars().all()
    return employees


#selct * from employees;
# select * from departments where id in (1,2,3,4)


#joinedload()


# select employees.id,employee.name,employees.salary,departments.id,departments.name,departments.location From Employees LEFT OUTER JOIN departments ON department.id=employees.department_id