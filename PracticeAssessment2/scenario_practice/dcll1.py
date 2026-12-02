"""Doubly Circular LL:
Question 1
Employee Management System
A company stores employee records using DCLL.
Each node contains:
• Employee ID
• Employee Name
• Department
• Salary
Write a program to:
1. Add an employee at the beginning.
2. Add an employee at the end.
3. Display employees forward and backward.
4. Update salary using Employee ID.
5. Delete the first employee.
6. Find the employee with the highest salary.
"""
class Node:
    def __init__(self, emp_id, name, department, salary):
        self.emp_id = emp_id
        self.name = name
        self.department = department
        self.salary = salary
        self.prev = None
        self.next = None


class DCLL:
    def __init__(self):
        self.head = None

    # 1. Add employee at beginning
    def insert_begin(self, emp_id, name, department, salary):
        new_node = Node(emp_id, name, department, salary)

        if self.head is None:
            self.head = new_node
            new_node.next = new_node
            new_node.prev = new_node

        else:
            last = self.head.prev

            new_node.next = self.head
            new_node.prev = last

            last.next = new_node
            self.head.prev = new_node

            self.head = new_node

        print("Employee added at beginning!")

    # 2. Add employee at end
    def insert_end(self, emp_id, name, department, salary):
        new_node = Node(emp_id, name, department, salary)

        if self.head is None:
            self.head = new_node
            new_node.next = new_node
            new_node.prev = new_node

        else:
            last = self.head.prev

            last.next = new_node
            new_node.prev = last

            new_node.next = self.head
            self.head.prev = new_node

        print("Employee added at end!")

    # 3. Display employees forward
    def display_forward(self):
        if self.head is None:
            print("Employee list is empty!")
            return

        temp = self.head

        print("\nEmployees in Forward Direction:")

        while True:
            print("Employee ID:", temp.emp_id)
            print("Name:", temp.name)
            print("Department:", temp.department)
            print("Salary:", temp.salary)
            print("----------------------")

            temp = temp.next

            if temp == self.head:
                break

    # Display employees backward
    def display_backward(self):
        if self.head is None:
            print("Employee list is empty!")
            return

        temp = self.head.prev

        print("\nEmployees in Backward Direction:")

        while True:
            print("Employee ID:", temp.emp_id)
            print("Name:", temp.name)
            print("Department:", temp.department)
            print("Salary:", temp.salary)
            print("----------------------")

            temp = temp.prev

            if temp == self.head.prev:
                break

    # 4. Update salary using Employee ID
    def update_salary(self, emp_id, salary):
        if self.head is None:
            print("Employee list is empty!")
            return

        temp = self.head

        while True:
            if temp.emp_id == emp_id:
                temp.salary = salary
                print("Salary updated successfully!")
                return

            temp = temp.next

            if temp == self.head:
                break

        print("Employee not found!")

    # 5. Delete first employee
    def delete_begin(self):
        if self.head is None:
            print("Employee list is empty!")
            return

        print("Deleted employee:", self.head.name)

        if self.head.next == self.head:
            self.head = None

        else:
            last = self.head.prev
            self.head = self.head.next

            self.head.prev = last
            last.next = self.head

    # 6. Find employee with highest salary
    def highest_salary(self):
        if self.head is None:
            print("Employee list is empty!")
            return

        temp = self.head
        highest = self.head

        while True:
            if temp.salary > highest.salary:
                highest = temp

            temp = temp.next

            if temp == self.head:
                break

        print("\nEmployee with Highest Salary:")
        print("Employee ID:", highest.emp_id)
        print("Name:", highest.name)
        print("Department:", highest.department)
        print("Salary:", highest.salary)


# Main program
dll = DCLL()

while True:
    print("\n--- Employee Management System ---")
    print("1. Add Employee at Beginning")
    print("2. Add Employee at End")
    print("3. Display Forward")
    print("4. Display Backward")
    print("5. Update Employee Salary")
    print("6. Delete First Employee")
    print("7. Find Highest Salary")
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
        dll.display_forward()

    elif choice == 4:
        dll.display_backward()

    elif choice == 5:
        emp_id = int(input("Enter Employee ID: "))
        salary = float(input("Enter New Salary: "))

        dll.update_salary(emp_id, salary)

    elif choice == 6:
        dll.delete_begin()

    elif choice == 7:
        dll.highest_salary()

    elif choice == 8:
        print("Exiting...")
        break

    else:
        print("Invalid choice!")