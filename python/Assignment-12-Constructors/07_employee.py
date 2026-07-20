"""

Problem Title: Employee Class Constructor Initialization
"""


class Employee:
    """Class representing an Employee with constructor initialization."""

    def __init__(self, emp_id, name, department, salary):
        """Constructor to initialize Employee instance attributes."""
        print(f"Initializing employee: {name}...")
        self.emp_id = emp_id
        self.name = name
        self.department = department
        self.salary = salary

    def display_details(self):
        """Displays formatted employee details."""
        print("\n--- Employee Details ---")
        print(f"ID: {self.emp_id}")
        print(f"Name: {self.name}")
        print(f"Department: {self.department}")
        print(f"Salary: ${self.salary:,.2f}")
        print("------------------------")


def main():
    # Instantiate employee objects
    emp1 = Employee(1001, "John Doe", "Engineering", 75000.0)
    emp2 = Employee(1002, "Jane Smith", "Marketing", 68000.0)
    
    # Display the employee details
    emp1.display_details()
    emp2.display_details()


if __name__ == "__main__":
    main()
