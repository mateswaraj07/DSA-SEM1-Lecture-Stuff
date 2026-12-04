"""Question 2 ·
Parcel Dispatch Management
A courier company maintains parcels using a stack. The last parcel stored is dispatched
first.
Requirements:
1. Push a parcel ID whenever a parcel arrives.
2. Display all available parcel IDs.
3. Dispatch the most recently arrived parcel.
4. Display the next parcel to be dispatched.
5. Search for a particular parcel ID.
6. Count the total available parcels.
7. Clear all parcel records after dispatch operations are completed.
Suggestions:
• Use clear() for removing all nodes.
• Use pop() for dispatching.
• Remember to handle an empty stack."""
class Node:
    def __init__(self,pid):
        self.pid=pid
        self.next=None
class Stack:
    def __init__(self):
        self.top=None

    def push(self,pid):
        new=Node(pid)
        new.next=self.top
        self.top=new

    def display_all(self):
        if self.top is None:
            print("Stack is empty!")
        else:
            curr=self.top
            while curr is not None:
                print(curr.pid, end=" ")
                curr=curr.next
            print("None")

    def pop(self):
        if self.top is None:
            print("Stack is Empty!")
        else:
            print("Popped: ",self.top.pid)
            self.top=self.top.next

    def peek(self):
        if self.top is not None:
            print("Next parcel to be dispatched is: ",self.top.pid)
        else:
            print("Stack is Empty!")

    def search(self,target):
        if self.top is None:
            print("Stack is empty!")
        else:
            curr=self.top
            count=1
            while curr is not None:
                if curr.pid == target:
                    print("Found at position: ",count)
                    return
                else:
                    curr=curr.next
                    count+=1
            print("Not Found")

    def count(self):
        if self.top is None:
            print("Count: 0")
        else:
            count=0
            curr=self.top
            while curr is not None:
                count+=1
                curr=curr.next
            return count

    def clear(self):
        self.top=None
        print("All parcels cleared!")

s=Stack()
s.push(101)
s.push(102)
s.push(103)
s.push(104)
s.push(105)
s.push(106)
s.push(107)
s.push(108)
s.push(109)
s.push(110)
s.display_all()
s.peek()
s.pop()
s.display_all()
s.count()
s.search(102)
s.clear()
s.count()