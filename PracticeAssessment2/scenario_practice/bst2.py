"""Question 2. Employee Salary Management
A company stores employee salaries in a BST.
Tasks:
1. Insert salaries: 40000, 25000, 60000, 20000, 30000, 50000, 70000.
2. Display salaries in ascending order.
3. Find the highest and lowest salary.
4. Count employees earning more than 40000.
5. Calculate the average salary.
6. Search for salary 50000."""
class Node:
    def __init__(self,salary):
        self.left=None
        self.salary=salary
        self.right=None
class BST:
    def __init__(self):
        self.root=None
    # Insert Salary
    def insert(self,salary):
        new=Node(salary)
        if self.root is None:
            self.root=new
        else:
            temp=self.root
            while True:
                if new.salary<temp.salary:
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
    # Display Salaries in Ascending Order
    def inorder(self,temp):
        if temp is not None:
            self.inorder(temp.left)
            print(temp.salary,end=" ")
            self.inorder(temp.right)
    # Highest Salary
    def highest(self,temp):
        while temp.right is not None:
            temp=temp.right
        return temp.salary
    # Lowest Salary
    def lowest(self,temp):
        while temp.left is not None:
            temp=temp.left
        return temp.salary
    # Search Salary
    def search(self,temp,value):
        if temp is None:
            return False
        elif temp.salary==value:
            return True
        elif value<temp.salary:
            return self.search(temp.left,value)
        else:
            return self.search(temp.right,value)
    # Count Total Employees
    def count(self,temp):
        if temp is None:
            return 0
        else:
            return 1+self.count(temp.left)+self.count(temp.right)
    # Count Employees Earning More Than 40000
    def count_above(self,temp):
        if temp is None:
            return 0
        if temp.salary>40000:
            return 1+self.count_above(temp.left)+self.count_above(temp.right)
        else:
            return self.count_above(temp.left)+self.count_above(temp.right)
    # Calculate Total Salary
    def total_salary(self,temp):
        if temp is None:
            return 0
        else:
            return temp.salary+self.total_salary(temp.left)+self.total_salary(temp.right)
    # Calculate Average Salary
    def average(self):
        total=self.total_salary(self.root)
        count=self.count(self.root)
        if count==0:
            return 0
        return total/count
# Main Program
t=BST()
t.insert(40000)
t.insert(25000)
t.insert(60000)
t.insert(20000)
t.insert(30000)
t.insert(50000)
t.insert(70000)
print("Salaries in Ascending Order:")
t.inorder(t.root)
print(f"\n\nHighest Salary: {t.highest(t.root)}")
print(f"Lowest Salary: {t.lowest(t.root)}")
print("Employees earning more than 40000:",t.count_above(t.root))
print("Average Salary:",round(t.average(),2))
print("Search 50000:",t.search(t.root,50000))