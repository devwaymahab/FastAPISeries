
from pydantic import BaseModel, Field


class EmployeeCreate(BaseModel):
    id: int = Field(gt=0,strict=True)
    name: str = Field(min_length=3,max_length=50)
    department_id: int | None = None
    salary: int = Field(ge=0)
    
class EmployeeUpdate(BaseModel):
    name: str = Field(min_length=3,max_length=50)
    department_id: int | None = None
    salary: int = Field(ge=0)
    
class EmployeePatch(BaseModel):
    name: str | None = None
    department_id: int | None = None
    salary: int | None = None
    
    
class DepartmentCreate(BaseModel):
    name:str
    location:str
    
    
class ProfileCreate(BaseModel):
    phone:str
    address:str
    
class ProjectCreate(BaseModel):
    name: str