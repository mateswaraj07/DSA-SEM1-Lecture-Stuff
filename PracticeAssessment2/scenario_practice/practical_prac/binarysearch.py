def binary_search(arr,key):
    low=0
    high=len(arr)-1
    while low<=high:
        mid=(low+high)//2
        if arr[mid]==key:
            print("Element found at position: ",mid+1)
            break
        elif arr[mid]<key:
            low=mid+1
        else:
            high=mid-1
    else:
        print("Element not found!")
n=int(input("How many elements? "))
arr=[]
for i  in range(n):
    arr.append(int(input("Enter element: ")))
arr.sort()
print("Array: ",arr)
key=int(input("Element element to search: "))
binary_search(arr,key)