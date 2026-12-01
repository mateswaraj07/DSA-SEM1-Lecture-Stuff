'''1. Hospital Emergency Management
Develop a Python program to manage patients in a hospital using a Priority Queue.
Requirements:
1. Accept patient ID, name and priority.
2. Priority 1 = Critical, 2 = Serious, 3 = Normal.
3. Patients with higher priority must be treated first.
Write the following functions:
• enqueue() – Add patient.
• peek() – Display next patient.
• dequeue() – Remove treated patient.
• display_all() – Display all waiting patients'''
class Node:
    def __init__(self,pid,pname,priority):
        self.pid=pid
        self.pname=pname
        self.priority=priority
        self.next=None
class PQ:
    def __init__(self):
        self.front=None
    def enqueue(self,pid,pname,priority):
        new=Node(pid,pname,priority)
        if self.front is None or priority<self.front.priority:
            new.next=self.front
            self.front=new
        else:
            temp=self.front
            while temp.next is not None and temp.next.priority<=priority:
                temp=temp.next
            new.next=temp.next
            temp.next=new
        print("Patient Added Successfully!")
        
    def peek(self):
        if self.front is None:
            print("Queue is empty!")
        else:
            print(f"\nNext Patient: PID: {self.front.pid} Pname: {self.front.pname} Priority: {self.front.priority}\n")
    def dequeue(self):
        if self.front is None:
            print("Queue is Empty!")
        else:
            print("Patient Treated:",end=" ")
            print(f"PID: {self.front.pid} Pname: {self.front.pname} Priority: {self.front.priority}\n")
            self.front=self.front.next
    def display(self):
        if self.front is None:
            print("Queue is empty!")
        curr=self.front
        while curr is not None:
            print(f"\nID: {curr.pid}\nName: {curr.pname}\nPriority: {curr.priority}")
            curr=curr.next

q=PQ()
q.enqueue(101,"Swaraj",3)
q.enqueue(102,"Shreepad",1)
q.enqueue(103,"Pranav",2)
q.peek()
q.dequeue()
q.peek()
q.display()