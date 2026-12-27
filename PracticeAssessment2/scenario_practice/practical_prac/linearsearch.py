n=int(input("How many elements? "))
arr=[]
for i  in range(n):
    arr.append(int(input("Enter element: ")))
print("Array: ",arr)
key=int(input("Element element to search: "))
for i in range(n):
    if arr[i]==key:
        print("Element found at position: ",i+1)
        break
else:
    print("Element not found!")