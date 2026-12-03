
from fastapi import FastAPI, Depends, HTTPException, Query
from database import engine, Base,SessionLocal, get_db
from sqlalchemy.orm import Session
from schemas import EmployeeCreate, EmployeeUpdate, EmployeePatch
from sqlalchemy import select, or_
from models import Employee

app = FastAPI()

Base.metadata.create_all(bind=engine)

@app.get("/employees")
def get_employees(db:Session = Depends(get_db)):
    #Database operation to get employees
    # employees = db.query(Employee).all() #select * from employees

    # employees = db.scalars(
    #     select(Employee)
    # ).all()
    statement = select(Employee)
    result = db.scalars(statement)
    print(result)
    employees = result.all()
    return employees
    
@app.post("/employees")
def create_employee(employee_data:EmployeeCreate,db:Session = Depends(get_db)):
    employee = Employee(
        id=employee_data.id,
        name=employee_data.name,
        department = employee_data.department,
        salary=employee_data.salary
    )
    db.add(employee)
    db.commit()
    
    db.refresh(employee)
    
    return employee

@app.get("/employees/{employee_id}")
def get_employee(employee_id:int,db:Session = Depends(get_db)):
    # employee = db.query(Employee).filter(Employee.id==employee_id).first()
    statement = select(Employee).where(Employee.id==employee_id)
    #select * from employess where id=101
    print(statement)
    employee = db.scalars(statement).all()
    return employee

@app.get("/employees/depeartment/{department}")
def get_employees_by_dept(department:str,db:Session=Depends(get_db)):
    # employees = db.query(Employee).filter(Employee.department==department).all()
    statement = select(Employee).where(Employee.department==department)
    employees = db.scalars(statement).al()
    #select * from employees where department="IT"
    return employees

# method	Purpose
# .all()	Retrieve all matching records
# .first()	Retrieve first matching record
# .filter()	Apply filtering conditions
# .order_by()	Sort results
# .count()	Count matching records
# .limit()	Limit the number of results
# .one_or_none()	Expect zero or one matching result

# db.query(Employee).order_by(Employee.salary.desc()).all()
# db.query(Employee).filter(
#     Employee.salary > 60000
# ).all()


@app.put("/employees/{employee_id}")
def update_employee(employee_id:int,employee_data:EmployeeUpdate,db: Session=Depends(get_db)):
    
    # employee = db.get(Employee,employee_id)
    statement = select(Employee).where(Employee.id==employee_id)
    employee = db.scalars(statement).first()
    if employee is None:
        raise HTTPException(
            status_code=404,
            detail="Employee Not Found"
        )
    employee.name = employee_data.name
    employee.department = employee_data.department
    employee.salary = employee_data.salary
    
    db.commit()
    db.refresh(employee)
    return employee

@app.patch("/employees/{employee_id}")
def patch_employee(employee_id:int,employee_data:EmployeePatch,db:Session=Depends(get_db)):
    # employee = db.get(Employee,employee_id)
    statement = select(Employee).where(Employee.id==employee_id)
    employee = db.scalars(statement).first()
    if employee is None:
        raise HTTPException(
            status_code=404,
            detail="Employee Not Found"
        )
    update_data = employee_data.model_dump(exclude_unset=True)
    
    for key,value in update_data.items():
        setattr(employee,key,value)
    db.commit()
    db.refresh(employee)
    return employee


@app.delete("/employees/{employee_id}")
def delete_employee(employee_id:int,db:Session=Depends(get_db)):
    
    # employee = db.get(Employee,employee_id)
    statement = select(Employee).where(Employee.id==employee_id)
    employee = db.scalars(statement).first()
    if employee is None:
        raise HTTPException(
            status_code=404,
            detail="Employee Not Found"
        )
    db.delete(employee)
    db.commit()
    return {
        "message":"Employee Deleted Successfully"
    }

#FILTERING



@app.get("/employees-filter/filter")
def filter_employee(salary:int,db:Session=Depends(get_db)):
    
    statement = select(Employee).where(Employee.salary>salary)
    # ==,!=,>,<,>=,<=
    employees = db.scalars(statement).all()
    return employees


#select * from employees where department="IT" and salary>60000



@app.get("/employees-filter-and-or/filter")
def filter_employee_and_or(department:str,salary:int,db:Session=Depends(get_db)):
    
    # statement = select(Employee).where(Employee.department==department,Employee.salary>salary)
    statement = select(Employee).where(or_(Employee.department==department,Employee.salary>salary))
    # ==,!=,>,<,>=,<=
    employees = db.scalars(statement).all()
    return employees

@app.get("/employees-filter-others")
def filter_employee_others(db:Session=Depends(get_db)):
    # statement = select(Employee).where(
    #     Employee.department.in_(["IT","HR","Finance"])
    # )
    statement = select(Employee).where(Employee.name.ilike("ra%"))
    employees = db.scalars(statement).all()
    return employees


