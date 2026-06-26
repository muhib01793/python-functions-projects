employees = []


def menu():
    print("\n========== Employee System ==========")
    print("1. Add Employee")
    print("2. Show Employees")
    print("3. Search Employee")
    print("4. Delete Employee")
    print("5. Exit")


def add_employee():

    name = input("Employee Name : ")

    salary = input("Salary : ")

    department = input("Department : ")

    employee = {
        "name": name,
        "salary": salary,
        "department": department
    }

    employees.append(employee)

    print("Employee Added Successfully")


def show_employee():

    if len(employees) == 0:

        print("No Employee Found")

        return

    print("\nEmployee List")

    for emp in employees:

        print("----------------------")
        print("Name :", emp["name"])
        print("Salary :", emp["salary"])
        print("Department :", emp["department"])


def search_employee():

    search = input("Enter Name : ")

    found = False

    for emp in employees:

        if emp["name"].lower() == search.lower():

            print("\nEmployee Found")
            print(emp)

            found = True

    if not found:
        print("Employee Not Found")


def delete_employee():

    name = input("Enter Employee Name : ")

    for emp in employees:

        if emp["name"].lower() == name.lower():

            employees.remove(emp)

            print("Deleted Successfully")

            return

    print("Employee Not Found")


while True:

    menu()

    choice = input("Enter Choice : ")

    if choice == "1":

        add_employee()

    elif choice == "2":

        show_employee()

    elif choice == "3":

        search_employee()

    elif choice == "4":

        delete_employee()

    elif choice == "5":

        print("Program Closed")

        break

    else:

        print("Invalid Option")