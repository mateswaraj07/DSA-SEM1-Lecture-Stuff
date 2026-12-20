# Accept numbers from user
n = int(input("Enter number of elements: "))
a = []
for i in range(n):
    a.append(int(input("Enter number: ")))
# Bubble Sort
for i in range(n):
    for j in range(n-i-1):
        if a[j] > a[j+1]:
            a[j], a[j+1] = a[j+1], a[j]
print("Sorted List:", a)