"""Question 4. Examination Result Analysis
An examination department stores student marks in a BST.
Tasks:
1. Insert marks: 65, 40, 85, 25, 50, 75, 95, 45, 55, 90.
2. Display all three traversals.
3. Find the highest and lowest marks.
4. Count students scoring above 60.
5. Calculate total and average marks.
6. Search for marks 75.
7. Delete marks 40 and 85.
8. Count leaf nodes.
9. Find the height of the BST.
10.Display the number of nodes at every level."""
class Node:
    def __init__(self, mark):
        self.mark = mark
        self.left = None
        self.right = None
class BST:
    def __init__(self):
        self.root = None
    # Insert a mark
    def insert(self, mark):
        new_node = Node(mark)
        if self.root is None:
            self.root = new_node
            return
        temp = self.root
        while True:
            if mark < temp.mark:
                if temp.left is None:
                    temp.left = new_node
                    return
                temp = temp.left
            else:
                if temp.right is None:
                    temp.right = new_node
                    return
                temp = temp.right
    # Inorder: Left, Root, Right
    def inorder(self, temp):
        if temp is not None:
            self.inorder(temp.left)
            print(temp.mark, end=" ")
            self.inorder(temp.right)
    # Preorder: Root, Left, Right
    def preorder(self, temp):
        if temp is not None:
            print(temp.mark, end=" ")
            self.preorder(temp.left)
            self.preorder(temp.right)
    # Postorder: Left, Right, Root
    def postorder(self, temp):
        if temp is not None:
            self.postorder(temp.left)
            self.postorder(temp.right)
            print(temp.mark, end=" ")
    # Find highest mark
    def highest(self):
        temp = self.root
        while temp.right is not None:
            temp = temp.right
        return temp.mark
    # Find lowest mark
    def lowest(self):
        temp = self.root
        while temp.left is not None:
            temp = temp.left
        return temp.mark
    # Count marks above a given value
    def count_above(self, temp, value):
        if temp is None:
            return 0
        count = 0
        if temp.mark > value:
            count = 1
        return count + self.count_above(temp.left, value) + self.count_above(temp.right, value)
    # Calculate total marks
    def total_marks(self, temp):
        if temp is None:
            return 0
        return temp.mark + self.total_marks(temp.left) + self.total_marks(temp.right)
    # Count students
    def count(self, temp):
        if temp is None:
            return 0
        return 1 + self.count(temp.left) + self.count(temp.right)
    # Search for a mark
    def search(self, mark):
        temp = self.root
        while temp is not None:
            if mark == temp.mark:
                return True
            elif mark < temp.mark:
                temp = temp.left
            else:
                temp = temp.right
        return False
    # Find minimum node in a subtree
    def minimum(self, temp):
        while temp.left is not None:
            temp = temp.left
        return temp
    # Delete a mark
    def delete(self, temp, mark):
        if temp is None:
            return None
        if mark < temp.mark:
            temp.left = self.delete(temp.left, mark)
        elif mark > temp.mark:
            temp.right = self.delete(temp.right, mark)
        else:
            # Node has no left child
            if temp.left is None:
                return temp.right
            # Node has no right child
            elif temp.right is None:
                return temp.left
            # Node has two children
            successor = self.minimum(temp.right)
            temp.mark = successor.mark
            temp.right = self.delete(temp.right, successor.mark)
        return temp
    # Count leaf nodes
    def leaf_count(self, temp):
        if temp is None:
            return 0
        if temp.left is None and temp.right is None:
            return 1
        return self.leaf_count(temp.left) + self.leaf_count(temp.right)
    # Find height (number of levels)
    def height(self, temp):
        if temp is None:
            return 0
        left_height = self.height(temp.left)
        right_height = self.height(temp.right)
        return 1 + max(left_height, right_height)
    # Print nodes at a particular level
    def print_level(self, temp, level):
        if temp is None:
            return
        if level == 1:
            print(temp.mark, end=" ")
        else:
            self.print_level(temp.left, level - 1)
            self.print_level(temp.right, level - 1)
    # Count nodes at a particular level
    def count_level(self, temp, level):
        if temp is None:
            return 0
        if level == 1:
            return 1
        return self.count_level(temp.left, level - 1) + self.count_level(temp.right, level - 1)
# Main program
bst = BST()
marks = [65, 40, 85, 25, 50, 75, 95, 45, 55, 90]
for mark in marks:
    bst.insert(mark)
print("Inorder Traversal:")
bst.inorder(bst.root)
print("\nPreorder Traversal:")
bst.preorder(bst.root)
print("\nPostorder Traversal:")
bst.postorder(bst.root)
print("\n\nHighest Mark:", bst.highest())
print("Lowest Mark:", bst.lowest())
print("Students scoring above 60:", bst.count_above(bst.root, 60))
total = bst.total_marks(bst.root)
students = bst.count(bst.root)
print("Total Marks:", total)
print("Average Marks:", total / students)
print("Search 75:", bst.search(75))
# Delete marks 40 and 85
bst.root = bst.delete(bst.root, 40)
bst.root = bst.delete(bst.root, 85)
print("\nInorder after deleting 40 and 85:")
bst.inorder(bst.root)
print("\nLeaf Nodes:", bst.leaf_count(bst.root))
height = bst.height(bst.root)
print("Height of BST:", height)
print("\nNumber of nodes at each level:")
for level in range(1, height + 1):
    print("Level", level, ":", bst.count_level(bst.root, level))