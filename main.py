from employee import employees

def view_employees():
    print("\nEmployee List")

    for emp in employees:
        print(f"ID: {emp['id']} | Name: {emp['name']} | Role: {emp['role']}")


def main():
    print("Welcome to Employee Management System")
    view_employees()


if __name__ == "__main__":
    main()