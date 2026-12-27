class Node:
    def __init__(self,data):
        self.left=None
        self.data=data
        self.right=None
class BST:
    def __init__(self):
        self.root=None
    def insert(self,newnode):
        if self.root is None:
            self.root=newnode
        else:
            temp=self.root
            while True:
                if newnode.data<temp.data:
                    if temp.left is None:
                        temp.left=newnode
                        break
                    else:
                        temp=temp.left
                else:
                    if temp.right is None:
                        temp.right=newnode
                        break
                    else:
                        temp=temp.right
    def inorder(self,temp):
        if temp is not None:
            self.inorder(temp.left)
            print(temp.data,end=" ")
            self.inorder(temp.right)
    def preorder(self,temp):
        if temp is not None:
            print(temp.data,end=" ")
            self.preorder(temp.left)
            self.preorder(temp.right)
    def postorder(self,temp):
        if temp is not None:
            self.postorder(temp.left)
            self.postorder(temp.right)
            print(temp.data,end=" ")
    def min(self,temp):
        while temp.left is not None:
            temp=temp.left
        return temp.data
    def max(self,temp):
        while temp.right is not None:
            temp=temp.right
        return temp.data
    def mindel(self,temp):
        while temp.left is not None:
            temp=temp.left
        return temp
    def descending(self,temp):
        if temp is not None:
            self.descending(temp.right)
            print(temp.data,end=" ")
            self.descending(temp.left)
    def delete(self,temp,value):
        if temp is None:
            return temp
        if value<temp.data:
            temp.left=self.delete(temp.left,value)
        elif value>temp.data:
            temp.right=self.delete(temp.right,value)
        else:
            if temp.left is None and temp.right is None:
                return None
            elif temp.left is None:
                return temp.right
            elif temp.right is None:
                return temp.left
            else:
                minnode=self.mindel(temp.right)
                temp.data=minnode.data
                temp.right=self.delete(temp.right,minnode.data)
    def search(self,key):
        temp=self.root
        while temp:
            if temp.data==key:
                return True
            elif key<temp.data:
                temp=temp.left
            else:
                temp=temp.right
        return False
b=BST()
b.insert(Node(10))
b.insert(Node(20))
b.insert(Node(30))
b.insert(Node(40))
b.insert(Node(50))
b.inorder(b.root)
b.preorder(b.root)
b.postorder(b.root)
b.root=b.delete(b.root,40)
if b.search(50):
    print("Found")
else:
    print("Not Found")
b.descending(b.root)