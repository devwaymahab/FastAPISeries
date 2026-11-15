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






@app.get("/employees/{emp_id}")
def get_employee(emp_id: int):
    for emp in employees:
        if emp["id"] == emp_id:
            return emp
    raise EmployeeNotFoundException(emp_id)
    
# HTTPException – FastAPI's built-in exception class.
# raise – Raises an exception and stops the current execution.
# status_code – HTTP status code returned to the client.
# detail – Error message returned to the client.




@app.post("/employees")
def create_employee(employee: EmployeeCreate):
    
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
    
    

    
# Custom Exception Classes
# - Employee does not exist.
# - Employee is already registered.
# - Employee salary is invalid.
# - Employee cannot be deleted.

# raise HTTPException(
#     status_code=404,
#     detail="Employee not found"
# )


# Standardizing API Error Responses
# {
#     "detail": "Employee not found"
# }

# {
#     "error": "Invalid salary"
# }

# {
#     "message": "Department not found"
# }


# {
#     "success": false,
#     "error_code": "EMPLOYEE_NOT_FOUND",
#     "message": "Employee with ID 999 not found",
#     "path": "/employees/999"
# }


# Handling Unexpected Exceptions (500 Internal Server Error)

@app.get("/test-error")
def test_error():

    result = 10 / 0

    return {"result": result}