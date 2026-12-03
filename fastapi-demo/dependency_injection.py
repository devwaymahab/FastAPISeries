from fastapi import FastAPI, Body, HTTPException, status, Path, Query, Request

from fastapi.responses import JSONResponse
from schemas import EmployeeCreate
from exceptions import EmployeeIDAlreadyExists,EmployeeNotFoundException
from exception_handlers import register_exception_handler

app = FastAPI()
register_exception_handler(app)



employees = [
    {
        "id": 101,
        "name": "Ravi",
        "department": "IT",
        "salary": 60000,
        "email": "ravi@example.com",
        "password": "ravi123"
    },
    {
        "id": 102,
        "name": "Sita",
        "department": "HR",
        "salary": 50000,
        "email": "sita@example.com",
        "password": "sita123"
    },
    {
        "id": 103,
        "name": "Kiran",
        "department": "IT",
        "salary": 70000,
        "email": "kiran@example.com",
        "password": "kiran123"
    },
    {
        "id": 104,
        "name": "Priya",
        "department": "Finance",
        "salary": 55000,
        "email": "priya@example.com",
        "password": "priya123"
    },
    {
        "id": 105,
        "name": "Arjun",
        "department": "IT",
        "salary": 65000,
        "email": "arjun@example.com",
        "password": "arjun123"
    },
    {
        "id": 106,
        "name": "Lakshmi",
        "department": "HR",
        "salary": 48000,
        "email": "lakshmi@example.com",
        "password": "lakshmi123"
    },
    {
        "id": 107,
        "name": "Rahul",
        "department": "Finance",
        "salary": 75000,
        "email": "rahul@example.com",
        "password": "rahul123"
    },
    {
        "id": 108,
        "name": "Anjali",
        "department": "IT",
        "salary": 58000,
        "email": "anjali@example.com",
        "password": "anjali123"
    },
    {
        "id": 109,
        "name": "Vijay",
        "department": "Sales",
        "salary": 52000,
        "email": "vijay@example.com",
        "password": "vijay123"
    },
    {
        "id": 110,
        "name": "Meena",
        "department": "Sales",
        "salary": 62000,
        "email": "meena@example.com",
        "password": "meena123"
    }
]


def get_employee(emp_id:int):
    for emp in employees:
        if emp["id"] == emp_id:
            return emp
    raise EmployeeNotFoundException(emp_id)

from fastapi import Depends

@app.get("/employees/{emp_id}")
def get_employee_by_id(employee=Depends(get_employee)):
    return employee

@app.put("/employees")
def update_employee(employee=Depends(get_employee)):

    employee["name"] = "Updated Name"

    return employee


@app.delete("/employees/{employee_id}")
def delete_employee(employee=Depends(get_employee)):


    employees.remove(employee)

    return {"message": "Employee deleted"}
  


# @app.post("/employees")
# def create_employee(employee: EmployeeCreate):
    
#     for emp in employees:
            
#         if emp["id"] == employee.id:

#             raise EmployeeIDAlreadyExists(employee.id)
    
#     employee=employee.model_dump()
#     employees.append(employee)
#     return JSONResponse(
#         content={
#             "message": "Employee created successfully",
#             "employee": employee
#         },
#         status_code=201
#     )
    
    
#Repeating Pagination Logic


def get_pagination(start:int=Query(0,ge=0), limit:int=Query(10,ge=1,le=100)):
    return {
        "start":start,
        "limit": limit
    }


@app.get("/employees-by-page")
def get_employees_by_pagination(pagination:dict=Depends(get_pagination)):
    start = pagination["start"]
    limit = pagination["limit"]
    return employees[start:start+limit]

@app.get("/employees/department/{department}")
def get_employees_by_department(department:str,pagination:dict=Depends(get_pagination)):
    result=[]
    start = pagination["start"]
    limit = pagination["limit"]
    for emp in employees:
        if emp["department"]==department:
            result.append(emp)
            
    return result[start:start+limit]
            

@app.get("/employees-by-salary")
def get_employees_by_salary(min_salary:int,pagination:dict=Depends(get_pagination)):
    result=[]
    start = pagination["start"]
    limit = pagination["limit"]
    for emp in employees:
        if emp["salary"]>=min_salary:
            result.append(emp)
            
    return result[start:start+limit]



from fastapi import Header

def get_current_user(
    emp_id:int=Header(...,alias="X-Employee-ID")
):
    for emp in employees:
        if emp["id"]==emp_id:
            return emp
        
    raise HTTPException(
        status_code=401,
        detail="Invalid Employee"
    )
    

@app.get("/my-profile")
def my_profile(current_user:dict=Depends(get_current_user)):#Ellipsis object.
    return current_user


#authorization
# Ravi(101)-admin
# Sita(102)-Normal employee
# Kiran(103)-Manage
employee_roles={
    101:"admin",
    102:"employee",
    103:"manager",
    104:"employee",
    105:"employee",
    106:"employee",
    107:"employee",
    108:"employee",
    109:"employee",
    110:"employee",
}


def get_current_admin(current_user:dict=Depends(get_current_user)):
    role = employee_roles.get(int(current_user["id"]))
    if role!="admin":
        raise HTTPException(
            status_code=403,
            detail="Admin access required"
        )
    return current_user

@app.post("/employees")
def create_employee(employee: EmployeeCreate,admin=Depends(get_current_admin)):
    

    for emp in employees:
            
        if emp["id"] == employee.id:

            raise EmployeeIDAlreadyExists(employee.id)
    
    employee=employee.model_dump()
    employees.append(employee)
    return JSONResponse(
        content={
            "message": "Employee created successfully",
            "employee": employee
        },
        status_code=201
    )


#employees - IT,HR,Finance
#get_it_employees()
#get_hr_employees()
#get_finance_employees()


class DepartmentFilter:
    # def __init__(self,department:str):
    #     self.department=department
        
    def __call__(self,department:str=Query(...)):
        result=[]
        for emp in employees:
            if emp["department"].lower()==department.lower():
                result.append(emp)
        return result
    
# it_filter= DepartmentFilter("IT")
# hr_filter=DepartmentFilter("HR")
# finance_filter=DepartmentFilter("FINANCE")

# @app.get("/it")
# def get_it_employees(result=Depends(it_filter)):
#     return result

# @app.get("/hr")
# def get_hr_employees(result=Depends(hr_filter)):
#     return result

# @app.get("/finance")
# def get_finance_employees(result=Depends(finance_filter)):
#     return result

department_filter=DepartmentFilter()

@app.get("/filter-by-dept")
def filter_by_dept(result=Depends(department_filter)):
    return result




# What are Dependency Overrides?

# Dependency Override means replacing an existing dependency with a different dependency without modifying the original endpoint.



@app.get("/profile")
def get_profile(user=Depends(get_current_user)):
    return user
