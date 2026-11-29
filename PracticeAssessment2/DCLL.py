class Node:
    def __init__(self, data):
        self.prev = None
        self.data = data
        self.next = None
class DCLL:
    def __init__(self):
        self.head = None
    def insert_begin(self, data):
        new = Node(data)
        if self.head is None:
            self.head = new
            new.next = new
            new.prev = new
        else:
            last = self.head.prev
            new.next = self.head
            new.prev = last
            last.next = new
            self.head.prev = new
            self.head = new
    def insert_end(self, data):
        new = Node(data)
        if self.head is None:
            self.head = new
            new.next = new
            new.prev = new
        else:
            last = self.head.prev
            last.next = new
            new.prev = last
            new.next = self.head
            self.head.prev = new
    def delete_begin(self):
        if self.head is None:
            print("List is empty")
            return
        if self.head.next == self.head:
            self.head = None
        else:
            last = self.head.prev
            self.head = self.head.next
            self.head.prev = last
            last.next = self.head
    def delete_end(self):
        if self.head is None:
            print("List is empty")
            return
        if self.head.next == self.head:
            self.head = None
        else:
            last = self.head.prev
            second_last = last.prev
            second_last.next = self.head
            self.head.prev = second_last
    def display_forward(self):
        if self.head is None:
            print("List is empty")
            return
        temp = self.head
        while True:
            print(temp.data, end=" <-> ")
            temp = temp.next
            if temp == self.head:
                break
        print()
    def display_backward(self):
        if self.head is None:
            print("List is empty")
            return
        temp = self.head.prev
        last = temp
        while True:
            print(temp.data, end=" <-> ")
            temp = temp.prev
            if temp == last:
                break
        print()
# Main program
list1 = DCLL()
while True:
    print("\n1. Insert Beginning")
    print("2. Insert End")
    print("3. Delete Beginning")
    print("4. Delete End")
    print("5. Display Forward")
    print("6. Display Backward")
    print("7. Exit")
    ch = int(input("Enter choice: "))
    if ch == 1:
        data = int(input("Enter data: "))
        list1.insert_begin(data)
    elif ch == 2:
        data = int(input("Enter data: "))
        list1.insert_end(data)
    elif ch == 3:
        list1.delete_begin()
    elif ch == 4:
        list1.delete_end()
    elif ch == 5:
        list1.display_forward()
    elif ch == 6:
        list1.display_backward()
    elif ch == 7:
        break
    else:
        print("Invalid choice")