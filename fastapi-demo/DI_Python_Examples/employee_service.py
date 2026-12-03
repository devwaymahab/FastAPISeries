

class EmployeeService:
    def __init__(self):
        self.employees = [
            {"id": 1, "name": "Rahul", "salary": 50000},
            {"id": 2, "name": "Priya", "salary": 60000},
            {"id": 3, "name": "John", "salary": 70000}
        ]
        
    def get_all_employees(self):
        return self.employees
    
    def get_employee_by_id(self,emp_id):
        for emp in self.employees:
            if emp["id"]==emp_id:
                return emp
        return None