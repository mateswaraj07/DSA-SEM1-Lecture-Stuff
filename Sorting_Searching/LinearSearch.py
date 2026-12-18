# Accept numbers from user
n = int(input("Enter how many numbers: "))
numbers = []
for i in range(n):
    num = int(input("Enter number: "))
    numbers.append(num)
# Display list
print("List:", numbers)
# Accept element to search
key = int(input("Enter element to search: "))
# Linear Search
for i in range(n):
    if numbers[i] == key:
        print("Element found at position:", i + 1)
        break
else:
    print("Element not found")