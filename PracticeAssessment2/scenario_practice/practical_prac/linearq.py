class Node:
    def __init__(self,data):
        self.data=data
        self.next=None
class LQ:
    def __init__(self):
        self.front=None
        self.rear=None
    def enqueue(self,data):
        new=Node(data)
        if self.rear is None:
            self.front=self.rear=new
        else:
            self.rear.next=new
            self.rear=new
    def dequeue(self):
        if self.front is None:
            print("Queue is Empty")
            return
        print("Deleted: ",self.front.data)
        self.front=self.front.next
        if self.front is None:
            self.rear=None
    def display(self):
        if self.front is None:
            print("Queue is Empty")
            return
        curr=self.front
        while curr is not None:
            print(curr.data,end="-> ")
            curr=curr.next
        print("None")
    def is_empty(self):
        return self.front is None
    def peek(self):
        if self.front is not None:
            print("Front: ",self.front.data)
        else:
            print("Queue is empty")
    def peek_last(self):
        if self.rear is not None:
            print("Rear: ",self.rear.data)
        else:
            print("Queue is empty")
    def count(self):
        count=0
        curr=self.front
        while curr is not None:
            count+=1
            curr=curr.next
        print("Count: ",count)
    def search(self,target):
        curr=self.front
        pos=1
        while curr is not None:
            if curr.data==target:
                print("Found at Position: ",pos)
                return
            curr=curr.next
            pos+=1
        print("Element Not Found")
    def clear(self):
        self.front=self.rear=None
        print("Cleared!")
    def reverse(self):
        prev=None
        curr=self.front
        self.rear=self.front
        while curr is not None:
            nextnode=curr.next
            curr.next=prev
            prev=curr
            curr=nextnode
        self.front=prev
q=LQ()
q.enqueue(10)
q.enqueue(20)
q.enqueue(30)
q.enqueue(40)
q.enqueue(50)
q.enqueue(60)
q.display()
q.peek()
q.peek_last()
q.dequeue()
q.display()
q.is_empty()
q.search(30)
q.count()
q.clear()
q.display()