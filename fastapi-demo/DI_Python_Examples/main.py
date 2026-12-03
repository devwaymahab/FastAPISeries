from employee_controller import EmployeeeController
from employee_service import EmployeeService
from mock_employee_service import MockEmployeeService

service = EmployeeService()
controller = EmployeeeController(service)
print(controller.get_all_employees())
print(controller.get_employee(2))


# Scenario                          	Benefit of DI
# Unit testing	            Inject mock services instead of real database services
# Database changes	        Replace MySQL service with PostgreSQL implementation
# Multiple implementations	Inject different service implementations
# Code maintenance	        Reduce tight coupling between classes
# Reusability	            Reuse the same service object across components when appropriate