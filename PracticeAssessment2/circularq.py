class Node:
    def __init__(self,data):
        self.data=data
        self.next=None
class CQ:
    def __init__(self):
        self.front=None
        self.rear=None
    def enqueue(self,data):
        new=Node(data)
        if self.front is None:
            self.front=new
            self.rear=new
            self.rear.next=self.front
        else:
            self.rear.next=new
            self.rear=new
            self.rear.next=self.front
        print(data, "inserted")
    def dequeue(self):
        if self.front is None:
            print("Queue is empty!")
        elif self.front==self.rear:
            print("Deleted: ",self.front.data)
            self.front=self.rear=None
        else:
            print("Deleted: ",self.front.data)
            self.front=self.front.next
            self.rear.next=self.front
    def peek(self):
        if self.front is None:
            print("Queue is Empty!")
        else:
            print("Front: ",self.front.data)
    def display_all(self):
        if self.front is None:
            print("Queue is empty!")
        else:
            temp=self.front
            while True:
                print(temp.data,end=" ")
                temp=temp.next
                if temp==self.front:
                    break
            print("(Back to front)")
q=CQ()
q.enqueue(10)
q.enqueue(20)
q.enqueue(30)
q.enqueue(40)
q.enqueue(50)
q.enqueue(60)
print("\nCircular Queue: ")
q.display_all()
q.peek()
q.dequeue()
q.display_all()