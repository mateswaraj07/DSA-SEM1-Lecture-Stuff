class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class CircularQueue:
    def __init__(self):
        self.front = None
        self.rear = None

    # Insert an element
    def enqueue(self, data):
        new = Node(data)

        if self.front is None:
            self.front = self.rear = new
            new.next = new
        else:
            new.next = self.front
            self.rear.next = new
            self.rear = new

    # Delete an element
    def dequeue(self):
        if self.front is None:
            print("Queue is empty")
            return

        print("Deleted:", self.front.data)

        if self.front == self.rear:
            self.front = self.rear = None
        else:
            self.front = self.front.next
            self.rear.next = self.front

    # Print queue elements
    def print_queue(self):
        if self.front is None:
            print("Queue is empty")
            return

        curr = self.front

        while True:
            print(curr.data, end=" -> ")
            curr = curr.next

            if curr == self.front:
                break

        print("(back to front)")


# Main program
q = CircularQueue()

q.enqueue(10)
q.enqueue(20)
q.enqueue(30)
q.enqueue(40)

print("Circular Queue:")
q.print_queue()

q.dequeue()

print("After dequeue:")
q.print_queue()

q.enqueue(50)

print("After enqueue:")
q.print_queue()