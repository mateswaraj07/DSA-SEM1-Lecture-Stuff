def bubble_sort(a,n):
    for i in range(n):
        for j in range(n-i-1):
            if a[j]>a[j+1]:
                a[j],a[j+1]=a[j+1],a[j]
    return a
n=int(input("How many elements? "))
arr=[]
for i  in range(n):
    arr.append(int(input("Enter element: ")))
result=bubble_sort(arr,n)
print(result)