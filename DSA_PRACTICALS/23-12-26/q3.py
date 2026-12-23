"""3. Write a program to accept array elements from user and perform following operations 
          a. Create Bubble_Sort Function to sort given array 
          b. Create Binary_Search  Function to search any elements in the data set"""

def bubble_sort(a,n):
    for i in range(n):   #for n-1 passes
        for j in range(n-i-1):   #reduce comparisons because largest element are already at end
            if a[j]>a[j+1]:      #compare two adjacent elements
                a[j],a[j+1]=a[j+1],a[j]    #swap if left is greater
    return a

def binary_search(numbers,key):
    low=0
    high=len(numbers)-1
    while low<=high:
        mid=(low+high)//2    #divide the list in two halves
        if numbers[mid]==key:   #found
            print("Element found at position: ",mid+1)    
            break
        elif numbers[mid]<key:
            low=mid+1   #search right
        else:
            high=mid-1    #search left
    else:
        print("Element not found...")

n=int(input("Enter number of elements: "))
numbers=[]
for i in range(n):
    numbers.append(int(input("Enter element: ")))
print("Original List: ",numbers)
sort=bubble_sort(numbers,n)
print("Sorted list: ",sort)
key=int(input("Enter element to search: "))
binary_search(numbers,key)