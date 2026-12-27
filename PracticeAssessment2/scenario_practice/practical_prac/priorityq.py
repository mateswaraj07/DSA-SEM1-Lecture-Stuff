class Node:
    def __init__(self,data,priority):
        self.data=data
        self.priority=priority
        self.next=None
class PQ:
    def __init__(self):
        self.front=None
    def enqueue(self,data,priority):
        new=Node(data,priority)
        if self.front is None or priority<=self.front.priority:
            new.next=self.front
            self.front=new
        else:
            temp=self.front
            while temp.next is not None and temp.next.priority<=priority:
                temp=temp.next
            new.next=temp.next
            temp.next=new
        print("added")
    def dequeue(self):
        if self.front is None:
            print("Queue is Empty")
        else:
            print("Removed: ",self.front.data)
            self.front=self.front.next
    def peek(self):
        if self.front is not None:
            print("Front: ",self.front.data)
        else:
            print("Queue is Empty")
    def display(self):
        if self.front is None:
            print("Queue is Empty")
        else:
            temp=self.front
            while temp is not None:
                print(temp.data,end="-> ")
                temp=temp.next
    def count(self):
        temp=self.front
        c=0
        while temp is not None:
            c+=1
            temp=temp.next
        print("Count: ",c)
q=PQ()
q.enqueue(10,3)
q.enqueue(20,1)
q.enqueue(30,2)
q.display()
q.count()
q.peek()
q.dequeue()