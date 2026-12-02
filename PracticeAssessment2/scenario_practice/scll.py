"""Singly Circular LL:
Question 1
Bank Transaction Management
A bank stores transaction details in a circular linked list.
Each node contains:
• Transaction ID
• Account Number
• Transaction Type
• Amount
Write a program to:
1. Add a transaction.
2. Display all transactions.
3. Search using Transaction ID.
4. Delete a transaction.
5. Calculate total deposit amount.
6. Calculate total withdrawal amount"""
class Node:
    def __init__(self, tid, acc_no, t_type, amount):
        self.tid = tid
        self.acc_no = acc_no
        self.t_type = t_type
        self.amount = amount
        self.next = None


class SCLL:
    def __init__(self):
        self.head = None

    # 1. Add a transaction
    def insert(self, tid, acc_no, t_type, amount):
        new_node = Node(tid, acc_no, t_type, amount)

        if self.head is None:
            self.head = new_node
            new_node.next = self.head

        else:
            temp = self.head

            while temp.next != self.head:
                temp = temp.next

            temp.next = new_node
            new_node.next = self.head

        print("Transaction added successfully!")

    # 2. Display all transactions
    def display(self):
        if self.head is None:
            print("No transactions available!")
            return

        temp = self.head

        print("\nBank Transactions:")

        while True:
            print("Transaction ID:", temp.tid)
            print("Account Number:", temp.acc_no)
            print("Transaction Type:", temp.t_type)
            print("Amount:", temp.amount)
            print("----------------------")

            temp = temp.next

            if temp == self.head:
                break

    # 3. Search transaction using ID
    def search(self, tid):
        if self.head is None:
            print("No transactions available!")
            return

        temp = self.head

        while True:
            if temp.tid == tid:
                print("\nTransaction Found!")
                print("Transaction ID:", temp.tid)
                print("Account Number:", temp.acc_no)
                print("Transaction Type:", temp.t_type)
                print("Amount:", temp.amount)
                return

            temp = temp.next

            if temp == self.head:
                break

        print("Transaction not found!")

    # 4. Delete a transaction
    def delete(self, tid):
        if self.head is None:
            print("No transactions available!")
            return

        temp = self.head
        prev = None

        # Search for the transaction
        while True:
            if temp.tid == tid:
                break

            prev = temp
            temp = temp.next

            if temp == self.head:
                print("Transaction not found!")
                return

        # Only one node
        if temp == self.head and temp.next == self.head:
            self.head = None

        # Delete first node
        elif temp == self.head:
            last = self.head

            while last.next != self.head:
                last = last.next

            self.head = self.head.next
            last.next = self.head

        # Delete any other node
        else:
            prev.next = temp.next

        print("Transaction deleted successfully!")

    # 5. Calculate total deposit amount
    def total_deposit(self):
        if self.head is None:
            return 0

        total = 0
        temp = self.head

        while True:
            if temp.t_type.lower() == "deposit":
                total += temp.amount

            temp = temp.next

            if temp == self.head:
                break

        return total

    # 6. Calculate total withdrawal amount
    def total_withdrawal(self):
        if self.head is None:
            return 0

        total = 0
        temp = self.head

        while True:
            if temp.t_type.lower() == "withdrawal":
                total += temp.amount

            temp = temp.next

            if temp == self.head:
                break

        return total


# Main program
bank = SCLL()

while True:
    print("\n--- Bank Transaction Management ---")
    print("1. Add Transaction")
    print("2. Display Transactions")
    print("3. Search Transaction")
    print("4. Delete Transaction")
    print("5. Total Deposit Amount")
    print("6. Total Withdrawal Amount")
    print("7. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        tid = int(input("Enter Transaction ID: "))
        acc_no = int(input("Enter Account Number: "))
        t_type = input("Enter Transaction Type (Deposit/Withdrawal): ")
        amount = float(input("Enter Amount: "))

        bank.insert(tid, acc_no, t_type, amount)

    elif choice == 2:
        bank.display()

    elif choice == 3:
        tid = int(input("Enter Transaction ID to search: "))
        bank.search(tid)

    elif choice == 4:
        tid = int(input("Enter Transaction ID to delete: "))
        bank.delete(tid)

    elif choice == 5:
        print("Total Deposit Amount:", bank.total_deposit())

    elif choice == 6:
        print("Total Withdrawal Amount:", bank.total_withdrawal())

    elif choice == 7:
        print("Exiting...")
        break

    else:
        print("Invalid choice!")