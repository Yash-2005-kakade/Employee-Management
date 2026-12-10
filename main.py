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


def main():
    print("Welcome to Employee Management System")

    view_employees()
    search_employee()


if __name__ == "__main__":
    main()