from employee import Employee


class HourlyEmployee(Employee):
    def __init__(self, name, department, hours, hourly_rate):
        super().__init__(name, department)
        self.hours = hours
        self.hourly_rate = hourly_rate

    def get_pay(self):
        return self.hours * self.hourly_rate

    def __str__(self):
        return super().__str__() + " (Hourly)"