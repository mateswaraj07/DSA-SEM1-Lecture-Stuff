class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class Queue:
    def __init__(self):
        self.front = None
        self.rear = None

    # Insert an element
    def enqueue(self, data):
        new = Node(data)

        if self.rear is None:
            self.front = self.rear = new
        else:
            self.rear.next = new
            self.rear = new

    # Delete an element
    def dequeue(self):
        if self.front is None:
            print("Queue is empty")
            return

        print("Deleted:", self.front.data)
        self.front = self.front.next

        if self.front is None:
            self.rear = None

    # Print queue elements
    def print_queue(self):
        curr = self.front

        while curr is not None:
            print(curr.data, end=" -> ")
            curr = curr.next

        print("None")


# Main program
q = Queue()

q.enqueue(10)
q.enqueue(20)
q.enqueue(30)
q.enqueue(40)

print("Queue:")
q.print_queue()

q.dequeue()

print("After dequeue:")
q.print_queue()