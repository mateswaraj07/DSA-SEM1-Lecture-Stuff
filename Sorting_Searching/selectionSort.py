# Accept numbers from user
n = int(input("Enter number of elements: "))
a = []
for i in range(n):
    a.append(int(input("Enter number: ")))
# Selection Sort
for i in range(n):
    min_index = i
    for j in range(i + 1, n):
        if a[j] < a[min_index]:
            min_index = j
    a[i], a[min_index] = a[min_index], a[i]
print("Sorted List:", a)