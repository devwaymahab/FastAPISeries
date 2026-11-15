   

class EmployeeNotFoundException(Exception):
    def __init__(self, emp_id: int):
        self.emp_id=emp_id
        self.message = f"Employee with ID {emp_id} not found"
        
        super().__init__(self.message)
    
class EmployeeIDAlreadyExists(Exception):
    
    def __init__(self, emp_id: int):
        self.emp_id=emp_id
        self.message = f"Employee with ID {emp_id} already exists"
        
        super().__init__(self.message)

