"""Circular Queue:
Q1. Circular Bus Route
A bus travels through different stops in a circular route.
Write a program to:
1. Add a new bus stop.
2. Remove the current first stop.
3. Display all bus stops.
4. Display the next stop using peek().
"""
class Node:
    def __init__(self, stop):
        self.stop = stop
        self.next = None
class CircularQueue:
    def __init__(self):
        self.front = None
        self.rear = None
    # 1. Add a new bus stop
    def enqueue(self, stop):
        new_node = Node(stop)
        if self.front is None:
            self.front = new_node
            self.rear = new_node
            self.rear.next = self.front
        else:
            self.rear.next = new_node
            self.rear = new_node
            self.rear.next = self.front
        print(stop, "added successfully.")
    # 2. Remove the first bus stop
    def dequeue(self):
        if self.front is None:
            print("Bus route is empty!")
            return
        print("Removed stop:", self.front.stop)
        if self.front == self.rear:
            self.front = None
            self.rear = None
        else:
            self.front = self.front.next
            self.rear.next = self.front
    # 3. Display all bus stops
    def display(self):
        if self.front is None:
            print("Bus route is empty!")
            return
        temp = self.front
        print("Bus Stops:")
        while True:
            print(temp.stop, end=" ")
            temp = temp.next
            if temp == self.front:
                break
        print()
    # 4. Display the next stop
    def peek(self):
        if self.front is None:
            print("Bus route is empty!")
        else:
            print("Next stop:", self.front.stop)
# Main program
cq = CircularQueue()
while True:
    print("\n--- Circular Bus Route ---")
    print("1. Add Bus Stop")
    print("2. Remove First Bus Stop")
    print("3. Display Bus Stops")
    print("4. Peek Next Stop")
    print("5. Exit")
    choice = int(input("Enter your choice: "))
    if choice == 1:
        stop = input("Enter bus stop name: ")
        cq.enqueue(stop)
    elif choice == 2:
        cq.dequeue()
    elif choice == 3:
        cq.display()
    elif choice == 4:
        cq.peek()
    elif choice == 5:
        print("Exiting...")
        break
    else:
        print("Invalid choice!")