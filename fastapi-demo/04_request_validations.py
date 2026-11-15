from fastapi import FastAPI, Body, HTTPException, status, Path, Query

app = FastAPI()


employees = [
    {"id": 101, "name": "Ravi", "department": "IT", "salary": 60000},
    {"id": 102, "name": "Sita", "department": "HR", "salary": 50000},
    {"id": 103, "name": "Kiran", "department": "IT", "salary": 70000},
    {"id": 104, "name": "Priya", "department": "Finance", "salary": 55000},
    {"id": 105, "name": "Arjun", "department": "IT", "salary": 65000},
    {"id": 106, "name": "Lakshmi", "department": "HR", "salary": 48000},
    {"id": 107, "name": "Rahul", "department": "Finance", "salary": 75000},
    {"id": 108, "name": "Anjali", "department": "IT", "salary": 58000},
    {"id": 109, "name": "Vijay", "department": "Sales", "salary": 52000},
    {"id": 110, "name": "Meena", "department": "Sales", "salary": 62000}
]
from pydantic import BaseModel, Field, field_validator, EmailStr
from typing import Annotated

projectName = Annotated[str,Field(min_length=3,max_length=50)]

class ContactDetails(BaseModel):
    phone: str
    email: EmailStr

class Address(BaseModel):
    city: str
    pincode: str = Field(
        pattern=r"^\d{6}$"
    )



class EmployeeCreate(BaseModel):
    id: int = Field(gt=0,strict=True)
    name: str = Field(min_length=3,max_length=50)
    department: str
    salary: int = Field(
        ge=0,
        le=1000000,
        title="Employee Salary",
        description="Annual employee salary in INR",
        examples=[60000,80000],
        strict=True
    )
    projects: list[projectName] = Field(
        default_factory=list,
        max_length=5
    )
    contact: ContactDetails
    address: Address
    
    @field_validator("department")
    @classmethod
    def validate_department(cls,value):
        allowed_departments = ["HR","Sales","IT","Finance"]
        if value not in allowed_departments:
            raise ValueError("Invalid department")
        return value
        

class EmployeeUpdate(BaseModel):

    name: str = Field(min_length=3)

    department: str

    salary: int = Field(ge=0)


@app.get("/employees")
def get_employees():
    return employees

@app.post("/employees")
def create_employee(employee: EmployeeCreate):
    employees.append(employee)
    return employee

@app.put("/employees/{employee_id}")
def update_employee(employee_id:int, employee_data:EmployeeUpdate):
    for employee in employees:
        if employee["id"] == employee_id:
            employee.update(employee_data)
            return employee
    
    raise HTTPException(
        status_code=404,
        detail="Employee not found"
    )


class EmployeeBasic(BaseModel):
    id: int = Field(gt=0,strict=True)
    name: str = Field(min_length=3,max_length=50)
    department: str
    salary: int = Field(
        ge=0,
        le=1000000,
        title="Employee Salary",
        description="Annual employee salary in INR",
        examples=[60000,80000],
        strict=True
    )

# {
#     "id": 111,
#     "name": "Mahesh",
#     "department": "IT",
#     "salary": 65000
# } 

# {
#     "employee": {
#         "id": 111,
#         "name": "Mahesh",
#         "department": "IT",
#         "salary": 65000
#     }
# }

    

@app.post("/employees/create")
def create_employee_with_department(department:str,employee_data:EmployeeBasic):
    if employee_data.department.lower() != department.lower():
        raise HTTPException(
            status_code=400,
            detail="Department mismatch"
        )
    if any(emp["id"]==employee_data.id for emp in employees):
        raise HTTPException(
            status_code=409,
            detail="Employee ID already exists"
        )
    employees.append(employee_data)
    return employee_data


@app.post("/employees/with-address")
def create_employee_with_address(
    employee: EmployeeBasic,
    address: Address
):
    if any(emp["id"]==employee.id for emp in employees):
        raise HTTPException(
            status_code=409,
            detail="Employee ID already exists"
        )
    employee_data = employee.model_dump()
    employee_data["address"]=address.model_dump()
    employees.append(employee_data)
    return employee_data
    

@app.post("/employees/embedded")
def create_employee_embedded(employee: EmployeeBasic = Body(embed=True)):
    if any(emp["id"] == employee.id for emp in employees):

        raise HTTPException(
            status_code=409,
            detail="Employee ID already exists"
        )
    employee_data = employee.model_dump()
    employees.append(employee_data)
    return employee_data





# 1. Imports and FastAPI initialization
# 2. Existing employee data
# 3. Request Body - First Attempt (dict)
# 4. Pydantic BaseModel
# 5. Required, Optional and Default Fields
# 6. Field Validation and Constraints
# 7. Strict Type Validation
# 8. List Validation
# 9. Nested Request Models
# 10. Custom Field Validation
# 11. 422 Validation Errors
# 12. Body + Path Parameters
# 13. Body + Query Parameters
# 14. Multiple Body Parameters
# 15. Embedded Request Body