from fastapi import FastAPI, Body, HTTPException, status, Path, Query

app = FastAPI()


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

from pydantic import BaseModel, Field
class EmployeeResponse(BaseModel):
    id:int
    name: str
    department: str
    salary: int
    email: str
    
# Request model: Defines what the client can send.
# Response model: Defines what the server sends back.

@app.get("/employees/{employee_id}",response_model=EmployeeResponse)
def get_employee(employee_id: int):
    for employee in employees:
        if employee["id"] == employee_id:
            return EmployeeResponse(
                id=employee["id"],
                name=employee["name"],
                department=employee["department"],
                salary=employee["salary"],
                email=employee["email"]
            )
    raise HTTPException(
        status_code=404,
        detail="Employee not found"
    )
    
@app.get("/employees",response_model=list[EmployeeResponse])
def get_employees():
    return employees

# Advantages of response models
# 1.Control which fields are exposed.
# 2.Validate the response data.
# 3.Serialize Pydantic models and compatible data structures.
# 4.Generate accurate API documentation.
# 5.Maintain a consistent response structure.

@app.get("/invalid-response",response_model=EmployeeResponse)
def invalid_response():
    return {
        "id": 101,
        "name": "Ravi",
        "department": "IT",
        "salary": "invalid",
        "email": "ravi@example.com"
    }
    

detailed_employees = [{
    "id": 111,
    "name": "Mahesh",
    "department": "IT",
    "salary": 65000,
    "email": "mahesh@example.com",
    "password": "mahesh123",
    "contact": {
        "phone": "9876543210",
        "email": "mahesh@example.com"
    },
    "address": {
        "city": "Guntur",
        "pincode": "522001"
    }
}]
class ContactResponse(BaseModel):
    phone: str
    email: str
    
class AddressResponse(BaseModel):
    city: str
    pincode: str

class EmployeeDetailedResponse(EmployeeResponse):
    
    contact: ContactResponse
    address: AddressResponse

@app.get("/employee/detailed/",response_model=list[EmployeeDetailedResponse])
def get_detailed_employees():
    return detailed_employees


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
    email: str

from fastapi import status
@app.post("/employees",status_code=status.HTTP_201_CREATED)
def create_employee(employee: EmployeeCreate):
    for emp in employees:
        if emp["id"]==employee.id:
            # Conflict error #409
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail="Employee ID already exists"
            )
    employees.append(employee.model_dump())
    return employee

# Range	Category	              Meaning
# 1xx	Informational	Request is being processed
# 2xx	Success	        Request was successful
# 3xx	Redirection	    Client needs to follow another URL
# 4xx	Client errors	Problem with the request
# 5xx	Server errors	Server failed to process a valid request

from fastapi import Response

@app.delete("/employees/{employee_id}",status_code=status.HTTP_204_NO_CONTENT)
def delete_employee(employee_id: int):
    for employee in employees:

        if employee["id"] == employee_id:

            employees.remove(employee)

            return Response(status_code=204)
        
@app.delete("/employees/restricted/{employee_id}")
def delete_restricted_employee(employee_id: int):

    for employee in employees:

        if employee["id"] == employee_id:

            if employee["department"] == "Finance":
                raise HTTPException(
                    status_code=400,
                    detail="Finance employees cannot be deleted through this API"
                )

            employees.remove(employee)

            return {
                "message": "Employee deleted successfully"
            }

    raise HTTPException(
        status_code=404,
        detail="Employee not found"
    )
    
    
# 401 Unauthorized
# Suppose only authenticated users can access employee information.
# The client has not provided valid authentication credentials.


@app.get("/secure-employees")
def get_secure_employees( authorization: str | None =None):
    if authorization != "Bearer demo-token":
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Authentication required",
            headers={"WWW-Authenticate": "Bearer"}
        )
    return employees

# 403 Forbidden
# The client is authenticated but does not have permission to perform the requested operation.
from fastapi import Header

@app.get("/employees/{employee_id}/salary")
def get_employee_salary(employee_id: int,role:str=Header()):
    
    if role.lower()!='hr':
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="You don't have permission to view employee salary"
        )
    for employee in employees:
        if employee["id"] == employee_id:
            return {
                "employee_id": employee_id,
                "salary": employee["salary"]
            }
    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail="Employee not found"
    )
    
    
@app.get("/responses/server-error")
def server_error_demo():

    result = 10 / 0

    return {"result": result}



# HTTP status code reference

