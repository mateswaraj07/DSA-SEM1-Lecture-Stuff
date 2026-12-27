# class Node:
#     def __init__(self, data):
#         self.data = data
#         self.next = None
# n1 = Node(10)
# n2 = Node(20)
# n3 = Node(30)
# n4 = Node(40)
# n1.next = n2
# n2.next = n3
# n3.next = n4
# n4.next = n1
# head = n1
# def display():
#     if head is None:
#         print("Empty List")
#         return
#     curr = head
#     while True:
#         print(curr.data, end=" -> ")
#         curr = curr.next
#         if curr == head:
#             break
#     print("(back to head)")
# display()
# print()
# print("Adding node at beginning.")
# new = Node(50)
# curr = head
# while curr.next != head:
#     curr = curr.next
# new.next = head
# curr.next = new
# head = new
# display()
# print()
# print("Deleting at beginning.")
# if head is not None:
#     if head.next == head:
#         head = None
#     else:
#         curr = head
#         while curr.next != head:
#             curr = curr.next
#         head = head.next
#         curr.next = head
# display()
# print()
# print("Deleting at last.")
# if head is not None:
#     if head.next == head:
#         head = None
#     else:
#         curr = head
#         while curr.next.next != head:
#             curr = curr.next
#         curr.next = head
# display()
# print()
# print("Deleting a particular node (30).")
# if head is not None:
#     curr = head
#     while curr.next != head and curr.next.data != 30:
#         curr = curr.next
#     if curr.next.data == 30:
#         curr.next = curr.next.next
# display()
# print()
# print("Inserting at last.")
# new = Node(60)
# if head is None:
#     head = new
#     new.next = head
# else:
#     curr = head
#     while curr.next != head:
#         curr = curr.next
#     curr.next = new
#     new.next = head
# display()
# print()
# print("Inserting at 3rd position.")
# new = Node(25)
# curr = head
# pos = 1
# while pos < 2 and curr.next != head:
#     curr = curr.next
#     pos += 1
# new.next = curr.next
# curr.next = new
# display()
 
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None
class LinkedList:
    def __init__(self):
        self.head = None
    # Display linked list
    def display(self):
        if self.head is None:                 # NEW
            print("Empty list")               # NEW
            return                            # NEW
        curr = self.head
        while True:                           # NEW: circular traversal
            print(curr.data, end=" -> ")
            curr = curr.next
            if curr == self.head:             # NEW: stop at head
                break
        print("(back to head)")                # NEW
    # Insert at beginning
    def insert_beginning(self, data):
        new = Node(data)
        if self.head is None:                  # NEW
            self.head = new                    # NEW
            new.next = self.head               # NEW: point to itself
            return                             # NEW
        curr = self.head                       # NEW: find last node
        while curr.next != self.head:          # NEW
            curr = curr.next                   # NEW
        new.next = self.head
        curr.next = new                        # NEW: last points to new
        self.head = new
    # Delete at beginning
    def delete_beginning(self):
        if self.head is None:
            return
        if self.head.next == self.head:        # NEW: only one node
            self.head = None                   # NEW
            return                             # NEW
        curr = self.head                       # NEW: find last node
        while curr.next != self.head:          # NEW
            curr = curr.next                   # NEW
        self.head = self.head.next
        curr.next = self.head                  # NEW: reconnect last node
    # Insert at last
    def insert_last(self, data):
        new = Node(data)
        if self.head is None:
            self.head = new
            new.next = self.head               # NEW
            return
        curr = self.head
        while curr.next != self.head:          # CHANGED
            curr = curr.next
        curr.next = new
        new.next = self.head                   # NEW
    # Delete at last
    def delete_last(self):
        if self.head is None:
            return
        if self.head.next == self.head:        # NEW
            self.head = None                   # NEW
            return                             # NEW
        curr = self.head
        while curr.next.next != self.head:     # CHANGED
            curr = curr.next
        curr.next = self.head                  # CHANGED: reconnect to head
    # Reverse the linked list
    def reverse(self):
        if self.head is None or self.head.next == self.head:  # NEW
            return
        prev = self.head                       # CHANGED
        curr = self.head.next                  # CHANGED
        while curr != self.head:               # CHANGED
            nextnode = curr.next
            curr.next = prev
            prev = curr
            curr = nextnode
        self.head.next = prev                  # NEW: close circle
        self.head = prev                       # CHANGED
    # Count the nodes
    def count(self):
        if self.head is None:                  # NEW
            print("Count:", 0)                 # NEW
            return                             # NEW
        count = 0
        curr = self.head
        while True:                            # CHANGED
            count += 1
            curr = curr.next
            if curr == self.head:              # NEW
                break
        print("Count:", count)
    # Delete alternate nodes (2nd, 4th, 6th...)
    def deletealternate(self):
        if self.head is None or self.head.next == self.head:  # NEW
            return
        curr = self.head
        while curr.next != self.head and curr.next.next != self.head:  # CHANGED
            curr.next = curr.next.next
            curr = curr.next
        if curr.next != self.head:             # NEW: handle final node
            curr.next = self.head              # NEW
    # Sum of two consecutive nodes
    def sumoftwoconsecutivenodes(self):
        if self.head is None or self.head.next == self.head:  # NEW
            return
        curr = self.head
        while curr.next != self.head:          # CHANGED
            print(curr.data + curr.next.data)
            curr = curr.next
    # Insert at a particular position (position starts from 1)
    def insertposition(self, data, position):
        if position < 1:                       # NEW
            print("Invalid position")          # NEW
            return                             # NEW
        new = Node(data)
        if position == 1:
            if self.head is None:              # NEW
                self.head = new                # NEW
                new.next = self.head           # NEW
                return                         # NEW
            curr = self.head                   # NEW: find last node
            while curr.next != self.head:      # NEW
                curr = curr.next               # NEW
            new.next = self.head
            curr.next = new                    # NEW
            self.head = new
            return
        curr = self.head
        count = 1
        while curr is not None and count < position - 1:  # CHANGED
            if curr.next == self.head:         # NEW
                print("Invalid position")      # NEW
                return                         # NEW
            curr = curr.next
            count += 1
        if curr is not None:
            new.next = curr.next
            curr.next = new
        else:
            print("Invalid position")
    # Delete at a particular position (position starts from 1)
    def delposition(self, position):
        if self.head is None or position < 1:  # NEW
            print("Invalid position")          # NEW
            return
        if position == 1:
            self.delete_beginning()            # CHANGED: handles circular links
            return
        curr = self.head
        count = 1
        while count < position - 1 and curr.next != self.head:  # CHANGED
            curr = curr.next
            count += 1
        if count == position - 1 and curr.next != self.head:
            curr.next = curr.next.next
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