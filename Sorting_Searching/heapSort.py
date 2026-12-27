"""
Heap Sort in Python
Heap Sort is a sorting algorithm that uses a 
Binary Heap data structure to arrange elements in ascending order.
It uses a Max Heap, where the parent node is always greater than or equal to its child nodes.
"""
def heapify(a, n, i):
    largest = i
    left = 2 * i + 1
    right = 2 * i + 2
    if left < n and a[left] > a[largest]:
        largest = left
    if right < n and a[right] > a[largest]:
        largest = right
    if largest != i:
        a[i], a[largest] = a[largest], a[i]
        heapify(a, n, largest)
def heap_sort(a):
    n = len(a)
    # Build Max Heap
    for i in range(n // 2 - 1, -1, -1):
        heapify(a, n, i)
    # Extract elements from heap
    for i in range(n - 1, 0, -1):
        a[0], a[i] = a[i], a[0]
        heapify(a, i, 0)
n = int(input("Enter number of elements: "))
a = []
for i in range(n):
    a.append(int(input("Enter number: ")))
print("Original List:", a)
heap_sort(a)
print("Sorted List:", a)