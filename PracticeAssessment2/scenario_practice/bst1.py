"""Question 1. Library Book Management
A library stores book ID numbers in a Binary Search Tree (BST).
Tasks:
1. Insert the book IDs: 45, 25, 65, 15, 35, 55, 75.
2. Display book IDs in ascending order.
3. Find the highest and lowest book IDs.
4. Search for book ID 35.
5. Delete book ID 25.
6. Count the total number of books.
7. Display the tree level-wise."""
class Node:
    def __init__(self,bid):
        self.left=None
        self.bid=bid
        self.right=None
class BST:
    def __init__(self):
        self.root=None
    def insert(self,bid):
        new=Node(bid)
        if self.root is None:
            self.root=new
        else:
            temp=self.root
            while True:
                if new.bid<temp.bid:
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
    def inorder(self,temp):
        if temp is not None:
            self.inorder(temp.left)
            print(temp.bid, end=" ")
            self.inorder(temp.right)
    def highest(self,temp):
        while temp.right is not None:
            temp=temp.right
        return temp.bid
    def lowest(self,temp):
        while temp.left is not None:
            temp=temp.left
        return temp.bid
    def search(self,temp,value):
        if temp is None:
            return False
        elif temp.bid==value:
            return True
        elif value<temp.bid:
            return self.search(temp.left,value)
        else:
            return self.search(temp.right,value)
    def count(self,temp):
        if temp is None:
            return 0
        else:
            return 1+self.count(temp.left)+self.count(temp.right)
    def helper(self,temp):
        while temp.left is not None:
            temp=temp.left
        return temp
    def delete(self,temp,value):
        if temp is None:
            return None
        if value<temp.bid:
            temp.left=self.delete(temp.left,value)
        elif value>temp.bid:
            temp.right=self.delete(temp.right,value)
        else:
            #No child
            if temp.left is None and temp.right is None:
                return None
            #Only left child
            elif temp.right is None:
                return temp.left
            #Only right child
            elif temp.left is None:
                return temp.right
            #Two children
            else:
                minnode=self.helper(temp.right)
                temp.bid=minnode.bid
                temp.right=self.delete(temp.right,minnode.bid)
        return temp
    def height(self, temp):
        if temp is None:
            return 0
        left = self.height(temp.left)
        right = self.height(temp.right)
        return 1 + max(left, right)
    def print_level(self, temp, level):
        if temp is None:
            return
        if level == 1:
            print(temp.bid, end=" ")
        else:
            self.print_level(temp.left, level - 1)
            self.print_level(temp.right, level - 1)
    def level_order(self):
        h = self.height(self.root)
        for i in range(1, h + 1):
            self.print_level(self.root, i)
    
t = BST()
t.insert(45)
t.insert(25)
t.insert(65)
t.insert(15)
t.insert(35)
t.insert(55)
t.insert(75)
t.inorder(t.root)
print(f"\nHighest Book ID: {t.highest(t.root)}\nLowest Book ID: {t.lowest(t.root)}")
print(t.search(t.root,65))
print(t.search(t.root,15))
print(t.search(t.root,45))
print(t.search(t.root,74))
print(f"Total Number of Books: {t.count(t.root)}")
print("Deleting Book ID 25")
t.root=t.delete(t.root,25)
t.inorder(t.root)
print("\nLevel Order Traversal:")
t.level_order()