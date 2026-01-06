import sqlite3

# 1. Connect to the SQLite Database

connection = sqlite3.connect('employee_db.sqlite')
cursor = connection.cursor()


cursor.execute('''
CREATE TABLE IF NOT EXISTS employees (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    department TEXT NOT NULL,
    salary REAL NOT NULL
)
''')
connection.commit()



# Function to add a new employee
def add_employee(name, department, salary):
    cursor.execute("INSERT INTO employees (name, department, salary) VALUES (?, ?, ?)", (name, department, salary))
    connection.commit()
    print("Employee added successfully.")

# Function to view all employees
def view_employees():
    cursor.execute("SELECT * FROM employees")
    employees = cursor.fetchall()
    for employee in employees:
        print(employee)

# Function to update an employee's details
def update_employee(employee_id, name, department, salary):
    cursor.execute("UPDATE employees SET name = ?, department = ?, salary = ? WHERE id = ?", (name, department, salary, employee_id))
    connection.commit()
    print("Employee updated successfully.")

# Function to delete an employee
def delete_employee(employee_id):
    cursor.execute("DELETE FROM employees WHERE id = ?", (employee_id,))
    connection.commit()
    print("Employee deleted successfully.")

# 4. Main loop for user interaction
def main():
    while True:
        print("\n1. Add Employee")
        print("2. View Employees")
        print("3. Update Employee")
        print("4. Delete Employee")
        print("5. Exit")

        choice = input("Enter your choice: ")

        if choice == '1':
            name = input("Enter name: ")
            department = input("Enter department: ")
            salary = float(input("Enter salary: "))
            add_employee(name, department, salary)
        elif choice == '2':
            view_employees()
        elif choice == '3':
            employee_id = int(input("Enter employee ID to update: "))
            name = input("Enter new name: ")
            department = input("Enter new department: ")
            salary = float(input("Enter new salary: "))
            update_employee(employee_id, name, department, salary)
        elif choice == '4':
            employee_id = int(input("Enter employee ID to delete: "))
            delete_employee(employee_id)
        elif choice == '5':
            break
        else:
            print("Invalid choice. Try again.")

# 5. Call the main function
if __name__ == "__main__":
    main()

# 6. Close the connection
cursor.close()
connection.close()
