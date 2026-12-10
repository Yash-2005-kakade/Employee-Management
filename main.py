from employee import employees


def view_employees():
    print("\nEmployee List")

    for emp in employees:
        print(f"ID: {emp['id']} | Name: {emp['name']} | Role: {emp['role']}")


def search_employee():
    name = input("\nEnter employee name to search: ")

    found = False

    for emp in employees:
        if emp["name"].lower() == name.lower():
            print("\nEmployee Found!")
            print(f"ID: {emp['id']}")
            print(f"Name: {emp['name']}")
            print(f"Role: {emp['role']}")
            found = True
            break

    if not found:
        print("Employee not found!")


def delete_employee():
    emp_id = int(input("\nEnter employee ID to delete: "))

    for emp in employees:
        if emp["id"] == emp_id:
            employees.remove(emp)
            print("Employee deleted successfully!")
            return

    print("Employee not found!")


def main():
    print("Welcome to Employee Management System")

    view_employees()
    search_employee()
    delete_employee()
    view_employees()


if __name__ == "__main__":
    main()