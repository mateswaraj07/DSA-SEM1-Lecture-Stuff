class Node:
    def __init__(self,data):
        self.data=data
        self.next=None
class SLL:
    def __init__(self):
        self.head=None
    def insert_beg(self,data):
        new=Node(data)
        new.next=self.head
        self.head=new
    def insert_end(self,data):
        new=Node(data)
        if self.head is None:
            self.head=new
            return
        curr=self.head
        while curr.next is not None:
            curr=curr.next
        curr.next=new
    def insert_pos(self,data,pos):
        new=Node(data)
        if pos==1:
            new.next=self.head
            self.head=new
            return
        curr=self.head
        for i in range(pos-2):
            curr=curr.next
        new.next=curr.next
        curr.next=new
    def display(self):
        if self.head is None:
            print("List is empty")
            return
        curr=self.head
        while curr is not None:
            print(curr.data,end="-> ")
            curr=curr.next
        print("None")
    def delete_beg(self):
        if self.head is not None:
            self.head=self.head.next
    def delete_end(self):
        if self.head is None:
            return
        if self.head.next is None:
            self.head=None
            return
        curr=self.head
        while curr.next.next is not None:
            curr=curr.next
        curr.next=None
    def delete_pos(self,pos):
        if self.head is None:
            return
        if pos==1:
            self.head=self.head.next
            return
        curr=self.head
        for i in range(pos-2):
            curr=curr.next
        curr.next=curr.next.next
    def count_node(self):
        count=0
        curr=self.head
        while curr is not None:
            count+=1
            curr=curr.next
        print("Count: ",count)
    def reverse(self):
        prev=None
        curr=self.head
        while curr is not None:
            nextnode=curr.next
            curr.next=prev
            prev=curr
            curr=nextnode
        self.head=prev
s=SLL()
s.insert_beg(10)
s.insert_beg(20)
s.insert_end(30)
s.display()
s.insert_pos(40,2)
s.insert_pos(50,3)
s.display()
s.count_node()
s.reverse()
s.delete_beg()
s.delete_end()
s.delete_pos(4)
s.display()