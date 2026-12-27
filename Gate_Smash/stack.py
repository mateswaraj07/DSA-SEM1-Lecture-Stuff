class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class Stack:
    def __init__(self):
        self.top = None

    # Push an element onto the stack
    def push(self, data):
        new = Node(data)
        new.next = self.top
        self.top = new

    # Pop an element from the stack
    def pop(self):
        if self.top is None:
            print("Stack is empty")
            return

        print("Popped:", self.top.data)
        self.top = self.top.next

    # Display stack elements
    def display(self):
        curr = self.top
        while curr is not None:
            print(curr.data, end=" -> ")
            curr = curr.next
        print("None")

    # Reverse using another stack
    def reverse(self):
        temp = Stack()

        while self.top is not None:
            data = self.top.data
            self.pop_node()
            temp.push(data)

        self.top = temp.top

    # Remove top node without printing
    def pop_node(self):
        if self.top is not None:
            self.top = self.top.next


# Main program
s = Stack()

s.push(10)
s.push(20)
s.push(30)
s.push(40)

print("Original stack:")
s.display()

print("After pop:")
s.pop()
s.display()

print("Reversed stack:")
s.reverse()
s.display()