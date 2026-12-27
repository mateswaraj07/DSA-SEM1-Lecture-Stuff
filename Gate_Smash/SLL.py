# class Node:
#   def __init__(self,data):
#     self.data=data
#     self.next=None
# n1=Node(10)
# n2=Node(20)
# n3=Node(30)
# n4=Node(40)
# n1.next=n2
# n2.next=n3
# n3.next=n4
# head=n1
# curr=head
# while curr is not None:
#   print(curr.data, end=" -> ")
#   curr=curr.next
# print("None")
# print()
# print("Adding node at beginning.")
# head=n1
# new=Node(50)
# new.next=head
# head=new
# curr=head
# while curr is not None:
#   print(curr.data, end=" -> ")
#   curr=curr.next
# print("None")
# print()
# print("Deleting at beginning.")
# if head is not None:
#   head=head.next
#   curr=head
# while curr is not None:
#   print(curr.data, end=" -> ")
#   curr=curr.next
# print("None")
# print()
# print("Deleting at last.")
# curr=head
# while curr.next.next is not None:
#   curr=curr.next
# curr.next=None
# curr=head
# while curr is not None:
#   print(curr.data, end=" -> ")
#   curr=curr.next
# print("None")
# print()
# print("Deleting a particular node.")
# curr=head
# while curr.next.data != 30:
#   curr=curr.next
# curr.next=curr.next.next
# curr=head
# while curr is not None:
#   print(curr.data, end=" -> ")
#   curr=curr.next
# print("None")
# print()
# print("Inserting at last.")
# new=Node(60)
# head=n1
# curr=head
# while curr.next is not None:
#   curr=curr.next
# curr.next=new
# curr=head
# while curr is not None:
#   print(curr.data, end=" -> ")
#   curr=curr.next
# print("None")
# print()
# print("Inserting at 3rd position.")
# new=Node(25)
# curr=n1
# while curr is not None and curr.data!=20:
#   curr=curr.next
# new.next=curr.next
# curr.next=new
# curr=head
# while curr is not None:
#   print(curr.data, end=" -> ")
#   curr=curr.next
# print("None")
# print()
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None
class LinkedList:
    def __init__(self):
        self.head = None
    # Display linked list
    def display(self):
        curr = self.head
        while curr is not None:
            print(curr.data, end=" -> ")
            curr = curr.next
        print("None")
    # Insert at beginning
    def insert_beginning(self, data):
        new = Node(data)
        new.next = self.head
        self.head = new
    # Delete at beginning
    def delete_beginning(self):
        if self.head is not None:
            self.head = self.head.next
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
    # Delete at last
    def delete_last(self):
        if self.head is None:
            return
        if self.head.next is None:
            self.head = None
            return
        curr = self.head
        while curr.next.next is not None:
            curr = curr.next
        curr.next = None
    # Reverse the linked list
    def reverse(self):
        prev = None
        curr = self.head
        while curr is not None:
            nextnode = curr.next
            curr.next = prev
            prev = curr
            curr = nextnode
        self.head = prev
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
            curr.next = curr.next.next
            curr = curr.next
    # Sum of two consecutive nodes
    def sumoftwoconsecutivenodes(self):
        curr = self.head
        while curr is not None and curr.next is not None:
            print(curr.data + curr.next.data)
            curr = curr.next
    # Insert at a particular position (position starts from 1)
    def insertposition(self, data, position):
        new = Node(data)
        if position == 1:
            new.next = self.head
            self.head = new
            return
        curr = self.head
        count = 1
        while curr is not None and count < position - 1:
            curr = curr.next
            count += 1
        if curr is not None:
            new.next = curr.next
            curr.next = new
        else:
            print("Invalid position")
    # Delete at a particular position (position starts from 1)
    def delposition(self, position):
        if self.head is None:
            return
        if position == 1:
            self.head = self.head.next
            return
        curr = self.head
        count = 1
        while curr.next is not None and count < position - 1:
            curr = curr.next
            count += 1
        if curr.next is not None:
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