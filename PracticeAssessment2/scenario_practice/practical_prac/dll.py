class Node:
    def __init__(self,data):
        self.prev=None
        self.data=data
        self.next=None
class DLL:
    def __init__(self):
        self.head=None
    def insert_beg(self,data):
        new=Node(data)
        if self.head is None:
            self.head=new
        else:
            new.next=self.head
            self.head.prev=new
            self.head=new
    def insert_end(self,data):
        new=Node(data)
        if self.head is None:
            self.head=new
        else:
            temp=self.head
            while temp.next is not None:
                temp=temp.next
            temp.next=new
            new.prev=temp
    def display(self):
        if self.head is None:
            print("List is empty")
        else:
            temp=self.head
            while temp is not None:
                print(temp.data,end="<=>")
                temp=temp.next
            print("None")
    def delete_beg(self):
        if self.head is None:
            print("List is empty")
        else:
            self.head=self.head.next
            if self.head is not None:
                self.head.prev=None
    def delete_end(self):
        if self.head is None:
            print("List is empty")
        elif self.head.next is None:
            self.head=None
        else:
            temp=self.head
            while temp.next is not None:
                temp=temp.next
            temp.prev.next=None
    def cnt(self):
        curr=self.head
        c=0
        while curr is not None:
            c+=1
            curr=curr.next
        print("Count: ",c)
    def reverse(self):
        temp=self.head
        while temp.next is not None:
            temp=temp.next
        while temp is not None:
            print(temp.data,end="<=>")
            temp=temp.prev
        print("None")

d=DLL()
d.insert_end(10)
d.insert_end(20)
d.insert_end(30)
d.insert_beg(40)
d.insert_beg(50)
d.display()
d.reverse()
d.cnt()
d.delete_beg()
d.delete_end()
d.display()