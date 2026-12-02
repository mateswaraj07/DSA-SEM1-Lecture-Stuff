"""Q3. Hospital Doctor Rotation
A hospital has doctors available in a circular rotation system.
Each doctor contains:
• Doctor ID
• Doctor name
• Specialization
Write a program to:
1. Add a doctor.
2. Remove the doctor whose duty is completed.
3. Display all available doctors.
4. Display the next doctor.
5. Count available doctors."""
class Node:
    def __init__(self, doctor_id, name, specialization):
        self.doctor_id = doctor_id
        self.name = name
        self.specialization = specialization
        self.next = None
class CircularQueue:
    def __init__(self):
        self.front = None
        self.rear = None
    # 1. Add a doctor
    def enqueue(self, doctor_id, name, specialization):
        new_node = Node(doctor_id, name, specialization)
        if self.front is None:
            self.front = new_node
            self.rear = new_node
            self.rear.next = self.front
        else:
            self.rear.next = new_node
            self.rear = new_node
            self.rear.next = self.front
        print("Doctor added successfully!")
    # 2. Remove doctor whose duty is completed
    def dequeue(self):
        if self.front is None:
            print("No doctors available!")
            return
        print("Doctor duty completed:", self.front.name)
        if self.front == self.rear:
            self.front = None
            self.rear = None
        else:
            self.front = self.front.next
            self.rear.next = self.front
    # 3. Display all available doctors
    def display(self):
        if self.front is None:
            print("No doctors available!")
            return
        temp = self.front
        print("\nAvailable Doctors:")
        while True:
            print("Doctor ID:", temp.doctor_id)
            print("Name:", temp.name)
            print("Specialization:", temp.specialization)
            print("----------------------")
            temp = temp.next
            if temp == self.front:
                break
    # 4. Display next doctor
    def peek(self):
        if self.front is None:
            print("No doctors available!")
        else:
            print("\nNext Doctor:")
            print("Doctor ID:", self.front.doctor_id)
            print("Name:", self.front.name)
            print("Specialization:", self.front.specialization)
    # 5. Count available doctors
    def count(self):
        if self.front is None:
            return 0
        temp = self.front
        count = 0
        while True:
            count += 1
            temp = temp.next
            if temp == self.front:
                break
        return count
# Main program
cq = CircularQueue()
while True:
    print("\n--- Hospital Doctor Rotation ---")
    print("1. Add Doctor")
    print("2. Remove Doctor")
    print("3. Display All Doctors")
    print("4. Display Next Doctor")
    print("5. Count Doctors")
    print("6. Exit")
    choice = int(input("Enter your choice: "))
    if choice == 1:
        doctor_id = int(input("Enter Doctor ID: "))
        name = input("Enter Doctor Name: ")
        specialization = input("Enter Specialization: ")
        cq.enqueue(doctor_id, name, specialization)
    elif choice == 2:
        cq.dequeue()
    elif choice == 3:
        cq.display()
    elif choice == 4:
        cq.peek()
    elif choice == 5:
        print("Available Doctors:", cq.count())
    elif choice == 6:
        print("Exiting...")
        break
    else:
        print("Invalid choice!")