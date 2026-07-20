"""

Problem Title: Read-Only Attributes
"""


class Employee:
    def __init__(self, employee_id: int, name: str):
        self._employee_id = employee_id
        self.name = name

    @property
    def employee_id(self) -> int:
        return self._employee_id

    # No setter for employee_id makes it read-only


if __name__ == "__main__":
    emp = Employee(1001, "Diana")
    print(f"Employee ID: {emp.employee_id}")
    print(f"Employee Name: {emp.name}")

    print("Modifying name to Diana Prince...")
    emp.name = "Diana Prince"
    print(f"New Name: {emp.name}")

    print("Attempting to modify read-only ID...")
    try:
        emp.employee_id = 1002
    except AttributeError as e:
        print(f"Caught expected error: {type(e).__name__}: {e}")

    print(f"ID is still: {emp.employee_id}")
