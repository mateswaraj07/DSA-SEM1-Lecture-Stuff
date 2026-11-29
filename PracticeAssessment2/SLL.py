"""
A supermarket maintains product information using a singly linked list. 
Each node contains Product ID, Product Name, Quantity, and Price. 
Requirements:
1. Add a new product. 
2. Search for a product using Product ID. 
3. Update product quantity. 
4. Delete a product that is discontinued. 
5. Display all products. 
6. Find the product with the highest price. 
7. Display products whose quantity is below a specified limit.
"""
class Node:
    def __init__(self,pid,pname,qty,price):
        self.pid=pid
        self.pname=pname
        self.qty=qty
        self.price=price
        self.next=None
class SLL:
    def __init__(self):
        self.head=None
    #Insert
    def add_product(self,pid,pname,qty,price):
        new=Node(pid,pname,qty,price)
        if self.head is None:
            self.head=new
        else:
            temp=self.head
            while temp.next is not None:
                temp=temp.next
            temp.next=new
        print("Product Added")
    #Search
    def search(self,pid):
        if self.head is None:
            print("List is empty!")
        else:
            temp=self.head
            while temp is not None:
                if temp.pid==pid:
                    print("Product Found!")
                    print(temp.pid,temp.pname,temp.qty,temp.price)
                    return
                temp=temp.next
            print("Product Not Found!")
    #Update
    def update(self,pid,new_qty):
        if self.head is None:
            print("List is empty!")
        else:
            temp=self.head
            while temp is not None:
                if temp.pid==pid:
                    temp.qty=new_qty
                    print("Quantity Updated")
                    return
                temp=temp.next
            print("Product Not Found!")
    #Delete
    def delete(self,pid):
        temp=self.head
        prev=None
        while temp is not None:
            if temp.pid==pid:
                if prev is None:
                    self.head=temp.next
                else:
                    prev.next=temp.next
                print("Product Deleted!")
                return
            prev=temp
            temp=temp.next
        print("Product Not found!")
    #Display
    def display(self):
        if self.head is None:
            print("List is Empty!")
            return
        temp=self.head
        while temp is not None:
            print(temp.pid,temp.pname,temp.qty,temp.price)
            temp=temp.next
    #Highest
    def highest_price(self):
        if self.head is None:
            print("List is Empty!")
            return
        temp=self.head
        highest=self.head
        while temp is not None:
            if temp.price>highest.price:
                highest=temp
            temp=temp.next
        print("Highest Price: ",highest.pname, highest.price)
    #Display low qty prods
    def low_qty(self,limit):
        temp=self.head
        while temp.next is not None:
            if temp.qty<limit:
                print(temp.pname, temp.qty)
            temp=temp.next
l=SLL()
l.add_product(101, "Rice", 50, 60)
l.add_product(102, "Sugar", 10, 45)
l.add_product(103, "Wheat", 15, 80)
l.add_product(104, "Oil", 40, 150)
print("\nAll Products:")
l.display()
print("Search: ")
l.search(120)
print("Update: ")
l.update(102,100)
print("Highest Qty: ")
l.highest_price()
print("Low Qty: ")
l.low_qty(20)