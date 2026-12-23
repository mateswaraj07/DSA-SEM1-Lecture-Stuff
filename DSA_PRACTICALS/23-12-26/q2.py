"""2. Write a program to accept array elements from user and 
write a quick sort function to sort the array elements.
Quick sort-> Display count of no. of partiotions and and no. of swaps
"""

partition_count=0
swap_count=0
def partition(a,low,high):
    global partition_count,swap_count
    partition_count+=1
    pivot=low    #Select first element as pivot
    i=low+1      #starts checking from element after pivot
    j=high       #starts checking from last element
    while i<=j:
        while i<=high and a[i]<=a[pivot]:   #move i forward while elements are smaller than or equal to pivot
            i+=1
        while a[j]>a[pivot]:     #move j backward while elements are greater than pivot
            j-=1
        if i<j:
            a[i],a[j]=a[j],a[i]     #SWAP elements if i has not crossed j
            swap_count+=1
    a[pivot],a[j]=a[j],a[pivot]    #plce pivot at its correct sorted position
    swap_count+=1
    return j    #return correct position of pivot

def quick_sort(a,low,high):
    if low<high:      #Continue only if partition contains more than 1 element
        p=partition(a,low,high)    #find correct position of pivot
        quick_sort(a,low,p-1)      #sort left part
        quick_sort(a,p+1,high)     #sort right part

n=int(input("Enter number of elements: "))
a=[]
for i in range(n):
    a.append(int(input("Enter Element: ")))
print("Original Array: ",a)
quick_sort(a,0,n-1)
print("Sorted List: ",a)
print("No. of Partitions: ",partition_count)
print("No. of Swap Count: ",swap_count)