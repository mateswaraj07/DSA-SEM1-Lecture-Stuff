"""Question 4: Inventory Management
Each node contains:
• Item ID
• Item Name
• Stock
• Price
Requirements:
1. Add an item.
2. Search an item.
3. Update stock.
4. Delete an item if stock becomes zero.
5. Display all items.
6. Display items having stock below 10.
7. Calculate the total inventory value (sum of stock × price for every item).
"""
class Node:
    def __init__(self, iid, name, stock, price):
        self.iid = iid
        self.name = name
        self.stock = stock
        self.price = price
        self.next = None
class Inventory:
    def __init__(self):
        self.head = None
    # 1. Add item at the end
    def add_item(self, iid, name, stock, price):
        new = Node(iid, name, stock, price)
        if self.head is None:
            self.head = new
        else:
            temp = self.head
            while temp.next is not None:
                temp = temp.next
            temp.next = new
        print("Item added successfully!")

    # 2. Search item using Item ID
    def search_item(self, iid):
        temp = self.head
        while temp is not None:
            if temp.iid == iid:
                print("Item Found!")
                print(temp.iid, temp.name, temp.stock, temp.price)
                return
            temp = temp.next
        print("Item Not Found!")

    # 3. Update stock
    def update_stock(self, iid, new_stock):
        temp = self.head
        while temp is not None:
            if temp.iid == iid:
                temp.stock = new_stock
                print("Stock Updated!")
                if temp.stock == 0:
                    self.delete_item(iid)
                return
            temp = temp.next
        print("Item Not Found!")

    # 4. Delete item if stock is zero
    def delete_item(self, iid):
        if self.head is None:
            print("Inventory is empty!")
            return
        if self.head.iid == iid:
            if self.head.stock == 0:
                self.head = self.head.next
                print("Item Deleted!")
            else:
                print("Stock is not zero!")
            return
        temp = self.head
        while temp.next is not None:
            if temp.next.iid == iid:
                if temp.next.stock == 0:
                    temp.next = temp.next.next
                    print("Item Deleted!")
                else:
                    print("Stock is not zero!")
                return
            temp = temp.next
        print("Item Not Found!")

    # 5. Display all items
    def display_all(self):
        if self.head is None:
            print("Inventory is empty!")
            return
        temp = self.head
        while temp is not None:
            print(temp.iid, temp.name, temp.stock, temp.price)
            temp = temp.next

    # 6. Display items having stock below 10
    def display_low_stock(self):
        temp = self.head
        found = False
        while temp is not None:
            if temp.stock < 10:
                print(temp.iid, temp.name, temp.stock, temp.price)
                found = True
            temp = temp.next
        if not found:
            print("No low-stock items!")

    # 7. Calculate total inventory value
    def total_inventory_value(self):
        total = 0
        temp = self.head
        while temp is not None:
            total = total + (temp.stock * temp.price)
            temp = temp.next
        return total
# Main program
inv = Inventory()
inv.add_item(101, "Laptop", 15, 50000)
inv.add_item(102, "Mouse", 5, 500)
inv.add_item(103, "Keyboard", 8, 1000)
inv.add_item(104, "Monitor", 12, 10000)
print("\nAll Items:")
inv.display_all()
print("\nSearching:")
inv.search_item(102)
print("\nUpdating Stock:")
inv.update_stock(101, 8)
print("\nLow Stock Items:")
inv.display_low_stock()
print("\nTotal Inventory Value:")
print(inv.total_inventory_value())
print("\nDeleting Item:")
inv.update_stock(103, 0)
print("\nFinal Inventory:")
inv.display_all()