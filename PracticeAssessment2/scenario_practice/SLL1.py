"""Question 1: Student Record Management
A college maintains student records using a singly linked list.
Each node contains:
• Roll Number
• Student Name
• Marks
Requirements:
1. Add a student at the end.
2. Display all students.
3. Search for a student using Roll Number.
4. Update student marks.
5. Count the total number of students."""
class Node:
    def __init__(self,rollno,name,marks):
        self.rollno=rollno
        self.name=name
        self.marks=marks
        self.next=None
class SLL:
    def __init__(self):
        self.head=None
    def add_student(self,rollno,name,marks):
        new=Node(rollno,name,marks)
        if self.head is None:
            new.next=self.head
            self.head=new
        else:
            temp=self.head
            while temp.next is not None:
                temp=temp.next
            temp.next=new
    def display(self):
        if self.head is None:
            print("List is Empty!")
        else:
            temp=self.head
            while temp is not None:
                print(temp.rollno,temp.name,temp.marks)
                temp=temp.next
            print("None")
    def count(self):
        count=0
        if self.head is None:
            return count
        else:
            temp=self.head
            while temp is not None:
                count+=1
                temp=temp.next
            return count
    def search(self,rno):
        if self.head is None:
            print("List is Empty!")
        else:
            temp=self.head
            while temp is not None:
                if temp.rollno==rno:
                    print("Found: ",temp.rollno,temp.name,temp.marks)
                    return
                temp=temp.next
            print("Not Found!")
    def update(self,rno,newmarks):
            if self.head is None:
                print("List is Empty!")
            else:
                temp=self.head
                while temp is not None:
                    if temp.rollno==rno:
                        temp.marks=newmarks
                        print("Updated: ",temp.rollno,temp.name,temp.marks)
                        return
                    temp=temp.next
                print("Not Found!")
l=SLL()
l.add_student(1,"Swaraj",98)
l.add_student(2,"Shreepad",75)
l.add_student(3,"Pranav",69)
l.display()
print("Total Students: ",l.count())
l.search(3)
l.update(2,80)