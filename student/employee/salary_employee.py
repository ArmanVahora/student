from employee import Employee


class SalariedEmployee(Employee):
    def __init__(self, name, department, salary):
        super().__init__(name, department)
        self.salary = salary

    def get_pay(self):
        return self.salary

    def __str__(self):
        return super().__str__() + " (Salaried)"