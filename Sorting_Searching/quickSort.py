def partition(a, low, high):
    pivot = low
    i = low + 1
    j = high
    while i <= j:
        while i <= high and a[i] <= a[pivot]:
            i += 1
        while a[j] > a[pivot]:
            j -= 1
        if i < j:
            a[i], a[j] = a[j], a[i]
    a[pivot], a[j] = a[j], a[pivot]
    return j
def quick_sort(a, low, high):
    if low < high:
        p = partition(a, low, high)
        quick_sort(a, low, p - 1)
        quick_sort(a, p + 1, high)
# Main Program
n = int(input("Enter number of elements: "))
a = []
for i in range(n):
    a.append(int(input("Enter number: ")))
print("Original List:", a)
quick_sort(a, 0, n - 1)
print("Sorted List:", a)
# # Partition Function
# def partition(numbers, low, high):
#     pivot = numbers[high]
#     i = low - 1
#     for j in range(low, high):
#         if numbers[j] < pivot:
#             i += 1
#             temp = numbers[i]
#             numbers[i] = numbers[j]
#             numbers[j] = temp
#     temp = numbers[i + 1]
#     numbers[i + 1] = numbers[high]
#     numbers[high] = temp
#     return i + 1
# # Quick Sort Function
# def quick_sort(numbers, low, high):
#     if low < high:
#         pi = partition(numbers, low, high)
#         quick_sort(numbers, low, pi - 1)
#         quick_sort(numbers, pi + 1, high)
# # Main Program
# n = int(input("Enter number of elements: "))
# numbers = []
# for i in range(n):
#     num = int(input("Enter number: "))
#     numbers.append(num)
# print("Original List:", numbers)
# quick_sort(numbers, 0, n - 1)
# print("Sorted List:", numbers)