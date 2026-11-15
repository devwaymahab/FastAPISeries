from fastapi import FastAPI, HTTPException,Request

from schemas import EmployeeCreate
from exceptions import EmployeeIDAlreadyExists,EmployeeNotFoundException

from exceptions import (
    EmployeeNotFoundException,
    EmployeeIDAlreadyExists
)
from error_responses import create_error_response

def register_exception_handler(app:FastAPI):
    # GLOBAL EXCEPTION HANDLING
    @app.exception_handler(HTTPException)
    def http_exception_handler(request: Request,exc: HTTPException):
        
        return create_error_response(
            status_code=exc.status_code,
            error_code="EMPLOYEE_NOT_FOUND",
            message=exc.detail,
            path=request.url.path
        )
        

    

    @app.exception_handler(EmployeeNotFoundException)
    def employee_not_found_handler(request: Request,exc: EmployeeNotFoundException):
        
        return create_error_response(
                status_code=404,
                error_code="EMPLOYEE_NOT_FOUND",
                message=exc.message,
                path=request.url.path
            )

    @app.exception_handler(EmployeeIDAlreadyExists)
    def employee_already_exists_handler(request: Request,exc: EmployeeIDAlreadyExists):
        
        return create_error_response(
                status_code=409,
                error_code="EMPLOYEE_ALREDY_EXISTS",
                message=exc.message,
                path=request.url.path
            )

    @app.exception_handler(Exception)
    def general_exception_handler(request: Request, exc: Exception):
        return create_error_response(
            status_code=500,
            error_code="INTERNAL_SERVER_ERROR",
            message="Something went wrong",
            path=request.url.path
        )
