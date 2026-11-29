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
            print("Stack is empty")
        else:
            print("Popped: ",self.top.data)
            self.top=self.top.next

    def pop_node(self):
        if self.top is not None:
            self.top=self.top.next

    def peek(self):
        if self.top is None:
            print("Stack is empty")
        else:
            print("TOP: ",self.top.data)

    def is_empty(self):
        return self.top is None

    def clear(self):
        self.top=None
        print("Stack Cleared!")

    def count(self):
        count=0
        curr=self.top
        while curr is not None:
            count+=1
            curr=curr.next
        print("Count: ",count)

    def search(self,data):
        curr=self.top
        pos=1
        while curr is not None:
            if curr.data==data:
                print("Element found at position: ",pos)
                return
            curr=curr.next
            pos+=1
        print("Element not found")

    def display(self):
        curr=self.top
        while curr is not None:
            print(curr.data,end=" ")
            curr=curr.next
        print("None")

    def reverse(self):
        temp=Stack()
        while self.top is not None:
            data=self.top.data
            self.pop_node()
            temp.push(data)
        self.top=temp.top
s=Stack()
s.push(10)
s.push(20)
s.push(30)
s.push(40)
s.push(50)
s.push(60)
print("Stack elements: ")
s.display()
print("\n")
s.pop()
print("\n")
s.peek()
s.count()
s.search(10)
print("\nReverse:")
s.reverse()
s.display()
s.clear()