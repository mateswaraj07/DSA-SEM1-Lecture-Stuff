"""Q2. Bank Customer Token System
Develop a Python program to manage customers waiting for banking services.
Requirements:
1. Accept token number, customer name and service type.
2. Customers must be served according to their arrival order.
Write the following functions:
1. add_customer()
2. display_next()
3. serve_customer()
4. display_all()"""
class Node:
    def __init__(self,tno,cname,stype):
        self.tno=tno
        self.cname=cname
        self.stype=stype
        self.next=None
class LQ:
    def __init__(self):
        self.front=None
        self.rear=None
    def add_customer(self,tno,cname,stype):
        new=Node(tno,cname,stype)
        if self.front is None:
            self.front=new
            self.rear=new
        else:
            self.rear.next=new
            self.rear=new
        print("Customer Added...")
    def display_next(self):
        if self.front is None:
            print("No Customer!")
        else:
            print(f"Next Customer: {self.front.tno, self.front.cname, self.front.stype}")
    def serve_customer(self):
        if self.front is None:
            print("All served...")
        else:
            print(f"Served: {self.front.tno, self.front.cname, self.front.stype}")
            if self.front==self.rear:
                self.front=self.rear=None
            else:
                self.front=self.front.next
    def display_all(self):
        if self.front is None:
            print("No Customer!")
        else: 
            temp=self.front
            while temp is not None:
                print(f"Customer: {temp.tno, temp.cname, temp.stype}")
                temp=temp.next
q=LQ()
q.add_customer(101,"Rahul","Deposit")
q.add_customer(102,"Amit","Withdraw")
q.add_customer(103,"Sneha","Deposit")
q.add_customer(104,"Rohit","Withdraw")
print("\nAll Customers:")
q.display_all()
q.display_next()
q.serve_customer()
q.display_all()