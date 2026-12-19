# Accept numbers from user
n = int(input("Enter number of elements: "))
a = []
for i in range(n):
    a.append(int(input("Enter number: ")))
# Insertion Sort
for i in range(1, n):
    key = a[i]
    j = i - 1
    while j >= 0 and a[j] > key:
        a[j + 1] = a[j]
        j -= 1
    a[j + 1] = key
print("Sorted List:", a)