# class Node:
#     def __init__(self, data):
#         self.data = data
#         self.prev = None
#         self.next = None


# n1 = Node(10)
# n2 = Node(20)
# n3 = Node(30)
# n4 = Node(40)

# n1.next = n2
# n2.prev = n1
# n2.next = n3
# n3.prev = n2
# n3.next = n4
# n4.prev = n3

# head = n1


# def display():
#     curr = head
#     while curr is not None:
#         print(curr.data, end=" <-> ")
#         curr = curr.next
#     print("None")


# display()
# print()

# print("Adding node at beginning.")
# new = Node(50)
# new.next = head
# if head is not None:
#     head.prev = new
# head = new
# display()
# print()

# print("Deleting at beginning.")
# if head is not None:
#     head = head.next
#     if head is not None:
#         head.prev = None
# display()
# print()

# print("Deleting at last.")
# if head is not None:
#     curr = head
#     while curr.next is not None:
#         curr = curr.next
#     if curr.prev is not None:
#         curr.prev.next = None
#     else:
#         head = None
# display()
# print()

# print("Deleting a particular node (30).")
# curr = head
# while curr is not None and curr.data != 30:
#     curr = curr.next

# if curr is not None:
#     if curr.prev is not None:
#         curr.prev.next = curr.next
#     else:
#         head = curr.next

#     if curr.next is not None:
#         curr.next.prev = curr.prev
# display()
# print()

# print("Inserting at last.")
# new = Node(60)
# if head is None:
#     head = new
# else:
#     curr = head
#     while curr.next is not None:
#         curr = curr.next
#     curr.next = new
#     new.prev = curr
# display()
# print()

# print("Inserting at 3rd position.")
# new = Node(25)
# curr = head

# if curr is not None:
#     for i in range(2):
#         if curr.next is not None:
#             curr = curr.next

#     new.next = curr.next
#     new.prev = curr

#     if curr.next is not None:
#         curr.next.prev = new

#     curr.next = new

# display()
# print()

class Node:
    def __init__(self, data):
        self.data = data
        self.next = None
        self.prev = None          # NEW: points to previous node
class LinkedList:
    def __init__(self):
        self.head = None
    # Display linked list
    def display(self):
        curr = self.head
        while curr is not None:
            print(curr.data, end=" <-> ")  # CHANGED
            curr = curr.next
        print("None")
    # Insert at beginning
    def insert_beginning(self, data):
        new = Node(data)
        new.next = self.head
        if self.head is not None:             # NEW
            self.head.prev = new              # NEW
        self.head = new
    # Delete at beginning
    def delete_beginning(self):
        if self.head is not None:
            self.head = self.head.next
            if self.head is not None:         # NEW
                self.head.prev = None         # NEW
    # Insert at last
    def insert_last(self, data):
        new = Node(data)
        if self.head is None:
            self.head = new
            return
        curr = self.head
        while curr.next is not None:
            curr = curr.next
        curr.next = new
        new.prev = curr                       # NEW
    # Delete at last
    def delete_last(self):
        if self.head is None:
            return
        if self.head.next is None:
            self.head = None
            return
        curr = self.head
        while curr.next is not None:          # CHANGED
            curr = curr.next
        curr.prev.next = None                 # CHANGED
    # Reverse the linked list
    def reverse(self):
        curr = self.head
        while curr is not None:
            curr.prev, curr.next = curr.next, curr.prev  # CHANGED
            self.head = curr                  # NEW
            curr = curr.prev                  # CHANGED
    # Count the nodes
    def count(self):
        count = 0
        curr = self.head
        while curr is not None:
            count += 1
            curr = curr.next
        print("Count:", count)
    # Delete alternate nodes (2nd, 4th, 6th...)
    def deletealternate(self):
        curr = self.head
        while curr is not None and curr.next is not None:
            temp = curr.next                   # NEW
            curr.next = temp.next              # CHANGED
            if temp.next is not None:          # NEW
                temp.next.prev = curr          # NEW
            curr = curr.next
    # Sum of two consecutive nodes
    def sumoftwoconsecutivenodes(self):
        curr = self.head
        while curr is not None and curr.next is not None:
            print(curr.data + curr.next.data)
            curr = curr.next
    # Insert at a particular position (position starts from 1)
    def insertposition(self, data, position):
        if position < 1:                       # NEW
            print("Invalid position")
            return
        new = Node(data)
        if position == 1:
            new.next = self.head
            if self.head is not None:          # NEW
                self.head.prev = new           # NEW
            self.head = new
            return
        curr = self.head
        count = 1
        while curr is not None and count < position - 1:
            curr = curr.next
            count += 1
        if curr is not None:
            new.next = curr.next
            new.prev = curr                    # NEW
            if curr.next is not None:          # NEW
                curr.next.prev = new           # NEW
            curr.next = new
        else:
            print("Invalid position")
    # Delete at a particular position (position starts from 1)
    def delposition(self, position):
        if self.head is None or position < 1:  # CHANGED
            print("Invalid position")
            return
        if position == 1:
            self.delete_beginning()            # CHANGED
            return
        curr = self.head
        count = 1
        while curr is not None and count < position:
            curr = curr.next
            count += 1
        if curr is not None:
            curr.prev.next = curr.next         # CHANGED
            if curr.next is not None:          # NEW
                curr.next.prev = curr.prev     # NEW
        else:
            print("Invalid position")
# Creating linked list
ll = LinkedList()
# Inserting nodes
ll.insert_last(10)
ll.insert_last(20)
ll.insert_last(30)
ll.insert_last(40)
print("Original linked list:")
ll.display()
print("Adding at beginning:")
ll.insert_beginning(50)
ll.display()
print("Deleting at beginning:")
ll.delete_beginning()
ll.display()
print("Deleting at last:")
ll.delete_last()
ll.display()
print("Reversed linked list:")
ll.reverse()
ll.display()
ll.count()
print("Deleting alternate nodes:")
ll.deletealternate()
ll.display()
print("Sum of two consecutive nodes:")
ll.sumoftwoconsecutivenodes()
print("Inserting at 3rd position:")
ll.insertposition(25, 3)
ll.display()
print("Deleting at 3rd position:")
ll.delposition(3)
ll.display()