@app.get("/employees-multi-filter")
def multi_filter_employees(department:str|None = None,
                           min_salary:int|None=None,
                           max_salary:int|None = None,
                           db:Session = Depends(get_db)):
    statement = select(Employee)
    
    #filter By Dept
    if department is not None:
        statement = statement.where(Employee.department==department)
        
    #filter by min_sal
    if min_salary is not None:
        statement = statement.where(Employee.salary>=min_salary)
        
    #filter by max_sal
    if max_salary is not None:
        statement = statement.where(Employee.salary<=max_salary)
    
    #execute query
    employees = db.scalars(statement).all()
    return employees
        
@app.get("/order-by-employees")
def employee_order_by(db:Session=Depends(get_db)):
    statement = select(Employee).order_by(Employee.name.desc())
    employees = db.scalars(statement).all()
    return employees

@app.get("/sort-employees")
def sort_employees(
    sort_by:str = Query(default="id"),
    order:str = Query(default="asc"),
    db:Session = Depends(get_db)
):
    #Allowed columns
    sort_columns = {
        "id": Employee.id,
        "name":Employee.name,
        "department":Employee.department,
        "salary":Employee.salary
    }
    
    if sort_by not in sort_columns:
        raise HTTPException(
            status_code = 400,
            detail = "Invalid sort column"
        )
        
    if order not in ["asc","desc"]:
        raise HTTPException(
                status_code = 400,
                detail = "Order must be asc or desc"
            ) 
        
    column = sort_columns[sort_by]
    
    if order == "asc":
        statement = select(Employee).order_by(column.asc())
    else:
        statement = select(Employee).order_by(column.desc())
        
    employees = db.scalars(statement).all()
    return employees
    
    
@app.get("/limit-offset")
def limit_offset_example(db:Session = Depends(get_db)) :
    
    statement = select(Employee).offset(3).limit(3)
    employees = db.scalars(statement).all()
    return employees
    
    
@app.get("/pagination-employees")
def pagenate_employees(
    page:int = Query(
        default=1,
        ge=1
    ),
    page_size:int = Query(
        default=3,
        ge=1,
        le=100
    ),
    db:Session = Depends(get_db)
):
    
    #calculate offset
    offset = (page-1)*page_size
    
    statement = select(Employee).order_by(Employee.id).offset(offset).limit(page_size)
    employees = db.scalars(statement).all()
    return employees
    


#IT
#>50000
#highest to lowest (desc)
#page-size=3
# select * from employees where department='IT' AND saalry>50000 ORDER BY salary DESC LIMIT 3 OFFSET 0;



@app.get("/search-employees")
def search_employees(
 department:str|None = None,
 min_salary:int|None = Query(
     default=None,
     ge=0
 ),
 sort_order:str = Query(
     default="asc"
 ),
 page:int=Query(
     default=1,
     ge=1
 ),
 page_size:int = Query(
     default=3,
     ge=1
 ),
 db:Session = Depends(get_db)
):
    
    if sort_order not in ["asc","desc"]:
        raise HTTPException(
                status_code = 400,
                detail = "Order must be asc or desc"
            ) 
    
    statement = select(Employee)
    
    if department is not None:
        statement = statement.where(
            Employee.department==department
        )
    if min_salary is not None:
        statement = statement.where(
            Employee.salary>=min_salary
        )
        
    #Apply ordering
    if sort_order=="asc":
        statement = statement.order_by(
            Employee.salary.asc()
        )
    else:
        statement = statement.order_by(
                    Employee.salary.desc()
                )
    #pagination
    offset = (page-1)*page_size
    
    statement = statement.offset(offset).limit(page_size)
    
    employees = db.scalars(statement).all()
    
    return employees
    
    


# GET
# RETREIVE
# POST
# PUT
# PATCH
# DELETE

# CRUD - CREATE, RETRIVE, UPDATE, DELETE

# select()-it is used to construct SQL QUERY
# scalars() - it is used to execute DQL Query
# where() - it is used to filter the records based on conditions


# ORDER BY
#1. Ascending Order
#2. Descending Order

# select * from employees order by salary asc;


#PAGINATION
# 50000
# 1.Huge API response 
# 2. many records retrieve from database
#3. huge data transfer via network
#4. frontend has to process more data
#5.users may get unwanted records

#10employees per page
#100 total employee
#10pages = 10*10=100
#page1-> 1-10
#page2-> 11-20
#page3-> 21-30



#LIMIT - select * from employees LIMIT 3;
# statement = select(Employee).limit(3)

#OFFSET 
# select * from employees LIMIT 3 OFFSET 3;
# statement = select(Employee).offset(3).limit(3)

#page,page_size
#/employee/pagination?page=1&page_size=3

# offset = (page-1)*page_size
# offset = (1-1)*3=0
# page=2&page_size=3
#offset=1*3=3
#page=3&page_size=3
#offset = 2*3=6