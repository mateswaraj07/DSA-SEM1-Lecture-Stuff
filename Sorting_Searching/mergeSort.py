def merge(a, low, mid, high):
    left = a[low:mid+1]
    right = a[mid+1:high+1]
    i = 0
    j = 0
    k = low
    while i < len(left) and j < len(right):
        if left[i] < right[j]:
            a[k] = left[i]
            i += 1
        else:
            a[k] = right[j]
            j += 1
        k += 1
    while i < len(left):
        a[k] = left[i]
        i += 1
        k += 1
    while j < len(right):
        a[k] = right[j]
        j += 1
        k += 1
def merge_sort(a, low, high):
    if low < high:
        mid = (low + high) // 2
        merge_sort(a, low, mid)
        merge_sort(a, mid + 1, high)
        merge(a, low, mid, high)
# Main Program
n = int(input("Enter number of elements: "))
a = []
for i in range(n):
    a.append(int(input("Enter number: ")))
print("Original List:", a)
merge_sort(a, 0, n - 1)
print("Sorted List: ", a)