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

# n4.next = n1
# n1.prev = n4

# head = n1


# def display():
#     if head is None:
#         print("Empty List")
#         return

#     curr = head
#     while True:
#         print(curr.data, end=" <-> ")
#         curr = curr.next
#         if curr == head:
#             break
#     print("(back to head)")


# display()
# print()

# print("Adding node at beginning.")
# new = Node(50)
# if head is None:
#     head = new
#     new.next = new
#     new.prev = new
# else:
#     last = head.prev
#     new.next = head
#     new.prev = last
#     last.next = new
#     head.prev = new
#     head = new
# display()
# print()

# print("Deleting at beginning.")
# if head is not None:
#     if head.next == head:
#         head = None
#     else:
#         last = head.prev
#         head = head.next
#         head.prev = last
#         last.next = head
# display()
# print()

# print("Deleting at last.")
# if head is not None:
#     if head.next == head:
#         head = None
#     else:
#         last = head.prev
#         second_last = last.prev
#         second_last.next = head
#         head.prev = second_last
# display()
# print()

# print("Deleting a particular node (30).")
# if head is not None:
#     curr = head
#     while curr.data != 30 and curr.next != head:
#         curr = curr.next

#     if curr.data == 30:
#         if curr.next == curr:
#             head = None
#         else:
#             curr.prev.next = curr.next
#             curr.next.prev = curr.prev
#             if curr == head:
#                 head = curr.next
# display()
# print()

# print("Inserting at last.")
# new = Node(60)
# if head is None:
#     head = new
#     new.next = new
#     new.prev = new
# else:
#     last = head.prev
#     new.next = head
#     new.prev = last
#     last.next = new
#     head.prev = new
# display()
# print()

# print("Inserting at 3rd position.")
# new = Node(25)
# if head is None:
#     head = new
#     new.next = new
#     new.prev = new
# else:
#     curr = head
#     for i in range(2):
#         curr = curr.next
#         if curr == head:
#             break

#     new.next = curr
#     new.prev = curr.prev
#     curr.prev.next = new
#     curr.prev = new

# display()
# print()

class Node:
    def __init__(self, data):
        self.data = data
        self.next = None
        self.prev = None
class LinkedList:
    def __init__(self):
        self.head = None
    # Display linked list
    def display(self):
        if self.head is None:                    # NEW
            print("Empty list")                  # NEW
            return                               # NEW
        curr = self.head
        while True:                              # CHANGED
            print(curr.data, end=" <-> ")
            curr = curr.next
            if curr == self.head:                # NEW
                break
        print("(back to head)")                  # CHANGED
    # Insert at beginning
    def insert_beginning(self, data):
        new = Node(data)
        if self.head is None:                    # NEW
            self.head = new                      # NEW
            new.next = new                       # NEW
            new.prev = new                       # NEW
            return                               # NEW
        last = self.head.prev                    # NEW
        new.next = self.head
        new.prev = last                          # NEW
        last.next = new                          # NEW
        self.head.prev = new                     # NEW
        self.head = new
    # Delete at beginning
    def delete_beginning(self):
        if self.head is None:
            return
        if self.head.next == self.head:          # NEW
            self.head = None                     # NEW
            return                               # NEW
        last = self.head.prev                    # NEW
        self.head = self.head.next
        self.head.prev = last                    # NEW
        last.next = self.head                    # NEW
    # Insert at last
    def insert_last(self, data):
        new = Node(data)
        if self.head is None:
            self.head = new
            new.next = new                       # NEW
            new.prev = new                       # NEW
            return
        last = self.head.prev                    # NEW
        new.next = self.head                     # NEW
        new.prev = last                          # NEW
        last.next = new                          # NEW
        self.head.prev = new                     # NEW
    # Delete at last
    def delete_last(self):
        if self.head is None:
            return
        if self.head.next == self.head:          # NEW
            self.head = None
            return
        last = self.head.prev                    # NEW
        second_last = last.prev                  # NEW
        second_last.next = self.head             # NEW
        self.head.prev = second_last             # NEW
    # Reverse the linked list
    def reverse(self):
        if self.head is None or self.head.next == self.head:  # NEW
            return
        curr = self.head
        while True:                              # CHANGED
            curr.next, curr.prev = curr.prev, curr.next  # CHANGED
            curr = curr.prev                     # CHANGED
            if curr == self.head:                # NEW
                break
        self.head = self.head.next               # NEW
    # Count the nodes
    def count(self):
        if self.head is None:                    # NEW
            print("Count:", 0)                   # NEW
            return                               # NEW
        count = 0
        curr = self.head
        while True:                              # CHANGED
            count += 1
            curr = curr.next
            if curr == self.head:                # NEW
                break
        print("Count:", count)
    # Delete alternate nodes (2nd, 4th, 6th...)
    def deletealternate(self):
        if self.head is None or self.head.next == self.head:  # NEW
            return
        curr = self.head
        while curr.next != self.head:            # CHANGED
            temp = curr.next                     # NEW
            if temp == self.head:                # NEW
                break                            # NEW
            curr.next = temp.next                # CHANGED
            temp.next.prev = curr                # NEW
            curr = curr.next
    # Sum of two consecutive nodes
    def sumoftwoconsecutivenodes(self):
        if self.head is None or self.head.next == self.head:  # NEW
            return
        curr = self.head
        while curr.next != self.head:            # CHANGED
            print(curr.data + curr.next.data)
            curr = curr.next
    # Insert at a particular position (position starts from 1)
    def insertposition(self, data, position):
        if position < 1:                         # NEW
            print("Invalid position")
            return
        new = Node(data)
        if self.head is None:                    # NEW
            if position == 1:                    # NEW
                self.head = new                  # NEW
                new.next = new                   # NEW
                new.prev = new                   # NEW
            else:
                print("Invalid position")
            return                               # NEW
        if position == 1:
            self.insert_beginning(data)          # CHANGED
            return
        curr = self.head
        count = 1
        while count < position - 1 and curr.next != self.head:  # CHANGED
            curr = curr.next
            count += 1
        if count == position - 1:
            new.next = curr.next                 # NEW
            new.prev = curr                     # NEW
            curr.next.prev = new                 # NEW
            curr.next = new                      # NEW
        else:
            print("Invalid position")
    # Delete at a particular position (position starts from 1)
    def delposition(self, position):
        if self.head is None or position < 1:
            print("Invalid position")
            return
        if position == 1:
            self.delete_beginning()              # CHANGED
            return
        curr = self.head
        count = 1
        while count < position and curr.next != self.head:  # CHANGED
            curr = curr.next
            count += 1
        if count == position:
            curr.prev.next = curr.next           # NEW
            curr.next.prev = curr.prev           # NEW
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