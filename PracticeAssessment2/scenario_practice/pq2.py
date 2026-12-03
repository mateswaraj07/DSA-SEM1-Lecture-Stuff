"""2. College Assignment Submission
Develop a Python program to manage student assignment submissions.
Requirements:
1. Accept student ID, student name and priority.
2. Priority 1 = Urgent, 2 = Regular, 3 = Low.
3. Urgent assignments must be evaluated first.
Write the following functions:
• add_submission() – Add submission.
• display_next() – Display next submission.
• remove_submission() – Remove evaluated submission.
• display_all() – Display all submissions."""
class Node:
    def __init__(self,sid,sname,pr):
        self.sid=sid
        self.sname=sname
        self.pr=pr
        self.next=None
class PQ:
    def __init__(self):
        self.front=None
    def add_submission(self,sid,sname,pr):
        new=Node(sid,sname,pr)
        if self.front is None or pr<self.front.pr:
            new.next=self.front
            self.front=new
        else:
            temp=self.front
            while temp.next is not None and pr>=temp.next.pr:
                temp=temp.next
            new.next=temp.next
            temp.next=new
        print("Submission Added Successfully...")
    def next_submission(self):
        if self.front is not None:
            print(f"Next Submission: {self.front.sid, self.front.sname, self.front.pr}")
        else:
            print("No more submissions!")
    def remove_submission(self):
        if self.front is None:
            print("No more submissions!")
        else:
            print(f"Evaluated: {self.front.sid, self.front.sname, self.front.pr}")
            self.front=self.front.next
    def display_all(self):
        if self.front is None:
            print("No Submissions!")
        else:
            curr=self.front
            while curr is not None:
                print(f"Submission: {curr.sid, curr.sname, curr.pr}")
                curr=curr.next

q=PQ()
q.add_submission(101,"Rahul",3)
q.add_submission(102,"Amit",1)
q.add_submission(103,"Sneha",2)
q.add_submission(104,"Rohit",1)
q.add_submission(105,"Jayashree",4)
print("\nAll Submissions:") 
q.display_all()
q.next_submission()
q.remove_submission()