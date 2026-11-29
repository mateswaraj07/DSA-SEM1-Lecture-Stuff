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
                if newnode.data <temp.data:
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

    def minimum_value(self,temp):
        while temp.left is not None:
            temp=temp.left
        return temp.data

    def maximum_value(self,temp):
        while temp.right is not None:
            temp=temp.right
        return temp.data

    def helper(self,temp):
        while temp.left is not None:
            temp=temp.left
        return temp

    def delete(self,temp,value):
        if temp is None:
            return temp
        if value<temp.data:
            temp.left=self.delete(temp.left,value)
        elif value>temp.data:
            temp.right=self.delete(temp.right,value)
        else:
            #No Child
            if temp.left is None and temp.right is None:
                return None
            #Only Left Child
            if temp.right is None:
                return temp.left
            #Only Right Child
            if temp.left is None:
                return temp.right
            #Two Children
            else:
                minnode=self.helper(temp.right)
                temp.data=minnode.data
                temp.right=self.delete(temp.right,minnode.data)
        return temp

    # Print Level Wise Nodes
    def levelorder(self):
        if self.root is None:
            return
        queue = []
        queue.append(self.root)
        while len(queue) > 0:
            temp = queue.pop(0)
            print(temp.data, end=" ")
            if temp.left is not None:
                queue.append(temp.left)
            if temp.right is not None:
                queue.append(temp.right)

    # Search a node
    def search(self, temp, value):
        if temp is None:
            return False
        if temp.data == value:
            return True
        elif value < temp.data:
            return self.search(temp.left, value)
        else:
            return self.search(temp.right, value)
        
    # Count Nodes at a Particular Level
    def countlevel(self, temp, level):
        if temp is None:
            return 0
        if level == 0:
            return 1
        return (self.countlevel(temp.left, level - 1) +
                self.countlevel(temp.right, level - 1))
    
    # Count Nodes at Every Level
    def countalllevels(self, temp, level=0):
        if temp is None:
            return
        count = self.countlevel(temp, level)
        if count == 0:
            return
        print("Level", level + 1, ":", count)
        self.countalllevels(temp, level + 1)
    
    # Count Nodes Greater Than Given Value
    def countgreater(self, temp, value):
        if temp is None:
            return 0
        if temp.data > value:
            return (1 + self.countgreater(temp.left, value) +
                    self.countgreater(temp.right, value))
        else:
            return self.countgreater(temp.right, value)
    
    def average(self, temp):
        if temp is None:
            return 0
        total = self.sum_nodes(temp)
        count = self.countnodes(temp)
        return total / count
    
    def sum_nodes(self, temp):
        if temp is None:
            return 0
        return temp.data + self.sum_nodes(temp.left) + self.sum_nodes(temp.right)
    
    def countnodes(self, temp):
        if temp is None:
            return 0
        return 1 + self.countnodes(temp.left) + self.countnodes(temp.right)


t=BST()
t.insert(Node(10))
t.insert(Node(20))
t.insert(Node(5))
t.insert(Node(-3))
t.insert(Node(15))
t.inorder(t.root)
t.root=t.delete(t.root,-3)
print("\n")
t.inorder(t.root)
if t.search(t.root, 15):
    print("Node Found")
else:
    print("Node Not Found")
t.levelorder()
print("Node Count at Each Level:")
t.countalllevels(t.root)
print("Count of nodes greater than 10:",t.countgreater(t.root, 10))
print("\nAverage:", t.average(t.root))