# Status	Name	                   Employee API example
# 200	     OK	                            Retrieve, employees
# 201	     Created	                 Create employee
# 204	     No Content	                 Delete employee
# 400	     Bad Request	            Invalid business operation
# 401	     Unauthorized	            Missing or invalid credentials
# 403	     Forbidden	                Insufficient permissions
# 404	     Not Found	                Employee does not exist
# 409	     Conflict	                Duplicate employee ID
# 422	     Unprocessable Entity	    Invalid request data
# 500	     Internal Server Error	    Unexpected server exception


#Response Types in FastAPI

# But what if we want to return:
# - JSON data?
# - Plain text?
# - An HTML webpage?
# - Redirect the user to another URL?
# - Send a large file gradually?
# - Allow the user to download a file?


# JSONResponse — Return JSON data


@app.get("/normal-response")
def get_employee():

    return {
        "id": 101,
        "name": "Ravi",
        "department": "IT",
        "salary": 60000
    }

# Custom status code.
# Custom response headers.
# Custom response content.

from fastapi.responses import JSONResponse, PlainTextResponse, HTMLResponse, RedirectResponse, StreamingResponse, FileResponse

@app.get("/json-response")
def json_response_example():

    content =  {
        "id": 101,
        "name": "Ravi",
        "department": "IT",
        "salary": 60000
    }
    return JSONResponse(
        content=content,
        status_code=201,
        headers={
            "X-App-Name": "Employee Management API"
        }
    )
    
# PlainTextResponse — Return plain text


@app.get("/health",response_class=PlainTextResponse)
def health_check():
    return "Application is running successfully..."


# When do we use it?
# - Health-check endpoints.
# - Simple status messages.
# - Plain text output.
# - APIs that return logs or text.



# HTMLResponse — Return HTML content

@app.get("/employee-page/{employee_id}")
def employee_page(employee_id: int):
    employee=None
    for eachemp in employees:
        if eachemp["id"]==employee_id:
            employee=eachemp
            break
    if employee is not None:
            return HTMLResponse(
                f"""
                    <html>
                        <head>
                            <title>Employee Details</title>
                        </head>

                        <body>
                            <h1>Employee Details</h1>

                            <p>Employee ID: {employee_id}</p>
                            <p>Name: {employee["name"]}</p>
                            <p>Department: {employee["department"]}</p>
                            <p>Salary: {employee["salary"]}</p>

                        </body>
                    </html>
                
                """
                
            )
    raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Employee not found"
        )
    
    
# The browser sends a request.
# FastAPI executes the endpoint.
# The endpoint generates HTML content.
# FastAPI sends the HTML response.
# The browser renders the HTML page.


#RedirectResponse — Redirect to another URL

# http://127.0.0.1:8000/old-employees
# http://127.0.0.1:8000/employees

@app.get("/old-employees")
def old_employees():
    return RedirectResponse(
        url="/employees",
        status_code=307
    )
    
    
# When do we use it?
# - Redirect old URLs to new URLs.
# - Redirect users after login.
# - Redirect users to another page.
# - Redirect to external websites.

@app.get("/google")
def redirect_google():
    return RedirectResponse(
        url="https://www.google.com",
        status_code=307
    )
    
# StreamingResponse — Send data in chunks
# Imagine our company has 10 lakh employee records.
# We want to export all employee data as a CSV file.
# One approach is to generate the entire CSV content first and then return it.
# But for large data, holding the entire generated content in memory can be inefficient.
# Instead, we can generate and send the data gradually using StreamingResponse.

@app.get("/export-csv")
def export_employees():
    
    def generate_csv():
        
        yield "id,name,department,salary\n"
        
        for employee in employees:
            row = (
                    f"{employee['id']},"
                    f"{employee['name']},"
                    f"{employee['department']},"
                    f"{employee['salary']}\n"
                )
            yield row
    return StreamingResponse(
        generate_csv(),
        media_type="text/csv",
        headers={
            "Content-Disposition":
                "attachment; filename=employees.csv"
        }
        
    )


# When do we use StreamingResponse?
# - Large CSV exports.
# - Large generated reports.
# - Streaming logs.
# - AI-generated responses streamed token by token.
# - Large data generated progressively.


# FileResponse — Return an existing file

@app.get("/download-report")
def download_report():
    return FileResponse(
        path="employee-response.txt",
        media_type="text/plain",
        filename="employee-summary.txt"
    )
    

# Complete comparison — All six response types


# Response type	       Content type	                 Typical use
# JSONResponse	       application/json	            REST API data
# PlainTextResponse	     text/plain	                Plain text
# HTMLResponse	          text/html	                HTML webpage
# RedirectResponse	   Depends on destination	    URL redirection
# StreamingResponse	   Depends on media_type	    Progressive data
# FileResponse	       Depends on file/media type	Existing file delivery