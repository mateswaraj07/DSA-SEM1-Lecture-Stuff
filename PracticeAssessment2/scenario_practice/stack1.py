"""Question 1
Mobile Call History Management
A mobile phone maintains recently received calls using a stack. The latest received call is
stored at the top.
Requirements:
1. Push a phone number whenever a new call is received.
2. Display all received phone numbers.
3. Remove the most recent call from the history.
4. Display the latest received phone number.
5. Search for a particular phone number.
6. Display the total number of received calls.
Suggestions:
• push(), pop(), peek()
• display(), search(), count()
• Store phone numbers as integers or strings."""
class Node:
    def __init__(self,data):
        self.data=data
        self.next=None
class Stack:
    def __init__(self):
        self.top=None
    def push(self,data):
        new=Node(data)
        new.next=self.top
        self.top=new
    def pop(self):
        if self.top is None:
            print("Stack is empty!")
        else:
            print("Popped: ", self.top.data)
            self.top=self.top.next
    def display(self):
        if self.top is None:
            print("Stack is Empty!")
        curr=self.top
        while curr is not None:
            print(curr.data, end=" ")
            curr=curr.next
        print()
    def peek(self):
        if self.top is None:
            print("Stack is empty!")
        else:
            return self.top.data
    def search(self, target):
        curr = self.top
        count = 1
        while curr is not None:
            if curr.data == target:
                print(f"Found at {count} position")
                return
            curr = curr.next
            count += 1
        print("Not Found!")
    def count(self):
        curr=self.top
        count=0
        while curr is not None:
            count+=1
            curr=curr.next
        print("Total number of call received: ",count)
s=Stack()
s.push(9087654321)
s.push(8907654321)
s.push(7890654321)
s.push(8790654213)
s.push(7980654312)
print("\nStack: ")
s.display()
s.pop()
s.display()
print("Recent added: ",s.peek())
print("Searched for: 7980654312")
s.search(7980654312)
s.count()