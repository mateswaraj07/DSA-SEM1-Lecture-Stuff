""""Question 2 · Easy
Employee Management System
A company maintains employee records using DLL. Each node contains Employee ID,
Employee Name, Department and Salary.
Requirements:
1. Insert an employee at the beginning.
2. Insert an employee at the end.
3. Update employee salary using Employee ID.
4. Delete the first employee.
5. Delete the last employee.
6. Display all employees in forward and backward directions."""
class Node:
    def __init__(self, emp_id, name, department, salary):
        self.emp_id = emp_id
        self.name = name
        self.department = department
        self.salary = salary
        self.prev = None
        self.next = None


class DLL:
    def __init__(self):
        self.head = None
        self.tail = None

    # 1. Insert employee at beginning
    def insert_begin(self, emp_id, name, department, salary):
        new_node = Node(emp_id, name, department, salary)

        if self.head is None:
            self.head = new_node
            self.tail = new_node

        else:
            new_node.next = self.head
            self.head.prev = new_node
            self.head = new_node

        print("Employee inserted at beginning.")

    # 2. Insert employee at end
    def insert_end(self, emp_id, name, department, salary):
        new_node = Node(emp_id, name, department, salary)

        if self.head is None:
            self.head = new_node
            self.tail = new_node

        else:
            self.tail.next = new_node
            new_node.prev = self.tail
            self.tail = new_node

        print("Employee inserted at end.")

    # 3. Update employee salary using Employee ID
    def update_salary(self, emp_id, salary):
        temp = self.head

        while temp is not None:
            if temp.emp_id == emp_id:
                temp.salary = salary
                print("Salary updated successfully.")
                return

            temp = temp.next

        print("Employee not found!")

    # 4. Delete first employee
    def delete_begin(self):
        if self.head is None:
            print("Employee list is empty!")
            return

        print("Deleted employee:", self.head.name)

        if self.head == self.tail:
            self.head = None
            self.tail = None

        else:
            self.head = self.head.next
            self.head.prev = None

    # 5. Delete last employee
    def delete_end(self):
        if self.head is None:
            print("Employee list is empty!")
            return

        print("Deleted employee:", self.tail.name)

        if self.head == self.tail:
            self.head = None
            self.tail = None

        else:
            self.tail = self.tail.prev
            self.tail.next = None

    # 6. Display employees in forward direction
    def display_forward(self):
        if self.head is None:
            print("Employee list is empty!")
            return

        temp = self.head

        print("\nEmployees in Forward Direction:")

        while temp is not None:
            print("Employee ID:", temp.emp_id)
            print("Name:", temp.name)
            print("Department:", temp.department)
            print("Salary:", temp.salary)
            print("----------------------")

            temp = temp.next

    # Display employees in backward direction
    def display_backward(self):
        if self.tail is None:
            print("Employee list is empty!")
            return

        temp = self.tail

        print("\nEmployees in Backward Direction:")

        while temp is not None:
            print("Employee ID:", temp.emp_id)
            print("Name:", temp.name)
            print("Department:", temp.department)
            print("Salary:", temp.salary)
            print("----------------------")

            temp = temp.prev


# Main program
dll = DLL()

while True:
    print("\n--- Employee Management System ---")
    print("1. Insert Employee at Beginning")
    print("2. Insert Employee at End")
    print("3. Update Employee Salary")
    print("4. Delete First Employee")
    print("5. Delete Last Employee")
    print("6. Display Forward")
    print("7. Display Backward")
    print("8. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        emp_id = int(input("Enter Employee ID: "))
        name = input("Enter Employee Name: ")
        department = input("Enter Department: ")
        salary = float(input("Enter Salary: "))

        dll.insert_begin(emp_id, name, department, salary)

    elif choice == 2:
        emp_id = int(input("Enter Employee ID: "))
        name = input("Enter Employee Name: ")
        department = input("Enter Department: ")
        salary = float(input("Enter Salary: "))

        dll.insert_end(emp_id, name, department, salary)

    elif choice == 3:
        emp_id = int(input("Enter Employee ID: "))
        salary = float(input("Enter New Salary: "))

        dll.update_salary(emp_id, salary)

    elif choice == 4:
        dll.delete_begin()

    elif choice == 5:
        dll.delete_end()

    elif choice == 6:
        dll.display_forward()

    elif choice == 7:
        dll.display_backward()

    elif choice == 8:
        print("Exiting...")
        break

    else:
        print("Invalid choice!")