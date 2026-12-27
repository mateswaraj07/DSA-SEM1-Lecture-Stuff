def partition(a,low,high):
    pivot=low
    i=low+1
    j=high
    while i<=j:
        while i<=high and a[i]<=a[pivot]:
            i+=1
        while a[j]>a[pivot]:
            j-=1
        if i<j:
            a[i],a[j]=a[j],a[i]
    a[pivot],a[j]=a[j],a[pivot]
    return j

def quick_sort(a,low,high):
    if low<high:
        p=partition(a,low,high)
        quick_sort(a,low,p-1)
        quick_sort(a,p+1,high)

n=int(input("How many elements? "))
arr=[]
for i  in range(n):
    arr.append(int(input("Enter element: ")))
quick_sort(arr,0,n-1)
print(arr)
