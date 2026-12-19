# Name: Abhay Yadav | Roll No: RU-25-10038
# Unit: 3 | Question: 3.2
# University Employee & Payroll System

class Employee:
    def __init__(self, emp_id, name, department, base_salary):
        self.emp_id = emp_id
        self.name = name
        self.department = department
        self.base_salary = float(base_salary)

    def calculate_salary(self):
        return self.base_salary

    def display_info(self):
        print(f"{self.emp_id} | {self.name} | {self.department} | Rs. {self.calculate_salary():.2f}")

class FullTimeEmployee(Employee):
    def __init__(self, emp_id, name, department, base_salary, hra, da, bonus):
        super().__init__(emp_id, name, department, base_salary)
        self.hra, self.da, self.bonus = hra, da, bonus

    def calculate_salary(self):
        return self.base_salary + self.hra + self.da + self.bonus

class PartTimeEmployee(Employee):
    def __init__(self, emp_id, name, department, hourly_rate, hours_worked):
        super().__init__(emp_id, name, department, 0)
        self.hourly_rate, self.hours_worked = hourly_rate, hours_worked

    def calculate_salary(self):
        return self.hourly_rate * self.hours_worked

class Intern(Employee):
    def __init__(self, emp_id, name, department, stipend, attendance_factor):
        super().__init__(emp_id, name, department, 0)
        self.stipend, self.attendance_factor = stipend, attendance_factor

    def calculate_salary(self):
        return self.stipend * self.attendance_factor

employees = []
while True:
    print("\n1.Full-time 2.Part-time 3.Intern 4.Payroll report 5.Exit")
    try:
        choice = int(input("Choice: "))
        if choice == 5:
            break
        if choice not in (1, 2, 3, 4):
            print("Invalid choice.")
            continue
        if choice == 4:
            total = 0
            print("\n--- MONTHLY PAYROLL ---")
            for employee in employees:
                employee.display_info()
                total += employee.calculate_salary()
            print(f"Total expenditure: Rs. {total:.2f}")
            continue

        emp_id = input("Employee ID: ")
        name = input("Name: ")
        department = input("Department: ")
        if choice == 1:
            salary = float(input("Base salary: "))
            hra = float(input("HRA: "))
            da = float(input("DA: "))
            bonus = float(input("Bonus: "))
            employee = FullTimeEmployee(emp_id, name, department, salary, hra, da, bonus)
        elif choice == 2:
            rate = float(input("Hourly rate: "))
            hours = float(input("Hours worked: "))
            employee = PartTimeEmployee(emp_id, name, department, rate, hours)
        else:
            stipend = float(input("Fixed stipend: "))
            attendance = float(input("Attendance factor (0 to 1): "))
            if not 0 <= attendance <= 1:
                print("Attendance factor must be between 0 and 1.")
                continue
            employee = Intern(emp_id, name, department, stipend, attendance)
        employees.append(employee)
        print("Employee added.")
    except ValueError:
        print("Enter valid numeric values.")
