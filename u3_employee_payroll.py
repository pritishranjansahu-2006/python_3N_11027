# Name: <Your Name> | Roll No: <Your Roll No> | Unit 3 | Q3.2
# University Employee & Payroll System


class Employee:
    def __init__(self, emp_id, name, department, base_salary):
        self.emp_id = emp_id
        self.name = name
        self.department = department
        self.base_salary = base_salary

    def calculate_salary(self):
        return self.base_salary

    def display_info(self):
        return f"{self.emp_id:<5}{self.name:<12}{self.department:<12}"


class FullTimeEmployee(Employee):
    def __init__(self, emp_id, name, department, base_salary, hra, da, bonus):
        super().__init__(emp_id, name, department, base_salary)
        self.hra, self.da, self.bonus = hra, da, bonus

    def calculate_salary(self):
        return self.base_salary + self.hra + self.da + self.bonus

    def display_info(self):
        return super().display_info() + "Full-Time"


class PartTimeEmployee(Employee):
    def __init__(self, emp_id, name, department, hourly_rate, hours):
        super().__init__(emp_id, name, department, 0)
        self.hourly_rate, self.hours = hourly_rate, hours

    def calculate_salary(self):
        return self.hourly_rate * self.hours

    def display_info(self):
        return super().display_info() + "Part-Time"


class Intern(Employee):
    def __init__(self, emp_id, name, department, stipend, attendance_pct):
        super().__init__(emp_id, name, department, stipend)
        self.attendance = attendance_pct

    def calculate_salary(self):
        return self.base_salary * (self.attendance / 100)

    def display_info(self):
        return super().display_info() + "Intern"


staff = [
    FullTimeEmployee(101, "Ravi", "CS", 50000, 10000, 5000, 3000),
    FullTimeEmployee(102, "Meena", "Maths", 45000, 9000, 4500, 2000),
    PartTimeEmployee(201, "Arjun", "Physics", 500, 80),
    PartTimeEmployee(202, "Sana", "CS", 600, 60),
    Intern(301, "Kiran", "CS", 10000, 90),
    Intern(302, "Neha", "Maths", 8000, 75),
]

print("=== MONTHLY PAYROLL REPORT ===")
print(f"{'ID':<5}{'Name':<12}{'Dept':<12}{'Type':<11}{'Salary':>10}")
print("-" * 50)
total = 0
for emp in staff:  # polymorphism
    sal = emp.calculate_salary()
    total += sal
    print(f"{emp.display_info():<40}{sal:>10.2f}")
print("-" * 50)
print(f"{'Total expenditure':<40}{total:>10.2f}")
