"""
Develop a Python program to manage patients in a hospital using a Priority QueueRequirements:
1. Accept patient ID, patient name and priority
2. Priority 1 represents Critical, 2 represents Serious and 3 represents
Normal
3. Patients with higher priority must be treated first
Write following functions
1. Add Patient (enqueue)
2. Display the next patient to be treated. (display_next)
3. Remove a patient from the queue after treatment. (dequeue)
4. Display all waiting patients in priority order(display_all)
"""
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
    def display_next(self): #peek()
        if self.front is None:
            print("Queue is empty!")
        else:
            print(f"Next patient to be treated:\nID: {self.front.pid}\nName: {self.front.pname}\nPriority: {self.front.priority}")
    def dequeue(self):
        if self.front is None:
            print("Queue is Empty!")
        else:
            print("Patient Treated: ",self.front.pname)
            self.front=self.front.next
    def display_all(self):
        if self.front is None:
            print("No waiting patients!")
        else:
            temp=self.front
            while temp is not None:
                print(f"\nID: {self.front.pid}\nName: {self.front.pname}\nPriority: {self.front.priority}")
                temp=temp.next
p=PQ()
p.enqueue(101,"Rahul",3)
p.enqueue(102,"Amit",1)
p.enqueue(103,"Sneha",2)
print("\nAll waiting patients:")
p.display_all()
print("\nNext Patient:")
p.display_next()
print("\nAfter Treatment: ")
p.dequeue()
print("Remaining patients: ")
p.display_all()