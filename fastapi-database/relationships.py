from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session, selectinload
from sqlalchemy import select
from database import get_db
from models import Department,Employee, EmployeeProfile, Project
from schemas import DepartmentCreate, ProfileCreate, ProjectCreate


router = APIRouter(
    prefix="/relationships",
    tags=["Relationships"]
)


@router.post("/departments")
def create_department(
    department_data: DepartmentCreate,
    db:Session = Depends(get_db)
):
    new_department = Department(
        name=department_data.name,
        location=department_data.location
    )
    db.add(new_department)
    db.commit()
    db.refresh(new_department)
    
    return new_department


#Assign Employees to Department

@router.put("/employees/{employee_id}/department/{department_id}")
def assign_department(
    employee_id:int,
    department_id:int,
    db:Session = Depends(get_db)
):
    employee = db.get(Employee,employee_id)
    if not employee:
        raise HTTPException(
            status=404,
            detail="Employee Not Found"
        )
        
    department = db.get(Department,department_id)
    
    if not department:
        raise HTTPException(
            status_code=404,
            detail="Department not found"
        )
        
    employee.department = department
    
    db.commit()
    db.refresh(employee)
    
    return {
        "message":"Department assigned successfully",
        "employee":employee.name,
        "department": department.name
    }
    
@router.get("/departments/{department_id}") 
def get_department(department_id:int,db:Session=Depends(get_db)):
    statement = select(Department).options(selectinload(Department.employees)).where(
        Department.id==department_id
    )
    department = db.scalars(statement).first()
    
    if not department:
        raise HTTPException(
            status_code=404,
            detail="Department Not Found"
        )
    employees_list=[]
    for eachemp in department.employees:
        employees_list.append(
            {
                "id":eachemp.id,
                "name":eachemp.name,
                "salary":eachemp.salary
            }
        )
    return {
        "id":department.id,
        "name":department.name,
        "location":department.location,
        "employees":employees_list
    }
    
@router.get("/employees/{employee_id}")  
def get_employee_department(employee_id:int,db:Session=Depends(get_db)):
    statement = select(Employee).options(selectinload(Employee.department)).where(Employee.id==employee_id)
    employee = db.scalars(statement).first()
    
    if not employee:
        raise HTTPException(
                status_code=404,
                detail="Employee Not Found"
            )
        
    if not employee.department:
        raise HTTPException(
                status_code=404,
                detail="Department Not Assigned"
            )
        
    return {
        "employee":employee.name,
        "department":employee.department.name,
        "location":employee.department.location
    }
    
@router.post("/employees/{employee_id}/profile")
def create_employee_profile(employee_id:int,profile:ProfileCreate,db:Session=Depends(get_db)):
    employee = db.get(Employee,employee_id)
    if not employee:
        raise HTTPException(
                status_code=404,
                detail="Employee Not Found"
            )
    if employee.profile:
        raise HTTPException(
                status_code=400,
                detail="Profile already exists"
            )
    new_profile = EmployeeProfile(
        phone=profile.phone,
        address=profile.address,
        employee=employee
    )
    db.add(new_profile)
    db.commit()
    db.refresh(new_profile)
    
    return {
        "message":"Profile created successfully",
        "employee": employee.name,
        "profile": {
            "phone": new_profile.phone,
            "address": new_profile.address
        }
    }

@router.get("/employees/{employee_id}/profile") 
def get_employee_profile(employee_id:int,db:Session=Depends(get_db)):
    statement = select(Employee).options(selectinload(Employee.profile)).where(Employee.id==employee_id)
    employee = db.scalars(statement).first()
    if not employee:
        raise HTTPException(
                status_code=404,
                detail="Employee Not Found"
            )
    if not employee.profile:
        raise HTTPException(
                status_code=404,
                detail="Employee Profile Not Found"
            )
        
    return {
        "employee": employee.name,
        "phone": employee.profile.phone,
        "address": employee.profile.address
    }
@router.post("/projects")    
def create_project(project: ProjectCreate,db:Session=Depends(get_db)):
    new_project = Project(**project.model_dump())
    db.add(new_project)
    db.commit()
    db.refresh(new_project)
    
    return new_project

@router.put("/projects/{project_id}/employees/{employee_id}")
def assign_employee_to_project(project_id:int,employee_id:int,db:Session=Depends(get_db)):
    project = db.get(Project,project_id)
    
    if not project:
        raise HTTPException(
                status_code=404,
                detail="Project Not Found"
            )
        
    employee = db.get(Employee,employee_id)
    
    if not employee:
        raise HTTPException(
                status_code=404,
                detail="Employee Not Found"
            )
    if employee in project.employees:
        raise HTTPException(
                status_code=400,
                detail="Employee already assigned to this project"
            )
    project.employees.append(employee)
    db.commit()
    
    return {
        "message": "Employee assigned to project successfully",
        "employee": employee.name,
        "project": project.name
    }
    
@router.get("/projects/{project_id}")  
def get_project(project_id:int,db:Session=Depends(get_db)):
    statement = select(Project).options(selectinload(Project.employees)).where(
        Project.id==project_id
    )
    
    project = db.scalars(statement).first()
    if not project:
        raise HTTPException(
                status_code=404,
                detail="Project Not Found"
            )
    
    employees_list = []
    for eachemp in project.employees:
        employees_list.append({
            "id":eachemp.id,
            "name":eachemp.name
        })
    return {
        "id":project.id,
        "name":project.name,
        "employees":employees_list
    }
    
    
@router.get("/employees-projects/{employee_id}")  
def get_employee_projects(employee_id:int,db:Session=Depends(get_db)):
    statement = select(Employee).options(selectinload(Employee.projects)).where(
        Employee.id==employee_id
    )
    
    employee = db.scalars(statement).first()
    if not employee:
        raise HTTPException(
                status_code=404,
                detail="Employee Not Found"
            )
    
    projects_list = []
    for eachproj in employee.projects:
        projects_list.append({
            "id":eachproj.id,
            "name":eachproj.name
        })
    return {
        "id":employee.id,
        "name":employee.name,
        "projects":projects_list
    }