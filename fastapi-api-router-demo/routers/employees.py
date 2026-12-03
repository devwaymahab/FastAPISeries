from fastapi import APIRouter, HTTPException, Depends
from dependencies.auth import verify_token

router = APIRouter(
    prefix="/employees",
    tags=["Employees"],
    dependencies=[Depends(verify_token)]
)


# Employee Data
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

# 1. GET ALL EMPLOYEES
@router.get("/")
def get_employees():
    return employees

# 2. GET EMPLOYEE BY ID
@router.get("/{employee_id}")
def get_employee(employee_id: int):

    for employee in employees:
        if employee["id"] == employee_id:
            return employee

    raise HTTPException(
        status_code=404,
        detail="Employee not found"
    )
    
# 3. CREATE EMPLOYEE
@router.post("/")
def create_employee(employee: dict):

    for emp in employees:
        if emp["id"] == employee["id"]:
            raise HTTPException(
                status_code=409,
                detail="Employee ID already exists"
            )

    employees.append(employee)

    return {
        "message": "Employee created successfully",
        "employee": employee
    }


# 4. UPDATE EMPLOYEE
@router.put("/{employee_id}")
def update_employee(employee_id: int, updated_data: dict):

    for employee in employees:

        if employee["id"] == employee_id:

            employee["name"] = updated_data.get(
                "name", employee["name"]
            )

            employee["department"] = updated_data.get(
                "department", employee["department"]
            )

            employee["salary"] = updated_data.get(
                "salary", employee["salary"]
            )

            return {
                "message": "Employee updated successfully",
                "employee": employee
            }

    raise HTTPException(
        status_code=404,
        detail="Employee not found"
    )
    
# 5. DELETE EMPLOYEE
@router.delete("/{employee_id}")
def delete_employee(employee_id: int):

    for employee in employees:

        if employee["id"] == employee_id:

            employees.remove(employee)

            return {
                "message": "Employee deleted successfully"
            }

    raise HTTPException(
        status_code=404,
        detail="Employee not found"
    )