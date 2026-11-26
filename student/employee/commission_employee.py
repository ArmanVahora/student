from employee import Employee


class CommissionEmployee(Employee):
    def __init__(self, name, department, base_pay, sales, commission_rate):
        super().__init__(name, department)
        self.base_pay = base_pay
        self.sales = sales
        self.commission_rate = commission_rate

    def get_pay(self):
        return self.base_pay + self.sales * self.commission_rate

    def commission_breakdown(self):
        print(f"Base pay: ${self.base_pay:.2f}")
        print(f"Commission: ${self.sales * self.commission_rate:.2f}")

    def __str__(self):
        return super().__str__() + " (Commission)"