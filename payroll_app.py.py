# Simple Employee Payroll System (Pure Python - no framework)

class User:
    def __init__(self, username, password):
        self.username = username
        self.password = password


class Employee:
    def __init__(self, emp_id, name, base_salary, bonus, deduction, net_salary):
        self.emp_id = emp_id
        self.name = name
        self.base_salary = base_salary
        self.bonus = bonus
        self.deduction = deduction
        self.net_salary = net_salary


class AuthManager:
    def __init__(self):
        # Default HR admin account for student demo
        self.users = [User("admin", "1234")]

    def verify_credentials(self, username, password):
        for user in self.users:
            if user.username == username and user.password == password:
                return True
        return False


class PayrollManager:
    def __init__(self):
        self.employees = []

    def calculate_net_salary(self, base_salary, bonus, deduction):
        return base_salary + bonus - deduction

    def add_employee_and_calc(self, emp_id, name, base_salary, bonus, deduction):
        net_salary = self.calculate_net_salary(base_salary, bonus, deduction)
        emp = Employee(emp_id, name, base_salary, bonus, deduction, net_salary)
        self.employees.append(emp)
        return emp


class ConsoleUI:
    def show_login_screen(self):
        print("=== HR Payroll Login ===")
        username = input("Username: ").strip()
        password = input("Password: ").strip()
        return username, password

    def show_main_menu(self):
        print("\n1. Add Employee and Calculate Payroll")
        print("2. Exit")
        return input("Choose an option: ").strip()

    def get_employee_input(self):
        emp_id = input("Employee ID: ").strip()
        name = input("Employee Name: ").strip()
        base_salary = float(input("Base Salary: "))
        bonus = float(input("Bonus: "))
        deduction = float(input("Deduction: "))
        return emp_id, name, base_salary, bonus, deduction

    def display_message(self, msg):
        print(msg)


def main():
    ui = ConsoleUI()
    auth = AuthManager()
    payroll = PayrollManager()

    # Use Case 1: Login
    logged_in = False
    while not logged_in:
        username, password = ui.show_login_screen()
        if auth.verify_credentials(username, password):
            ui.display_message("Login successful.")
            logged_in = True
        else:
            ui.display_message("Invalid username or password. Try again.")

    # Use Case 2: Add Employee and Calculate Payroll
    while True:
        choice = ui.show_main_menu()
        if choice == "1":
            try:
                emp_id, name, base_salary, bonus, deduction = ui.get_employee_input()
                if not emp_id or not name or base_salary < 0 or bonus < 0 or deduction < 0:
                    ui.display_message("Warning: Invalid input or negative salary values.")
                    continue
                emp = payroll.add_employee_and_calc(emp_id, name, base_salary, bonus, deduction)
                ui.display_message(f"Saved! Employee: {emp.name} | Net Salary: {emp.net_salary:.2f}")
            except ValueError:
                ui.display_message("Warning: Please enter valid numbers for salary fields.")
        elif choice == "2":
            ui.display_message("Goodbye.")
            break
        else:
            ui.display_message("Invalid option.")


if __name__ == "__main__":
    main()