"""Question 3. Online Shopping Price Management
An online shopping system stores product prices in a BST.
Tasks:
1. Insert prices: 500, 200, 800, 100, 300, 700, 900, 250.
2. Display prices in ascending order.
3. Count products costing more than 500.
4. Find the average product price.
5. Search for price 300.
6. Delete price 800.
7. Display nodes at level 2.
8. Count nodes at every level."""
class Node:
    def __init__(self,price):
        self.left=None
        self.price=price
        self.right=None
class BST:
    def __init__(self):
        self.root=None
    # Insert Price
    def insert(self,price):
        new=Node(price)
        if self.root is None:
            self.root=new
        else:
            temp=self.root
            while True:
                if new.price<temp.price:
                    if temp.left is None:
                        temp.left=new
                        break
                    else:
                        temp=temp.left
                else:
                    if temp.right is None:
                        temp.right=new
                        break
                    else:
                        temp=temp.right
    # Display Prices in Ascending Order
    def inorder(self,temp):
        if temp is not None:
            self.inorder(temp.left)
            print(temp.price,end=" ")
            self.inorder(temp.right)
    # Count Products Costing More Than 500
    def count_above(self,temp):
        if temp is None:
            return 0
        elif temp.price>500:
            return 1+self.count_above(temp.left)+self.count_above(temp.right)
        else:
            return self.count_above(temp.left)+self.count_above(temp.right)
    # Count Total Products
    def count(self,temp):
        if temp is None:
            return 0
        else:
            return 1+self.count(temp.left)+self.count(temp.right)
    # Calculate Total Price
    def total_price(self,temp):
        if temp is None:
            return 0
        else:
            return temp.price+self.total_price(temp.left)+self.total_price(temp.right)
    # Calculate Average Price
    def average(self):
        total=self.total_price(self.root)
        count=self.count(self.root)
        if count==0:
            return 0
        return total/count
    # Search Price
    def search(self,temp,value):
        if temp is None:
            return False
        elif temp.price==value:
            return True
        elif value<temp.price:
            return self.search(temp.left,value)
        else:
            return self.search(temp.right,value)
    # Find Minimum Node
    def helper(self,temp):
        while temp.left is not None:
            temp=temp.left
        return temp
    # Delete Price
    def delete(self,temp,value):
        if temp is None:
            return None
        if value<temp.price:
            temp.left=self.delete(temp.left,value)
        elif value>temp.price:
            temp.right=self.delete(temp.right,value)
        else:
            # No child
            if temp.left is None and temp.right is None:
                return None
            # Only right child
            elif temp.left is None:
                return temp.right
            # Only left child
            elif temp.right is None:
                return temp.left
            # Two children
            else:
                minnode=self.helper(temp.right)
                temp.price=minnode.price
                temp.right=self.delete(temp.right,minnode.price)
        return temp
    # Display Nodes at a Particular Level
    def print_level(self,temp,level):
        if temp is None:
            return
        if level==1:
            print(temp.price,end=" ")
        else:
            self.print_level(temp.left,level-1)
            self.print_level(temp.right,level-1)
    # Count Nodes at Every Level
    def count_level(self,temp,level):
        if temp is None:
            return 0
        if level==1:
            return 1
        return self.count_level(temp.left,level-1)+self.count_level(temp.right,level-1)
    # Calculate Height
    def height(self,temp):
        if temp is None:
            return 0
        left=self.height(temp.left)
        right=self.height(temp.right)
        return 1+max(left,right)
    # Display Count of Nodes at Every Level
    def level_count(self):
        h=self.height(self.root)
        for i in range(1,h+1):
            print(f"Level {i}: {self.count_level(self.root,i)} nodes")
# Main Program
t=BST()
# Insert Prices
t.insert(500)
t.insert(200)
t.insert(800)
t.insert(100)
t.insert(300)
t.insert(700)
t.insert(900)
t.insert(250)
# Display Prices in Ascending Order
print("Prices in Ascending Order:")
t.inorder(t.root)
# Count Products Costing More Than 500
print("\n\nProducts costing more than 500:",t.count_above(t.root))
# Average Product Price
print("Average Product Price:",round(t.average(),2))
# Search Price 300
print("Search 300:",t.search(t.root,300))
# Delete Price 800
print("\nDeleting Price 800")
t.root=t.delete(t.root,800)
# Display Updated BST
print("Prices after Deletion:")
t.inorder(t.root)
# Display Nodes at Level 2
print("\n\nNodes at Level 2:")
t.print_level(t.root,2)
# Count Nodes at Every Level
print("\n\nCount of Nodes at Every Level:")
t.level_count()