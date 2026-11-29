class Node:
    def __init__(self,data):
        self.data=data
        self.next=None
class Queue:
    def __init__(self):
        self.front=None
        self.rear=None
    def enqueue(self,data):
        new=Node(data)
        if self.front is None:
            self.front=new
            self.rear=new
        else:
            self.rear.next=new
            self.rear=new
        print(data," inserted")
    def dequeue(self):
        if self.front is None:
            print("Queue is empty!")
        else:
            print("Deleted: ",self.front.data)
            if self.front==self.rear:
                self.front=None
                self.rear=None
            else:
                self.front=self.front.next
    def peek(self):
        if self.front is None:
             print("Queue is empty!")
        else:
            print("Front: ",self.front.data)
    def display_all(self):
        if self.front is None:
            print("Queue is empty!")
        else:
            temp=self.front
            while temp is not None:
                print(temp.data,end="-> ")
                temp=temp.next
            print("None")
q=Queue()
q.enqueue(10)
q.enqueue(20)
q.enqueue(30)
print("Queue:")
q.display_all()
q.dequeue()
q.peek()
q.display_all()