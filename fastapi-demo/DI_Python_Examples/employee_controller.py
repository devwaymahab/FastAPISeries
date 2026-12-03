
from employee_service import EmployeeService
from mock_employee_service import MockEmployeeService

class EmployeeeController:
    
    def __init__(self,service):
        self.service = service
        
    def get_all_employees(self):
        
        employees = self.service.get_all_employees()
        return employees
    
    def get_employee(self,id):
        employee = self.service.get_employee_by_id(id)
        return employee
    
    
# Controller is responsible for handling requests.

# But controller is also responsible for creating its dependency.

# Controller is tightly coupled to the EmployeeService class.