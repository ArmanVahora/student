from hourly_employee import HourlyEmployee
from salary_employee import SalariedEmployee
from commission_employee import CommissionEmployee


def load_employees():
    employees = [
        HourlyEmployee("John", "IT", 40, 25),
        SalariedEmployee("Sarah", "IT", 1500),
        CommissionEmployee("Mike", "Sales", 500, 4000, 0.10),
        HourlyEmployee("Emma", "Sales", 35, 20),
        SalariedEmployee("David", "HR", 1200)
    ]
    return employees


def main():
    employees = load_employees()

    # Group employees by department
    employee_dict = {}
    for emp in employees:
        if emp.department not in employee_dict:
            employee_dict[emp.department] = []

        employee_dict[emp.department].append(emp)

    for department, emp_list in employee_dict.items():
        print(f"Department: {department}")

        for emp in emp_list:
            print(emp)
            print(f"Weekly pay: ${emp.get_pay():.2f}")

            if isinstance(emp, CommissionEmployee):
                emp.commission_breakdown()

            print()


if __name__ == "__main__":
    main()