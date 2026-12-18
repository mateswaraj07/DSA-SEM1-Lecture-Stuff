#1.
numbers = [10, 20, 30, 40, 50, 60, 70]
key = int(input("Enter element to search: "))
low = 0
high = len(numbers) - 1
while low <= high:
    mid = (low + high) // 2
    if numbers[mid] == key:
        print("Element found at position:", mid + 1)
        break
    elif numbers[mid] < key:
        low = mid + 1
    else:
        high = mid - 1
else:
    print("Element not found")

#2.
# Accept numbers from user
n = int(input("Enter how many numbers: "))
numbers = []
for i in range(n):
    num = int(input("Enter number: "))
    numbers.append(num)
# Sort the list
numbers.sort()
print("Sorted List:", numbers)
# Accept element to search
key = int(input("Enter element to search: "))
# Binary Search
low = 0
high = len(numbers) - 1
while low <= high:
    mid = (low + high) // 2
    if numbers[mid] == key:
        print("Element found at position:", mid + 1)
        break
    elif numbers[mid] < key:
        low = mid + 1
    else:
        high = mid - 1
else:
    print("Element not found")

#3.
# Accept numbers from user
n = int(input("Enter how many numbers: "))
numbers = []
for i in range(n):
    num = int(input("Enter number: "))
    numbers.append(num)
# Sorting using Bubble Sort
for i in range(n):
    for j in range(n - i - 1):
        if numbers[j] > numbers[j + 1]:
            temp = numbers[j]
            numbers[j] = numbers[j + 1]
            numbers[j + 1] = temp
print("Sorted List:", numbers)
# Accept element to search
key = int(input("Enter element to search: "))
# Binary Search
low = 0
high = n - 1
while low <= high:
    mid = (low + high) // 2
    if numbers[mid] == key:
        print("Element found at position:", mid + 1)
        break
    elif numbers[mid] < key:
        low = mid + 1
    else:
        high = mid - 1
else:
    print("Element not found")