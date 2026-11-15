from pydantic import BaseModel,Field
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
    