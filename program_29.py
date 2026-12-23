class employee:
    def __init__(self, name, emp_ID, salary):
        self.name = name
        self.emp_ID = emp_ID
        self.salary = salary

    def display(self):
        print(
            f"Name: {self.name}, Employee ID: {self.emp_ID}, Salary: {self.salary}")


emp = employee("CHARAN", "E2129", 500000)
emp.display()
