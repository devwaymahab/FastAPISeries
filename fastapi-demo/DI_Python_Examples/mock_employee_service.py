class MockEmployeeService:

    def get_all_employees(self):
        return [
            {"id": 101, "name": "Test Employee"}
        ]

    def get_employee_by_id(self, emp_id):
        return {"id": emp_id, "name": "Test Employee"}